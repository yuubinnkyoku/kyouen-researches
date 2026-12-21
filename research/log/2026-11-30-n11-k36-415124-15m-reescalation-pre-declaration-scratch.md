# n11 k36 415124 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Eleventh-host pre-declaration scratch for the k36 415124 15M
reescalation (the worklist head that the k35 415123 15M adoption
premeasure pre-declaration scratch published in the same push
selects as its successor), prepared while the k21 adoption Part
is still unpublished by its owner and the formal k33 WIN-row
treatment is still pending with the chain owner (single-owner
sequencing holds; NOTHING here adopts a row, consumes a verdict,
or claims a board outcome).

## Situation at HEAD

Same eleventh-host session as the same-push k35 adoption
premeasure scratch (HEAD 5078dab8... at the session's pre-push
re-fetch; this is the SECOND push of the session).  This scratch
pre-measures the NEXT worklist head k36 as a 15M reescalation
candidate, extending the chain of pre-declaration scratches.

## Environment reconstruction (all from published bytes, sha-verified)

Identical eleventh-host environment as the same-push k34/k35
scratches: pinned inputs sha-verified; gate sources trio pinned
at commit 154f3b7a sha-verified; zig 0.13.0 tarball d45312e6...
verified; gate built with `zig c++ -std=c++20 -O2` (eleventh-host
binary da668c2c...); the k18 CALIBRATION replayed byte-exactly in
the same session (raw sha256 04975a19... including wall_s 5; k18
input csv 40a6aa78... byte-identical).  The hand-merge chain is
byte-exact through the k35 SCEN candidate d326c729... (see the
same-push k35 premeasure scratch).

## k36 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,68719476736,79,0,0,0,0,0` (sha256
a319eaaa37b543e58230674155a1be29e7770bc9edf8761c9d3df66268a986f2)
was generated MECHANICALLY from the probe-worklist head row of the
k35 premeasure measurement (s5_index 415124, lo
1152921504606848033, hi 68719476736, legal 79, serving class
12264, class_unknown_now 6) and verified against it with zero
deviation.

## k36 15M gate + third_impl (eleventh-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four **LOSS(2), nodes
  3,167,194 = 21.1% of the 15M budget**, with ALL node-level
  fields identical across the four passes (NO straddling in the
  cold set); raws c1 = c2 = c3 = c4 sha256
  11c30345d1e3f4b90d9de93540bd6e00f86686e2a3c1f59e1ad8ee9551c32f3
  byte-identical.
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied
  LIVE in its kit layout (scripts/ + input/ + output/raw/): both
  passes byte-identical 11c30345... (pair fields
  `79,15000000,2,3167194` on both passes) - **GATE-PASS
  `k36 GATE-PASS 79,15000000,2,3167194`** (2-pass determinism;
  the expected tuple was pinned to this session's own cold-pass
  SSOT because no published raw exists for a not-yet-adopted
  row, disclosed).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 3,613,244,
  expansions 2,117,548, ttOverwrites 140,423, quads 95,670,
  legalDerived 79 == legalIn, reason clean, wall 11.32 / 11.27 s
  - pair identical on all node-level fields, result-level
  agreement with the C++ gate.
- If the chain proceeds through the k33 WIN row (whose formal
  treatment, including the WIN-stop rule, belongs to the chain
  owner) and the k34/k35 LOSS rows, and k36 is sustained through
  the formal reescalation, this would be the TWENTY-SEVENTH
  worklist-head LOSS record of the chain era (k09..k32 the first
  twenty-three, k34 the twenty-fifth and k35 the twenty-sixth
  pinned by the published reescalation scratches, k36 following).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k34 adoption merged heads will be
byte-identical to the published SCEN pins (with the k35 SCEN
candidate d326c729... in place of any k35 adoption output), and
the worklist head at the k36 selection equal to s5 415124.  If
any adoption Part produces a different merged head, or if the
k33 WIN row is not adopted so that the successor head differs,
this scratch is VOID as a pre-registration and the formal k36
reescalation must re-derive and re-run everything fresh (the
gate row result stands as an experiment fact about one s5
position either way; the k36 input csv, the runner procedure
and the raws remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is
NOT a verdict for the serving class 12264, NOT a win-hit, NOT a
coverage event, and NOT an adoption.  Nothing was adopted in
this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache.  The k36 input
  csv is regenerable mechanically from the k35 premeasure
  worklist head (see the same-push k35 adoption-premeasure
  scratch).
- The next chain item is the k36 adoption premeasure (SCEN =
  the k35 SCEN candidate d326c729... + the k36 LOSS row
  `s5verdict,1152921504606848033,68719476736,5,2,3167194`), then
  the k37 reescalation candidate from its worklist head.
- Working tree /home/user/lane71/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's
  k21 adoption Part).
