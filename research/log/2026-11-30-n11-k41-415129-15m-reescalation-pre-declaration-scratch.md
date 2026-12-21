# n11 k41 415129 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k41 415129 15M reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the NEW
worklist head selected by the k40 415128 15M adoption premeasure
(same-push log: fourteenth-host k40 premeasure), while the k21
adoption Part is still unpublished by its owner and the formal k33
WIN-row treatment (WIN-stop rule) is still pending with the chain
owner (single-owner sequencing holds; NOTHING here adopts a row,
consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
0a87ae0a...).  Target row: the k40 premeasure worklist head
k41 = s5 415129, key `1152921504606848033:16777216`, legal 88,
serving class 12264 (class_unknown_now 1), probe_order 1.

## Probe row (machine-typed from the k40 premeasure worklist)

input csv `target,0,5,1152921504606848033,16777216,88,0,0,0,0,0`
sha256
14006572081fad33d5136d93ee3a2bd2817ebcac7612bea90b6b1fa579323c89.

## Gate (fourteenth-host binary, 4 cold passes)

GATE_BIN 0b949db3... (fourteenth-host binary; gate sources trio at
commit 154f3b7a: root 9193f5b6..., micro 5976935d..., quarantine
2e36d694...; zig 0.13.0 d45312e6...; k18 calibration raw byte-exact
04975a19... including wall_s 5 on this host), arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=15000000`.  FOUR fresh-cold passes (one
process per pass), ALL FOUR:

- replay row `replay,0,5,88,0,15000000,2,2889311,5,1152921504606848033,16777216`
- **LOSS(2), nodes 2,889,311** (19.3% of the 15,000,000 budget),
  wall_s 5 on all four passes
- ALL FOUR raws BYTE-IDENTICAL sha256
  e8700852d4f130716763e21260624b493b5163a6e5fdb2b208074bb7ae8a3234
  (no wall_s straddle, like k39/k40 and unlike the k37/k38 7/8
  straddles; disclosed)
- GATE-PASS line `88,15000000,2,2889311` (determinism 4/4,
  node-exact)

The published gate_runner.sh 2f69483d (k22 reescalation kit) was
reused live in kit layout (GATE_BIN pointed at the fourteenth-host
binary): `k41 GATE-PASS 88,15000000,2,2889311` (2-pass determinism;
pair raws byte-identical e8700852...).

## third_impl pair (independent implementation)

third_impl.js 08ea958f... (`--lo=1152921504606848033
--hi=16777216 --stones=5 --legal=88 --row=r0`), TWO cold passes:

- both `third,r0,5,88,88,2,3288151,1966871,...` - **LOSS(2), nodes
  3,288,151, expansion count 1,966,871**, legal 88 == 88 clean,
  quads 95,670, ttOverwrites 66,286, memoPower 22
- wall_s 10.25 / 10.17; raw shas
  18d6dafbb9e5c02f8c5e7fafac847e3ec20297406965883fb82da317975e84b7 /
  aef4b8c81f29be60c5dc596d692e2a4d03a65131c8cf45ea837e4f58bf563f85
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on LOSS for this row at the
15M budget.

## Chain note (bookkeeping, no claim)

The k38..k41 worklist heads all serve class 12264 (415125 ->
415126 -> 415127 -> 415128 -> 415129); after a hypothetical k40
adoption the k40 premeasure's churn brings the serving class 12264
to class_unknown_now 1, and after a hypothetical k41 LOSS adoption
it would reach class_unknown_now 0 - the FIRST ladder EXIT of the
k-chain era.  This is scheduling bookkeeping only: no adoption
happened here, and class 12264 stays UNKNOWN.  If maintained, this
is the EIGHTH consecutive worklist-head LOSS since the k33 WIN-stop.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k39 LOSS rows adopted
byte-identically, the k40 LOSS row adopted into a merged head
byte-identical to the k40 SCEN candidate 4abc60ee..., and the
worklist head at the k41 selection equal to s5 415129.  If any
adoption Part produces a different merged head, or the k33 formal
WIN treatment changes the chain, this scratch is VOID as a
pre-registration and the formal k41 reescalation must re-derive
everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class: UNKNOWN.  Nodes and wall_s are bookkeeping, never
verdicts.

## Reproducibility notes for the next session

- Next premeasure: k41 SCEN = k40 SCEN 4abc60ee... (6,948 rows) +
  the k41 LOSS row `s5verdict,1152921504606848033,16777216,5,2,2889311`;
  next worklist head from the k41 premeasure output.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).
