# n11 k39 415127 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k39 415127 15M reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the NEW
worklist head selected by the k38 415126 15M adoption premeasure
(same-push log: thirteenth-host k38 premeasure), while the k21
adoption Part is still unpublished by its owner and the formal k33
WIN-row treatment (WIN-stop rule) is still pending with the chain
owner (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
5cbe0ca0... = the thirteenth-host k36+k37 verification + k37
premeasure + k38 reescalation scratches).  Target row: the k38
premeasure worklist head k39 = s5 415127, key
`1152921504606848033:549755813888`, legal 91, serving class 12264
(class_unknown_now 3), probe_order 1.

## Probe row (machine-typed from the k38 premeasure worklist)

input csv `target,0,5,1152921504606848033,549755813888,91,0,0,0,0,0`
sha256
35abdfee43ce2af97e29020a2d63f13bc8387918ffb0069a4887329e8f8c286b.

## Gate (thirteenth-host binary, 4 cold passes)

GATE_BIN 8fb5325d... (the thirteenth-host binary of the same-push
verification log; gate sources trio 154f3b7a...; zig 0.13.0
d45312e6...; k18 calibration raw byte-exact 04975a19... including
wall_s 5 on this host), gate_runner 2f69483d... arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=15000000`.  FOUR fresh-cold passes (one process
per pass), ALL FOUR:

- replay row `replay,0,5,91,0,15000000,2,3312626,6,1152921504606848033,549755813888`
- **LOSS(2), nodes 3,312,626** (22.1% of the 15,000,000 budget),
  wall_s 6 on all four passes
- ALL FOUR raws BYTE-IDENTICAL sha256
  c93ec238cac052f302d8b64817e6554742e3d95af12633250a00c40937efa85c
  (no wall_s straddle this time, unlike the k37 7/8 and k38 7/8
  straddles; disclosed)
- GATE-PASS line `91,15000000,2,3312626` (determinism 4/4,
  node-exact)

## third_impl pair (independent implementation)

third_impl.js 08ea958f... (`--lo=1152921504606848033
--hi=549755813888 --stones=5 --legal=91 --row=r0`), TWO cold passes:

- both `third,r0,5,91,91,2,3857993,2061654,...` - **LOSS(2), nodes
  3,857,993, expansion count 2,061,654**, legal 91 == 91 clean,
  quads 95,670, ttOverwrites 239,872, memoPower 22
- wall_s 11.42 / 11.51; raw shas
  1ee69ef3052549d00ca370f3f12c2cfa4ab2d2ff8516f4cf334f2a21bca3e4fe /
  eec9fc9dc6c03d8a710b1347ad6561f450dfe2ffb725e36ebe3f7ef54f1a4730
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on LOSS for this row at the
15M budget.

## Semantics (no verdict consumed)

If the chain owner later adopts this row it would be the THIRTIETH
worklist-head LOSS of the k09..k39 chain; at this scratch it is an
EXPERIMENT FACT about ONE s5 position only.  A LOSS label is not a
win-hit and flips NO owner S4 class.  NOTHING was adopted here.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34..k37 LOSS rows
adopted byte-identically, the k38 LOSS row adopted into a merged head
byte-identical to the k38 SCEN candidate ee8f01a7..., and the
worklist head at the k39 selection equal to s5 415127.  If any
adoption Part produces a different merged head, or the k33 formal WIN
treatment changes the chain, this scratch is VOID as a
pre-registration and the formal k39 reescalation must re-derive
everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class: UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- Next premeasure: k39 SCEN = k38 SCEN ee8f01a7... (6,946 rows) +
  the k39 LOSS row `s5verdict,1152921504606848033,549755813888,5,2,3312626`;
  next worklist head from the k39 premeasure output.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).
