# 2026-11-29 n11 k06 957713 15M canonical adoption declaration

Single-owner declaration (publish-then-execute) for the k06-only
canonical adoption of the k06 957713 15M WIN row
(`1152921504624676864:68719476736`, s5 index 957713, legal 88,
WIN(1) nodes 2,530,544 @15M = 16.9% of budget, 3 pillars
COMPLETE: k06 957713 15M reescalation kit `62de7a88` replica cold
pair node-identical (`raws/raws-at15m-k06-p{1,2}.raw`, wall 11/12
in the published raws, p2 byte-identical to the disclosed scratch
raw `f7e168a4`, p1 differs only in wall_s) + C++ gate GATE-PASS
`88,15000000,1,2530544` kit `fc1b17a9` + third_impl
CORROBORATION-PASS (result 1, expansions 1,605,193, nodes
2,921,465, ttOverwrites 28,547, x2 identical) + pillars completion
log `14770743`).  Declaration published at main HEAD
`1477074303686fb6b34c3f76a5cd25fd6ab461f7` before the declared maker
execution; this lane (the n11 long-term lane) is the declared owner
of this Part.
Pre-declaration host scratch disclosed: base pin reproduction
(`head.cache` = the published k05 adoption merged head,
byte-identical to
`dadd3d4d8f615e7d024354d07605fc935ee601303c3905ec7090e648f262813f`,
6,913 rows WIN 231 / LOSS 6,682), gate source `9193f5b6` + hpp
`5976935d`/`2e36d694` pins verified (raw-CDN fetch at commit
`154f3b7a`, the pin source), zig 0.13.0 tarball `d45312e6...`
sha-verified, build on this host (binary sha256 `6a4971e0...`,
host-dependent bookkeeping); anchors 3/3 GATE-PASS node-exact
(`98,2000000,0,2000000` / `84,30000000,2,5156075` /
`89,30000000,2,19234232`) and the k06 15M gate cold pair GATE-PASS
`88,15000000,1,2530544` (raws sha256 `47ee4415` both passes,
byte-identical to the published gate raws) were run fresh on this
host pre-declaration as scratch; the declared G1 live re-run below
is executed fresh again post-publication.  k06 verified absent
from the base (grep on this host: zero matches) and absent from
the quarantine registry (`81d23160`); canonical-safe per
`s5_evidence_policy` (`78655e94`).  A pre-declaration scratch
maker run of the declared maker passed (MAKER-PASS, increment
`d11cbfdd`, merged `30c2e418`, 6,914 rows WIN 232 / LOSS 6,682,
shape-exact) and a pre-declaration scratch tamper battery passed
8/8 fail-closed (N1-N3, T1-T5); both are re-executed fresh
post-publication as declared below.

## Pre-registered plan and expectations

- Base: `merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache`
  sha256 `dadd3d4d8f615e7d024354d07605fc935ee601303c3905ec7090e648f262813f`
  (6,913 rows WIN 231 / LOSS 6,682).
- Expected merged shape: **6,914 rows WIN 232 / LOSS 6,682**, new
  head of record
  `merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`.
- Owner-union precheck (INHERITED from the published k06 957713
  15M reescalation batch-summary `73db6662`, graph-invariant from
  the frozen dependency graph `54f9c364...`, NOT recomputed on
  this host): k06 s5 957713 owners **[34207, 34269, 34912]**.
  The published owner-status premeasure (commit `192331f3`,
  measured at BASE `d1d68c24` with the k05-k07 non-serving owner
  unions pairwise disjoint, so the measurement remains valid at
  BASE `dadd3d4d`) says: class 34207 unknown, class 34912
  pre-excluded, serving class 34269 already `excluded_now` with
  ladder rank 1 and unknown_now 4 -> 3 expected.  Naive flip
  prediction: **exactly 1 flip [34207] unknown -> excluded_now**,
  ladder stay, NO class exit - to be confirmed by the follow-up
  flip-census reaudit before any further chain step consumes it
  (shared-owner pre-exclusion caveat applies).  s5 957713 sits
  inside the frozen update8 baseline requirement set, so the
  update8 resolved accounting is unchanged by this adoption.
- Maker: `make_adoption_k06_957713.py` (mechanical adaptation of
  the published k05 956329 15M maker `make_adoption_k05_956329.py`
  lineage (kit `cb5e9ed`); single adopted row k06, one
  reescalation kit, one cppgate kit, one thirdimpl kit).
  Disclosed adaptation inherited from the k05 maker: the k06
  reescalation kit MANIFEST carries an annotated trailing line for
  runner-jsreplay.js ("NOT republished here"); the maker's
  parse_manifest_line strips a trailing parenthesised annotation
  and then REQUIRES the pinned file to exist locally at the pinned
  sha (fail-closed; the pinned replica `84585617` was fetched from
  the published corpus-regen kit path on this host and
  sha-verified).  Gates: G0 pins (merger `90711961`, policy
  `78655e94`, quarantine `81d23160`, base `dadd3d4d`, gate source
  `9193f5b6` + hpp `5976935d`/`2e36d694`) - G1 live re-run of the
  published C++ gate runner (source `9193f5b6`, zig 0.13.0
  `d45312e6`) on a scratch kit copy (GATE-PASS expected
  `88,15000000,1,2530544`, live raw == published raw) - G2 pillar
  re-parse (replica pair, gate pair, third-impl pair x2
  identical, TI_EXPECT result 1 expansions **1,605,193** (nodes
  2,921,465)) - G3 freshness vs base (absent, no WIN/LOSS
  conflict) - G4 quarantine-free + canonical-safe - G5 increment
  build - G6 merger x3 byte-identical + merged shape.  Maker x2
  runs must produce byte-identical kitout.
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
- Outputs: adoption kit `n11-k06-957713-15m-adoption-20261129`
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
(including 34269, 34207, 34912) stay UNKNOWN.  Nodes and
expansions are bookkeeping, never verdicts.
