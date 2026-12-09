# n11 5746-lane reclaim + relaunch (claim) — dup predictions pinned BEFORE launch

2026-12-09 ~14:2xZ long-lane session. Class 5746 is the next
closeout-queue head (14165 and 14170 both complete with full two-impl
closure evidence; 14165 completed this session with the r5849/r5853
battery CLOSED kits, commit fbbb3d7d).

## Stall state (machine-checked this session, from primary files only)

- Lane `_n11-216th-class5746-lane` last wrote 2026-12-08 22:53:01Z
  (r5414 gate `2 11325014 15000000`, third missing; last reclaim Dec 8
  21:55Z, deadline long expired).
- Progress: 24 rows fully closed (r5390-r5413, gate+third), r5414
  gate-done/third-missing, r5415-r5447 untouched (33 rows). 49 .done
  markers total (25 gate + 24 third).
- Shared env proc scan at 14:0xZ: ZERO driver processes; lane log has
  no START line after Dec 8 22:41:37Z. No other claimant (latest main
  head bb05cd5b/fbbb3d7d has no 5746 reclaim).
- Pins re-verified byte-exact: host_bin 36542394eb3f7ab0...,
  third_impl.js 08ea958ff59c3234..., probe-worklist.csv 202992f5...,
  k18.input.csv 40a6aa78... (all four match the lane README pins).
- k18cal.gate.ok present (calibration will be skipped by the driver).

## Claim

This session claims the 5746 lane and relaunches the resume-safe
driver (same script, no nice per the 1-core cgroup lesson b5f22cac;
deadline +3h; SKIP guards verified: rows with .done+.third.done are
skipped, per-pass "# replay_done" guards intact). r5414's third reruns
first, then r5415-r5447.

## Dup predictions pinned BEFORE launch (this commit)

`research/experiments/n11-5746-dup-predictions-1420z-20261209/
dup-partner-predictions-5746.txt` is a byte-identical copy of the lane
output pin `_n11-216th-class5746-lane/output/dup-partner-predictions-5746.txt`
(sha256 d85079c8a2950daeeec7aca4bba5cfbe8c132e43d7bc7b8c5aebc6f6d2ceb418),
written before the relaunch:

- r5442 == ledger r487 (key 4035225266124029984:0, legal 88): expect
  LOSS(2) — first raw measurement of this key (partner r487, class
  5687, unmeasured)
- r5443 == ledger r491 (key 1189513251579232256:129, legal 86): expect
  WIN(1) (partner r491, class 5687, unmeasured)
- r5445 == ledger r384 (key 3531385057811890176:128, legal 88): expect
  WIN(1) (partner r384, class 5830, unmeasured)
- r5414 third: expect LOSS(2) pair-identical at 15M or 30M
- Pinned primaries for the already-measured dup rows r5390/r5391/r5412
  (future reproduction obligations for classes 2634/5830)

Verdict-level expectations only (the ledger is verdict-only; no
node-count obligation). A lane measurement contradicting the ledger
verdict is a machine-detectable anomaly to report immediately.

## Epistemic status

11x11 empty board remains UNKNOWN. Verdicts NOT consumed;
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's;
nodes are df-pn ledger bookkeeping. check.py/build.py not executed in
this sandbox (repo checkout not present, disclosed per convention).
Personal computer unreachable (scheduled task run).
