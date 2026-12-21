# n11 k54 (probe_order 13) s5 160350 15M pre-adoption scratch - SEVENTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the ninth
previously-unpublished class-5343 worklist candidate:
probe_order 13, s5 index 160350, key `1171516445255811072:0`,
legal 88, row identity from the published k41 415129 premeasure
worklist (pin `a01c404a...`) as quoted verbatim in the published
k53 scratch log's reproducibility section.  Same non-commit
pre-adoption scratch format as k43..k53.  NOTHING here adopts a
row, consumes a verdict, or claims a board outcome; k42..k53 WIN
treatments and every hypothetical below stay owner-pending
(k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured at HEAD `148ec5ec...` (fast-lane K1455 tip; k52/k53
scratches already published at `6ff15a47...`).  At measurement
time no k54 row had been published by any host.  Latest main
re-fetched before this push.

## Probe row and input

- probe row: probe_order 13 = s5 160350 key
  `1171516445255811072:0` legal 88 (k41 pm worklist pin
  `a01c404a...`; full row pinned in that worklist file).
- input csv `target,0,5,1171516445255811072,0,88,0,0,0,0,0`
  sha256 `759bc705b8be234a7799b890a2ee2a16dd99b057a950cad05e106a1a679f9283`.

## Gate measurement (seventeenth-host binary `61be3a3d...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,88,0,15000000,1,7263370,<wall>,1171516445255811072,0`
- **WIN(1), nodes 7,263,370 = 48.4% of budget**, wall_s 14/14/15/14,
  **3/4 raw byte-identical `3929f7e9`, one `5f7567c2` (wall_s 15)
  - wall straddle disclosed** (k16 precedent; node fields
  identical).  Runner: **GATE-PASS `88,15000000,1,7263370`**
  (2-pass determinism, expected pinned from this host's own
  4-pass measurement; runner script sha `9e483210...`, the
  published generic k08-kit gate runner - machine-identical
  semantics to the `2f69483d...` runner used by recent hosts:
  2 fresh-cold passes, tuple legal,budget,result,nodes,
  FAIL-closed; disclosed).

## third_impl.js pair (independent implementation)

Both `third,r0,5,88,88,1,8557123,4489251,<wall>,1171516445255811072,0,clean,quads=95670,ttOverwrites=4362861,memoPower=22`
- **WIN(1), nodes 8,557,123, expansions 4,489,251, legal 88 == 88
  clean**, pair node-identical (wall 23.99/24.29 s).  Two
  independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN (this host: 25-step hand-merge
from the published k16 head `a0aeb868...` + published
k17..k41 rows, ALL 25 intermediate SCEN pins reproduced
byte-exactly, k41 SCEN full sha
`c49c0eb104a9d95885065eae0551d86b583bf64a4905adbdf08779c34807fee4`,
6,949 rows) + hypothetical WIN rows k42..k53 (owner-pending) +
this row; measured with this host's offline measurer
(independent reimplementation: graph `54f9c364...` s4_cost
membership, mask-contained direct frames; calibrated against
the published k53 step - union [4198, 4199, 5343, 28575],
cost 101->100/106->105/35->34/116->115, direct 48->47/62->62
non-drop/15->14/61->60 - AND the published k52 step - union
[4103, 4104, 5343, 28139], cost 105->104/103->102/36->35/
105->104, direct 50->49/65->65 non-drop/16->15/54->53 - both
byte-exact 2/2 PASS).  For this row:

- **owner union of s5 160350 = [4292, 4293, 5343, 28941]**
  (co-owners all graph-status unknown; ladder determination
  not re-derived this session, disclosed).
- class 4292: cost 105->104, direct 50->49.
- class 4293: cost 111->110, direct 61->61 non-drop.
- class 28941: cost 113->112, direct 59->58.
- **class 5343: cost 34->33, direct 14->13** - would be the
  THIRTEENTH consecutive hypothetical class-5343 WIN
  (k42..k54), all owner-pending.
- hypothetical cache (this host's serialization, chain end at
  k54) `8419b6b5...` (6,962 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4292, 4293, 28941 and all others):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.
WIN rows must NOT be folded into SCEN candidates before the
chain owner's WIN-stop ruling.

## Reproducibility

Next class-5343 candidate: probe_order 14 = s5 167491
`1171516445255860224:0` legal 78 (same-push k55 scratch).
A hypothetical chain-end refresh run (this host, see the k55
scratch log) predicts the post-k55 hypothetical worklist head
s5 183025 `1171516445322903552:0` legal 86 (hypothetical
only, owner-pending).  Re-fetch latest main before any further
step (hourly parallel runs).  Gate invocation
`--exact-replay=<csv>`.  Environment reconstruction: gate trio
at `154f3b7a...` (root `9193f5b6...`/micro `5976935d...`/
quarantine `2e36d694...`), zig 0.13.0 tarball `d45312e6...`
verified, k18 calibration replayed byte-exactly (raw
`04975a19...` wall_s 5, input csv `40a6aa78...`).  Working
tree `/home/user/lane77/` may be lost to env reset; all pins
needed are in the published logs and this one.
