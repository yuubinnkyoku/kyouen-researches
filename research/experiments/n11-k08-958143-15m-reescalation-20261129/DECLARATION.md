# Declaration: n11 k08 958143 15M WIN-stop reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k08 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
`3a72c647fb616231a584fd36444fa79a7865cd2e`.

## Scope

15M-budget exact-replay escalation of the parked row k08 (s5
index 958143, key `1152921504607899648:73014444032`, legal 76,
owner union [34269, 34912] INHERITED from the published k07 15M
reescalation batch-summary (kit `fe663686`), graph-invariant
from graph `54f9c364`, recomputed at the then-head in the
published owner premeasure `192331f3` and re-measured at the
current head in the k08 owner premeasure log `3a72c647`).
Stage-1 2M record: UNKNOWN(0), nodes 2,000,000, pair
node-identical (published twentieth escalation kit `44290797`,
standing; not repeated here).  Head basis of this Part:
`5a4234a1...` (6,915 rows WIN 233 / LOSS 6,682, k07 958080 15M
adoption kit `4a56c4ea`, reaudit kit `67b2aef0`, completion
`89ed9e03`); concurrently-owned lanes may move the head in
parallel - path-independent of this Part.

## Pre-declaration scratch (disclosed)

- jsreplay replica pair (runner sha `84585617`, byte-identical
  to the published k07 reescalation kit's pinned runner; fresh
  cold solver per pass, budget-pinned --only=5 --memo=22, fq
  95,670): p1 = p2 = **WIN(1), nodes 2,236,690**, wall_s 10 / 10,
  raws byte-identical (`14cd763e...` both).
- C++ scrutiny gate pair (gate binary built from the pinned gate
  source, same reproduced configuration): p1 = p2 = **WIN(1),
  nodes 2,236,690**, wall_s 4 / 4, raws byte-identical
  (`40cb2665...` both) - **2-implementation node-exact WIN
  agreement, 4 cold passes total**.
- k08 resolved at nodes 2,236,690 = **14.9% of the 15M budget**
  (chain so far: k01 36.4% @50M-budget lane, k02 53.6%, k03
  17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%); recorded
  as an experiment fact, not a prediction about any later row.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh jsreplay pair post-publication: WIN(1), nodes 2,236,690,
  node-identical pair, byte-identical to the scratch pair except
  possibly wall_s.
- Fresh C++ gate pair post-publication: WIN(1), nodes 2,236,690,
  node-identical pair, agreeing node-exactly with the jsreplay
  pair.
- Input row byte-identical to the published k07 reescalation kit
  input `9413c81e` (k08.input.csv republished there for the
  parked record).

## Adoption-side premeasure (already published, for a LATER Part)

The k08 owner premeasure log `3a72c647` (measured at head
`5a4234a1`): both owners [34269, 34912] pre-excluded -> naive
**ZERO status flips** on WIN adoption; k08 IS the LAST
cost-unknown child of the serving class 34269 (unknown_now 1);
adopting k08 (WIN) moves 34269 unknown_now 1 -> 0 -> **closure
ladder EXIT of the rank-1 serving class (the FIRST serving-class
exit)**, triggering the 25th fresh closure-ladder-top selection;
34912 unknown_now 55 -> 54 via its OWN row (k06-precedent
rank-region churn watch); update8 resolved 301 -> 302 (958143
sits INSIDE the frozen baseline requirement).  Statuses MUST be
re-measured fresh at the then-current head before any k08
adoption declaration.

## Non-claims / status guard

Escalation bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (34269, 34912 included) stay UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the
user's computer (scheduled task); publication is via the GitHub
API only.
