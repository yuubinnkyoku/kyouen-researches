# n11 k07 958080 15M canonical adoption (2026-11-29)

Single-owner canonical adoption Part (declaration
research/experiments/n11-k07-958080-15m-adoption-20261129/DECLARATION.md,
commit `02068ad7`, publish-then-execute, HEAD pin `51134e4f`): the
k07 WIN row `1152921508919640064:68719476736` (s5 index 958080,
legal 76, WIN(1) nodes 4,701,704 @15M = 31.3% of budget, three
pillars COMPLETE: k07 958080 15M reescalation kit `fe663686`
replica cold pair node-identical + C++ gate GATE-PASS
`76,15000000,1,4701704` kit `84838311` + third_impl
CORROBORATION-PASS result 1 expansions 3,063,352 nodes 5,427,297
x2 identical + pillars completion log `eb04d94c`) is consumed into
the s5 chain.

## Head of record

- Base: `merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`
  sha256 `30c2e41864c071739938a4cfca97d77924b08fb4b1a60cb371e645580d08e117`
  (6,914 rows WIN 232 / LOSS 6,682).
- Increment: `output/increment-k07-958080-15m-adoption-20261129.cache`
  sha256 `5f383214e4137f72e3dde92d961673ea7c1196e47af492e6c234c9acdfe4957a`
  (1 fresh WIN row, k07).
- New head of record:
  `output/merged/merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache`
  sha256 `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`
  (6,915 rows WIN 233 / LOSS 6,682; pre-registered shape exact,
  sha independently pre-registered by the SCEN scratch merger run
  in the published premeasure commit `51134e4f`).
- Merger `s5_union_merge.py` pin `90711961` x3 runs byte-identical
  (merge-audit-run{1,2,3}.json identical).

## Gates (all fresh, post-declaration)

- G0 pins verified: merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `30c2e418`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694` (raw-CDN fetch at commit `154f3b7a`,
  the pin source).  Kit MANIFESTs of the three source kits verify
  100% (the k07 reescalation kit MANIFEST's annotated
  runner-jsreplay.js line is handled by the disclosed
  annotation-strip adaptation; the pinned file exists locally at
  the pinned sha `84585617`, fetched fresh from main).
- G1 live gate re-run: zig 0.13.0 tarball sha-verified
  (`d45312e6...`), gate binary built on this host (sha256
  `3e550e60...`, host-dependent bookkeeping), the published
  `gate_runner.sh` re-run fresh on a scratch kit copy at the 15M
  budget: GATE-PASS `76,15000000,1,4701704`, live raw == published
  raw (node-exact; host-dependent wall_s bookkeeping).
- G2 pillars re-parse: replica pair (`raws-at15m-k07-p{1,2}.raw`)
  node-identical quad `76,15000000,1,4701704`, key exact (p1/p2
  byte-identical, wall_s 22/22; both byte-identical to the
  disclosed scratch p2); gate pair identical; third-impl pair
  identical, result 1, legal 76/76, expansions 3,063,352, nodes
  5,427,297, clean; pillars-summary cross-check PASS.
- G3 freshness: k07 absent from base (zero grep matches);
  duplicate-key and WIN/LOSS conflict checks pass.
- G4: k07 not quarantined (`81d23160`), canonical-safe per
  `s5_evidence_policy` (pin `78655e94`).
- G5/G6: increment built; merger x3 byte-identical; merged shape
  6,915/233/6,682 exact.
- Maker x2 runs: kitout byte-identical (MAKER-PASS JSON outputs
  byte-identical, `cd7a1230...` both runs).

## Tamper battery (8/8 fail-closed + clean control PASS)

`scripts/tamper-battery-stdout.log`.  No-repin 3/3 (replica /
gate / third-impl kit byte-tampers without MANIFEST re-pin -> G0
kit MANIFEST mismatch) + repinned T1-T5 5/5 (T1 replica pair ->
G2; T2 third-impl pair -> G2; T3 gate raw vs live re-run -> G1;
T4 valid synthetic quarantine entry + QUAR_SHA re-pin -> G4; T5
coherent freshness world -> G3), all fail-closed; clean control
re-PASS with kitout byte-identical to the canonical kitout.
The single stdout log is one fresh ALL run of the battery (each
case copies a fresh ROOT and includes the live 15M gate re-run
where the gate is reached); the battery prints the nine cases in
sequence.  All tampering was done in scratch
copies; no published input was modified.  A pre-declaration
scratch battery also passed 8/8 (disclosed in the declaration);
the published log is the fresh post-publication run.

## Owner-union precheck (inherited + published premeasure)

Owner union k07 = [34255, 34266, 34269], INHERITED from
the published k07 958080 15M reescalation batch-summary
(`d61754cd`, graph-invariant from the frozen graph `54f9c364`),
NOT recomputed on this host; it agrees with the dump of classes
whose unknown_now contains s5 index 958080 in the published
premeasure (commit `51134e4f`, measured FRESH at BASE `30c2e418`
after the k06 reaudit ladder churn, as required by the k07
reescalation kit's standing disclosure).  Measured: classes 34255
and 34266 both unknown (cost 96/108, both outside the ladder),
serving class 34269 already `excluded_now` with ladder rank 1 and
unknown_now 2 -> 1 expected.  Naive flip prediction: exactly 2
flips [34255, 34266] unknown -> excluded_now, ladder stay, ZERO
entry/exit and ZERO rank churn (SCEN scratch measured in
`51134e4f`) - to be confirmed by the follow-up flip-census
reaudit (shared-owner pre-exclusion caveat applies).

## Resume (next lane)

- Next: the k07 flip-census/reaudit Part (fresh declaration;
  BASE `30c2e418` -> SCEN `5a4234a1`, owner union [34255, 34266,
  34269]; naive 2-flip prediction [34255, 34266] with zero ladder
  churn pre-registered from the published premeasure `51134e4f`;
  template = the k06 reaudit kit `a6730f67`).
- After that: k08 (958143, potential 0-flip) remains parked (15M
  under a fresh declaration, WIN-stop order; a k08 WIN adoption
  would take the serving class 34269 to unknown_now 0 and EXIT
  the closure ladder, making the 25th fresh closure-ladder-top
  selection due).
- Claim status: adoption bookkeeping only; NO verdict consumed.
  **The standard 11x11 empty board, all 19 central-reply roots,
  the two-stone root {60,27}, the third-move pair {100,108} and
  every closure class (including 34269, 34255, 34266)
  remain UNKNOWN.**  Nodes and expansions are bookkeeping, never
  verdicts.
