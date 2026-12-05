# Handoff — GA4 product analytics

**For:** any agent (or person) picking up this repo. **As of:** 5 Dec 2026 (E9 finished; E10 next).
Read this, then `CLAUDE.md` (local, gitignored: conventions and rules) and `README.md` (the
analysis). Section 5 is the agreed to-do list, in order.

---

## 1 · Current state

| Item | State |
|---|---|
| Branch | `main`, in sync with GitHub (E9 notebook, brief and dashboard committed 5 Dec) |
| Tests | 133 pass offline (`python -m pytest -q`), `pyflakes` clean; GitHub Actions `tests` green on 3.11–3.13 |
| Live dashboard | https://guiarpi.github.io/ga4-product-analytics/dashboard.html — includes E9's diagnosed Recommendation 1 |
| BigQuery quota | Free tier, 1 TB of scanned bytes per month. Ran out on 22 Nov; reset 1 Dec and confirmed 5 Dec. A full notebook run or dashboard rebuild scans ~17 GB: dry-run first |
| Workflow `regenerate dashboard` (E8) | Set up (secrets + keyless auth verified) and **disabled** until the quota resets |
| AI brief | Committed (`product_brief_ga4_funnel.md` + `product_brief_context.json`), context **v5**, regenerated 5 Dec by Gemini; every number traces to the context (57,996 is now `landings_by_diagnosis`) |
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

