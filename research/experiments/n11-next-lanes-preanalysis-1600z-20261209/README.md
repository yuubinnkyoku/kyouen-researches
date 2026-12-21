# n11 next-lanes pre-analysis (closeout-queue ranks 3-9) + 5746 primaries snapshot cross-check

Authored 2026-12-09 ~16:0xZ by the long-lane session, from repo data only
(the session could not reach the shared mount; see Limitations). Companion log:
`research/log/2026-12-09-n11-next-lanes-preanalysis-1600z.md`.

## Purpose

Two independent results, both machine-derived from sha-verified repo sources:

1. **5746 pinned primaries vs 1445Z snapshot cross-check (4/4 byte-exact).**
   The four pinned primaries of the 5746 closeout verifier
   (r5390, r5391, r5412, r5414) were compared line-by-line against the
   independent 1445Z census raw-done-snapshot. All gate lines and third
   lines match byte-exactly; r5414's third absence in the snapshot
   independently confirms the snapshot predates the 14:09Z resume-safe
   relaunch. Machine record: `output/5746-primaries-snapshot-crosscheck.txt`.

2. **Pre-analysis of closeout-queue ranks 3-9** (the next seven lanes after
   5746 and 1016): every dup row in those seven classes is identified and
   pinned with its partner raw, so the mount session can publish per-lane
   predictions pins BEFORE launch (5746/1016 precedent) and get immediate
   WIN/LOSS conflict detection plus closeout-verifier readiness.

## Sources (all sha256-verified byte-exact; see output/source-integrity-check.txt)

- 1445Z census kit `output/ledger-v2-report.txt` (sha256 7e920e3a...) —
  pending-group sections give the row/key/partner grouping.
- 1445Z census kit `input/raw-done-snapshot.txt.part1of5..part5of5` —
  partner raws (gate + third lines, with source lane dirs).
- 1445Z census kit `output/class-planner.csv`, `output/closeout-queue.csv` —
  per-class counts and queue ranks.
- Addendum (second-source verification): every partner raw re-verified
  against an independent published source (Dec 7 ledger-kit snapshot for
  20 rows; 8583 closeout preverify output for r6389/r6407/r6416) —
  24/24 match, see `output/partner-raws-second-source-check.txt`.

## Findings

### Ranks 3-5 (classes 9001 / 11426 / 11779): pure backward-dup lanes

Each class: 59 rows, **0 measured rows, 4 measured keys**. All 4 measured
keys are backward dups: the partner row (earlier lane) is already measured
with a published raw, so the obligation is on the upcoming lane to reproduce
the partner's verdict **node-exactly**. This is the opposite polarity of the
1016 lane (12 forward dups, partners unmeasured). Full gate+third
expectations for all 12 rows: `output/ranks3-5-backward-dup-pins.txt`.

- Node-exactness convention is grounded in `closed-groups.csv` of the same
  census: groups close as "PASS node-exact (gate)" only when both rows'
  verdicts AND node counts match (e.g. r560/r1264 both 2314940 nodes).
- **Escalation flag**: r7783 (class 11426) has partner r1682 measured at
  budget 30,000,000 (15,410,484 nodes > 15M). A 15M-only attempt on r7783
  would go INDET; the lane driver must allow the 30M escalation rung.
- Verdict mix across the 12 pins: WIN(1) x3, LOSS(2) x9.

### Ranks 6-9 (classes 18683 / 19299 / 20417 / 20423): 2 ledger-covered + 1 raw-partner each

Each class: 58 rows, **2 measured rows (ledger-covered: chain-ledger verdict,
no raw), 3 measured keys**. Per class the 3 pinned rows are 2
ledger-covered+raw-partner rows and 1 plain backward-dup row. All partner
raws are 15M-budget (no escalation flags). Full pins:
`output/ranks6-9-dup-pins.txt`.

### Coverage arithmetic (1445Z census snapshot)

All seven classes have remaining_keys = 55. Running ranks 3-9 after 5746/1016
would add 7 x 55 = 385 fresh keys toward closure; the 24 pinned dup rows are
pure re-verification (0 fresh keys, but each closes a pending group when it
reproduces node-exactly).

## Reclaim checklist for the mount session (per lane, ranks 3-9)

1. Re-derive the lane's dup map from the pinned worklist
   (probe-worklist.csv, sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
   and confirm it equals this kit's pin list (row -> key -> partner).
2. For ranks 6-9, confirm the 8 ledger-covered rows' ledger verdicts equal
   the partner raw verdicts pinned here (this session could not read the
   ledger raws; see Limitations).
3. Publish the per-lane predictions pin on main BEFORE launch (5746/1016
   precedent), quoting this kit.
4. Driver: honor the r7783 30M escalation flag (rank 4).
5. On LANE_DONE, run/extend the closeout verifier pattern
   (verify_closeout_1016.sh lineage) with this kit's pins as the P-block
   predictions.

## Limitations

- No mount access this session: driver progress for 5746/1016 could not be
  collected; the ledger-covered rows' own ledger verdicts (ranks 6-9) were
  not directly inspected (expectations pinned from partner raws; step 2 of
  the checklist closes this).
- The worklist row->key mapping was not re-derived here (the pinned
  ledger-v2-report is the published intermediate; step 1 of the checklist
  re-derives it on mount).
- check.py/build.py not run (no repo checkout in this environment; standing
  convention disclosure).
- No verdict is consumed anywhere in this kit; WIN/LOSS adjudication remains
  chain-owner only. **11x11 empty board: UNKNOWN.**

## Addendum 2 (2026-12-09 ~15:5xZ): ledger-verdict check CLOSED + ranks 10-19 pins

1. **Checklist step 2 is closed from repo data** (machine record:
   `output/ranks6-9-ledger-verdict-check.txt`, LEDGER_CHECK_OK=48 BAD=0): the
   8 ledger-covered rows' own ledger verdicts (r6677/r6706/r6793/r6822/r6849/
   r6884/r6907/r6942) all equal the partner raw verdicts pinned here (ledger
   propagation sources: gate-16901 / gate-19749). WIN/LOSS conflicts: 0. The
   same run re-derived all 24 pinned partner raws byte-exact from the 1445Z
   snapshot (independent re-derivation of both pin files, 24/24) and confirmed
   the 16 unmeasured pinned rows are absent from the chain ledger (16/16).
   All 12 sources sha256-verified against the published kit MANIFESTs.
2. **Ranks 10-19 pre-analysis** (`output/ranks10-19-dup-pins.txt`, 14 pins over
   10 classes, EXT_CHECK_OK=14 BAD=0): 9 raw-partner pins (node-exact
   obligations, incl. r3338 whose partner r634 is gate-only so no third
   expectation is pinned) and 5 ledger-only-both-sides pins (r2317/r2377/
   r2653/r5626/r5627: no raw exists on either side; verdict-level obligation
   only, against the chain ledger, sources r544end.cache). No escalation
   flags (all raw partners at 15M). Group counts == planner measured_keys
   for all 10 classes.
3. **Parser-annotation observation** (verified against the pinned parser
   source dupkey_ledger_v4.py): the pending-group label "1 raw +
   ledger-only member" is a fixed template emitted whenever (raw +
   ledger-only) >= 2; it does NOT assert a raw exists. Readers of
   ledger-v2-report.txt must not infer raw presence from that label.

Both new outputs computed twice, byte-identical (sha256 08ff8161... /
28f056a5...). Limitations item 1 (ledger verdicts not directly inspected)
is resolved; the mount session can proceed to checklist steps 3-5 for
ranks 3-19. No verdict consumed; 11x11 empty board UNKNOWN.
