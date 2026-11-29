# n11 k06 957713 15M canonical adoption (2026-11-29)

Single-owner canonical adoption Part (declaration
research/experiments/n11-k06-957713-15m-adoption-20261129/DECLARATION.md,
commit `babe9e73`, publish-then-execute, HEAD pin `14770743`): the
k06 WIN row `1152921504624676864:68719476736` (s5 index 957713,
legal 88, WIN(1) nodes 2,530,544 @15M = 16.9% of budget, three
pillars COMPLETE: k06 957713 15M reescalation kit `62de7a88`
replica cold pair node-identical + C++ gate GATE-PASS
`88,15000000,1,2530544` kit `fc1b17a9` + third_impl
CORROBORATION-PASS result 1 expansions 1,605,193 nodes 2,921,465
x2 identical + pillars completion log `14770743`) is consumed into
the s5 chain.

## Head of record

- Base: `merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache`
  sha256 `dadd3d4d8f615e7d024354d07605fc935ee601303c3905ec7090e648f262813f`
  (6,913 rows WIN 231 / LOSS 6,682).
- Increment: `output/increment-k06-957713-15m-adoption-20261129.cache`
  sha256 `d11cbfdd6859e36b392c0765f7ef3e68b38c221802f5705b3b197a5a4840a2ec`
  (1 fresh WIN row, k06).
- New head of record:
  `output/merged/merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`
  sha256 `30c2e41864c071739938a4cfca97d77924b08fb4b1a60cb371e645580d08e117`
  (6,914 rows WIN 232 / LOSS 6,682; pre-registered shape exact).
- Merger `s5_union_merge.py` pin `90711961` x3 runs byte-identical
  (merge-audit-run{1,2,3}.json identical).

## Gates (all fresh, post-declaration)

- G0 pins verified: merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `dadd3d4d`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694` (raw-CDN fetch at commit `154f3b7a`,
  the pin source).  Kit MANIFESTs of the three source kits verify
  100% (the k06 reescalation kit MANIFEST's annotated
  runner-jsreplay.js line is handled by the disclosed
  annotation-strip adaptation; the pinned file exists locally at
  the pinned sha `84585617`).
- G1 live gate re-run: zig 0.13.0 tarball sha-verified
  (`d45312e6...`), gate binary built on this host (sha256
  `6a4971e0...`, host-dependent bookkeeping), the published
  `gate_runner.sh` re-run fresh on a scratch kit copy at the 15M
  budget: GATE-PASS `88,15000000,1,2530544`, live raw == published
  raw (node-exact; host-dependent wall_s bookkeeping).
- G2 pillars re-parse: replica pair (`raws-at15m-k06-p{1,2}.raw`)
  node-identical quad `88,15000000,1,2530544`, key exact (p1/p2
  differ only in wall_s 11/12, node-exact; p2 byte-identical to
  the disclosed scratch raw); gate pair identical; third-impl pair
  identical, result 1, legal 88/88, expansions 1,605,193, nodes
  2,921,465, clean; pillars-summary cross-check PASS.
- G3 freshness: k06 absent from base (zero grep matches);
  duplicate-key and WIN/LOSS conflict checks pass.
- G4: k06 not quarantined (`81d23160`), canonical-safe per
  `s5_evidence_policy` (pin `78655e94`).
- G5/G6: increment built; merger x3 byte-identical; merged shape
  6,914/232/6,682 exact.
- Maker x2 runs: kitout byte-identical (MAKER-PASS JSON outputs
  byte-identical, `28767dd3...` both runs).

## Tamper battery (8/8 fail-closed + clean control PASS)

`scripts/tamper-battery-stdout.log`.  No-repin 3/3 (replica /
gate / third-impl kit byte-tampers without MANIFEST re-pin -> G0
kit MANIFEST mismatch) + repinned T1-T5 5/5 (T1 replica pair ->
G2; T2 third-impl pair -> G2; T3 gate raw vs live re-run -> G1;
T4 valid synthetic quarantine entry + QUAR_SHA re-pin -> G4; T5
coherent freshness world -> G3), all fail-closed; clean control
re-PASS with kitout byte-identical to the canonical kitout.
Battery cases were run case-by-case (each including the live 15M
gate re-run where the gate is reached), the single stdout log
concatenates the nine cases.  All tampering was done in scratch
copies; no published input was modified.  A pre-declaration
scratch battery also passed 8/8 (disclosed in the declaration);
the published log is the fresh post-publication run.

## Owner-union precheck (inherited + published premeasure)

Owner union k06 = [34207, 34269, 34912], INHERITED from
the published k06 957713 15M reescalation batch-summary
(`73db6662`, graph-invariant from the frozen graph `54f9c364`),
NOT recomputed on this host.  The published owner-status
premeasure (commit `192331f3`, measured at BASE `d1d68c24` with
the k05-k07 non-serving owner unions pairwise disjoint, so the
measurement remains valid at BASE `dadd3d4d`) says: class 34207
unknown, class 34912 pre-excluded, serving class 34269 already
`excluded_now` with ladder rank 1 and unknown_now 4 -> 3 expected.
Naive flip prediction: exactly 1 flip [34207] unknown ->
excluded_now, ladder stay, NO class exit - to be confirmed by the
follow-up flip-census reaudit (shared-owner pre-exclusion caveat
applies).

## Resume (next lane)

- Next: the k06 flip-census/reaudit Part (fresh declaration;
  BASE `dadd3d4d` -> SCEN `30c2e418`, owner union [34207, 34269,
  34912]; naive 1-flip prediction [34207] pre-registered from the
  published premeasure `192331f3`; template = the k05 reaudit kit
  `89a49cbb`).
- After that: k07 (958080, naive 2-flips [34255, 34266]) / k08
  (958143, potential 0-flip) remain parked (15M under a fresh
  declaration, WIN-stop order k07 -> k08).
- Claim status: adoption bookkeeping only; NO verdict consumed.
  **The standard 11x11 empty board, all 19 central-reply roots,
  the two-stone root {60,27}, the third-move pair {100,108} and
  every closure class (including 34269, 34207, 34912)
  remain UNKNOWN.**  Nodes and expansions are bookkeeping, never
  verdicts.
