# n11 k43 87306 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Pre-declaration scratch for the k43 87306 15M reescalation: a fresh
4-cold-pass scrutiny-gate + third_impl-pair measurement of the
probe_order-2 worklist entry selected by the k41 415129 15M adoption
premeasure, run while the k42 28037 worklist-head WIN row's formal
treatment (WIN-stop, k33 precedent) is pending with the chain
owner, the k21 adoption Part is still unpublished by its owner, and
the formal k33 WIN-row treatment is likewise still pending
(single-owner sequencing holds; NOTHING here adopts a row, consumes
a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
37848887... = the same-host k41 premeasure + k42 reescalation
scratches).  Target row: the k41 premeasure worklist probe_order-2
entry **k43 = s5 87306, key `1171516445390012416:0`, legal 86,
serving class 5343 (class_unknown_now 46), membership_class_count
2**.  Rationale: with the k42 WIN row owner-pending (k33 precedent
- the chain continued k34.. past the k33 WIN), the successor head
is ambiguous; the probe_order-2 entry is pre-measured here as a
NON-COMMITTAL experiment fact.  If the chain owner instead WIN-stops
class 5343 on the k42 row, this scratch's target may leave the
worklist and the measurement remains a reusable fact only.

## Probe row (machine-typed from the k41 premeasure worklist)

input csv `target,0,5,1171516445390012416,0,86,0,0,0,0,0` sha256
6310e6412aed3957bf0e5e3dc7c01054c8f50ddf5c1dca086aac0435b0140fa9.

## Gate (fourteenth-host binary, 4 cold passes)

GATE_BIN 0b949db3... (fourteenth-host binary; gate sources trio at
commit 154f3b7a: root 9193f5b6..., micro 5976935d..., quarantine
2e36d694...; zig 0.13.0 d45312e6...; k18 calibration raw
byte-exact 04975a19... including wall_s 5 on this host), arguments
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay-budget=15000000 --exact-replay=k43.csv`.  FOUR
fresh-cold passes (one process per pass), ALL FOUR:

- replay row `replay,0,5,86,0,15000000,1,6527041,<wall>,1171516445390012416,0`
- **WIN(1), nodes 6,527,041** (43.5% of the 15,000,000 budget),
  wall_s 12/11/12/11 (2-value straddle, disclosed)
- raw shas c926e1cae5538801438f7fca9526de982aa415ebe7691ff561e1e2e7f95a215f (x3, wall 12) / e4a85b412c7aff9d583f8c06d3c01337687e4fa585a8ebff1b90a14c626fe689 (x1, wall 11) -
  the raws differ ONLY in the wall_s field (the k16-precedent
  straddle disclosure); every other field including nodes is
  IDENTICAL on all four
- GATE-PASS line `86,15000000,1,6527041` (determinism 4/4 on all
  node fields, node-exact)

The published gate_runner.sh 2f69483d (k22 reescalation kit) was
reused live in kit layout (GATE_BIN pointed at the fourteenth-host
binary): `k43 GATE-PASS 86,15000000,1,6527041` (2-pass
determinism; both kit raws byte-identical c926e1ca... on this
invocation; node fields compared, wall straddle tolerated by the
gate fields 4/6/7/8 check).

## third_impl pair (independent implementation)

third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
(`--lo=1171516445390012416 --hi=0 --stones=5 --legal=86
--row=r0`), TWO cold passes:

- both `third,r0,5,86,86,1,7624309,4113380,...` - **WIN(1), nodes
  7,624,309, expansion count 4,113,380**, legal 86 == 86 clean,
  quads 95,670, ttOverwrites 3,430,496, memoPower 22
- wall_s 21.27 / 20.69; raw shas
  99739ed2382263ecf9deffd138089618615a8be5854a618df264268b6db3f3ab /
  c45bc2ba04d332eebc7fa0c889becbb73129078639087fb89967688b29447767
  (differ ONLY in the wall_s field; every node/exp/legal field
  identical)

Two independent implementations agree on WIN for this row at the
15M budget.  This is the SECOND CONSECUTIVE worklist WIN serving
class 5343 (after k42 28037, same-push chain tip).

## Chain note (bookkeeping, no claim)

If the chain owner adopts both, the hypothetical rows (gate nodes,
k33 precedent) would be
`s5verdict,1315631633331650560,0,5,1,13183855` (k42) and
`s5verdict,1171516445390012416,0,5,1,6527041` (k43); the WIN-stop
rule would fire for the serving class 5343 on each.  The formal
treatment stays with the chain owner; NOTHING is adopted here and
class 5343 stays UNKNOWN.

## Hypothetical-adoption premeasure (offline, disclosed as such)

The independent offline measurer (k36..k39-calibrated 4/4 PASS) was
run on the HYPOTHETICAL cache sha256
dfba0a06540e6ede81751c8a8db79b57ced4605d95d49dc56f146e412fe9525e
(k41 SCEN c49c0eb1... + BOTH hypothetical WIN rows appended; NOT a
SCEN candidate while the owner decisions are pending): owner union
of the k43 key = **[2042, 5343]**.  Against the k41-SCEN +
k42-WIN-hypothetical base (ffdf489b...): cost frames 2042 61 -> 60
(direct 49 -> 48, direct-complete), **5343 45 -> 44 (direct 25 ->
24 of direct_size 32, direct-NON-complete: 8 further non-immediate
children would remain even after both WIN rows)**.  Against the
plain k41 SCEN base: 2042 61 -> 60, 5343 46 -> 44.  Experiment-fact
bookkeeping only; no adoption.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads byte-identical
to the published SCEN pins, the k34..k41 LOSS rows adopted
byte-identically, the k41 LOSS row adopted into a merged head
byte-identical to the k41 SCEN candidate c49c0eb1..., and the
worklist at the k43 selection equal to the k41 premeasure worklist.
If any adoption Part produces a different merged head, or the
k33/k42/k43 formal WIN treatments change the chain, this scratch is
VOID as a pre-registration and the formal k43 reescalation must
re-derive everything fresh.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 2042 and all others): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The k42/k43 WIN rows' formal treatments (WIN-stop, k33 precedent)
  are the chain owner's decisions; do NOT fold them into a SCEN
  candidate before those decisions.  While pending, the next
  candidate heads are the remaining class-5343 worklist entries
  (probe_order 3 = s5 118693, key 1171516445255794689:0, legal 91,
  membership_class_count 4) - non-committal experiment facts.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the chain
  owner).
