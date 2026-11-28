# 2026-11-28 n11 k03 900687 15M canonical adoption completion log

Completion of the declared k03-only canonical adoption Part
(declaration commit `d3c04cdf`, HEAD pin `6a237d4c`,
publish-then-execute, single owner n11 long-term lane).  Kit:
`research/experiments/n11-k03-900687-15m-adoption-20261128`
(kit commit `b96cf050` + amendment `0fe1369f`, fetch-back 12/12
byte-identical against the kit MANIFEST pins).

## Consumed row and head advance

- Adopted row: k03 `1152921504624672768:68720525312` (s5 index
  900687, legal 80, **WIN(1) nodes 2,593,751 @15M**), the published
  twenty-third remainder reescalation WIN row with three pillars
  COMPLETE (reescalation kit `84006a12` replica cold pair
  node-identical; C++ gate GATE-PASS `80,15000000,1,2593751` kit
  `54cfe9d3`; third_impl CORROBORATION-PASS result 1, expansions
  1,665,279, nodes 2,962,456, x2 identical).
- Base: `merged-exact-s5-chain-plus-k01-355050-l50m-20261128.cache`
  `3b83d82a...` (6,910 rows WIN 228 / LOSS 6,682).
- New head of record:
  `merged-exact-s5-chain-plus-k03-900687-15m-20261128.cache` sha256
  `251b04c8699e7e578403e09275697b4c9118277441e9784e73b2a7991e428744`
  (6,911 rows WIN 229 / LOSS 6,682, pre-registered shape exact).
- Increment `d3ec5a0c...` (1 fresh WIN row).  Merger `90711961` x3
  byte-identical.

## Executed gates (fresh, post-declaration)

- Maker `make_adoption_k03_900687.py` (structural adaptation of
  the published k01 355050 L50M maker): **MAKER-PASS x2,
  kitout byte-identical**.
- G0 pins all verified (merger `90711961`, policy `78655e94`,
  quarantine `81d23160`, base `3b83d82a`, gate source `9193f5b6` +
  hpp `5976935d`/`2e36d694`; three source-kit MANIFESTs 100%).
- G1 live gate re-run (zig 0.13.0 tarball `d45312e6` sha-verified,
  gate binary built on this host sha256 `39c70d65...`, build 113s):
  **GATE-PASS `80,15000000,1,2593751`**, live raw == published raw
  (node-exact; wall 4/4 this host vs 11/12 published,
  host-dependent bookkeeping).  Pre-declaration scratch anchors 3/3
  node-exact (at2m `98,2000000,0,2000000` / aj001
  `84,30000000,2,5156075` / af039 `89,30000000,2,19234232`).
- G2/G3/G4/G5/G6 all PASS as pre-registered.
- Tamper battery **8/8 fail-closed + clean control PASS
  (kitout byte-identical)**: no-repin 3/3 + repinned T1-T5 5/5.
  Battery cases ran one-per-process on this host (published log =
  concatenation of the per-case stdouts).

## Owner union and naive flip prediction (measured)

k03 s5 900687 owner union **[30341, 34269]**, recomputed on this
host from the frozen dependency graph `54f9c364...` (AND inherited
from the published twenty-third remainder reescalation batch-summary,
exact agreement).  Measured at BASE `3b83d82a` on this host (graph +
update8 `b658290a` + head cache; census recount unknown 34,344 /
excluded_now 176 / free_now 39 / excluded 390, identical to the
published k01 355050 adoption reaudit SCEN census): **30341
unknown, 34269 excluded_now (pre-excluded)**.  Naive flip
prediction for the follow-up flip-census reaudit: **exactly 1 flip
(30341 unknown -> excluded_now)**; serving class 34269 ladder stay
expected (unknown_now 6 -> 5, rank 1, NO class exit).  The measured
census of the reaudit replaces the naive prediction.

## Disclosures

- **Publication incident and repair**: the initial kit push
  (`b96cf050`) truncated the 289,625-byte merged head cache to
  63,980 bytes (the sandbox `read_file` 64KB cap; the fetch-back
  MANIFEST check caught it immediately).  Republished via
  line-chunked reads (7 x 1000 lines) as amendment `0fe1369f`;
  fetch-back now byte-identical, 6,911 s5verdict rows, sha
  `251b04c8...` exact.  All other kit files were unaffected
  (fetch-back 10/10 at `b96cf050`).
- Chunked-read lesson recorded: when concatenating `read_file`
  line-chunks, advance the offset by (line count - 1) when the
  chunk ends with a newline, otherwise one line is skipped per
  chunk boundary (this host first produced a 248-byte-short
  concatenation and was caught before the push by the length
  check).
- The published k03 thirdimpl `ti/k03.p{1,2}.txt` lines list nodes
  BEFORE expansions (opposite order to the k01 kit lines); the
  maker parses positions 6/7 accordingly and cross-checks the
  published pillars-summary.json.  Disclosed in the kit README and
  the maker docstring.
- Pre-declaration scratch (base pin reproduction, gate source pins,
  zig build, anchors 3/3, k03 15M cold pair node-exact) was run and
  disclosed in the declaration before the maker execution, per the
  publish-then-execute protocol.

## Claim status

Adoption bookkeeping only: NO root verdict is claimed or consumed.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269 and 30341) stay UNKNOWN.  Nodes and
expansions are bookkeeping, never verdicts.  The follow-up
flip-census reaudit (BASE `3b83d82a` -> SCEN `251b04c8`) is the
next Part; its measured census replaces the naive 1-flip
prediction.
