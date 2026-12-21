# n11 k38 415126 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Thirteenth-host pre-declaration scratch for the k38 415126 15M
reescalation (the worklist head that the k37 415125 15M adoption
premeasure pre-declaration scratch published in the same push selects
as its successor), prepared while the k21 adoption Part is still
unpublished by its owner and the formal k33 WIN-row treatment is still
pending with the chain owner (single-owner sequencing holds; NOTHING
here adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Same thirteenth-host session as the same-push k36+k37 verification
and k37 adoption-premeasure scratches (HEAD c3d9639f... at the
session's pre-push re-fetch plus the same-push lane files).  This
scratch pre-measures the NEXT worklist head k38 as a 15M reescalation
candidate, extending the chain of pre-declaration scratches.

## Environment reconstruction (all from published bytes, sha-verified)

Identical thirteenth-host environment as the same-push verification
log: pinned inputs sha-verified; gate sources trio pinned at commit
154f3b7a sha-verified; zig 0.13.0 tarball d45312e6... verified; gate
built with `zig c++ -std=c++20 -O2` (thirteenth-host binary
8fb5325d...); the k18 CALIBRATION replayed byte-exactly in the same
session (raw sha256 04975a19... including wall_s 5; k18 input csv
40a6aa78... byte-identical).  The hand-merge chain is byte-exact
through the k37 SCEN candidate f6535c2d... (see the same-push k37
adoption-premeasure scratch).

## k38 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,274877906944,89,0,0,0,0,0` (sha256
2386d57ba76ed290b0e7e9a9ac821599fdf2702c1f341d6132d66095b5b8efb3)
was generated MECHANICALLY from the probe-worklist head row of the
k37 premeasure measurement (s5_index 415126, lo
1152921504606848033, hi 274877906944, legal 89, serving class 12264,
class_unknown_now 4) and verified against it with zero deviation.

## k38 15M gate + third_impl (thirteenth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four **LOSS(2), nodes
  4,020,057 = 26.8% of the 15M budget**, with ALL node-level fields
  identical across the four passes; wall_s 7/8/7/8 straddling (the
  k16 precedent; node fields identical, disclosed); raws c1 = c3 =
  3a73befd... (wall_s 7) and c2 = c4 = c6f5c80f... (wall_s 8),
  node fields identical.
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied LIVE
  in its kit layout (scripts/ + input/ + output/raw/): both passes
  byte-identical 3a73befd... (pair fields `89,15000000,2,4020057` on
  both passes) - **GATE-PASS `k38 GATE-PASS 89,15000000,2,4020057`**
  (2-pass determinism; the expected tuple was pinned to this
  session's own cold-pass SSOT because no published raw exists for a
  not-yet-adopted row, disclosed).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 4,641,169,
  expansions 2,593,394, ttOverwrites 656,893, quads 95,670,
  legalDerived 89 == legalIn, reason clean, wall 14.02 / 13.83 s -
  pair identical on all node-level fields, result-level agreement
  with the C++ gate.
- If the chain proceeds through the k33 WIN row (whose formal
  treatment, including the WIN-stop rule, belongs to the chain owner)
  and the k34..k37 LOSS rows, and k38 is sustained through the formal
  reescalation, this would be the TWENTY-NINTH worklist-head LOSS
  record of the chain era (k09..k32 the first twenty-three, k34/k35/
  k36/k37 the next four pinned by the published reescalation
  scratches, k38 following).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this scratch
assumes the k21..k33 adoption merged heads will be byte-identical to
the published SCEN pins, the k34..k36 LOSS rows adopted into merged
heads byte-identical to the k34..k36 SCEN candidates, the k37 SCEN
candidate f6535c2d... in place of any k37 adoption output, and the
worklist head at the k38 selection equal to s5 415126.  If any
adoption Part produces a different merged head, or if the k33 WIN row
is not adopted so that the successor head differs, this scratch is
VOID as a pre-registration and the formal k38 reescalation must
re-derive and re-run everything fresh (the gate row result stands as
an experiment fact about one s5 position either way; the k38 input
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
  input csv; it does NOT read the merged cache.  The k38 input csv is
  regenerable mechanically from the k37 premeasure worklist head (see
  the same-push k37 adoption-premeasure scratch).
- The next chain item is the k36 adoption Part (owner-gated on the
  k21 adoption Part and the k33 formal WIN treatment), then the k36
  reaudit, then the k38 adoption premeasure (SCEN = the k37 SCEN
  candidate f6535c2d... + the k38 LOSS row
  `s5verdict,1152921504606848033,274877906944,5,2,4020057`), then
  the k39 reescalation candidate from the k38 premeasure worklist
  head.
- Working tree /home/user/lane72/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel runs;
  this lane's k22 adoption Part is gated on the owner's k21 adoption
  Part).
