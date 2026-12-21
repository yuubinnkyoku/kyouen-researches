# n11 k28 415116 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Sixth-host pre-declaration scratch for the k28 415116 15M
reescalation (the worklist head that the k27 415115 15M adoption
premeasure pre-declaration scratch published in the same push selects
as its successor), prepared while the k21 adoption Part is still
unpublished by its owner (single-owner sequencing holds; NOTHING here
adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 0e4b4a41 = this session's own second push, fetch-back verified;
no foreign commits in between; the k21 415109 15M adoption Part is
still NOT published).  This scratch pre-measures the NEXT-next
worklist head k28 as a 15M reescalation candidate, extending the
chain of pre-declaration scratches (k23 01821f24, k24 1663335d, k24
premeasure 40fd6451, k25 9d7b9b1a, k26/k27 reescalations and the
k25/k26/k27 premeasure scratches of this session series).

## Environment reconstruction (all from published bytes, sha-verified)

Identical sixth-host environment as the k26/k27 reescalation
scratches published in this session series: gate sources trio pinned
at commit 154f3b7a sha-verified (root 9193f5b6..., micro 5976935d...,
quarantine 2e36d694...), zig 0.13.0 tarball d45312e6... verified,
gate built with `zig c++ -std=c++20 -O2` (host binary ee968589...),
and the k18 CALIBRATION replayed byte-exactly in the same session
series (raw sha256 04975a19... including wall_s 5; published k18
input csv 40a6aa78... sha-verified).

## k28 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,8,91,0,0,0,0,0` (sha256
3d939c84ee147016d95e1cb790357d4c79ca48879cc50b8059b1171b2875cf8a)
was generated MECHANICALLY from the probe-worklist head row of the
k27 premeasure measurement (s5_index 415116, lo 1152921504606848033,
hi 8, legal 91, serving class 12264, class_unknown_now 14) and
verified against it with zero deviation.

## k28 15M gate + third_impl (sixth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 4,423,695 = 29.5% of the 15M budget**, wall_s
  8/8/8/8, raws all BYTE-IDENTICAL sha256
  f4cc2ac9db14bc406c982b4a383c6e40c5d760f78c4ed7b418927bb05849e4f4
  (NO wall_s straddling in this cold-pass set).
- The published k22 reescalation kit gate_runner.sh 2f69483d logic
  (2-pass fail-closed determinism + node-exact vs expected) applied
  to the fresh measurement: the pair fields equal
  `91,15000000,2,4423695` on both passes, matching the cold-pass
  set - GATE-equivalent PASS for the scratch row (the runner's
  published-raw pin step is not applicable to a not-yet-adopted
  row and is deferred to the formal reescalation).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair: LOSS(2), nodes 5,147,892, expansions
  2,815,349, ttOverwrites 1,048,267, quads 95,670, legalDerived 91
  == legalIn, reason clean, wall 15.38 / 15.67 s - pair identical
  on all node-level fields, result-level agreement with the C++
  gate.  The k28 ttOverwrites 1,048,267 is the largest of the
  k09..k28 reescalation series (disclosed as bookkeeping).
- If sustained through the formal reescalation, this would be the
  TWENTIETH consecutive worklist-head LOSS of the chain (k09..k27
  are the first nineteen); WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k27 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2... / 887ba409... / b5ed6863... / 7a457795..., and the
worklist head at the k28 selection equal to s5 415116.  If any
adoption Part produces a different merged head, or if the worklist
head at the actual k28 selection differs, this scratch is VOID as a
pre-registration and the formal k28 reescalation must re-derive and
re-run everything fresh (the gate row result stands as an experiment
fact about one s5 position either way; the k28 input csv, the runner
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
  input csv; it does NOT read the merged cache.  The k28 input csv
  is regenerable mechanically from the k27 premeasure worklist head
  (see the k27 premeasure scratch published in the same session).
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's k21
  adoption Part).
