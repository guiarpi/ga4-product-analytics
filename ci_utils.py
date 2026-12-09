"""
ci_utils.py
-----------
Helpers for the scheduled regeneration workflow (.github/workflows/
regenerate_dashboard.yml, roadmap E8).

    python ci_utils.py dashboard-changed

compares the freshly generated dashboard.html with the committed one, ignoring
the "Generated YYYY-MM-DD" stamps and the Python patch release in the footer
(the runner's 3.13.x moves on its own and changes no output). It prints changed=true/false (and writes it
to $GITHUB_OUTPUT when run in Actions), so the workflow commits only when the
page really changed — on a static dataset, a weekly run changes nothing else.

tracking_report() turns the tracking monitor's flags (roadmap E14) into GitHub
Actions annotations and a job-summary block: a warning for each new flag, a
notice for one the analysis already handles. The build never fails on them —
the page still publishes, with the flag on it.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

DATE_STAMP = re.compile(r"\b([Gg]enerated) \d{4}-\d{2}-\d{2}\b")
PYTHON_PATCH = re.compile(r"\b(Python \d+\.\d+)\.\d+\b")


def without_dates(html: str) -> str:
    """The page with its generated-date stamps and Python patch release neutralised."""
    return PYTHON_PATCH.sub(r"\1.<patch>", DATE_STAMP.sub(r"\1 <date>", html))


def meaningful_change(old_html: str, new_html: str) -> bool:
    """True if the pages differ in anything but their generated dates or Python patch release."""
    return without_dates(old_html) != without_dates(new_html)


def dashboard_changed(path: str = "dashboard.html") -> bool:
    committed = subprocess.run(["git", "show", f"HEAD:{path}"], capture_output=True, text=True, check=True).stdout
    return meaningful_change(committed, Path(path).read_text(encoding="utf-8"))


MAX_ANNOTATIONS = 10


def tracking_report(event_gaps: list[dict], page_gaps: list[dict]) -> tuple[list[str], str]:
    """Annotations and a markdown summary for the tracking monitor.

    event_gaps: {"date", "event", "before", "recorded", "expected"} — days inside
    the window when a funnel event is nearly silent (always a warning).
    page_gaps: {"page", "kind", "from", "to", "rate_in", "rate_out", "known"} —
    a known flag (already excluded from the analysis) is a notice, not a warning.
    """
    notes = []
    for g in event_gaps[:MAX_ANNOTATIONS]:
        notes.append(f"::warning title=Tracking check::{g['event']} on {g['date']}: {g['recorded']:,} recorded, "
                     f"~{g['expected']:,.0f} expected from {g['before']}")
    if len(event_gaps) > MAX_ANNOTATIONS:
        notes.append(f"::warning title=Tracking check::… and {len(event_gaps) - MAX_ANNOTATIONS} more quiet event-days")
    for g in page_gaps:
        level, tag = ("notice", "Tracking check (known)") if g["known"] else ("warning", "Tracking check")
        notes.append(f"::{level} title={tag}::{g['page']} — {g['kind']}, {g['from']} to {g['to']}: "
                     f"view_item on {g['rate_in']:.1f}% of visits vs {g['rate_out']:.1f}% in other weeks"
                     + (" (already excluded from the sizing)" if g["known"] else ""))
    new = len(event_gaps) + sum(not g["known"] for g in page_gaps)
    lines = ["### Tracking checks", "",
             "All clear: no funnel event or monitored page went quiet." if not (event_gaps or page_gaps) else
             f"{new} new flag(s), {len(page_gaps) - sum(not g['known'] for g in page_gaps)} known. "
             "The dashboard was still built and shows them."]
    if event_gaps or page_gaps:
        lines += ["", "| Where | What | When |", "|---|---|---|"]
        lines += [f"| `{g['event']}` | {g['recorded']:,} recorded, ~{g['expected']:,.0f} expected | {g['date']} |"
                  for g in event_gaps]
        lines += [f"| `{g['page']}` | {g['kind']}{' (known)' if g['known'] else ''} | {g['from']} – {g['to']} |"
                  for g in page_gaps]
    return notes, "\n".join(lines) + "\n"


def main(argv) -> int:
    if argv[1:] != ["dashboard-changed"]:
        print("usage: python ci_utils.py dashboard-changed", file=sys.stderr)
        return 2
    changed = dashboard_changed()
    line = f"changed={'true' if changed else 'false'}"
    print(line)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
