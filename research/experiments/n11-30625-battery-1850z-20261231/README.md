# n11-30625 battery kit (1845z long-term lane, 2026-12-31)

## Status

- rank 247 (u63-band viable_rank, 1450z band scan), 63 keys (sha256
  21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a,
  byte-exact vs the 1835z queue prep 655a97c4 staging keys-30625.txt),
  legal 88..115 mean 106.587302, published priority range 424..14820.
  Ranks 241-246 all deferred by the 0-concurrent-in-flight-overlap
  discipline (29229/29232 with in-flight 28405, 29203 with in-flight
  29198, 30081/30390 with held 15540, 30518 with held 16081; see
  the 1835z queue prep log and claim.md).
- prep re-verified this session (scripts/prep_30625.py, full PASS):
  working-copy identity by reproducing keys-14593.txt sha256 9808b511
  byte-exact from the frozen u63 children CSV; 63 serving rows, 0 dup,
  0 winchild, 0 WIN-key overlap, citation-closable CSV cross-check
  (not listed, 0 witness overlap), 0 kid overlap with all 12
  in-flight/held batteries (12016, 14711, 12243, 12166, 14783, 15540,
  16081, 17118, 20116, 23769, 28405, 29198; keysets fetched from main
  and kid-level checked), 9 duals disclosed (claim.md): 1 same-engine
  prior measurement (898357 LOSS(2) @15M in the 30208 kit - cold
  re-measurement + cross-kit reproducibility check per the 17025
  precedent), 8 fresh-cold with no partner kit found on main for any
  (kid-level done-raw search 0; 33006/33003/33005 are citation-closable
  classes but 887272/901476/897056 are not their witnesses - exact
  split in claim.md).
- k18cal START PASS 18:45:52Z (gate pp1/pp2 node-exact 2,794,769
  result=2, third 3,206,199 / 1,825,665 / ttOv 66,792 clean). A second
  bracket run 18:48:34Z reproduced all pins node-exact (4 gate rows /
  2 third rows in the raws; the published k18cal-start console
  snapshot is from the second bracket because the first bracket's
  console was truncated at capture - both brackets' rows are in
  raw-k18cal-gate.txt / raw-k18cal-third.txt and are identical on
  all deterministic fields; bracket-2 gate walls 52/34s are inflated
  by CPU contention with the runner r1 first wave, disclosed).
- runner r1 18:45:57Z (pid 1132, maxpar 2, budget 100000s,
  STOP_AT_WIN, setsid detached, first wave 887272 + 556412 cold;
  legal probes 108/108 and 106/106 derived==expected).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Contents

- `claim.md` - claim-first ownership publish (queue position + ranks
  241-246 deferral rationale, not-citation-closable verification,
  in-flight overlap 0x12, duals disclosure with prior-measurement
  status, kit lineage, k18cal, runner).
- `input/k18.csv` - frozen k18 calibration input (ece228430f).
- `input/keys-30625.txt` - 63 keys.
- `scripts/` - prep_30625.py, k18cal_30625.sh, parallel_slice_30625.sh,
  measure_one_30625.sh, third_impl.js, jsreplay.js,
  build_verdict_30625.py, merge_raw_30625.sh, audit_30625.py (sed
  29198 -> 30625 lineage from the published 29198 kit scripts,
  inverse roundtrip byte-exact 6/6; engine pins unchanged: jsreplay
  845856175d / third_impl 08ea958ff5).
- `output/raw/` - k18cal START logs (2 brackets), runner r1 log,
  per-key gate/third/legal/done raws (publish-as-you-go).
- `log-2026-12-31-1850z-30625-battery.md` - kit log.

## Engine pins

- jsreplay 845856175d, third_impl 08ea958ff5, k18.csv ece228430f
  (same as the 29198 / 23769 / 28405 kits).
