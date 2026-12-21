# 2026-11-28 n11 k01 355050 L50M canonical adoption declaration

Single-owner declaration (publish-then-execute) for the k01-only
canonical adoption of the twenty-third-remainder k01 WIN row
(`1152921504624738304:68719476736`, s5 index 355050, legal 85,
WIN(1) nodes 18,182,847 @50M, 3 pillars COMPLETE: L50M escalation
kit `b2f2da47` replica cold pair node-identical
(`at50m-k01-p{1,2}.raw`) + C++ gate GATE-PASS `85,50000000,1,18182847`
kit `993c547b` + third_impl CORROBORATION-PASS (result 1,
expansions 21,476,776, nodes 11,743,453, ttOverwrites 17,282,472,
x2 identical)).  Declaration published at main HEAD `9504469c`
before the declared maker execution; this lane is the declared
owner of this Part.  Pre-declaration host scratch disclosed: base
pin reproduction (`head.cache` byte-identical to
`56586289eef9fc4cf9f3996c93d73a97074d0ecf9d6cc5bf2c93453c63d802f0`),
gate source `9193f5b6` + hpp `5976935d`/`2e36d694` pins verified,
zig 0.13.0 tarball `d45312e6...` sha-verified, build 111s, anchors
3/3 node-exact (at2m `98,2000000,0,2000000` / aj001
`84,30000000,2,5156075` / af039 `89,30000000,2,19234232`), k01 50M
cold pair node-exact `85,50000000,1,18182847` wall 38/36 on this
host vs 37/36 in the published raws (host-dependent bookkeeping).
k01 verified absent from the base (grep on this host) and absent
from the quarantine registry (`81d23160`).

## Pre-registered plan and expectations

- Base: `merged-exact-s5-chain-plus-twenty-third-k02-20261128.cache`
  sha256 `56586289eef9fc4cf9f3996c93d73a97074d0ecf9d6cc5bf2c93453c63d802f0`
  (6,909 rows WIN 227 / LOSS 6,682).
- Expected merged shape: **6,910 rows WIN 228 / LOSS 6,682**, new
  head of record
  `merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`.
- Owner-union precheck (recomputed on this host from the frozen
  dependency graph AND inherited from the published twenty-second
  escalation batch-summary, graph-invariant, agreement exact):
  k01 s5 355050 owners **[10153, 10691, 34269]**.  Measured at BASE
  56586289: classes 10153 and 10691 are `unknown`, class 34269 is
  already `excluded_now` (pre-excluded).  Serving class 34269
  ladder rank 1 (unknown_now 7 -> 6 expected, ladder stay, NO
  class exit).  Naive flip prediction for the follow-up flip-census
  reaudit: **exactly 2 flips** (10153 and 10691
  unknown -> excluded_now); the measured census replaces the
  naive prediction.  s5 355050 is inside the update8 baseline
  requirement set (`required_new_s5`), so the update8 resolved
  accounting is unchanged by this adoption.
- Maker: `make_adoption_k01_355050.py` (structural adaptation of
  the published twenty-third k02 maker
  `make_adoption_twentythird_k02.py` lineage; single adopted row
  k01, one escalation kit, one cppgate kit, one thirdimpl kit).
  Gates: G0 pins (merger `90711961`, policy `78655e94`, quarantine
  `81d23160`, base `56586289`, gate source `9193f5b6` + hpp
  `5976935d`/`2e36d694`) - G1 live re-run of the published C++ gate
  runner (source `9193f5b6`, zig 0.13.0 `d45312e6`) on a scratch kit
  copy (GATE-PASS expected `85,50000000,1,18182847`, live raw ==
  published raw) - G2 pillar re-parse (replica pair, gate pair,
  third-impl pair x2 identical, TI_EXPECT result 1 expansions
  **21,476,776** (nodes 11,743,453) - G3 freshness vs base (absent, no WIN/LOSS
  conflict) - G4 quarantine-free + canonical-safe - G5 increment
  build - G6 merger x3 byte-identical + merged shape.  Maker x2
  runs must produce byte-identical kitout.
- Tamper battery (pre-registered; all must be fail-closed):
  no-repin 3/3 (a byte tamper in each of the replica/cppgate/
  thirdimpl kits WITHOUT re-pinning the kit MANIFEST -> G0 kit
  MANIFEST mismatch) + repinned T1-T5 5/5 with the tampered-input
  shas re-pinned into a maker copy so the semantic gates are
  exercised (T1 replica raw pair node tamper + MANIFEST re-pin ->
  G2 replica pair mismatch; T2/third-impl raw pair tamper + re-pin
  -> G2 third-impl pair mismatch; T3 published gate raw node
  tamper + re-pin -> G1 live raw != published raw; T4 a fully valid
  quarantine entry for the adopted key + QUAR_SHA re-pin -> G4
  quarantined key; T5 a coherent freshness world (base cache
  extended with a verdict row for the adopted key, shape pins
  re-pinned) -> G3 WIN/LOSS conflict).  All tampered inputs
  restored byte-identical; a clean control maker run must re-PASS
  byte-identically.
- Outputs: adoption kit `n11-k01-355050-l50m-adoption-20261128`
  (DECLARATION / README / adoption-manifest / increment /
  merged head cache + 3 merge audits / maker script / tamper
  battery log / MANIFEST) published with fetch-back, then a
  completion log.  The merged head cache (~290 KB) is published
  via a single push_files content read (`jq -Rs`), length-verified
  at fetch-back.

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The adopted row is cache bookkeeping for the s5 chain; the standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(including 34269, 10153, 10691) stay UNKNOWN.  Nodes and expansions
are bookkeeping, never verdicts.
