# n11 k35 415123 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Eleventh-host pre-declaration scratch for the k35 415123 15M
reescalation (the worklist head that the k34 415122 15M adoption
premeasure pre-declaration scratch published in the same push
selects as its successor), prepared while the k21 adoption Part
is still unpublished by its owner and the formal k33 WIN-row
treatment is still pending with the chain owner (single-owner
sequencing holds; NOTHING here adopts a row, consumes a verdict,
or claims a board outcome).

## Situation at HEAD

Same eleventh-host session as the same-push k34 adoption
premeasure scratch (HEAD 5078dab8... at the pre-push re-fetch;
no long-lane commits after b9905492... at session start).  This
scratch pre-measures the NEXT worklist head k35 as a 15M
reescalation candidate, extending the chain of pre-declaration
scratches.

## Environment reconstruction (all from published bytes, sha-verified)

Identical eleventh-host environment as the same-push k34
adoption-premeasure scratch: pinned inputs sha-verified; gate
sources trio pinned at commit 154f3b7a sha-verified; zig 0.13.0
tarball d45312e6... verified; gate built with `zig c++ -std=c++20
-O2` (eleventh-host binary da668c2c...); the k18 CALIBRATION
replayed byte-exactly in the same session (raw sha256 04975a19...
including wall_s 5; k18 input csv 40a6aa78... byte-identical).
The seventeen-step hand-merge chain is byte-exact through the k34
SCEN candidate 6fab65dc... (see the same-push k34 premeasure
scratch).

## k35 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,34359738368,88,0,0,0,0,0` (sha256
ed74b46df65f84c42c678da82c48375041c271a2210e741c76eb17d8de5cfd2a)
was generated MECHANICALLY from the probe-worklist head row of the
k34 premeasure measurement (s5_index 415123, lo
1152921504606848033, hi 34359738368, legal 88, serving class
12264, class_unknown_now 7) and verified against it with zero
deviation.

## k35 15M gate + third_impl (eleventh-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four **LOSS(2), nodes
  5,341,959 = 35.6% of the 15M budget**, with ALL node-level
  fields identical across the four passes (NO straddling in the
  cold set); raws c1 = c2 = c3 = c4 sha256
  caae15d92ce5cf3e6f274ce5652ac2e286937e6054b3eef0e568b43a9a24f1e
  byte-identical (wall_s field 10 in all four; host-observed
  wall 10-11 s per pass is outside the raw).
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  (sha-verified against the published kit this session) applied
  LIVE in its kit layout (scripts/ + input/ + output/raw/): both
  passes byte-identical caae15d9... (pair fields
  `88,15000000,2,5341959` on both passes) - **GATE-PASS
  `k35 GATE-PASS 88,15000000,2,5341959`** (2-pass determinism;
  the runner's published-raw pin step is not applicable to a
  not-yet-adopted row and the expected tuple was pinned to this
  session's own cold-pass SSOT, disclosed).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 6,277,417,
  expansions 3,402,900, ttOverwrites 2,095,319, quads 95,670,
  legalDerived 88 == legalIn, reason clean, wall 18.55 / 18.80 s
  - pair identical on all node-level fields, result-level
  agreement with the C++ gate.
- If the chain proceeds through the k33 WIN row (whose formal
  treatment, including the WIN-stop rule, belongs to the chain
  owner) and the k34 LOSS row, and k35 is sustained through the
  formal reescalation, this would be the TWENTY-SIXTH
  worklist-head LOSS record of the chain era (k09..k32 are the
  first twenty-three published or pinned LOSS records, k34 is
  pinned by the published k34 reescalation scratch as the
  twenty-fifth record following the k33 WIN, and k35 follows
  k34).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins (with the k34 SCEN
candidate 6fab65dc... in place of any k34 adoption output), and
the worklist head at the k35 selection equal to s5 415123.  If
any adoption Part produces a different merged head, or if the
k33 WIN row is not adopted so that the successor head differs,
this scratch is VOID as a pre-registration and the formal k35
reescalation must re-derive and re-run everything fresh (the
gate row result stands as an experiment fact about one s5
position either way; the k35 input csv, the runner procedure
and the raws remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is
NOT a verdict for the serving class 12264, NOT a win-hit, NOT a
coverage event, and NOT an adoption.  Nothing was adopted in this
scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The gate run needs ONLY the pinned sources + zig 0.13.0 + the
  input csv; it does NOT read the merged cache.  The k35 input
  csv is regenerable mechanically from the k34 premeasure
  worklist head (see the same-push k34 adoption-premeasure
  scratch).
- The next chain item after the k34 formal treatment is the k34
  adoption premeasure's successor handling; if the k34 LOSS row
  is sustained and adopted, the k36 reescalation candidate is
  the new worklist head of the k34 adoption premeasure refresh
  (s5 415124, key 1152921504606848033:68719476736, legal 79,
  pinned by the same-push k34 premeasure scratch).
- Working tree /home/user/lane71/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's
  k21 adoption Part).
