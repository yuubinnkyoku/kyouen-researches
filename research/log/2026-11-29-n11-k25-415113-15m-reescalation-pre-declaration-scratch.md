# n11 k25 415113 15M reescalation PRE-DECLARATION SCRATCH (2026-11-29)

Fifth-host pre-declaration scratch for the k25 415113 15M
reescalation (the worklist head that the k24 415112 15M adoption
premeasure pre-declaration scratch published in the same session
selects as its successor), prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds; the
k22 adoption Part belongs to this lane and remains gated on the
owner's k21 adoption Part; NOTHING here adopts a row, consumes a
verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch (HEAD 1663335d at session
start; the k21 415109 15M adoption Part is still NOT published).
The k22..k24 adoption Parts are all pending in sequence.  This
scratch pre-measures the NEXT-next worklist head k25 as a
pre-validated candidate, extending the chain of pre-declaration
scratches (k23 01821f24, k24 1663335d, and the k24 premeasure
scratch published in the same session as this log).

## Environment reconstruction (all from published bytes, sha-verified)

Identical fifth-host environment as the k24 premeasure scratch
published in the same session: gate sources trio pinned at commit
154f3b7a sha-verified (root 9193f5b6..., micro 5976935d...,
quarantine 2e36d694...), zig 0.13.0 tarball d45312e6... verified,
gate built with `zig c++ -std=c++20 -O2` (host binary 3b7687b5...),
and the k18 CALIBRATION replayed byte-exactly (raw sha256
04975a19... INCLUDING wall_s 5).

## k25 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1153202979583558689,0,76,0,0,0,0,0` (sha256
0b978a66ed5afc8f0d9939bd572fec8ade6a27142461b882bce8e0a782ad47e5)
was generated MECHANICALLY from the probe-worklist head row of the
k24 premeasure measurement (s5_index 415113, lo 1153202979583558689,
hi 0, legal 76) and verified against it with zero deviation (the
same row is also the second worklist entry of the published k23
premeasure pins, matching the k24 SCEN measurement head).

## k25 15M gate + third_impl (fifth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 2,306,195 = 15.4% of the 15M budget**, wall_s
  4/4/4/4, raws all BYTE-IDENTICAL sha256
  e6fa0b80b4e01506b4252b5279d023a010db636e17a015efd1c128e5b44ef0e1
  (NO wall_s straddling in this set).
- The published k22 reescalation kit gate_runner.sh 2f69483d run
  UNCHANGED on this host (comment-only k22 wording retained; the
  computation region is byte-identical): **GATE-PASS
  76,15000000,2,2306195** (fail-closed 2-pass determinism +
  node-exact against the fresh measurement).
- third_impl.js (published canonical second implementation,
  08ea958f...) fresh pair: LOSS(2), nodes 2,636,906, expansions
  1,522,634, ttOverwrites 15,166, quads 95,670, legalDerived 76 ==
  legalIn, reason clean, wall 8.11 / 8.52 s - pair identical on all
  node-level fields, result-level agreement with the C++ gate.
- If sustained through the formal reescalation, this would be the
  SEVENTEENTH consecutive worklist-head LOSS of the chain (k09..k24
  are the first sixteen); WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21/k22/k23 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75..., the k24
adoption merged head byte-identical to the k24 SCEN candidate
f2db44e2..., and the worklist head at the k25 selection equal to
s5 415113.  If any adoption Part produces a different merged head,
or if the worklist head at the actual k25 selection differs, this
scratch is VOID as a pre-registration and the formal k25
reescalation must re-derive and re-run everything fresh (the gate
row result stands as an experiment fact about one s5 position
either way; the k25 input csv, the runner procedure and the raws
remain reusable).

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
  input csv; it does NOT read the merged cache.  The k25 input csv
  is regenerable mechanically from the k24 premeasure worklist head
  (see the k24 premeasure scratch published in the same session).
- Working tree /home/user/lane65/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; the fast lane is actively pushing K-items and this lane's
  k22 adoption Part is gated on the owner's k21 adoption Part).
