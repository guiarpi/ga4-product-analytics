# Handoff — GA4 product analytics

**For:** any agent (or person) picking up this repo. **As of:** 8 Dec 2026 (E8–E12 finished, cohorts fixed to new users; E7 waits for the owner).
Read this, then `CLAUDE.md` (local, gitignored: conventions and rules) and `README.md` (the
analysis). Section 5 is the agreed to-do list, in order.

---

## 1 · Current state

| Item | State |
|---|---|
| Branch | `main`, in sync with GitHub (E9–E12 and the window change pushed 5 Dec) |
| **Analysis window** | **26 Nov 2020 – 31 Jan 2021** (was 1 Nov). `add_to_cart` is missing on 20 of the 25 days before 26 Nov; `config.DATE_START` defaults to 20201126 and the check (§2.3, Data quality 4) runs on every build |
| Tests | 172 pass offline (`python -m pytest -q`), `pyflakes` clean; GitHub Actions `tests` on 3.11–3.13 |
| Live dashboard | https://guiarpi.github.io/ga4-product-analytics/dashboard.html |
| BigQuery quota | Free tier, 1 TB of scanned bytes per month (reset 1 Dec). A full notebook run or dashboard rebuild scans ~18 GB: dry-run first |
| Workflow `regenerate dashboard` (E8) | **Enabled** (weekly, Mondays 06:17 UTC). First manual run 5 Dec: keyless auth, dry run (15.4 GB) and rebuild passed; project ID absent from the log. It committed once because the footer's Python patch release differed (3.13.13 local vs 3.13.18 on the runner); `ci_utils` now ignores that |
| AI brief | Committed, context **v7**, Gemini, 8 Dec. Every number traces to the context; `brief_checks.py` sends a draft that breaks a wording rule back once. The first 8 Dec draft misquoted the channel spread's endpoints and was regenerated |
| Power BI (E7) | Step 1 done (guide + data export). **Report build waits for the owner's go-ahead** |

---

## 2 · Rules (non-negotiable)

- **Ask before** every `git commit`, `git push`, force push, history rewrite and file deletion.
  Use logical commits (one concern each); test each commit in a clean export
  (`git archive HEAD | tar -x -C <tmp>` then pytest + pyflakes) before pushing.
- **No attribution** in commit messages or PRs: no `Co-Authored-By`, no "Generated with".
  History was rewritten to remove them.
- **Never print or commit** keys, credentials or the GCP **project ID**. BigQuery error messages
  contain the project ID in their URLs: mask it in any output you show. Report key status only as
  set or unset.
- **Secret scan** before pushing: diff and messages for `AIza…`, `sk-ant-…` and `private_key`, and
  the project ID (compare against `config.PROJECT_ID`, never print it).
  The shell's `grep` hides gitignored files: use `rg -uu` or Python for the worktree.
- **Investigate before changing a claim.** Numbers in prose come from the run, never hand-typed.
  Keep each verdict's certainty: borderline stays borderline, and an unknown cause is listed, not chosen.
- **Never hand-edit `dashboard.html`.** Edit `templates/` or `generate_dashboard.py`, then
  regenerate. **Keep the notebook in step** with the dashboard.
- **One numbering** across notebook, dashboard and README: 1 setup and data, 2 data quality,
  3 funnel leak, 4 traffic, 5 device, 6 catalogue, 7 retention, 8 actions, 9 AI brief.
- **Stop after each phase or part,** show what changed, and wait for the owner.
- Career and interview material stays outside the repo. Do not read out or quote `_private/`.
- Power BI (E7): do not build the report until the owner says so.

---

## 3 · What was done (Nov – Dec 2026)

