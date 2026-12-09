"""ci_utils.py — the scheduled workflow commits only on a real change."""
from ci_utils import meaningful_change, without_dates

PAGE = '<span>Generated 2026-11-22</span><p>0.77% ended in a purchase</p><p class="t">generated 2026-11-22</p>'


def test_a_new_date_alone_is_not_a_change():
    assert not meaningful_change(PAGE, PAGE.replace("2026-11-22", "2026-12-07"))


def test_a_changed_number_is_a_change():
    assert meaningful_change(PAGE, PAGE.replace("0.77%", "0.78%"))


def test_only_generated_stamps_are_ignored():
    # A date inside the analysis (e.g. a tracking gap) must still count.
    a = PAGE + "<p>silent from 2020-11-30</p>"
    assert meaningful_change(a, a.replace("2020-11-30", "2020-12-07"))
    assert "Generated <date>" in without_dates(PAGE) and "generated <date>" in without_dates(PAGE)


def test_a_python_patch_release_is_not_a_change():
    # The runner's setup-python "3.13" moves to each new patch release.
    a = PAGE + '<p class="table-note">Python 3.13.13 · Plotly 6.7.0</p>'
    assert not meaningful_change(a, a.replace("3.13.13", "3.13.18"))
    assert meaningful_change(a, a.replace("Python 3.13.13", "Python 3.14.0"))
    assert meaningful_change(a, a.replace("Plotly 6.7.0", "Plotly 6.8.0"))


# ── E14: tracking monitor annotations ─────────────────────────────────────────
from ci_utils import tracking_report

_PAGE = {"page": "/tee", "kind": "tag silent", "from": "30 Nov 2020", "to": "17 Jan 2021",
         "rate_in": 0.7, "rate_out": 61.7}


def test_tracking_report_all_clear():
    notes, summary = tracking_report([], [])
    assert notes == [] and "All clear" in summary


def test_a_known_page_gap_is_a_notice_and_a_new_one_a_warning():
    notes, summary = tracking_report([], [dict(_PAGE, known=True), dict(_PAGE, page="/new", known=False)])
    assert notes[0].startswith("::notice title=Tracking check (known)::/tee")
    assert notes[1].startswith("::warning title=Tracking check::/new")
    assert "1 new flag(s), 1 known" in summary and "| `/tee` | tag silent (known) |" in summary


def test_event_gaps_are_warnings_and_capped():
    gaps = [{"date": f"{k} Jan 2021", "event": "add_to_cart", "before": "view_item",
             "recorded": 3, "expected": 812.4} for k in range(1, 13)]
    notes, summary = tracking_report(gaps, [])
    assert len(notes) == 11 and notes[0] == ("::warning title=Tracking check::add_to_cart on 1 Jan 2021: "
                                             "3 recorded, ~812 expected from view_item")
    assert "2 more" in notes[-1] and summary.count("| `add_to_cart` |") == 12
