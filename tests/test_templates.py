"""Every dashboard template parses, and only uses the filters the generator provides."""
from pathlib import Path

import jinja2
import jinja2.meta
import pytest

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"


def env():
    e = jinja2.Environment(loader=jinja2.FileSystemLoader(TEMPLATES), autoescape=True,
                           undefined=jinja2.StrictUndefined)
    e.filters["fmt"] = lambda value, spec: format(value, spec)
    e.filters["pval"] = lambda p: "p"
    return e


NAMES = sorted(p.relative_to(TEMPLATES).as_posix() for p in TEMPLATES.rglob("*") if p.suffix in (".j2", ".css"))


@pytest.mark.parametrize("name", NAMES)
def test_template_parses(name):
    e = env()
    e.parse(e.loader.get_source(e, name)[0])        # raises TemplateSyntaxError on bad syntax


def test_every_include_exists():
    e = env()
    for name in NAMES:
        for ref in jinja2.meta.find_referenced_templates(e.parse(e.loader.get_source(e, name)[0])):
            assert ref in NAMES, f"{name} includes missing template {ref}"


def test_fmt_filter_matches_python_format():
    e = env()
    out = e.from_string("{{ 354857|fmt(',') }} {{ 0.76679|fmt('.2f') }} {{ -0.33|fmt('+.2f') }}").render()
    assert out == "354,857 0.77 -0.33"


def test_values_are_escaped_unless_marked_safe():
    e = env()
    assert e.from_string("{{ x }}").render(x="<Other>") == "&lt;Other&gt;"
    assert e.from_string("{{ x|safe }}").render(x="<b>ok</b>") == "<b>ok</b>"


# ── E13: the test line reads right in each case ──────────────────────────────
def _render_test(t):
    tpl = env().from_string('{% from "partials/test_macros.html.j2" import test_text %}'
                            '{{ test_text(t, "sessions", 8) }}')
    return " ".join(tpl.render(t=t).split())


def test_test_line_quick_test_with_a_partial_fix():
    from metrics import test_plan
    out = _render_test(test_plan(8.5, 20.3, weekly_units=5000))
    assert "under a week" in out and "8.5% → 20.3%" in out
    assert "partial fix is measurable too" in out and "longer than" not in out


def test_test_line_untestable_target():
    from metrics import test_plan
    out = _render_test(test_plan(10.0, 10.5, weekly_units=500))
    assert "longer than 8 weeks" in out and "partial fix" not in out


def test_test_line_no_partial_fix_claim_when_4_weeks_cannot_see_one():
    from metrics import test_plan
    t = test_plan(10.0, 15.0, weekly_units=200)        # needs ~7 weeks: testable, but 4 weeks detect > 5pp
    assert t["testable"] and t["detectable_pct"] > t["target_pct"]
    assert "partial fix" not in _render_test(t)


# ── E14: the tracking-check paragraph says what scrolling did ─────────────────
def test_tracking_check_wording_follows_the_kind_of_gap():
    src = (TEMPLATES / "partials" / "data_quality.html.j2").read_text()
    i = src.index("{% for g in tracking_page_gaps %}")
    tpl = env().from_string(src[i:src.index("{% endfor %}", i) + len("{% endfor %}")])
    g = {"page": "/p", "from": "1 Dec", "to": "21 Dec", "rate_in": 0.5, "rate_out": 30.0,
         "scroll_in": 2.0, "scroll_out": 9.0, "known": False}
    silent = " ".join(tpl.render(tracking_page_gaps=[dict(g, kind="tag silent")]).split())
    broken = " ".join(tpl.render(tracking_page_gaps=[dict(g, kind="page stopped showing products")]).split())
    assert "while scrolling held" in silent and "scrolling fell too" not in silent
    assert "and scrolling fell too" in broken and "New — check this" in broken
