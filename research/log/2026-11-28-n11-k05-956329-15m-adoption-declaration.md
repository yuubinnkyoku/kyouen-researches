# 2026-11-28 n11 k05 956329 15M canonical adoption declaration

Single-owner declaration (publish-then-execute) for the k05-only
canonical adoption of the twenty-fourth-remainder k05 WIN row
(`1152921504624672770:68719476736`, s5 index 956329, legal 84,
WIN(1) nodes 10,959,413 @15M = 73.1% of budget, 3 pillars
COMPLETE: twenty-fourth remainder k05 reescalation kit `065bc595`
replica cold pair node-identical (`raws/raws-at15m-k05-p{1,2}.raw`,
wall 61/61 in the published raws) + C++ gate GATE-PASS
`84,15000000,1,10959413` kit `fe8b9a49` + third_impl
CORROBORATION-PASS (result 1, expansions 6,949,014, nodes
12,786,525, ttOverwrites 8,592,221, x2 identical) + pillars
completion log `f0d60c57`).  Declaration published at main HEAD
`192331f3ac36bde1f3446da7f9ba18b600b74132` before the declared maker execution; this lane (the n11
long-term lane) is the declared owner of this Part.
Pre-declaration host scratch disclosed: base pin reproduction
(`head.cache` = the published k04 adoption merged head,
byte-identical to
`d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876`,
6,912 rows WIN 230 / LOSS 6,682), gate source `9193f5b6` + hpp
`5976935d`/`2e36d694` pins verified (raw-CDN fetch at commit
`154f3b7a`, the pin source), zig 0.13.0 tarball `d45312e6...`
sha-verified, build on this host (binary sha256 `0131b0f7...`,
host-dependent bookkeeping; anchors 3/3 node-exact and the k05
15M gate cold pair node-exact `84,15000000,1,10959413` were run
fresh post-publication in the pillars Part `a4ac3b2d`->`fe8b9a49`
on this host).  k05 verified absent from the base (grep on this
host: zero matches) and absent from the quarantine registry
(`81d23160`); canonical-safe per `s5_evidence_policy` (`78655e94`).

## Pre-registered plan and expectations

- Base: `merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache`
  sha256 `d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876`
  (6,912 rows WIN 230 / LOSS 6,682).
- Expected merged shape: **6,913 rows WIN 231 / LOSS 6,682**, new
  head of record
  `merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache`.
- Owner-union precheck (INHERITED from the published twenty-fourth
  remainder k05 reescalation batch-summary, graph-invariant from
  the frozen dependency graph `54f9c364...`, NOT recomputed on
  this host): k05 s5 956329 owners **[34080, 34081, 34269, 34903]**.
  Serving class 34269 is already `excluded_now` at BASE d1d68c24
  (pre-excluded, win-hit by earlier adopted children).  The
  BASE-side census statuses of the non-serving owners 34080 /
  34081 / 34903 are UNKNOWN at declaration time on this host and
  MUST be measured at the follow-up flip-census reaudit before the
  naive flip prediction is registered (shared-owner pre-exclusion
  caveat applies).  Serving class 34269 ladder rank 1
  (unknown_now 4 -> 3 expected, ladder stay, NO class exit).
  s5 956329 sits inside the frozen update8 baseline requirement
  set, so the update8 resolved accounting is unchanged by this
  adoption.
- Maker: `make_adoption_k05_956329.py` (structural adaptation of
  the published k04 941211 15M maker
  `make_adoption_k04_941211.py` lineage; single adopted row k05,
  one reescalation kit, one cppgate kit, one thirdimpl kit).
  Disclosed adaptation: the k05 reescalation kit MANIFEST carries
  an annotated trailing line for runner-jsreplay.js ("NOT
  republished here"); the maker's parse_manifest_line strips a
  trailing parenthesised annotation and then REQUIRES the pinned
  file to exist locally at the pinned sha (fail-closed) - the
  k04 replica kit MANIFEST had no such line.  Gates: G0 pins
  (merger `90711961`, policy `78655e94`, quarantine `81d23160`,
  base `d1d68c24`, gate source `9193f5b6` + hpp
  `5976935d`/`2e36d694`) - G1 live re-run of the published C++
  gate runner (source `9193f5b6`, zig 0.13.0 `d45312e6`) on a
  scratch kit copy (GATE-PASS expected `84,15000000,1,10959413`,
  live raw == published raw) - G2 pillar re-parse (replica pair,
  gate pair, third-impl pair x2 identical, TI_EXPECT result 1
  expansions **6,949,014** (nodes 12,786,525)) - G3 freshness vs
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
- Outputs: adoption kit `n11-k05-956329-15m-adoption-20261128`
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
(including 34269, 34080, 34081, 34903) stay UNKNOWN.  Nodes and
expansions are bookkeeping, never verdicts.
