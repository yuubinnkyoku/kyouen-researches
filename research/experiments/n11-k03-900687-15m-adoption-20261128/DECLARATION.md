# 2026-11-28 n11 k03 900687 15M canonical adoption declaration

Single-owner declaration (publish-then-execute) for the k03-only
canonical adoption of the twenty-third-remainder k03 WIN row
(`1152921504624672768:68720525312`, s5 index 900687, legal 80,
WIN(1) nodes 2,593,751 @15M, 3 pillars COMPLETE: twenty-third
remainder reescalation kit `84006a12` replica cold pair
node-identical (`raws/raws-at15m-k03-p{1,2}.raw`, wall 11/12 in the
published raws) + C++ gate GATE-PASS `80,15000000,1,2593751` kit
`54cfe9d3` + third_impl CORROBORATION-PASS (result 1, expansions
1,665,279, nodes 2,962,456, ttOverwrites 34,665, x2 identical)).
Declaration published at main HEAD `6a237d4c` before the declared
maker execution; this lane (the n11 long-term lane) is the declared
owner of this Part.  Pre-declaration host scratch disclosed: base
pin reproduction (`head.cache` byte-identical to
`3b83d82a67ec4ab2bf1f7e5b8919ae30ca9575d2e9e3267bc5d2fade4672ca74`,
6,910 rows WIN 228 / LOSS 6,682), gate source `9193f5b6` + hpp
`5976935d`/`2e36d694` pins verified (raw-CDN fetch at main HEAD),
zig 0.13.0 tarball `d45312e6...` sha-verified, build 113s (binary
sha256 `39c70d65...` on this host), anchors 3/3 node-exact (at2m
`98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
`89,30000000,2,19234232`), k03 15M cold pair node-exact
`80,15000000,1,2593751` wall 4/4 on this host vs 11/12 in the
published raws (host-dependent bookkeeping).  k03 verified absent
from the base (grep on this host: zero matches) and absent from
the quarantine registry (`81d23160`).

## Pre-registered plan and expectations

- Base: `merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`
  sha256 `3b83d82a67ec4ab2bf1f7e5b8919ae30ca9575d2e9e3267bc5d2fade4672ca74`
  (6,910 rows WIN 228 / LOSS 6,682).
- Expected merged shape: **6,911 rows WIN 229 / LOSS 6,682**, new
  head of record
  `merged-exact-s5-chain-plus-k03-900687-15m-20261128.cache`.
- Owner-union precheck (recomputed on this host from the frozen
  dependency graph `54f9c364...` AND inherited from the published
  twenty-third remainder reescalation batch-summary,
  graph-invariant, agreement exact): k03 s5 900687 owners
  **[30341, 34269]**.  Measured at BASE 3b83d82a on this host
  (graph `54f9c364` + update8 `b658290a` + head cache, census
  recount unknown 34,344 / excluded_now 176 / free_now 39 /
  excluded 390, identical to the published k01 355050 adoption
  reaudit SCEN census): class 30341 is `unknown`, class 34269 is
  already `excluded_now` (pre-excluded, win-hit by earlier adopted
  children).  Serving class 34269 ladder rank 1 (unknown_now 6 ->
  5 expected, ladder stay, NO class exit).  Naive flip prediction
  for the follow-up flip-census reaudit: **exactly 1 flip** (30341
  unknown -> excluded_now); the measured census replaces the
  naive prediction.  s5 900687 sits inside the frozen update8
  baseline requirement set, so the update8 resolved accounting is
  unchanged by this adoption.
- Maker: `make_adoption_k03_900687.py` (structural adaptation of
  the published k01 355050 L50M maker
  `make_adoption_k01_355050.py` lineage; single adopted row k03,
  one reescalation kit, one cppgate kit, one thirdimpl kit).
  Gates: G0 pins (merger `90711961`, policy `78655e94`, quarantine
  `81d23160`, base `3b83d82a`, gate source `9193f5b6` + hpp
  `5976935d`/`2e36d694`) - G1 live re-run of the published C++
  gate runner (source `9193f5b6`, zig 0.13.0 `d45312e6`) on a
  scratch kit copy (GATE-PASS expected `80,15000000,1,2593751`,
  live raw == published raw) - G2 pillar re-parse (replica pair,
  gate pair, third-impl pair x2 identical, TI_EXPECT result 1
  expansions **1,665,279** (nodes 2,962,456)) - G3 freshness vs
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
- Outputs: adoption kit `n11-k03-900687-15m-adoption-20261128`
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
(including 34269, 30341) stay UNKNOWN.  Nodes and expansions are
bookkeeping, never verdicts.
