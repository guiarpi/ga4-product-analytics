"""queries.py builds SQL strings only, so their structure can be checked offline."""
import inspect
import re

import pytest

import queries

W = ("proj.dataset_x", "20240101", "20240131")


def all_query_sql():
    """Every public *_sql builder in queries.py, called with a test window."""
    out = {}
    for name, fn in inspect.getmembers(queries, inspect.isfunction):
        if not name.endswith("_sql") or name.startswith("_"):
            continue
        n_args = len(inspect.signature(fn).parameters)
        out[name] = fn(*W[:1]) if n_args == 1 else fn(*W)
    return out


def test_every_query_scans_only_the_window():
    for name, sql in all_query_sql().items():
        assert "`proj.dataset_x.events_*`" in sql, name
        if name != "date_range_sql":           # reads table names only, by design
            assert sql.count("_TABLE_SUFFIX BETWEEN '20240101' AND '20240131'") >= sql.count("events_*`"), name


def test_no_unfilled_placeholders():
    for name, sql in all_query_sql().items():
        assert "{" not in sql and "}" not in sql, name


def test_step_flags_are_sequential_and_never_null():
    sql = queries.sessions_cte(*W)
    assert "ts_s IS NOT NULL AS s1" in sql
    assert "IFNULL(ts_s IS NOT NULL AND ts_v >= ts_s, FALSE) AS s2" in sql
    assert ("IFNULL(ts_s IS NOT NULL AND ts_v >= ts_s AND ts_c >= ts_v AND ts_k >= ts_c "
            "AND ts_p >= ts_k, FALSE) AS s5") in sql


def test_funnel_columns_follow_step_order():
    sql = queries.session_funnel_sql(*W)
    cols = re.findall(r"AS (sessions|view_item|add_to_cart|begin_checkout|purchase)\b", sql.split("SELECT\n  ")[-1])
    assert cols == ["sessions", "view_item", "add_to_cart", "begin_checkout", "purchase"]
    assert sql.rstrip().endswith("FROM sessions WHERE s1")


def test_shoppers_funnel_starts_at_view_item():
    sql = queries.shoppers_funnel_sql(*W)
    assert "'session_start'" not in sql
    assert "ts_v IS NOT NULL AS s1" in sql
    assert "COUNT(*) AS view_item" in sql and "COUNTIF(s4) AS purchase" in sql


def test_grouped_funnel_groups_by_position():
    sql = queries.device_funnel_sql(*W)
    assert "device.category AS device_category" in sql
    assert "GROUP BY 1" in sql and "ORDER BY sessions DESC" in sql


def test_channel_funnel_uses_session_medium_not_first_touch_for_the_session():
    sql = queries.channel_funnel_sql(*W)
    assert "session_attrs AS (" in sql                       # medium from every event of the session
    assert "COALESCE(session_medium, '(not set)') AS session_medium" in sql
    assert "traffic_source.medium AS first_touch_medium" in sql
    assert "GROUP BY 1, 2" in sql
    assert "SUM(IF(s5, IFNULL(revenue, 0), 0))" in sql      # revenue of full-sequence sessions only


def test_category_query_counts_only_the_carted_item():
    sql = queries.category_sql(*W)
    assert "event_name='add_to_cart' AND quantity > 0" in sql
    assert queries.CATEGORY_LABEL_SQL in sql


@pytest.mark.parametrize("entry, first", [("session_start", "sessions"), ("view_item", "view_item")])
def test_funnel_sql_entry_names_the_first_count(entry, first):
    assert f"COUNT(*) AS {first}" in queries.funnel_sql(*W, entry=entry)


def test_medians_are_exact():
    # APPROX_QUANTILES varies between uncached runs, so a regenerated page could
    # show a different median with no change to the data or code.
    for name, sql in all_query_sql().items():
        assert "APPROX_QUANTILES" not in sql, name


def test_dashboard_queries_list_matches_what_it_runs():
    # q() refuses unlisted builders at run time; this catches it before a run.
    import ast, pathlib
    src = pathlib.Path(__file__).resolve().parent.parent.joinpath("generate_dashboard.py").read_text()
    called = set(re.findall(r"\bq\(queries\.(\w+_sql)\s*[,)]", src))   # with or without arguments
    tree = ast.parse(src)
    listed = next({e.attr for e in node.value.elts} for node in ast.walk(tree)
                  if isinstance(node, ast.Assign)
                  and getattr(node.targets[0], "id", None) == "DASHBOARD_QUERIES")
    assert called == listed