## 3 · What was done (Nov 2026)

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
| History rewrites | (1) removed 17 Claude and 2 Cursor attribution trailers; (2) replaced the project ID with `your-gcp-project` in every commit and dropped `FunnelImport.ipynb` and `HW_20260428.ipynb`. All earlier hashes changed. Local backup bundles sit next to the repo (`../ga4-backup-*.bundle`), and still contain the ID: deleting them is the owner's call | — |
| E9 — landing-page diagnosis | Landed vs reached-from-inside visitors, week by week. Apparel, Drinkware and `store.html` = **entry traffic**; the Dino Game Tee page = **tracking** (`view_item` silent 30 Nov 2020 – 17 Jan 2021), left out of the sizing: Recommendation 1 = ~253 orders, $9.0k–$18.0k | `d2c280d`, `41ef4c0`, `e52468d`; notebook §3.4 run 5 Dec |
| E10–E12 groundwork | Queries, metrics and tests, **not run**: cross-session paths and cart recovery; country funnel and `segment_spread`; comparison window and `diff_ci` / `compare_periods` | `0641e9c`, `fea02f5`, `f9e0dcf` |
| E7 step 1 | `pbi_*` extracts (built from the dashboard's own SQL; all 23 dashboard queries byte-identical); `powerbi_export.py`; private guide rewritten | `4c42ba5`, `64e5ef5`, `8a6c70b` |
| E8 | Weekly and manual keyless rebuild; brief tracked; setup script run and verified; workflow paused | `f8eeee7`, `7a35deb`, `890ce4f` |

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
| E12 periods | Configurable window `GA4_COMPARE_START/END`; on the public sample Jan 2021 vs Nov 2020 (holiday December left out) |
| E8 | Keyless Workload Identity Federation (no service-account key); the reviewed brief is tracked and CI never writes one; weekly + manual, commit only on a real change |
| E7 data route | Files from `powerbi_export.py` under the cost cap (the BigQuery connector has no cap) |
| Waiting for the quota | Wait for the 1 Dec reset rather than enable billing |

---

## 5 · Next steps — in this order

The quota reset was confirmed on 5 Dec 2026. Before heavy work, run `python generate_dashboard.py --dry-run`.

### 5.1 · E9 — finish the notebook — **done 5 Dec 2026** (kept as the recipe for later runs)
1. `jupyter nbconvert --to notebook --execute --inplace ga4_funnel_analysis.ipynb`
   (`--inplace` writes only on success; Gemini may return 503, and §9.5 retries, then skips).
2. Re-save the JSON: `json.dumps(nb, indent=1, ensure_ascii=False)`, no trailing newline.
3. Accept only if: execution counts 1..N with no gaps, no errors, output in every code cell,
   8 PNG charts, and the brief says `Context v5` with **every number traceable** to
   `product_brief_context.json` (totals by diagnosis are in the context; $k figures are rounded from it).
4. `python generate_dashboard.py`; check the page against the committed one
   (`python ci_utils.py dashboard-changed` should be false except for the brief).
5. Ask, then commit: notebook; then the brief files and `dashboard.html`.

### 5.2 · E10 — cross-session paths — **written up 5 Dec 2026**; final notebook run, rebuild and brief v6 come with E12
Results: 252 of 4,848 purchasing sessions follow an earlier cart, 1,748 show no cart in the window;
7.4% (6.9–8.0) of carts abandoned before checkout are bought later within 7 days with no campaign.
Rec 2 keeps its 10% sizing; the baseline sits under its Action. `BRIEF_CONTEXT_VERSION` is now 6
(test `test_brief_context_version_matches_notebook` keeps the two in step), so a dashboard built
before the brief is regenerated flags the brief as out of date — do not push `dashboard.html` until then.
Original recipe: run `queries.purchase_paths_sql` and `cart_recovery_sql`. **Reconcile before writing anything:**
the paths add up to 4,848 purchasing sessions; the sequential path = 2,721; "earlier session"
+ "no cart seen" = 2,000. Then: a notebook subsection; under Recommendation 2, the measured
1/7/14-day recovery rate against its 10% assumption; README and roadmap; brief context v6
(bump `BRIEF_CONTEXT_VERSION` in both `generate_dashboard.py` and notebook §9.3). Ask before
committing.

### 5.3 · E11 — geography (committed, not run)
Add `country_funnel_sql` to `DASHBOARD_QUERIES`; "Country · …" options (≥1% of sessions) in the
funnel menu; a markets line in section 4 from `metrics.segment_spread` (verdict wording
conditional); a notebook subsection in section 4. Optionally move the channel spread onto
`segment_spread`, but only if the channel numbers stay identical.

### 5.4 · E12 — period comparison (committed, not run)
Run the funnel and revenue for `config.CURRENT_*` (Jan 2021) and `config.COMPARE_*` (Nov 2020);
a "What changed" block from `metrics.compare_periods` (each change with its Newcombe interval;
`changed` means significant, not important; say December is left out for the holiday season);
a notebook subsection; both periods in the brief context.

### 5.5 · E8 — first real run
With the owner's OK: `gh workflow enable "regenerate dashboard"`, then run it from the Actions
tab. Check: the keyless auth works, the dry run passes, **the project ID does not appear in the
log**, and no commit is made when only the date changed.

### 5.6 · E7 — Power BI report (only when the owner says go)
Needs Windows (a PC, or a Windows 11 for ARM VM) and one `python powerbi_export.py` run (~11 GB).
Follow `_private/POWERBI_GUIDE.md`. The export refuses to write unless `fct_sessions` reproduces
the funnel. QA every figure against the same run's dashboard. Nobody can open Power BI here, so
fixes come from the owner's errors and screenshots.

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
- **The LLM brief** sometimes adds figures up or picks a cause. Rules 2 and 12 of the prompt
  forbid it; check every brief with the traceability script before committing it.

---

## 7 · Where things live

| Path | Purpose |
|---|---|
| `queries.py` | All SQL (dashboard, notebook, Power BI extracts) |
| `metrics.py`, `stats_utils.py` | Rules and statistics (tested) |
| `generate_dashboard.py`, `templates/`, `charts.py` | The dashboard |
| `ga4_funnel_analysis.ipynb` | The analysis, Sections 1–9 |
| `config.py` | Env-var settings, cost cap, comparison window |
| `powerbi_export.py` | Power BI data (E7) |
| `.github/workflows/`, `ci/`, `ci_utils.py` | Tests CI; scheduled keyless rebuild (E8) |
| `docs/DASHBOARD_GUIDE.md`, `docs/future_enhancements.md` | Runbook; roadmap |
| `CLAUDE.md` (gitignored) | Session rules and conventions |
| `~/.claude/projects/…ga4-product-analytics/memory/` | Agent memory: one note per pending item (`e9-notebook-pending`, `e10/e11/e12-pending`, `e7-status`, `e8-status`) |
