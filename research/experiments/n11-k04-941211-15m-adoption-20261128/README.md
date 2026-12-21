# n11 k04 941211 15M canonical adoption (2026-11-28)

Single-owner canonical adoption Part (declaration
`research/log/2026-11-28-n11-k04-941211-15m-adoption-declaration.md`,
commit `52734d0e`, publish-then-execute, HEAD pin `786ec516`): the
k04 WIN row `1152921504624689152:68719476736` (s5 index 941211,
legal 83, WIN(1) nodes 14,853,857 @15M = 99.0% of budget, three
pillars COMPLETE: twenty-third remainder k04 reescalation kit
`83af80a8` replica cold pair node-identical + C++ gate GATE-PASS
`83,15000000,1,14853857` kit `9c9018f3` + amendment `622f29a6` +
third_impl CORROBORATION-PASS result 1 expansions 9,585,707 nodes
17,423,363 x2 identical) is consumed into the s5 chain.

## Head of record

- Base: `merged-exact-s5-chain-plus-k03-900687-15m-20261128.cache`
  sha256 `251b04c8699e7e578403e09275697b4c9118277441e9784e73b2a7991e428744`
  (6,911 rows WIN 229 / LOSS 6,682).
- Increment: `output/increment-k04-941211-15m-adoption-20261128.cache`
  sha256 `5bcffe980c0c04d043e0f92f6843b654436eacfd152996fd232e39ca66f26f0d`
  (1 fresh WIN row, k04).
- New head of record:
  `output/merged/merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache`
  sha256 `d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876`
  (6,912 rows WIN 230 / LOSS 6,682; pre-registered shape exact).
- Merger `s5_union_merge.py` pin `90711961` x3 runs byte-identical
  (merge-audit-run{1,2,3}.json identical).

## Gates (all fresh, post-declaration)

- G0 pins verified: merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `251b04c8`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694` (raw-CDN fetch at commit `154f3b7a`,
  the pin source).  Kit MANIFESTs of the three source kits verify
  100%.
- G1 live gate re-run: zig 0.13.0 tarball sha-verified
  (`d45312e6...`), gate binary built on this host (sha256
  `636094e6...`, host-dependent bookkeeping), the published
  `gate_runner.sh` re-run fresh on a scratch kit copy at the 15M
  budget: GATE-PASS `83,15000000,1,14853857`, live raw == published
  raw (node-exact; wall 31/31 on this host vs 11/12-style published
  gate raws, host-dependent bookkeeping).  Pre-declaration scratch:
  anchors at2m `98,2000000,0,2000000` / aj001
  `84,30000000,2,5156075` / af039 `89,30000000,2,19234232` 3/3
  node-exact.
- G2 pillars re-parse: replica pair (`raws-at15m-k04-p{1,2}.raw`)
  node-identical quad `83,15000000,1,14853857`, key exact; gate pair
  identical; third-impl pair identical, result 1, legal 83/83,
  expansions 9,585,707, nodes 17,423,363, clean; pillars-summary
  cross-check PASS.
- G3 freshness: k04 absent from base (zero grep matches);
  duplicate-key and WIN/LOSS conflict checks pass.
- G4: k04 not quarantined (`81d23160`), canonical-safe per
  `s5_evidence_policy` (pin `78655e94`).
- G5/G6: increment built; merger x3 byte-identical; merged shape
  6,912/230/6,682 exact.
- Maker x2 runs: kitout byte-identical.

## Tamper battery (8/8 fail-closed + clean control PASS)

`scripts/tamper-battery-stdout.log`.  No-repin 3/3 (replica /
gate / third-impl kit byte-tampers without MANIFEST re-pin -> G0
kit MANIFEST mismatch) + repinned T1-T5 5/5 (T1 replica pair ->
G2; T2 third-impl pair -> G2; T3 gate raw vs live re-run -> G1;
T4 valid synthetic quarantine entry + QUAR_SHA re-pin -> G4; T5
coherent freshness world -> G3), all fail-closed with restored
byte-identical inputs; clean control re-PASS with kitout
byte-identical to the canonical kitout.  Battery cases were run
case-by-case (each ~60s including the live 15M gate re-run), the
single stdout log concatenates the nine cases.

## Owner-union precheck (inherited, not recomputed)

Owner union k04 = [32720, 32748, 32861, 34269], INHERITED from
the published twenty-third remainder k04 reescalation batch-summary
(graph-invariant from the frozen graph `54f9c364`), NOT recomputed
on this host.  Serving class 34269 is already `excluded_now` at
BASE `251b04c8` (pre-excluded).  The BASE-side census statuses of
the non-serving owners 32720 / 32748 / 32861 are UNKNOWN at this
Part and MUST be measured at the follow-up flip-census reaudit
before the naive flip prediction is registered (shared-owner
pre-exclusion caveat applies).  Serving class 34269 ladder rank 1
(unknown_now 5 -> 4 expected, ladder stay, NO class exit).

## Resume (next lane)

- Next: the k04 flip-census/reaudit Part (fresh declaration;
  BASE `251b04c8` -> SCEN `d1d68c24`, owner union [32720, 32748,
  32861, 34269]; FIRST measure the BASE-side census statuses of
  32720/32748/32861, then register the naive flip prediction;
  template = the k03 900687 reaudit kit `1d6e95b9`).
- After that: k05-k08 remain parked (15M under a fresh declaration,
  WIN-stop order k05 -> k08).
- Claim status: adoption bookkeeping only; NO verdict consumed.
  **The standard 11x11 empty board, all 19 central-reply roots,
  the two-stone root {60,27}, the third-move pair {100,108} and
  every closure class (including 34269, 32720, 32748, 32861)
  remain UNKNOWN.**  Nodes and expansions are bookkeeping, never
  verdicts.
