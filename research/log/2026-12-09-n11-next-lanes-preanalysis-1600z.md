# 2026-12-09 n11 next-lanes pre-analysis (ranks 3-9) + 5746 primaries snapshot cross-check (~16:0xZ)

Long-lane session, second deliverable of the ~15:0xZ-16:0xZ run (first was the
1016 closeout verifier kit, commit 40de04d3). Authored from repo data only:
the session runs as a scheduled task and could not reach the shared mount
(no 5746/1016 driver progress collection, no proc scan, no live-lane verifier
runs). All sources were fetched via the GitHub connector and sha256-verified
byte-exact against the 1445Z census kit MANIFEST pins (6/6; machine record in
the kit).

Kit: `research/experiments/n11-next-lanes-preanalysis-1600z-20261209/`

## Result 1: 5746 pinned primaries cross-checked vs independent snapshot (4/4)

The four pinned primaries of the 5746 closeout verifier (r5390, r5391, r5412,
r5414) match the 1445Z census raw-done-snapshot byte-exactly (gate and third
lines). r5414's third absence in the snapshot independently confirms the
snapshot predates the 14:09Z resume-safe relaunch that closed r5414-third.
This closes the "5746 primaries snapshot cross-check pending publication"
leftover from the 14:0xZ session. No conflict found.

## Result 2: ranks 3-9 pre-analyzed and pinned (24 dup rows, next 7 lanes)

From the 1445Z ledger pending-groups + raw-done-snapshot:

- **Ranks 3-5 (classes 9001/11426/11779)**: 59 rows, 0 measured rows,
  4 measured keys each. All 4 keys per class are BACKWARD dups with published
  partner raws (opposite polarity of 1016's 12 forward dups): the upcoming lane
  carries the node-exact reproduction obligation. All 12 rows pinned with full
  gate+third expectations. Escalation flag: r7783's partner r1682 was measured
  at 30M budget (15,410,484 nodes), so the 11426 driver must allow the 30M
  rung for r7783.
- **Ranks 6-9 (classes 18683/19299/20417/20423)**: 58 rows, 2 ledger-covered
  rows + 1 raw-partner backward dup each; all 12 rows pinned from partner raws
  (all 15M-budget). Caveat recorded: the ledger-covered rows' own ledger
  verdicts were not directly readable this session; the mount checklist
  requires confirming ledger verdict == partner raw verdict before launch.
- Node-exactness convention grounded in the same census's closed-groups.csv
  (cross-row "PASS node-exact (gate)" precedent, e.g. r560/r1264).
- Coverage arithmetic: each of the seven lanes adds 55 fresh keys; the 24
  pinned rows are pure re-verification that closes pending groups.

## Consumption (mount session)

Per-lane predictions pins should be published BEFORE launch (5746/1016
precedent), quoting this kit; the kit README carries a 5-step reclaim
checklist (worklist dup-map re-derivation, ledger-verdict confirmation for
ranks 6-9, predictions pin, r7783 escalation, closeout verifier extension).

## Epistemic state

No verdict consumed; WIN/LOSS adjudication chain-owner only.
**11x11 empty board: UNKNOWN.** These are coverage/closure mechanics, not
verdicts about the empty board.

## Addendum (~16:2xZ): partner-raws second-source verification (24/24)

Every partner raw pinned in this kit was re-verified against a second,
independent published source: 20 rows via the Dec 7 ledger-kit snapshot
(sha256 852a52b5.../4b5e9b97... both MATCH, gather v2 = different gather
run and script generation than the 1445Z v3 snapshot), and the remaining
3 rows (r6389/r6407/r6416, 179th-class8583 lane, not in the Dec 7 DIRS) via
the 8583 closeout preverify kit's independent third-party output
(preverify8583-output.txt: gate/third values and A/B node-identity records).
All 24 match byte-for-byte; 0 verdict conflicts, 0 node-count discrepancies.
Bonus: the 8583 kit README independently records the same pending pairings
(r6389==r7786, r6407==r7693, r6416==r7906), derived on mount from the
worklist — an independent derivation path confirming this kit's ledger-based
pairings. Machine record: `output/partner-raws-second-source-check.txt`
(MANIFEST updated).
