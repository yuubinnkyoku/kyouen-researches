# 2026-12-18 n11 public verdict ledger refresh 1200z (long-lane session)

Third full public-ledger refresh, consuming the nine new results-gate
sources published since the 0700z refresh (5160 dup-rows 0800z kit;
14165+14170 dup-rows 0900z kit; 14161+14171+34197 dup-rows 1000z kit;
closed-groups stragglers 1100z kit). This was the top resume priority
recorded by the 1100z session.

## Session flow

1. Latest main re-checked at session start: HEAD 58a56814 (1100z
   stragglers kit). Commits since the 0700z refresh inspected via
   get_commit: exactly four long-lane kits added results-gate CSVs
   (3b16adce / 18f094a9 / e9a139cc / 58a56814); the fast-lane push
   5053f2c3 added none. No parallel refresh found.
2. Source list rebuilt from the 0700z x0-inputs pins (58 sources,
   re-verified byte-exact on fetch against those pins) + 9 new = 67
   sources across 59 kits; 128 files fetched from public main
   (67 CSVs, 59 MANIFEST-sha256, 2 baseline files of the 160th kit),
   staged with "/" -> "__" naming. Fetch driver resumed across 60s
   budget stops by re-listing the staging dir (no loss, no refetch
   of completed files); one transient 502 retried successfully.
3. public_ledger_refresh.py (0700z edition, 4 metadata lines updated)
   run 3 times: byte-identical on all outputs. X0 67/67 MATCH
   (0 MISMATCH, 0 NO-MANIFEST).
4. Strict-prefix audit vs the published 0700z ledger: 0 rows changed,
   0 removed, +27 new (exactly the nine new sources' rows: r1415,
   r2742/r2771/r2775/r2777/r2779, r3054/r3058, r5755/r5786/r5791/
   r5793/r5794, r5813/r5844/r5850/r5851/r5853, r5929/r5960/r5964/
   r5967/r5969, r6675/r6701/r6717/r6723).

## Results

- measured rows 3,197 -> 3,224 (+27); keys 3,009 -> 3,015
- WIN 676 -> 685 (+9), LOSS 2,495 -> 2,513 (+18), INDET 26 unchanged
- two_impl 2,388 -> 2,413; dup groups 182 -> 203, all decisive-consistent
- conflicts 0 in every category; X0 67/67
- class-health: win_hit 69 -> 71 (new: 5160 win_hit 1/55 W1 L0;
  14165 all_loss_partial -> win_hit 7/58 W2 L5); all_loss_partial
  55 -> 54; unmeasured 658 -> 657
- status changes vs 160th baseline: 32 (0700z: 30)
- per-class row gains match the assembly kits' projections exactly:
  14165 7/58, 14170 7/58, 14161 7/58, 14171 7/56, 34197 4/56,
  18683 6/58

## Epistemic state

11x11 empty board UNKNOWN (unchanged). Joins only, no new
measurements. Verdicts not consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only. check.py / build.py
not run (no repo checkout; convention disclosure). PC unreachable
(scheduled task).

## Next resume

1. Coordinator input: this class-health (71 win_hit / 7 all_loss_full
   / 54 all_loss_partial / 657 unmeasured) feeds certificate-candidate
   selection.
2. closed-groups-derived assembly lane is EXHAUSTED (1100z survey);
   remaining unmeasured rows of completed lanes need a rows-facts
   publication from a mount-access session (keys are mount-only).
3. INDET 26 rows: cap-raise measurements need mount recovery
   (incl. r7784's third at 30M).
4. Next refresh consumes any results-gate CSVs published after
   58a56814; the 1200z ledger is the new consolidation baseline
   candidate for the next session (strict-prefix property holds).
