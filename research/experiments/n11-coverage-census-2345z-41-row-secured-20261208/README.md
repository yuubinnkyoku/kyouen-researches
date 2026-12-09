# n11 coverage census 2345Z: measured keys 2,429, row-secured classes 39 -> 41 (34912 + 15453 machine-confirmed), 2 newly closed dup-key groups all PASS node-exact (14161 anchor r5772=r583, 14171 anchor r2759=r585) (2026-12-08 ~23:45-2026-12-09 00:15Z, long-term-lane session)

Fresh union re-run of the pinned census parser **v4**
(`dupkey_ledger_v4.py` + `class_planner_v4.py`, byte-identical
sha256-verified copies of the scripts published in the 2100Z census
kit, themselves verified copies of the v4 parser kit
`n11-census-parser-v4-csv-markers-20261208/`) with gather **v3**
(atomic per-directory sections), over a NEW raw done-marker snapshot
taken while lanes were mid-flight. This is the first census after
the 2100Z edition; a 2230Z staging (same inputs, same scripts,
sha256-verified) died before gathering and this kit resumes that
staging directory exactly (5 pre-existing .section files kept,
DIRS list unchanged, 63 dirs).

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 11,241 snapshot lines, 52 sections (63 gather DIRS; 11
  dirs carry no r*.done markers - third-only batteries and empty
  pre-registered batteries); all 52 headers unique; 3,747 marker
  headers (1,950 gate + 1,797 third), parser-recognized unique rows
  1,925 gate + 1,785 third (the 25 gate / 12 third same-row markers
  appearing in more than one directory all agree; same-row gate true
  conflicts: 0). Gather v3 ran without a single torn-header
  incident (two env-reset kills hit the gather mid-run - a 300s
  foreground run and an earlier unrelated broad-ls kill - and each
  resume continued cleanly from the completed .section files;
  disclosed in the session log).
- raw gate rows 1,925 / raw third rows 1,785 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,613 (raw 1,925 + ledger-only 688);
  **measured keys 2,429 of 59,962 (+60 vs the 2100Z census's
  2,369)**.
- **row-secured classes: 41 (== key-secured 41; +2 vs the 2100Z
  census's 39).** The two newly row-secured classes are exactly the
  two closeout candidates the 2100Z queue head flagged:
  - **class 34912: 54/54 rows measured** (243rd host kit, closeout
    22:14:39Z, 54W/0L/0I) - machine-confirmed row-secured.
  - **class 15453: 55/55 rows measured** (244th host kit, closeout
    22:20:43Z, in-lane 18W/36L/1I + r1572 via the 242nd kit + r1564
    via the 234th kit -> 19W/36L/0 unresolved) - machine-confirmed
    row-secured.
  key-secured-but-not-row-secured: 0.
- dup groups: 3,597; **closed groups (>=2 raw gate members): 28
  (+2 vs 2100Z), all 28 PASS node-exact, 0 FAIL, 0 verdict-only**;
  same-row gate true conflicts: 0.
- **the 2 newly closed groups (all PASS node-exact):**
  - r583 = r5772 (key 1152922604118474784:66): gate LOSS(2)
    @2,912,845 @15M node-exact on both sides (r583 143rd gate lane,
    r5772 14161 lane / 220th), r5772 third LOSS(2) @3,337,342 @15M
    - machine-confirms the 14161 lane's cross-lane anchor.
  - r585 = r2759 (key 1152922604118474784:70368744177666): gate
    WIN(1) @3,172,022 @15M node-exact on both sides (r585 143rd
    gate lane, r2759 14171 lane / 218th), r2759 third WIN(1)
    @3,628,170 @15M - machine-confirms the 14171 lane's cross-lane
    anchor (group's third member r30315 still unmeasured).
- csv-format gate markers recognized (v4): 4 (r3005, r985, r1009,
  r1019 - all @100M, all agreeing with their rows' other records).
- closeout-queue head (rank, class, remaining_keys,
  measured/rows): 1) 14171: 13 (43/56), 2) 34197: 13 (43/56),
  3) 14161: 17 (41/58), 4) 15601: 23 (33/56), 5) 5160: 27 (28/55),
  6) 14168: 29 (29/58), 7) 5746: 30 (28/58), 8) 14165: 30 (28/58),
  9) 14170: 31 (27/58), 10) 8583: 43 (14/58 rows, 15/58 keys -
  cross-class dup coverage), 11) 1016: 45 (10/55), 12) 11426: 55
  (0/59). 15453 and 34912 left the queue entirely (row-secured).

## Integrity (verify/)

- Determinism: dupkey_ledger_v4.py + class_planner_v4.py re-run
  from the pinned inputs after the first full run; all five outputs
  byte-identical (cmp).
- Snapshot integrity (verify/integrity-run.log): 52 sections
  verified in a single background invocation; 51 byte-identical to
  the live dirs; 1 FAIL explained (file-list-growth-only drift on
  the 14171 lane dir: snap=84 vs live=85 marker files at check
  time, a driver-active lane - reclaimed 22:49Z by a parallel
  session and reclaimed again at 00:09Z after a hosting-env death
  ~23:44Z; content of the 84 snapshotted files byte-identical, the
  growth is one additional r*.done marker completed after the
  gather passed that directory). No quiescent section drifted.

## Inputs (pinned, unchanged from the published census kits)

- probe-worklist.csv (fleet pin 202992f5434aeeaa...),
  ledger-measured-rows.csv parts, results-170th-kit.md,
  results-180th-shv.md: byte-identical copies of the 2100Z census
  kit inputs (sha256-verified against this staging's copies;
  same lineage as the 1730Z/1530Z/1140Z kit inputs).
- raw-done-snapshot.txt parts 1-5 of 5: this census's fresh gather
  (reassemble byte-exact; cmp).

## Gather incident disclosure

Two env-reset kills hit this session's bash before/during the
gather (a broad ls loop over stash dirs - the standing
"never run broad globs over the knowledge mount" lesson, violated
once and paid for; and a 300s foreground gather run that exceeded
the 300s cap). The gather was then relaunched with setsid nohup and
completed cleanly; each kill's partial state was resume-safe (the
v3 per-directory .section design; no torn headers possible). No
lane drivers were harmed by this session (it owns no lanes; all
lane drivers observed were owned by parallel sessions).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
