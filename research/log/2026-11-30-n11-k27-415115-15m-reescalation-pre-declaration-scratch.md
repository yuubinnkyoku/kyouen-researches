# n11 k27 415115 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Sixth-host pre-declaration scratch for the k27 415115 15M
reescalation (the worklist head that the k26 415114 15M adoption
premeasure pre-declaration scratch published in the same push selects
as its successor), prepared while the k21 adoption Part is still
unpublished by its owner (single-owner sequencing holds; NOTHING here
adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 580e0a08 = this session's own first push; no foreign commits in
between; the k21 415109 15M adoption Part is still NOT published).
This scratch pre-measures the NEXT-next worklist head k27 as a
pre-validated candidate, extending the chain of pre-declaration
scratches (k23 01821f24, k24 1663335d, k24 premeasure 40fd6451, k25
9d7b9b1a, and the same-session k25 premeasure / k26 reescalation /
k26 premeasure scratches).

## Environment

Identical sixth-host environment as the same-session k25 premeasure
scratch (gate sources 154f3b7a trio sha-verified, zig 0.13.0
d45312e6, host binary ee968589..., k18 calibration raw byte-exact
04975a19... INCLUDING wall_s 5).

## k27 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,64,77,0,0,0,0,0` (sha256
d5496c3dd859c130e2d6a0c845a846085fc6b32b6cecfa08e0693a76b99d6cef)
was generated MECHANICALLY from the probe-worklist head row of the
k26 premeasure measurement (s5_index 415115, lo 1152921504606848033,
hi 64, legal 77, serving class 12264, class_unknown_now 15) and
verified against it with zero deviation.

## k27 15M gate + third_impl (sixth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 2,073,418 = 13.8% of the 15M budget**; wall_s
  3/4/4/4 straddling (node fields identical, the k16 straddling
  precedent); raws p1 sha256
  355e65696c8af7d51baf4e27957fc8eceec155fd5ee85c419b877e7c0e3398c5,
  p2..p4 BYTE-IDENTICAL sha256
  e7b158da8356bc83dbc1f846dfedc203b950e8c2a18229b98cc7b08a078ee1b8
  (both variants identical on every node-level field).
- The published k22 reescalation kit gate_runner.sh 2f69483d run
  UNCHANGED on this host (comment-only k22 wording retained; the
  computation region is byte-identical): **GATE-PASS
  77,15000000,2,2073418** (fail-closed 2-pass determinism +
  node-exact against the fresh measurement).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair: LOSS(2), nodes 2,366,168, expansions
  1,385,935, ttOverwrites 4,558, quads 95,670, legalDerived 77 ==
  legalIn, reason clean, wall 7.59 / 7.40 s - pair identical on all
  node-level fields, result-level agreement with the C++ gate.
- If sustained through the formal reescalation, this would be the
  NINETEENTH consecutive worklist-head LOSS of the chain (k09..k26
  are the first eighteen); WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21/k22/k23/k24 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2..., the k25 adoption merged head byte-identical to the k25
SCEN candidate 887ba409..., the k26 adoption merged head
byte-identical to the k26 SCEN candidate b5ed6863..., and the
worklist head at the k27 selection equal to s5 415115.  If any
adoption Part produces a different merged head, or if the worklist
head at the actual k27 selection differs, this scratch is VOID as a
pre-registration and the formal k27 reescalation must re-derive and
re-run everything fresh (the gate row result stands as an experiment
fact about one s5 position either way; the k27 input csv, the runner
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
  input csv; it does NOT read the merged cache.  The k27 input csv
  is regenerable mechanically from the k26 premeasure worklist head
  (see the k26 premeasure scratch published in the same push).
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's k21
  adoption Part).