def test_brief_context_version_matches_notebook():
    # The notebook stamps the brief with its version; the dashboard flags a brief
    # below its own. If the two drift, a fresh brief is wrongly flagged (or a
    # stale one is not).
    import json, pathlib
    root = pathlib.Path(__file__).resolve().parent.parent
    gen = re.search(r"^BRIEF_CONTEXT_VERSION = (\d+)", root.joinpath("generate_dashboard.py").read_text(), re.M)
    nb = json.loads(root.joinpath("ga4_funnel_analysis.ipynb").read_text())
    code = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    found = re.findall(r"^BRIEF_CONTEXT_VERSION = (\d+)", code, re.M)
    assert gen and found == [gen.group(1)]


def test_multi_row_results_have_a_total_order():
    # Ties in ORDER BY let BigQuery return rows in any order, which reorders
    # notebook tables and the saved brief context between identical runs.
    expected = {
        "device_funnel_sql":   "ORDER BY sessions DESC, device_category",
        "country_funnel_sql":  "ORDER BY sessions DESC, country",
        "channel_funnel_sql":  "ORDER BY session_medium, first_touch_medium",
        "event_inventory_sql": "ORDER BY event_count DESC, event_name",
        "event_quality_sql":   "ORDER BY event_name DESC",
        "category_sql":        "ORDER BY viewing_sessions DESC, item_category",
        "session_quality_sql": "ORDER BY cut, size_bucket, dev, attributed, visitor",
        "cohort_sql":          "ORDER BY f.cohort_week, weeks_since_cohort",
        "cohort_channel_sql":  "ORDER BY 1, 2",
        "price_band_sql":      "ORDER BY price_band",
        "landing_pages_sql":   "ORDER BY sessions DESC, landing_page",
        "category_overlap_sql": "ORDER BY sightings DESC, item_name",
        "purchase_paths_sql":  "ORDER BY path, hours_since_cart, session_number_in_window, revenue",
        "cart_recovery_sql":   "ORDER BY reached_checkout, hours_to_next_purchase, hours_left",
        "daily_cart_events_sql": "ORDER BY event_date",
        "page_tracking_sql":   "ORDER BY page_path, week",
    }
    sqls = all_query_sql()
    for name, clause in expected.items():
        assert clause in sqls[name], name
    assert "ORDER BY event_timestamp, medium LIMIT 1" in queries.session_attrs_cte(*W)


def test_price_bands_cover_every_positive_price_once():
    sql = queries._price_band_sql("p")
    labels = [label for _, label in queries.PRICE_BANDS]
    assert all(f"'{l}'" in sql for l in labels)
    assert "p IS NULL OR p <= 0 THEN NULL" in sql            # no band for missing or zero prices
    bounds = [hi for hi, _ in queries.PRICE_BANDS if hi]
    assert bounds == sorted(bounds) and queries.PRICE_BANDS[-1][0] is None


def test_landing_pages_use_the_funnel_session_table():
    sql = queries.landing_pages_sql(*W)
    assert "COUNTIF(s.s2) AS view_item" in sql and "WHERE s.s1" in sql
    assert "HAVING COUNT(*) >= 100" in sql
    assert "event_name = 'page_view'" in sql


def test_landing_diagnosis_quotes_and_limits_its_pages():
    sql = queries.landing_diagnosis_sql(*W, pages=("/a", "/b'c"))
    assert "IN ('/a', '/bc')" in sql                 # a quote cannot break out of the list
    assert "IF(landing_page = page_path, 'landed', 'inside')" in sql
    assert sql.count("FROM `proj.dataset_x.events_*`") == 1     # one pass over the events


def test_cross_session_queries_use_the_funnel_session_table():
    for sql in (queries.purchase_paths_sql(*W), queries.cart_recovery_sql(*W)):
        assert "sessions AS (" in sql and "ROWS BETWEEN" in sql
    assert "WHERE ts_p IS NOT NULL" in queries.purchase_paths_sql(*W)
    assert "WHERE ts_c IS NOT NULL AND ts_p IS NULL" in queries.cart_recovery_sql(*W)



def test_cohorts_are_new_users_only():
    # Users whose first session in the window is a return visit were acquired before it;
    # counted as new they inflated the earliest cohorts (a left-censoring boundary effect).
    for sql in (queries.cohort_sql(*W), queries.pbi_users_sql(*W)):
        assert "WHERE first.sn = 1" in sql
    assert "WHERE fs.f.sn = 1" in queries.cohort_channel_sql(*W)
    cov = queries.cohort_coverage_sql(*W)
    assert "COUNTIF(sn = 1) FROM u) AS new_users" in cov and "COUNTIF(sn > 1) FROM u) AS known_users" in cov
    assert "DATE_ADD(u.wk, INTERVAL 13 DAY) <= PARSE_DATE('%Y%m%d', '20240131')" in cov   # next week observed
