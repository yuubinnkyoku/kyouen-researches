# n11 coverage census 2100Z (post-9001): stage-2 drain state machine-confirmed 8/8, closed groups 49 -> 53, and the 1810Z stage-3/4 measured_keys erratum (2829 / 2882)

Kit: `research/experiments/n11-coverage-census-2100z-53-row-secured-20261209/`
(MANIFEST-sha256 24 pins). Erratum (same push):
`research/experiments/n11-queue-drain-expectations-pins-1810z-20261209/ERRATUM-stage34-measured-keys.md`
+ `output/queue-drain-expectations.corrected.csv`.

## Census (9th edition, 1445Z lineage)

- Gather v3 over 83 DIRS (the 1845Z edition MINUS the active 11426
  lane output and the staged-unlaunched 11779 lane output; disclosed
  exclusion) = the clean post-9001 closeout state. Fresh snapshot
  13,554 lines / 60 sections / 4,518 marker headers; gather resumed
  losslessly after an environment reset at 26/83 sections (v3 atomic
  sections).
- Pinned parsers v4 (git blobs f585362b/585e4b0b, byte-identical),
  2 runs, all 5 outputs byte-identical. raw gate 2,300 / raw third
  2,167 / ledger-only 674 / measured rows 2,974 / measured keys 2,775
  / row-secured 53 / key-secured 53 / closed groups 53 (52 node-exact
  + 1 verdict-only, 0 FAIL) / dup groups 3,597 / same-row conflicts 0
  / csv markers 11 (unchanged).
- **1810Z expectations stage-2 row: 8/8 cells machine-confirmed.**
  drain_check.py (1810Z ADDENDUM 2): OK=21 BAD=0 PARTIAL=2 (D1 1016
  COMPLETE, D2 9001 COMPLETE, D3/D4 not-started by design, D5 OK).
- 4 newly closed groups = 9001's backward-dup obligations
  (r7666=r1748, r7667=r1709, r7673=r1896, r7693=r6407), all PASS
  node-exact gate+third @15M, exactly as pre-registered.
- Snapshot integrity: 60/60 dirs byte-match the live lane dirs
  (bad=0; pinned snapshot-integrity.py f8eebb91).
- Closeout queue: 11426 head (remaining_keys 54), 11779 (54), then
  18683/19299/20417/20423 (55). 1016 and 9001 left the queue.

## Erratum to the 1810Z expectations CSV (stage-3/4 keys column)

- The stage-3/4 `new_measured_keys` / `measured_keys_after` cells
  over-count the three cross-pair second sides: r7788 = r7721's key
  (measured stage 2), r7904 = r7679's key (stage 2), r7931 = r7822's
  key (stage 3). Corrected: stage 3 (11426) 54 new keys -> **2,829**
  (published 55/2,830); stage 4 (11779) 53 new keys -> **2,882**
  (published 55/2,885). The notes and closed_groups columns already
  accounted for the cross-pairs, so the CSV contradicted itself
  between columns; drain_check D5 (internal delta consistency) passes
  on both versions and cannot catch this class of error.
- Machine-verified by the kit's verify/stage34_erratum_check.py
  (ERRATUM_OK=11 BAD=0): exact 6+6 partner structure from the pinned
  worklist, all 8 backward partners' keys + r7721/r7679 keys in the
  post-9001 measured set, stage-3/4 simulations +54/+53. The pinned
  planner's own remaining_keys column independently agrees (11426:
  54, 11779: 54; 11779 drops to 53 after 11426).
- Impact: row/key-secured, closed_groups, measured_rows predictions
  unaffected; D1-D4 unaffected. Practical risk if uncorrected: the
  post-11426 census outputs 2,829 and a comparison against 2,830
  would misread a 1-key discrepancy (3 keys after 11779) as a
  coverage gap. Original CSV left untouched; corrected copy
  published alongside.

## Operational finding (disclosed in kit)

- The 1845Z parser runner (never executed before) split the assembled
  snapshot at BYTE boundaries; the first 2100Z parser invocation
  crashed on the torn line "6851 15000000 pair-identical" (from
  r3014.third.done's "1 13066851 15000000 pair-identical", 34197
  lane) parsed as a third record with cap='pair-identical'. The 2100Z
  runner now splits at LINE boundaries with a cmp rejoin guard; no
  parser or input bytes modified.

## Session context

- Same session as the r2182+r7695 third-60M battery (prereg e02d8502,
  kit 4947f40b + fixup 992e7396, third-party verify 51ebcc4d) and the
  11426 lane launch (claim e61a5a7d, 20:33:58Z). r2182/r7695 third
  markers keep their 30M indef records per the lane-marker-unchanged
  policy; the decisive 60M results are in the battery kit, outside the
  marker census's reach by design.
- 11426 lane progress at kit time (excluded from the snapshot):
  r7781-r7793 closed, third pairs pair-identical; r7783 resolved at
  30M exactly matching the preregistered expectation (gate 2
  @15,410,484 + third 2 @17,725,822). 11779 launch gated on
  LANE11426_DONE (queue order).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn bookkeeping, not distance. check.py / build.py not
run (no repo checkout; standing disclosure). User's computer
unreachable (scheduled task run).
