# 2026-11-28 n11 k01 355050 L50M WIN pillars declaration

Single-owner declaration (publish-then-execute) for the 3-pillar
verification of the k01 WIN row produced by the k01 355050 L50M
escalation (kit `b2f2da47`, declaration `fa1d39e6`):
k01 `1152921504624738304:68719476736` (s5 355050, legal 85, class
34269) is WIN(1) at nodes 18,182,847 @50M, cold pair
node-identical (jsreplay replica `84585617`).  Head of record at
declaration: `de640809` (6,908 rows WIN 226 / LOSS 6,682); k01 is
absent from the head cache.  Path-independent of the concurrently
owned twenty-third adoption lane (`9e5ca1dd`).

## Pre-registered plan

- Pillar 2 (C++ scrutiny gate): the pinned standalone exact-replay
  source `9193f5b6...` (cpp/solvers/kyouen_dfpn_root.cpp @154f3b7a)
  plus headers kyouen_residual_micro.hpp `5976935d...` and
  n11_s5_quarantine.hpp `2e36d694...`, built with zig 0.13.0
  c++ -std=c++20 -O2 (tarball sha256 verified `d45312e6...`).
  Runner: the published twenty-third k02 gate runner
  `gate_runner.sh` used UNCHANGED (sha256 `4059a64e...`,
  byte-identical to the published twenty-third kit runner,
  disclosed).  Fresh cold pair (one process per pass) at budget
  50,000,000 must both equal the expected row
  `85,50000000,1,18182847` (SSOT: the escalation raws
  `878b1f47`/`344d0668`) and be node-identical to each other.
- Anchors at2m/aj001/af039: identical input csvs and expected
  rows as the published twenty-third k02 cppgate kit
  (`98,2000000,0,2000000` / `84,30000000,2,5156075` /
  `89,30000000,2,19234232`, input pins ecc0299b/2f6daea5/e51a3c9d).
- Pre-declaration scratch (disclosed): the gate binary was built
  and all three anchors plus the k01 pair were run BEFORE this
  declaration; all four GATE-PASS node-exact (status log will be
  republished with the kit; post-declaration the k01 pair is
  re-run fresh and the battery executed, per publish-then-execute).
- Pillar 3 (third implementation): third_impl `08ea958f...`
  (published twenty-third thirdimpl kit script, sha-verified)
  corroboration, run x2 identical, `--row=k01 --legal=85
  --lo=1152921504624738304 --hi=68719476736 --cap=400000000
  --wallcap=260`.
- Tamper battery (pre-registered, fail-closed required):
  T1 expected-row tamper -> G2; T2 raw replay-node tamper -> G2;
  T3 input pin tamper -> G0; T4 status-log GATE-PASS line removal
  -> G1.  Plus a clean control re-PASS.
- Outputs: cppgate kit (gate-rows.json schema
  `n11-k01-355050-cppgate-rows-v1`, raws, gate-status.log,
  tamper battery stdout, make_summary.py adapted schema
  `n11-k01-355050-cppgate-summary-v1`) + thirdimpl kit (scripts,
  ti outputs x2, pillars-summary.json schema
  `n11-k01-355050-pillars-summary-v1`) with MANIFEST +
  fetch-back, then a completion log.
- Owner union [10153, 10691, 34269] (inherited graph-invariant);
  no adoption and no flip census in this Part.  The k01 row is NOT
  adopted here: a separate k01-only canonical adoption Part with
  its own declaration follows under a future lane.

## Claim status

Pillar bookkeeping only: NO verdict is claimed or consumed.  The
standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes, expansions
and wall_s are bookkeeping, never verdicts.
