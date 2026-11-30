# n11 k40 415128 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k40 415128 15M reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the NEW
worklist head selected by the k39 415127 15M adoption premeasure
(same-push log: thirteenth-host k39 premeasure), while the k21
adoption Part is still unpublished by its owner and the formal k33
WIN-row treatment (WIN-stop rule) is still pending with the chain
owner (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
1d4dc47d...).  Target row: the k39 premeasure worklist head k40 =
s5 415128, key `1152921504606848033:70368744177664`, legal 79,
serving class 12264 (class_unknown_now 2), probe_order 1.

## Probe row (machine-typed from the k39 premeasure worklist)

input csv `target,0,5,1152921504606848033,70368744177664,79,0,0,0,0,0`
sha256
8bee9576ba612a4131c197283d48b9884c23ddd159c0bb1e3119507aa14403b3.

## Gate (thirteenth-host binary, 4 cold passes)

GATE_BIN 8fb5325d... (thirteenth-host binary; gate sources trio
154f3b7a...; zig 0.13.0 d45312e6...; k18 calibration raw byte-exact
04975a19... including wall_s 5 on this host), arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=15000000`.  FOUR fresh-cold passes (one process
per pass), ALL FOUR:

- replay row `replay,0,5,79,0,15000000,2,2543237,5,1152921504606848033,70368744177664`
- **LOSS(2), nodes 2,543,237** (17.0% of the 15,000,000 budget),
  wall_s 5 on all four passes
- ALL FOUR raws BYTE-IDENTICAL sha256
  0930606c0568ce5532bb7e82a19916e5a8072257de04bb6d46e753e5fbfec817
  (no wall_s straddle, like k39 and unlike the k37/k38 7/8
  straddles; disclosed)
- GATE-PASS line `79,15000000,2,2543237` (determinism 4/4,
  node-exact)

## third_impl pair (independent implementation)

third_impl.js 08ea958f... (`--lo=1152921504606848033
--hi=70368744177664 --stones=5 --legal=79 --row=r0`), TWO cold passes:

- both `third,r0,5,79,79,2,2898557,1696591,...` - **LOSS(2), nodes
  2,898,557, expansion count 1,696,591**, legal 79 == 79 clean,
  quads 95,670, ttOverwrites 28,710, memoPower 22
- wall_s 8.87 / 8.99; raw shas
  61e34edb688748e051c9a082266a631edea725bc1c3235c7e4a1a3a7145a119f /
  0e1d9b7f5e5455541ad1695ac63fe2b1ca9b14146cd6c2b83100f874e8e22a41
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on LOSS for this row at the
15M budget.

## Chain note (bookkeeping, no claim)

The k38..k40 worklist heads all serve class 12264 (k37 415125 ->
415126 -> 415127 -> 415128); after a hypothetical k40 adoption the
k39 premeasure's single-cell ladder churn would bring the serving
class 12264 to class_unknown_now 1 - ONE remaining cost-unknown key
before its ladder EXIT.  This is scheduling bookkeeping only: no
adoption happened here, and class 12264 stays UNKNOWN.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k38 LOSS rows adopted
byte-identically, the k39 LOSS row adopted into a merged head
byte-identical to the k39 SCEN candidate 47b17ff0..., and the
worklist head at the k40 selection equal to s5 415128.  If any
adoption Part produces a different merged head, or the k33 formal
WIN treatment changes the chain, this scratch is VOID as a
pre-registration and the formal k40 reescalation must re-derive
everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class: UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- Next premeasure: k40 SCEN = k39 SCEN 47b17ff0... (6,947 rows) +
  the k40 LOSS row `s5verdict,1152921504606848033,70368744177664,5,2,2543237`;
  next worklist head from the k40 premeasure output.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).
