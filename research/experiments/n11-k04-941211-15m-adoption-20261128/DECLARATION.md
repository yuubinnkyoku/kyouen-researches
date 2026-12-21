# 2026-11-28 n11 k04 941211 15M canonical adoption declaration

Single-owner declaration (publish-then-execute) for the k04-only
canonical adoption of the twenty-third-remainder k04 WIN row
(`1152921504624689152:68719476736`, s5 index 941211, legal 83,
WIN(1) nodes 14,853,857 @15M = 99.0% of budget, 3 pillars
COMPLETE: twenty-third remainder k04 reescalation kit `83af80a8`
replica cold pair node-identical (`raws/raws-at15m-k04-p{1,2}.raw`,
wall 85/86 in the published raws) + C++ gate GATE-PASS
`83,15000000,1,14853857` kit `9c9018f3` + amendment `622f29a6` +
third_impl CORROBORATION-PASS (result 1, expansions 9,585,707,
nodes 17,423,363, ttOverwrites 13,229,059, x2 identical)).
Declaration published at main HEAD `786ec516` before the declared
maker execution; this lane (the n11 long-term lane) is the declared
owner of this Part.  Pre-declaration host scratch disclosed: base
pin reproduction (`head.cache` fetched from the published k03
adoption kit and byte-identical to
`251b04c8699e7e578403e09275697b4c9118277441e9784e73b2a7991e428744`,
6,911 rows WIN 229 / LOSS 6,682), gate source `9193f5b6` + hpp
`5976935d`/`2e36d694` pins verified (raw-CDN fetch at commit
`154f3b7a`, the pin source), zig 0.13.0 tarball `d45312e6...`
sha-verified, build on this host (binary sha256 `636094e6...`,
host-dependent bookkeeping), anchors 3/3 node-exact (at2m
`98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
`89,30000000,2,19234232`, pre-declaration scratch disclosed in the
pillars declaration `d0d33105`), k04 15M gate cold pair node-exact
`83,15000000,1,14853857` wall 31/31 on this host vs 85/86 jsreplay
(host-dependent bookkeeping).  k04 verified absent from the base
(grep on this host: zero matches) and absent from the quarantine
registry (`81d23160`).

## Pre-registered plan and expectations

- Base: `merged-exact-s5-chain-plus-k03-900687-15m-20261128.cache`
  sha256 `251b04c8699e7e578403e09275697b4c9118277441e9784e73b2a7991e428744`
  (6,911 rows WIN 229 / LOSS 6,682).
- Expected merged shape: **6,912 rows WIN 230 / LOSS 6,682**, new
  head of record
  `merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache`.
- Owner-union precheck (INHERITED from the published twenty-third
  remainder k04 reescalation batch-summary, graph-invariant from
  the frozen dependency graph `54f9c364...`, NOT recomputed on this
  host): k04 s5 941211 owners **[32720, 32748, 32861, 34269]**.
  Serving class 34269 is already `excluded_now` at BASE 251b04c8
  (pre-excluded, win-hit by earlier adopted children).  The
  BASE-side census statuses of the non-serving owners 32720 /
  32748 / 32861 are UNKNOWN at declaration time on this host and
  MUST be measured at the follow-up flip-census reaudit before the
  naive flip prediction is registered (shared-owner pre-exclusion
  caveat applies).  Serving class 34269 ladder rank 1
  (unknown_now 5 -> 4 expected, ladder stay, NO class exit).
  s5 941211 sits inside the frozen update8 baseline requirement
  set, so the update8 resolved accounting is unchanged by this
  adoption.
- Maker: `make_adoption_k04_941211.py` (structural adaptation of
  the published k03 900687 15M maker
  `make_adoption_k03_900687.py` lineage; single adopted row k04,
  one reescalation kit, one cppgate kit, one thirdimpl kit).
  Gates: G0 pins (merger `90711961`, policy `78655e94`, quarantine
  `81d23160`, base `251b04c8`, gate source `9193f5b6` + hpp
  `5976935d`/`2e36d694`) - G1 live re-run of the published C++
  gate runner (source `9193f5b6`, zig 0.13.0 `d45312e6`) on a
  scratch kit copy (GATE-PASS expected `83,15000000,1,14853857`,
  live raw == published raw) - G2 pillar re-parse (replica pair,
  gate pair, third-impl pair x2 identical, TI_EXPECT result 1
  expansions **9,585,707** (nodes 17,423,363)) - G3 freshness vs
  base (absent, no WIN/LOSS conflict) - G4 quarantine-free +
  canonical-safe - G5 increment build - G6 merger x3
  byte-identical + merged shape.  Maker x2 runs must produce
  byte-identical kitout.
- Tamper battery (pre-registered; all must be fail-closed):
  no-repin 3/3 (a byte tamper in each of the replica/cppgate/
  thirdimpl kits WITHOUT re-pinning the kit MANIFEST -> G0 kit
  MANIFEST mismatch) + repinned T1-T5 5/5 with the tampered-input
  shas re-pinned into a maker copy so the semantic gates are
  exercised (T1 replica raw pair node tamper + MANIFEST re-pin ->
  G2 replica pair mismatch; T2 third-impl raw pair tamper + re-pin
  -> G2 third-impl pair mismatch; T3 published gate raw node
  tamper + re-pin -> G1 live raw != published raw; T4 a fully
  valid quarantine entry for the adopted key + QUAR_SHA re-pin ->
  G4 quarantined key; T5 a coherent freshness world (base cache
  extended with a verdict row for the adopted key, shape pins
  re-pinned) -> G3 WIN/LOSS conflict).  All tampered inputs
  restored byte-identical; a clean control maker run must re-PASS
  byte-identically.
- Outputs: adoption kit `n11-k04-941211-15m-adoption-20261128`
  (DECLARATION / README / adoption-manifest / increment / merged
  head cache + 3 merge audits / maker script / tamper battery log
  / MANIFEST) published with fetch-back, then a completion log.
  The merged head cache (~290 KB) is published via push_files with
  content read from the published bytes, length-verified at
  fetch-back.

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The adopted row is cache bookkeeping for the s5 chain; the standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(including 34269, 32720, 32748, 32861) stay UNKNOWN.  Nodes and
expansions are bookkeeping, never verdicts.
