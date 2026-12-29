# u62/u63 active-fleet dual-key xcheck (1516z lane, 2026-12-29 15:16-15:35Z)

Independent third-party xcheck of the ACTIVE battery fleet's keyset
structure and of the two realized cross-kit determinism witnesses.
Follows the xcheck_26781_closure.py / xcheck_34849_closure.py /
xcheck_10897_terminal.py precedent: a scratch parser re-parses the
published artifacts from scratch; NO kit scripts (parallel_slice_*.sh /
build_verdict_*.py / audit_*.py / merge_raw_*.sh) are imported or
executed.

Batteries covered (kits on main, state as of ~15:38Z 2026-12-29):
u63-band 6526 (27/63), 9399 (14/63), 10897 (TERMINAL 29/63
STOP_AT_WIN), 11868 (14/63), 12016 (26/63), 12124 (13/63); u62-band
34070 (29/62), 34848 (46/62), 34849 (COMPLETE 62/62).

## Checked artifacts (fetched from main via the contents API,
git-blob-SHA-1 computed locally with hashlib and spot-verified against
the API status SHA, 6/6 match; no CRLF in any of these files)
- input/keys-<cl>.txt for the 9 batteries (9 files, blob-exact):
  6526 c97b0673f5d3, 9399 4fc26c444076, 10897 ec42080de598,
  11868 752ad68b66e0, 12016 8e6ca807e9b5, 12124 a791f00fe798,
  34070 677f9c8f8b66, 34848 77516e51b004, 34849 0d9cb6ff4bdc.
- Dual kid 383887 (serves 10897 + 11868), 8 files:
  10897 gate 2ccfdc73db2e / third 3ccd5a118ba9 / legal d812ac702264 /
  done 8eba5bf75422; 11868 gate 18d9e908384b / third 5de330124406 /
  legal d812ac702264 (byte-identical to the 10897 copy) /
  done 8d9d8cbad68e.
- Dual kid 962312 (serves 34848 + 34849), 8 files:
  34848 gate 019c948a515c / third b9c2fb33974a / legal c177cf56035a /
  done 16fa4980514c; 34849 gate e315e9020adf / third 2ce70d6a4395 /
  legal 890240bb4400 / done e8be439d2a92.
- input/done-snapshot-1516z.csv: the done-marker kid set of each of
  the 9 batteries as listed from main at ~15:38Z (260 rows; derived
  data, timestamped snapshot, not a repo file).

## Checks (X1..X9, fail-closed, 375 checks)
- X1 keyset integrity: 63 keys x 6 u63 kits, 62 x 3 u62 kits; unique
  kids; 3-field rows.
- X2 fleet disjointness: 564 key-slots, 562 unique kids; exactly 2
  kids serve 2 batteries (383887 -> {10897, 11868}, 962312 ->
  {34848, 34849}); every other kid serves exactly 1 battery.
- X3 dual-key keyset rows byte-identical across their two batteries
  (same s5key, same legal).
- X4 gate cross-kit concordance: pp1-pp4 replay rows node-exact
  across kits on every field except wall_s; 383887 nodes 9,223,315
  result=2 (walls 141-147s vs 130-137s); 962312 nodes 7,247,656
  result=2 (walls 189-214s vs 88-93s).
- X5 third cross-kit concordance: A/B pair-identical within each
  kit and identical across kits ex-wall_s, status clean; 383887
  10,981,986 / ttHits 5,497,685 / quads 95,670 / ttOverwrites
  6,787,683; 962312 8,560,363 / 4,473,107 / 95,670 / 4,366,118.
- X6 two-impl concordance: resolving gate result == resolving third
  result (2 == 2) for both dual kids in all 4 kits.
- X7 done markers: KEY_DONE capres=15000000 res15=2 in both kits of
  each dual kid; completion stamps differ (independent completions):
  383887 19:34:36Z (10897) vs 05:28:23Z (11868); 962312 23:35:35Z
  (34848) vs 00:51:48Z (34849).
- X8 legal probes: identical across kits ex-wall (383887 byte-
  identical, wall 0.06 both; 962312 wall 0.02 vs 0.01); probe legal
  == keyset legal (106 / 108); lo/hi == s5key.
- X9 done-snapshot consistency: every snapshot kid in its battery's
  keyset; counts 27/14/29/14/26/13/29/46/62; both dual kids done in
  BOTH of their batteries.

## Result
ALL CHECKS PASSED: PASS=375 FAIL=0
(output/xcheck-u63-fleet-dualkey.log).

Structural consequences (measurement-planning facts, all derived from
the published artifacts above):
1. The 9 active/terminal batteries are pairwise key-disjoint except
   the 2 dual kids; there is NO remaining-remaining or done-remaining
   cross-battery key overlap, so no citation or skip savings are
   available across the active fleet, and none were missed.
2. Both dual kids are already realized cross-kit determinism
   witnesses: the pinned engines reproduce node-exact across
   different kit lineages (6526 -> 8459 -> 9399 -> 10897 -> 11868 vs
   the 10897 lineage; 34070-lineage vs 34849), different hosts and
   different takeover generations; only wall times differ. This is
   the first published cross-kit witness verification of the u62/u63
   wave (the 12124 prior-measurement disclosure verified within-kit
   warm keys; the closure xchecks verified within-kit consistency).
3. Fleet progress snapshot at ~15:38Z: 260 done measurements over
   564 key-slots (46.1%); 270 key measurements remain in the 7
   in-flight batteries (6526: 36, 9399: 49, 11868: 49, 12016: 37,
   12124: 50, 34070: 33, 34848: 16); 10897 is STOP_AT_WIN terminal
   with 34 unmeasured keys; 34849 is COMPLETE 62/62.
4. Scan-level context (published 1450z bandscan kit
   n11-next-bracket-r6-u63-bandscan-1450z-20261228, per-class summary
   CSV): 281 viable classes, 16,984 unknown r6 key-slots in total; 7
   citation-closable classes (9486/16211/16865/20114/23768/33006/
   33879) pending chain-owner adjudication; 8816 excluded
   (contains_1500z_winchild_key=1, status_r6w_projected=excluded_now).

Epistemic note: this xcheck verifies published-artifact structure and
cross-kit reproducibility of the two shared kids; it does not re-run
any engine and does not adjudicate any verdict. LOSS(2)/WIN(1) row
semantics are cited from the published raws only. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
