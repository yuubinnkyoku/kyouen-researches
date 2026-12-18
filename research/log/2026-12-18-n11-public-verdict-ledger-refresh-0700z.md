# 2026-12-18 n11 public verdict ledger refresh 0700z (long-lane session)

Second full public-ledger refresh, consuming the two new results-gate
sources published since the 0520z refresh (11426 gather-extract 0550z
kit; 8583 dup-rows assembly 0650z kit, this session's first deliverable).

## Session flow

1. 0650z part 1 (this session): 8583 dup-rows assembly kit published
   (commit 014263af, fetch-back 7/7 sha256 MATCH).
2. Source list rebuilt from the 0520z source-inventory (56 sources)
   + 2 new = 58 sources across 55 kits; 115 files fetched from public
   main (58 CSVs, 55 MANIFEST-sha256, 2 baseline files of the 160th
   kit), staged with "/" -> "__" naming. One transient 503 retried
   successfully; one chunk boundary re-fetched after a 60s budget
   stop (no loss).
3. public_ledger_refresh.py run 3 times: byte-identical on all
   outputs. X0 58/58 MATCH (0 MISMATCH, 0 NO-MANIFEST).
4. Script metadata lines (kit name, snapshot time, docstring session)
   updated for this publication; diff vs the 0520z publication is
   exactly 4 lines, no logic change, disclosed in the kit README.

## Results

- measured rows 3,132 -> 3,197 (+65 = 59 + 6, exactly the two new
  sources; 0520z ledger is a strict row-level prefix: 0 changed,
  0 removed)
- keys 2,955 -> 3,009; WIN 670 -> 676; LOSS 2,436 -> 2,495; INDET 26
  unchanged; two_impl 2,324 -> 2,388; dup groups 171 -> 182
- conflicts 0 in every category; X0 58/58
- class-health: win_hit 67 -> 69 (new: 11426 win_hit 59/59 W4 L55;
  8583 win_hit 6/58 W2 L4); unmeasured 660 -> 658
- status changes vs 160th baseline: 30 (0520z: 28)

## Epistemic state

11x11 empty board UNKNOWN (unchanged). Joins only, no new
measurements. Verdicts not consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only. check.py / build.py
not run (no repo checkout; convention disclosure). PC unreachable
(scheduled task).

## Next resume

1. Coordinator input: this class-health (69 win_hit / 7 all_loss_full
   / 55 all_loss_partial / 658 unmeasured) feeds certificate-candidate
   selection.
2. Class 8583's 52 remaining rows: need a rows-facts publication from
   a mount-access session (keys are mount-only).
3. INDET 26 rows: cap-raise measurements need mount recovery
   (incl. r7784's third at 30M).
4. Other measured-but-unconsolidated classes: the 0830Z census
   snapshot contains done-state for all completed mount lanes;
   classes with preverify/census records on main but no results-gate
   CSV are candidates for the 0650z dup-rows-first assembly pattern.