| Block | What | Key commits |
|---|---|---|
| Phase 1 — credibility | Category bug, CVR rounding (0.77%, not 0.80%), "View Products" relabel, data-quality checks, one consistent story | `a061729`, `d3a0afb` |
| E3, E6 | New vs returning (Recommendation 2 sized as a range); Wilson intervals, chi-square and Cramér's V | `22d304d`, `5b513dd` |
| Phase 2 | AI brief tied to computed verdicts and confounders; context JSON saved for traceability | `d3a0afb` |
| Part A — engineering | Date validation; pytest suite; all SQL in `queries.py`; Jinja2 templates and `charts.py`; exact medians; per-query cost cap and `--dry-run`; CI; total `ORDER BY` everywhere; equivalence checks | `924de85` … `c5f0eff` |
| Phase 3 — restructure | Question-led page. Listing pages split by level and price bands (`item_category` is a listing context, not a product attribute: 414 of 420 products appear under several). Landing pages. Retention trend (mix explains 7% of the Nov → Dec fall: seasonal). Three recommendations in one format | `ff917b8`, `58d8dad`, `fc97ad7` |
| Phase 4 — polish | Conclusion titles; funnel counts and continue rates; heatmap (Week 0 out, every row labelled, partial week grey); one colour scheme; phone layout | `b9ef423` |
| Phase 5 — interactivity | Funnel segment menu (includes new/returning), calculator, sort and view toggles, sortable tables, section menu | `f3ec76d` |
| Part B — docs | Notebook renumbered 1–9, plus a section on the 113 extra `session_start` events (105 sessions log it more than once); PNG charts on GitHub (kaleido); README rewritten; docs moved to `docs/`; `POWERBI_GUIDE.md` made private; `requirements-lock.txt`; screenshot; roadmap | `413d558` … `1d5af63` |
| History rewrites | (1) removed 17 Claude and 2 Cursor attribution trailers; (2) replaced the project ID with `your-gcp-project` in every commit and dropped `FunnelImport.ipynb` and `HW_20260428.ipynb`. All earlier hashes changed. The local backup bundles of the old history were deleted on 6 Dec 2026 at the owner's request | — |
| E9 — landing-page diagnosis | Landed vs reached-from-inside visitors, week by week. Apparel, Drinkware and `store.html` = **entry traffic**; the Dino Game Tee page = **tracking** (`view_item` silent 30 Nov 2020 – 17 Jan 2021), left out of the sizing: Recommendation 1 = ~253 orders, $9.0k–$18.0k | `d2c280d`, `41ef4c0`, `e52468d`; notebook §3.4 run 5 Dec |
| E10 — purchase paths | 231 of 3,626 purchasing sessions follow an earlier cart, 643 show none in the window; with no campaign 7.6% (7.0–8.2) of carts abandoned before checkout are bought within 7 days — the baseline under Recommendation 2 (sizing kept at 10%) | 5 Dec |
| E11 — markets | 16 countries ≥1% of sessions: 2.8pp spread in product reach → uniform; countries ≥3% in the funnel menu; table in section 4 | 5 Dec |
| E12 — what changed | Jan 2021 vs Dec 2020 (holiday caveat): saw → carted 30.3% → 19.6%, session → purchase 1.15% → 0.69%, both real at 95% | 5 Dec |
| Window change | Found while running E12: `add_to_cart` missing 1–25 Nov 2020. Window moved to 26 Nov; every number recomputed (CVR 0.77% → 0.98%, saw → carted 19.8% → 26.3%). Retention trend now tests the change first: Dec vs Jan is within noise, so no trend is claimed | 5 Dec |
| Acquisition cohorts (8 Dec) | The first cohort looked far stickier than the rest. Cause: **left-censoring** — users whose first session in the window has GA4 session number > 1 were acquired earlier (8,713 users, 4.2%; next-week return 16.8% vs 3.4% for new users). Cohorts are now new users only (`queries._first_session_start_cte`, `cohort_coverage_sql`), the users left out are disclosed. Week-1 return 3.7% → 3.3%; Dec → Jan is now a real rise, 3.2% → 3.5% (CI +0.15 to +0.50pp), within all 6 channels, the mix worked against it | 8 Dec |
| E13 — test sizing (9 Dec) | Each recommendation's 50/50 test: units per arm, minimum weeks, lift detectable in 4 weeks (`stats_utils.n_per_arm`/`mde`, `metrics.test_plan`). All three testable within 8 weeks; cart recovery's limit is reach. Brief context v8; brief must say "needs at least N weeks" | 9 Dec |
| E14 — tracking monitor (9 Dec) | Every build checks each funnel event per day against the step before (`metrics.event_tracking_gaps`) and every page with ≥ 1% of sessions per week (`queries.page_tracking_sql`, `metrics.page_tracking_gaps`, E9's rule now `metrics.silent_run`). Catches both known gaps, nothing else: 21 Nov cart days before the window; only the Dino Game Tee page (27 pages monitored). CI: notice for a known flag, warning for a new one, job summary (`ci_utils.tracking_report`); never fails the build. Notebook 2.4; Data quality section 5 | 9 Dec |
| Brief checks | `brief_checks.py`: forbidden wording (confirms/proves, failing/broken, benchmark, product page) → one revision request; survivors printed for review | 5 Dec |
| E7 step 1 | `pbi_*` extracts (built from the dashboard's own SQL; all 23 dashboard queries byte-identical); `powerbi_export.py`; private guide rewritten | `4c42ba5`, `64e5ef5`, `8a6c70b` |
| E8 | Weekly and manual keyless rebuild; brief tracked; setup script run and verified; enabled and first run 5 Dec | `f8eeee7`, `7a35deb`, `890ce4f` |

---

## 4 · Decisions (with the owner)

| Topic | Decision |
|---|---|
| Primary basis | All sessions. "Excluding untagged" is a sensitivity check only, labelled "biased up". Untagged = 26.2% of sessions, **1 purchase** (0.00%) |
| Catalogue | Listing pages ranked only among product types; brand, collection and parent pages shown apart; price bands added |
| Channel verdict | 10pp spread = driver, 7–10pp = borderline (an analyst threshold, stated) |
| Medians | Exact (`PERCENTILE_CONT/DISC`), never `APPROX_QUANTILES` (it varies between runs) |
| Cost | 5 GB per-query cap (`GA4_MAX_BYTES_BILLED`); dry run before heavy work |
| Charts on GitHub | Static PNG beside each interactive chart (kaleido), drawn by `charts.py` |
| Docs | Runbook and roadmap in `docs/`; Power BI guide in `_private/` (gitignored) |
| Analysis window (5 Dec) | Start on 26 Nov 2020 for everything (not a hybrid of windows); disclose the gap in Data quality |
| E12 periods (5 Dec) | Configurable `GA4_COMPARE_START/END`; on the public sample Jan 2021 vs **Dec 2020** (November's cart tracking is broken), with a holiday caveat |
| E10 sizing (5 Dec) | Keep Recommendation 2's 10% assumption; show the measured no-campaign baseline beside it |
| Autonomy (5 Dec) | The owner pre-approved routine, verified commits and pushes; still ask on risky, costly or judgement calls (E8 enable, E7, deletions, history) |
| E8 | Keyless Workload Identity Federation (no service-account key); the reviewed brief is tracked and CI never writes one; weekly + manual, commit only on a real change |
| Retention cohorts (8 Dec) | Acquisition cohorts of new users only (session number 1 on the first `session_start` in the window); known users left out and counted, not mixed in. Power BI `dim_users` follows |
| E7 data route | Files from `powerbi_export.py` under the cost cap (the BigQuery connector has no cap) |

---

## 5 · Next steps — in this order

The quota reset was confirmed on 5 Dec 2026. Before heavy work, run `python generate_dashboard.py --dry-run`.

### Recipe for a full run (used for E9–E12)
1. `python generate_dashboard.py --dry-run` (~18 GB in all).
2. `jupyter nbconvert --to notebook --execute --inplace ga4_funnel_analysis.ipynb`
   (`--inplace` writes only on success; Gemini may return 503, and §9.5 retries, then skips).
3. Re-save the JSON: `json.dumps(nb, indent=1, ensure_ascii=False)`, no trailing newline.
4. Accept only if: execution counts 1..N, no errors, output in every code cell, 8 PNG charts,
   the brief says `Context v8`, `brief_checks.rule_breaks` finds nothing, and **every number
   traces** to `product_brief_context.json` ($k figures are rounded from it).
5. `python generate_dashboard.py`; read the page text against the notebook (sizing must agree).
6. README key findings, roadmap, this file; secret scan; commit and push.

### 5.1 · E8 — done (5 Dec)
Enabled and run by hand. Watch the Monday runs: on the static sample they should make no commit.
A commit then means a real change (e.g. a Plotly or Python minor upgrade in the lock file) —
check it. A manual dispatch once sat queued with no job for 10+ minutes; a fresh dispatch ran.

### 5.2 · E7 — Power BI report (only when the owner says go)
Needs Windows (a PC, or a Windows 11 for ARM VM) and one `python powerbi_export.py` run (~9 GB).
Follow `_private/POWERBI_GUIDE.md`. The export refuses to write unless `fct_sessions` reproduces
the funnel. QA every figure against the same run's dashboard. Nobody can open Power BI here, so
fixes come from the owner's errors and screenshots. The guide was aligned with the 26 Nov
window and E10–E12 on 6 Dec 2026. The export also writes E10 (`fct_purchase_paths`,
`fct_cart_recovery`, `agg_purchase_paths`, `agg_cart_recovery`) and the country chi-squares in
`stats_tests`, and checks the purchase paths against `fct_sessions` before writing.

### 5.3 · Later
E13 (experiment design) and E14 (tracking monitor) are done (9 Dec). E15–E19 (price bands within listing pages, untagged
landing sources, user-level funnel, site search, promotions) were added 9 Dec as planned, goal and
reason only — the owner chose to leave them as future work. E7 (5.2) waits for the owner.

### Always, after any of the above
Update the README key findings if headline numbers change; update the roadmap status; update
`CLAUDE.md`; retake `assets/dashboard-preview.png` if the top of the page changes; secret-scan.

---

## 6 · Pitfalls already hit

- **zsh:** unquoted variables do not word-split, so loops over `$flags` see one string. A glob
  with no match aborts the whole command. Use `bash -c` for such loops.
- **CTE recomputation:** a BigQuery CTE referenced several times is recomputed each time.
  `landing_diagnosis_sql` went from 7 minutes to 5 seconds as a single pass.
- **Regex rewrites over notebook code** hit function arguments (`.round(1)` → `.round(1.1)`).
  Restrict them to markdown, diff every code cell after, and restore from git if anything is off.
- **`pbi_*` extracts slice the dashboard SQL at markers** (`,\nagg AS (`, `\nSELECT price_band,`,
  `\nSELECT f.cohort_week,`). Changing those queries must keep the markers (the export fails
  loudly otherwise).
- **Round the site rate only for display.** Sizing uses the exact rate: a rounded 21.2% moved
  Recommendation 1 by 7 sessions.
- **The LLM brief** sometimes adds figures up, picks a cause, or mixes a figure across groups
  (it once gave the entry-traffic pages' "from inside" range using the tracking page's rate).
  The context now states per-diagnosis ranges and totals; check every brief before committing.
- **Look at the raw daily events before comparing periods.** E12's first comparison (Jan vs Nov)
  showed a 11pp "change" that was a tracking gap. `daily_cart_events_sql` + `cart_tracking_gaps`
  now guard the cart step; other events have no such check yet.
- **Rounded display rates must not feed sizing.** Recommendation 2 differed by one order between
  notebook and dashboard until both used the exact checkout → purchase rate.
- **Peak/trough is not a direction.** The retention trend compared the highest and lowest months and
  always said "fell"; it now compares months in date order and tests the change first.

---

## 7 · Where things live

| Path | Purpose |
|---|---|
| `queries.py` | All SQL (dashboard, notebook, Power BI extracts) |
| `metrics.py`, `stats_utils.py` | Rules and statistics (tested) |
| `generate_dashboard.py`, `templates/`, `charts.py` | The dashboard |
| `ga4_funnel_analysis.ipynb` | The analysis, Sections 1–9 |
| `config.py` | Env-var settings, cost cap, window (26 Nov default), comparison window |
| `brief_checks.py` | Wording checks on the LLM brief (tested) |
| `powerbi_export.py` | Power BI data (E7) |
| `.github/workflows/`, `ci/`, `ci_utils.py` | Tests CI; scheduled keyless rebuild (E8) |
| `docs/DASHBOARD_GUIDE.md`, `docs/future_enhancements.md` | Runbook; roadmap |
| `CLAUDE.md` (gitignored) | Session rules and conventions |
| `~/.claude/projects/…ga4-product-analytics/memory/` | Agent memory: one note per item (`e7-status`, `e8-status`, `cart-tracking-gap`, `autonomy-level`, …) |
