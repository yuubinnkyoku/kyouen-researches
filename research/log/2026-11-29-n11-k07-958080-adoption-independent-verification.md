# n11 k07 958080 adoption independent verification (second environment, read-only lane)

Read-only independent verification of the published k07 958080 15M
canonical adoption (declaration `02068ad7`, kit `4a56c4ea`, completion
log `1e6d8555`, new head of record
`merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache` sha256
`5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`,
6,915 rows WIN 233 / LOSS 6,682).  This lane started the k07 adoption
Part from the resume (the premeasure `51134e4f` was published and the
adoption was not yet declared), completed the full pre-declaration
scratch (independent maker x2 + tamper battery 9/9 + live gate
re-runs), and then observed the owning lane's declaration `02068ad7`
land mid-flight; per the single-owner rule this lane did NOT publish
the adoption kit/declaration and instead discloses the scratch here
as an independent verification.  All work below ran fresh in this
environment from published bytes only.  11x11 verdict status:
UNKNOWN everywhere.

## Environment rebuild (all pins sha-verified on this host)

- BASE head cache
  `merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`
  fetched from the published k06 adoption kit: sha256
  `30c2e41864c071739938a4cfca97d77924b08fb4b1a60cb371e645580d08e117`
  (6,914 rows WIN 232 / LOSS 6,682) exact.
- Merger `s5_union_merge.py` `90711961...`, policy `s5_evidence_policy.py`
  `78655e94...`, quarantine `n11-s5-evidence-quarantine.json`
  `81d23160...` fetched from the repo and sha-verified exact.
- Gate source trio fetched raw-CDN at the pin source commit
  `154f3b7a`: `kyouen_dfpn_root.cpp` `9193f5b6...`,
  `kyouen_residual_micro.hpp` `5976935d...`,
  `n11_s5_quarantine.hpp` `2e36d694...` all exact.  zig 0.13.0
  tarball sha256 `d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea`
  verified; gate binary rebuilt fresh with
  `zig c++ -std=c++20 -O2` (host-dependent sha256 `ec918121...`,
  bookkeeping; differs from the owning lane's host sha `3e550e60`,
  also host-dependent).
- All three k07 pillar kits fetched and MANIFEST-verified 100%
  locally: reescalation `n11-k07-958080-15m-reescalation-20261129`
  (kit `fe663686`; the annotated runner-jsreplay.js MANIFEST line
  satisfied by the pinned replica `84585617...` fetched from the
  published corpus-regen kit path), cppgate
  `n11-k07-958080-win-cppgate-20261129` and thirdimpl
  `n11-k07-958080-thirdimpl-20261129` (kits `84838311`).

## Independent maker reproduction (own mechanical adaptation, x2)

A fresh maker `make_adoption_k07_958080.py` was written here as a
mechanical adaptation of the published k06 maker
`make_adoption_k06_957713.py` (`86893d7e`, kit `bba7f133`) - same
gate structure G0-G6, same fail-closed discipline, k07 values
(row `1152921508919640064:68719476736` WIN(1) nodes 4,701,704,
legal 76, s5 index 958080, BASE `30c2e418` 6,914/232/6,682,
expected merged 6,915/233/6,682, gate quad
`76,15000000,1,4701704`, third-impl result 1 / expansions
3,063,352 / nodes 5,427,297).  Two consecutive runs, each including
a fresh live G1 gate re-run:

- G1 live gate re-run (x2, one per maker run, plus the battery's
  gate-reaching cases): GATE-PASS `76,15000000,1,4701704` every
  time, live raw == published gate raw (node-exact; wall_s
  host-dependent).
- G2 pillar re-parse: replica pair node-identical, gate pair
  identical, third-impl pair identical, pillars-summary cross-check
  PASS.
- G3 freshness (k07 absent from BASE), G4 quarantine-free +
  canonical-safe, G5 increment, G6 merger x3 byte-identical.
- **MAKER-PASS x2 with kitout byte-identical between the two runs**:
  merged sha256
  `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`,
  6,915 rows WIN 233 / LOSS 6,682 - **byte-identical to the
  published new head of record** (cmp, full 289,843 bytes).  This
  also independently confirms the premeasure `51134e4f`'s SCEN
  scratch merger prediction.
- My increment file sha `de13de46...` differs from the published
  increment `5f383214...` only in comment text; the `s5verdict`
  row content is identical (verified by line diff), and both merge
  into the same byte-identical head via the pinned merger.

## Independent tamper battery (9/9 fail-closed + clean control)

Own adaptation of the published k06 battery (same case structure),
run case-by-case in scratch copies, all fresh:

- N1/N2/N3 (byte tamper in replica / gate / third-impl kit WITHOUT
  MANIFEST re-pin): all FAIL-CLOSED at G0 kit MANIFEST mismatch.
- T1 (replica raw pair node tamper + re-pin) -> FAIL-CLOSED at G2
  replica pair mismatch; T2 (third-impl pair tamper + re-pin) ->
  FAIL-CLOSED at G2; T3 (published gate raw tamper + re-pin) ->
  FAIL-CLOSED at G1 live raw != published raw; T4 (valid synthetic
  quarantine entry + QUAR_SHA re-pin) -> FAIL-CLOSED at G4
  quarantined key; T5 (coherent freshness world: BASE extended with
  a k07 verdict row, shape re-pinned) -> FAIL-CLOSED at G3
  freshness.
- Clean control: maker re-PASS with kitout byte-identical to the
  canonical kitout.

## Fetch-back verification of the published kit

All 11 kit files of
`research/experiments/n11-k07-958080-15m-adoption-20261129/`
fetched from main and sha256-verified against the published
MANIFEST: 11/11 OK, including the merged head cache at full length
289,843 bytes and increment `5f383214...` (1 fresh WIN row, k07,
identical verdict row to mine).  The published merge-audit
`6d695745...` x3 consistent (unique_rows 6,915, WIN 233 / LOSS
6,682, zero duplicates, zero nodes mismatches).

## Non-claims / status guard

NO verdict consumed. This is verification and bookkeeping only.
The standard 11x11 empty board, the 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (34269, 34255, 34266, 34207, 34912, 721 included)
stay UNKNOWN. Nodes, expansions and wall_s are bookkeeping, never
verdicts. The follow-up k07 flip-census reaudit (BASE `30c2e418` ->
SCEN `5a4234a1`, naive 2-flip prediction [34255, 34266] from the
premeasure `51134e4f`) belongs to the owning lane. This lane runs
without access to the user's computer (scheduled task); publication
is via the GitHub API only.
