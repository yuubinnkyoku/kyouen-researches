# n11 k29 415117 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Seventh-host pre-declaration scratch for the k29 415117 15M
reescalation (the worklist head that the k28 415116 15M adoption
premeasure pre-declaration scratch published in the same push selects
as its successor), prepared while the k21 adoption Part is still
unpublished by its owner (single-owner sequencing holds; NOTHING here
adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 51eb7b68 = the high-speed lane K1441 commit; no foreign
commits in between; the k21 415109 15M adoption Part is still NOT
published).  This scratch pre-measures the NEXT-next worklist head
k29 as a 15M reescalation candidate, extending the chain of
pre-declaration scratches (k23 01821f24, k24 1663335d, k24 premeasure
40fd6451, k25 9d7b9b1a, the k26..k28 reescalations and the
k25/k26/k27/k28 premeasure scratches of the session series).

## Environment reconstruction (all from published bytes, sha-verified)

Identical seventh-host environment as the k28 premeasure scratch
published in the same push: gate sources trio pinned at commit
154f3b7a sha-verified (root 9193f5b6..., micro 5976935d...,
quarantine 2e36d694...), zig 0.13.0 tarball d45312e6... verified,
gate built with `zig c++ -std=c++20 -O2` (seventh-host binary
66d4ba39...), and the k18 CALIBRATION replayed byte-exactly in the
same session (raw sha256 04975a19... including wall_s 5; published
k18 input csv 40a6aa78... sha-verified).

## k29 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,33554432,91,0,0,0,0,0` (sha256
276ddc2f01ccb0fb1c82f0d81d1832c716a3d3c310b238acd9600b797f840d58)
was generated MECHANICALLY from the probe-worklist head row of the
k28 premeasure measurement (s5_index 415117, lo 1152921504606848033,
hi 33554432, legal 91, serving class 12264, class_unknown_now 13)
and verified against it with zero deviation.

## k29 15M gate + third_impl (seventh-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 4,032,770 = 26.9% of the 15M budget**, wall_s
  8/9/9/9 with ALL node-level fields identical across the four
  passes (wall_s straddling, the k16 precedent, disclosed); raws
  p1 sha256 5ee11793d4dccb145ea8aa8fdad3e487da1984383ecdafd9b4677911e518a773
  (wall_s 8) and p2=p3=p4 sha256
  b3636cffe4d0e49339a10b902f2d23832c2c821693b78421aaaf88dd6fc6bb6e
  (wall_s 9) - the wall_s field is the ONLY byte difference.
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied
  LIVE in its kit layout (scripts/ + input/ + output/raw/): both
  passes byte-identical 5ee11793..., pair fields
  `91,15000000,2,4032770` on both passes - **GATE-PASS**
  `k29 GATE-PASS 91,15000000,2,4032770` (2-pass determinism +
  node-exact vs the cold-pass set; the runner's published-raw pin
  step is not applicable to a not-yet-adopted row and is deferred
  to the formal reescalation).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 4,664,881,
  expansions 2,593,184, ttOverwrites 666,449, quads 95,670,
  legalDerived 91 == legalIn, reason clean, wall 14.38 / 14.56 s -
  pair identical on all node-level fields, result-level agreement
  with the C++ gate.
- If sustained through the formal reescalation, this would be the
  TWENTY-FIRST consecutive worklist-head LOSS of the chain (k09..k28
  are the first twenty); WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k27 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2... / 887ba409... / b5ed6863... / 7a457795..., and the
worklist head at the k29 selection equal to s5 415117.  If any
adoption Part produces a different merged head, or if the worklist
head at the actual k29 selection differs, this scratch is VOID as a
pre-registration and the formal k29 reescalation must re-derive and
re-run everything fresh (the gate row result stands as an experiment
fact about one s5 position either way; the k29 input csv, the runner
procedure and the raws remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264 and all co-owners): UNKNOWN.  Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache.  The k29 input csv
  is regenerable mechanically from the k28 premeasure worklist head
  (see the k28 premeasure scratch published in the same push).
- Working tree /home/user/lane67/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's k21
  adoption Part).
