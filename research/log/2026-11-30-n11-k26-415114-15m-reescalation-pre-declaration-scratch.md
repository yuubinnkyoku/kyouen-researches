# n11 k26 415114 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Sixth-host pre-declaration scratch for the k26 415114 15M
reescalation (the worklist head that the k25 415113 15M adoption
premeasure pre-declaration scratch published in the same session
selects as its successor), prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds; the
k22 adoption Part belongs to this lane and remains gated on the
owner's k21 adoption Part; NOTHING here adopts a row, consumes a
verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD f3c034ef, no new commits in between; the k21 415109 15M
adoption Part is still NOT published).  The k22..k26 adoption Parts
are all pending in sequence.  This scratch pre-measures the
NEXT-next worklist head k26 as a pre-validated candidate, extending
the chain of pre-declaration scratches (k23 01821f24, k24 1663335d,
k24 premeasure 40fd6451, k25 9d7b9b1a, and the k25 premeasure
scratch published in the same session as this log).

## Environment reconstruction (all from published bytes, sha-verified)

Identical sixth-host environment as the k25 premeasure scratch
published in the same session: gate sources trio pinned at commit
154f3b7a sha-verified (root 9193f5b6..., micro 5976935d...,
quarantine 2e36d694...), zig 0.13.0 tarball d45312e6... verified,
gate built with `zig c++ -std=c++20 -O2` (host binary ee968589...),
and the k18 CALIBRATION replayed byte-exactly (raw sha256
04975a19... INCLUDING wall_s 5; published k18 input csv 40a6aa78...
sha-verified).

## k26 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152956688978936865,0,85,0,0,0,0,0` (sha256
2c34b3a76a22ac68bd4fca465627c36ac38295dcae398826bd207e775b2cb0d9)
was generated MECHANICALLY from the probe-worklist head row of the
k25 premeasure measurement (s5_index 415114, lo 1152956688978936865,
hi 0, legal 85, serving class 12264, class_unknown_now 16) and
verified against it with zero deviation.

## k26 15M gate + third_impl (sixth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 3,481,602 = 23.2% of the 15M budget**, wall_s
  6/6/6/6, raws all BYTE-IDENTICAL sha256
  aa1f6babd1ed6d88e529fc50fdc375294038ea7ad5748a1ae7941518d1d0a158
  (NO wall_s straddling in this cold-pass set).
- The published k22 reescalation kit gate_runner.sh 2f69483d run
  UNCHANGED on this host (comment-only k22 wording retained; the
  computation region is byte-identical): **GATE-PASS
  85,15000000,2,3481602** (fail-closed 2-pass determinism +
  node-exact against the fresh measurement).  The runner fresh pair
  shows a wall_s 7/6 straddling (node fields identical; the k16
  straddling precedent; disclosed, no computational impact).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair: LOSS(2), nodes 4,033,077, expansions
  2,211,243, ttOverwrites 316,216, quads 95,670, legalDerived 85 ==
  legalIn, reason clean, wall 11.71 / 11.66 s - pair identical on
  all node-level fields, result-level agreement with the C++ gate.
- If sustained through the formal reescalation, this would be the
  EIGHTEENTH consecutive worklist-head LOSS of the chain (k09..k25
  are the first seventeen); WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21/k22/k23/k24 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2..., the k25 adoption merged head byte-identical to the k25
SCEN candidate 887ba409..., and the worklist head at the k26
selection equal to s5 415114.  If any adoption Part produces a
different merged head, or if the worklist head at the actual k26
selection differs, this scratch is VOID as a pre-registration and the
formal k26 reescalation must re-derive and re-run everything fresh
(the gate row result stands as an experiment fact about one s5
position either way; the k26 input csv, the runner procedure and the
raws remain reusable).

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
  input csv; it does NOT read the merged cache.  The k26 input csv
  is regenerable mechanically from the k25 premeasure worklist head
  (see the k25 premeasure scratch published in the same session).
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).
