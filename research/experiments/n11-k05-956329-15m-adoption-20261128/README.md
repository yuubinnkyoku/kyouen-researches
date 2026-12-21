# n11 k05 956329 15M canonical adoption (2026-11-28)

Single-owner canonical adoption Part (declaration
research/log/2026-11-28-n11-k05-956329-15m-adoption-declaration.md,
commit `22797323`, publish-then-execute, HEAD pin `192331f3`): the
k05 WIN row `1152921504624672770:68719476736` (s5 index 956329,
legal 84, WIN(1) nodes 10,959,413 @15M = 73.1% of budget, three
pillars COMPLETE: twenty-fourth remainder k05 reescalation kit
`065bc595` replica cold pair node-identical + C++ gate GATE-PASS
`84,15000000,1,10959413` kit `fe8b9a49` + third_impl
CORROBORATION-PASS result 1 expansions 6,949,014 nodes 12,786,525
x2 identical + pillars completion log `f0d60c57`) is consumed into
the s5 chain.

## Head of record

- Base: `merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache`
  sha256 `d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876`
  (6,912 rows WIN 230 / LOSS 6,682).
- Increment: `output/increment-k05-956329-15m-adoption-20261128.cache`
  sha256 `6a692143828d849812eca5c07424e46f499a109b306b5d9081b698a12a353b0b`
  (1 fresh WIN row, k05).
- New head of record:
  `output/merged/merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache`
  sha256 `dadd3d4d8f615e7d024354d07605fc935ee601303c3905ec7090e648f262813f`
  (6,913 rows WIN 231 / LOSS 6,682; pre-registered shape exact).
- Merger `s5_union_merge.py` pin `90711961` x3 runs byte-identical
  (merge-audit-run{1,2,3}.json identical).

## Gates (all fresh, post-declaration)

- G0 pins verified: merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `d1d68c24`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694` (raw-CDN fetch at commit `154f3b7a`,
  the pin source).  Kit MANIFESTs of the three source kits verify
  100% (the k05 reescalation kit MANIFEST's annotated
  runner-jsreplay.js line is handled by the disclosed
  annotation-strip adaptation; the pinned file exists locally at
  the pinned sha `84585617`).
- G1 live gate re-run: zig 0.13.0 tarball sha-verified
  (`d45312e6...`), gate binary built on this host (sha256
  `0131b0f7...`, host-dependent bookkeeping), the published
  `gate_runner.sh` re-run fresh on a scratch kit copy at the 15M
  budget: GATE-PASS `84,15000000,1,10959413`, live raw == published
  raw (node-exact; host-dependent wall_s bookkeeping).
- G2 pillars re-parse: replica pair (`raws-at15m-k05-p{1,2}.raw`)
  node-identical quad `84,15000000,1,10959413`, key exact; gate pair
  identical; third-impl pair identical, result 1, legal 84/84,
  expansions 6,949,014, nodes 12,786,525, clean; pillars-summary
  cross-check PASS.
- G3 freshness: k05 absent from base (zero grep matches);
  duplicate-key and WIN/LOSS conflict checks pass.
- G4: k05 not quarantined (`81d23160`), canonical-safe per
  `s5_evidence_policy` (pin `78655e94`).
- G5/G6: increment built; merger x3 byte-identical; merged shape
  6,913/231/6,682 exact.
- Maker x2 runs: kitout byte-identical.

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
copies; no published input was modified.

## Owner-union precheck (inherited, not recomputed)

Owner union k05 = [34080, 34081, 34269, 34903], INHERITED from
the published twenty-fourth remainder k05 reescalation batch-summary
(graph-invariant from the frozen graph `54f9c364`), NOT recomputed
on this host.  Serving class 34269 is already `excluded_now` at
BASE `d1d68c24` (pre-excluded).  The BASE-side census statuses of
the non-serving owners 34080 / 34081 / 34903 are UNKNOWN at this
Part and MUST be measured at the follow-up flip-census reaudit
before the naive flip prediction is registered (shared-owner
pre-exclusion caveat applies).  Serving class 34269 ladder rank 1
(unknown_now 4 -> 3 expected, ladder stay, NO class exit).

## Resume (next lane)

- Next: the k05 flip-census/reaudit Part (fresh declaration;
  BASE `d1d68c24` -> SCEN `dadd3d4d`, owner union [34080, 34081,
  34269, 34903]; FIRST measure the BASE-side census statuses of
  34080/34081/34903, then register the naive flip prediction;
  template = the k04 941211 reaudit kit `4b2dff1e`).
- After that: k06-k08 remain parked (15M under a fresh declaration,
  WIN-stop order k06 -> k08).
- Claim status: adoption bookkeeping only; NO verdict consumed.
  **The standard 11x11 empty board, all 19 central-reply roots,
  the two-stone root {60,27}, the third-move pair {100,108} and
  every closure class (including 34269, 34080, 34081, 34903)
  remain UNKNOWN.**  Nodes and expansions are bookkeeping, never
  verdicts.
