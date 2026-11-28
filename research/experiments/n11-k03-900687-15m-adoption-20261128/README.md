# n11 k03 900687 15M canonical adoption (2026-11-28)

Single-owner canonical adoption Part (declaration
`research/log/2026-11-28-n11-k03-900687-15m-adoption-declaration.md`,
commit `d3c04cdf`, publish-then-execute, HEAD pin `6a237d4c`): the
k03 WIN row `1152921504624672768:68720525312` (s5 index 900687,
legal 80, WIN(1) nodes 2,593,751 @15M, three pillars COMPLETE:
twenty-third remainder reescalation kit `84006a12` replica cold
pair node-identical + C++ gate GATE-PASS `80,15000000,1,2593751`
kit `54cfe9d3` + third_impl CORROBORATION-PASS result 1 expansions
1,665,279 nodes 2,962,456 x2 identical) is consumed into the s5
chain.

## Head of record

- Base: `merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`
  sha256 `3b83d82a67ec4ab2bf1f7e5b8919ae30ca9575d2e9e3267bc5d2fade4672ca74`
  (6,910 rows WIN 228 / LOSS 6,682).
- Increment: `output/increment-k03-900687-15m-adoption-20261128.cache`
  sha256 `d3ec5a0c3e8f70db76b48ed035add8c7bf20fb1e5a3d2ac63411542bbf34d3ae`
  (1 fresh WIN row, k03).
- New head of record:
  `output/merged/merged-exact-s5-chain-plus-k03-900687-15m-20261128.cache`
  sha256 `251b04c8699e7e578403e09275697b4c9118277441e9784e73b2a7991e428744`
  (6,911 rows WIN 229 / LOSS 6,682; pre-registered shape exact).
- Merger `s5_union_merge.py` pin `90711961` x3 runs byte-identical
  (merge-audit-run{1,2,3}.json identical).

## Gates (all fresh, post-declaration)

- G0 pins verified: merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `3b83d82a`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694` (raw-CDN fetch at main HEAD `6a237d4c`).
  Kit MANIFESTs of the three source kits verify 100%.
- G1 live gate re-run: zig 0.13.0 tarball sha-verified
  (`d45312e6...`), gate binary built on this host (sha256
  `39c70d65...`), the published `gate_runner.sh` re-run fresh on a
  scratch kit copy at the 15M budget: GATE-PASS
  `80,15000000,1,2593751`, live raw == published raw
  (node-exact; wall 4/4 on this host vs 11/12 in the published
  raws, host-dependent bookkeeping).  Pre-declaration scratch:
  anchors at2m `98,2000000,0,2000000` / aj001
  `84,30000000,2,5156075` / af039 `89,30000000,2,19234232` 3/3
  node-exact.
- G2 pillars re-parse: replica pair (`raws-at15m-k03-p{1,2}.raw`)
  node-identical quad `80,15000000,1,2593751`, key exact; gate pair
  identical; third-impl pair identical, result 1, legal 80/80,
  expansions 1,665,279, nodes 2,962,456, clean; pillars-summary
  cross-check PASS.
- G3 freshness: k03 absent from base (zero grep matches);
  duplicate-key and WIN/LOSS conflict checks pass.
- G4: k03 not quarantined (`81d23160`), canonical-safe per
  `s5_evidence_policy` (pin `78655e94`).
- G5/G6: increment built; merger x3 byte-identical; merged shape
  6,911/229/6,682 exact.
- Maker x2 runs: kitout byte-identical.

## Tamper battery (8/8 fail-closed + clean control PASS)

`scripts/tamper-battery-stdout.log`.  No-repin 3/3 (replica / gate
/ thirdimpl kit byte tamper without MANIFEST re-pin -> G0 kit
MANIFEST mismatch) + repinned T1-T5 5/5 (T1 replica pair node
tamper -> G2 replica pair mismatch; T2 third-impl pair tamper -> G2
third-impl pair mismatch; T3 published gate raw tamper -> G1 live
raw != published raw; T4 fully valid synthetic quarantine entry +
QUAR_SHA re-pin -> G4 quarantined key; T5 coherent freshness world
(base extended with a verdict row for the adopted key, shape pins
re-pinned) -> G3 freshness).  All tampered inputs lived in
per-case fresh copies (originals untouched, restore implicit);
clean control re-PASS with kitout byte-identical to the published
kit bytes.  Battery cases were executed one-per-process (the
published log is the concatenation of the per-case stdouts).

## Owner union and naive flip prediction

k03 s5 900687 owner union **[30341, 34269]** (recomputed on this
host from the frozen dependency graph `54f9c364...` AND inherited
from the published twenty-third remainder reescalation
batch-summary, exact agreement).  Measured at BASE `3b83d82a` on
this host (graph + update8 `b658290a` + head cache; census recount
unknown 34,344 / excluded_now 176 / free_now 39 / excluded 390,
identical to the published k01 355050 adoption reaudit SCEN
census): 30341 `unknown`, 34269 `excluded_now` (pre-excluded).
Naive flip prediction for the follow-up flip-census reaudit:
**exactly 1 flip** (30341 unknown -> excluded_now); serving class
34269 stays in the ladder (unknown_now 6 -> 5 expected, rank 1, NO
class exit).  The measured census of the reaudit replaces the
naive prediction.  s5 900687 sits inside the frozen update8
baseline requirement set.

## Disclosures

- The published k03 thirdimpl `ti/k03.p{1,2}.txt` lines list
  nodes BEFORE expansions (`third,k03,5,80,80,1,2962456,1665279,...`),
  the OPPOSITE order to the k01 kit lines; the maker parses
  positions 6 (nodes) / 7 (expansions) accordingly and cross-checks
  the published pillars-summary.json (schema
  `n11-twentythird-remainder-k03-thirdimpl-summary-v1`).
- Maker G1 scratch guard requires a fresh `gaterun-k03` directory
  per run (stale scratch aborts fail-closed); the maker x2 and the
  battery each ran with a fresh scratch copy.
- The battery ran as 8 separate per-case processes on this host
  (host sandbox single-call time caps); each case internally
  re-copies the full ROOT, applies the tamper, re-runs the maker
  and checks the fail-closed signature.

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269, 30341) stay UNKNOWN.  Nodes and
expansions are bookkeeping, never verdicts.
