# n11 k31 415119 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Eighth-host pre-declaration scratch for the k31 415119 15M
reescalation (the SECOND row of the k29 premeasure probe-worklist:
s5 415119, key 1152921504606848033:16384, legal 92, serving class
12264, class_unknown_now 12; the anticipated next-next worklist
head after the k30 415118 row measured in the same-push k30
scratch), prepared while the k21 adoption Part is still unpublished
by its owner (single-owner sequencing holds; NOTHING here adopts a
row, consumes a verdict, or claims a board outcome).  Disclosed
ordering caveat: this row is measured at the k29-premeasure
worklist position 2; the k30 adoption may reorder the ladder, in
which case the SELECTION context of this scratch is VOID (the gate
row result below stands as a self-contained experiment fact about
one s5 position either way).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the
push (HEAD 2dac74df = the high-speed lane K1442 completion commit
plus this session's k29/k30 scratch commits; the k21 415109 15M
adoption Part is still NOT published).  This scratch extends the
chain of pre-declaration scratches (the k23..k30 reescalations and
the k24..k29 premeasure scratches of the session series).

## Environment reconstruction (all from published bytes, sha-verified)

Identical eighth-host environment as the k29 premeasure and k30
reescalation scratches published in the same session: gate sources
trio pinned at commit 154f3b7a sha-verified (root 9193f5b6...,
micro 5976935d..., quarantine 2e36d694...), zig 0.13.0 tarball
d45312e6... verified, gate built with `zig c++ -std=c++20 -O2`
(eighth-host binary 82d3ca38...), and the k18 CALIBRATION replayed
byte-exactly in the same session (raw sha256 04975a19... including
wall_s 5; k18 input csv sha 40a6aa78... regenerated
byte-identically).

## k31 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,16384,92,0,0,0,0,0` (sha256
fe771e27c0bd26e5dd013647096086a7a4df4aa23e34d68331a4959a6d2fef3d)
was generated MECHANICALLY from the second probe-worklist row of
the k29 premeasure measurement (s5_index 415119, lo
1152921504606848033, hi 16384, legal 92, serving class 12264,
class_unknown_now 12) and verified against it with zero deviation.

## k31 15M gate + third_impl (eighth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four
  **LOSS(2), nodes 3,824,571 = 25.5% of the 15M budget**, wall_s
  7/7/7/7, ALL four raws BYTE-IDENTICAL sha256
  7a19bd51364bd8262da36b796d745f7d7d02f96f2f194521cd31f84546a1e865
  (NO straddling this time; disclosed as a measurement).
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied
  LIVE in its kit layout (scripts/ + input/ + output/raw/): both
  passes byte-identical 7a19bd51..., pair fields
  `92,15000000,2,3824571` on both passes - **GATE-PASS**
  `k31 GATE-PASS 92,15000000,2,3824571` (2-pass determinism +
  node-exact vs the cold-pass set; the runner's published-raw pin
  step is not applicable to a not-yet-adopted row and is deferred
  to the formal reescalation).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 4,413,114,
  ttHits 2,477,176, ttOverwrites 510,162, quads 95,670,
  legalDerived 92 == legalIn, reason clean, wall 13.46 / 13.09 s -
  pair identical on all node-level fields, result-level agreement
  with the C++ gate.
- If sustained through the formal reescalation (and if the k31 row
  is still the worklist head at its own selection), this would
  extend the consecutive worklist-head LOSS run of the chain
  (k09..k30 are the first twenty-two if the k30 scratch holds);
  WIN-stop did not fire (WIN-specific).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k28 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2... / 887ba409... / b5ed6863... / 7a457795... /
cc2e24be..., the k29 row adopted as premeasured, and the k31 row
still the worklist head at its own selection.  If any adoption Part
produces a different merged head, or if the worklist head at the
actual k31 selection differs, this scratch is VOID as a
pre-registration and the formal k31 reescalation must re-derive
and re-run everything fresh (the gate row result stands as an
experiment fact about one s5 position either way; the k31 input
csv, the runner procedure and the raws remain reusable).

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
  input csv; it does NOT read the merged cache.  The k31 input csv
  is regenerable mechanically from the k29 premeasure worklist
  second row (see the k29 premeasure scratch published in the same
  session).
- Working tree /home/user/lane68/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's k21
  adoption Part).
