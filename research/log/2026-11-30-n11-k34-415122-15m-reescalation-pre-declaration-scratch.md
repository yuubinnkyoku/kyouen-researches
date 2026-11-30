# n11 k34 415122 15M reescalation PRE-DECLARATION SCRATCH (2026-11-30)

Tenth-host pre-declaration scratch for the k34 415122 15M
reescalation (the worklist head that the k33 415121 15M adoption
premeasure pre-declaration scratch published in the same push
selects as its successor), prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds;
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome).

## Situation at HEAD

Same tenth-host session as the same-push k33 reescalation and
k33 adoption-premeasure scratches (HEAD ee608cad at the pre-push
re-fetch; the k21 415109 15M adoption Part still NOT published).
This scratch pre-measures the NEXT worklist head k34 as a 15M
reescalation candidate, extending the chain of pre-declaration
scratches.

## Environment reconstruction (all from published bytes, sha-verified)

Identical tenth-host environment as the same-push k33 reescalation
scratch: gate sources trio pinned at commit 154f3b7a sha-verified,
zig 0.13.0 tarball d45312e6... verified, gate built with
`zig c++ -std=c++20 -O2` (tenth-host binary 50d612e2...), the k18
CALIBRATION replayed byte-exactly in the same session (raw sha256
04975a19... including wall_s 5; k18 input csv 40a6aa78...
byte-identical).

## k34 input row (machine-typed, mechanically verified)

The scratch input csv
`target,0,5,1152921504606848033,131072,90,0,0,0,0,0` (sha256
42d4ecb7bcf5345689b7626334d42796c1943de6a5139fb01a0807ae5e829e13)
was generated MECHANICALLY from the probe-worklist head row of the
k33 premeasure measurement (s5_index 415122, lo
1152921504606848033, hi 131072, legal 90, serving class 12264,
class_unknown_now 8) and verified against it with zero deviation.

## k34 15M gate + third_impl (tenth-host measurement)

- C++ gate 4 cold passes (fresh cold process per pass,
  `--n=11 --memo=22 --only=5 --exact-order=count`,
  `--exact-replay-budget=15000000`): all four **LOSS(2), nodes
  3,983,670 = 26.6% of the 15M budget**, wall_s 8/8/8/8 with ALL
  node-level fields identical across the four passes (NO
  straddling in the cold set); raws c1 = c2 = c3 = c4 sha256
  f0599c5bb9397c060a7c98048a453aea29daf3459e82f5a8157845d5622b1575
  byte-identical.
- The published k22 reescalation kit gate_runner.sh 2f69483d...
  applied LIVE in its kit layout: **GATE-PASS
  `k34 GATE-PASS 90,15000000,2,3983670`** (pair fields
  `90,15000000,2,3983670` on both passes, 2-pass determinism;
  the expected tuple was pinned to this session's own cold-pass
  SSOT because no published raw exists for a not-yet-adopted
  row, disclosed).  The runner pair raws straddle on the wall_s
  bookkeeping field ONLY (p1 raw f0599c5b... wall_s 8, p2 raw
  d5779c3c... wall_s 7; every node-level field identical; the
  k16 precedent, disclosed).
- third_impl.js (published canonical second implementation,
  08ea958f... sha-verified) fresh pair: LOSS(2), nodes 4,610,562,
  expansions 2,573,404, ttOverwrites 633,180, quads 95,670,
  legalDerived 90 == legalIn, reason clean, wall 14.47 / 14.74 s
  - pair identical on all node-level fields, result-level
  agreement with the C++ gate.
- If the chain proceeds through the k33 WIN row (whose formal
  treatment, including the WIN-stop rule, belongs to the chain
  owner) and k34 is sustained through the formal reescalation,
  this would be the TWENTY-FIFTH worklist-head LOSS record of
  the chain era (k09..k32 are the first twenty-three published
  or pinned LOSS records and k34 follows the k33 WIN).

## VOID clause

The gate replay row is self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21..k32 adoption merged heads will be
byte-identical to the published SCEN pins (with the k33 SCEN
candidate 18ae9db2... in place of any k33 adoption output, or the
k33 adoption output byte-identical to it), and the worklist head
at the k34 selection equal to s5 415122.  If any adoption Part
produces a different merged head, or if the k33 WIN row is not
adopted so that the successor head differs, this scratch is VOID
as a pre-registration and the formal k34 reescalation must
re-derive and re-run everything fresh (the gate row result stands
as an experiment fact about one s5 position either way; the k34
input csv, the runner procedure and the raws remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT
a verdict for the serving class 12264, NOT a win-hit, NOT a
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
  input csv; it does NOT read the merged cache.  The k34 input
  csv is regenerable mechanically from the k33 premeasure
  worklist head (see the same-push k33 adoption-premeasure
  scratch).
- The next chain item after the k33 formal treatment is the k34
  adoption premeasure (SCEN = the k33 SCEN 18ae9db2... + the k34
  LOSS row `s5verdict,1152921504606848033,131072,5,2,3983670`).
- Working tree /home/user/lane70/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log (gate sources 154f3b7a trio, zig d45312e6, the k22 kit
  gate_runner.sh 2f69483d, third_impl.js 08ea958f).
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's
  k21 adoption Part).
