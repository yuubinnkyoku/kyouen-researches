# caps-m4row-entrans-20270102 (2027-01-02, 0330z fast lane)

Row-wise transition-point anatomy of ALL EIGHT published E_N en-scan
failure tables (k = 28..35; T28..T34-EXACT plus the just-published
T35-EXACT / K8493). Every literal in the kit is machine-extracted from
the published kit output jsons (no hand-typed tables); the recompute gate
additionally rebuilds all eight tables from the published kit modules'
own g4 certificate construction and re-reads the published output jsons
from the repo, so the embedded tables carry triple provenance: published
json == embedded literal == independent recompute.

## The anatomy (finite observations, machine-checked, k = 28..35)

For each published table (window N = 55..NEXP, k=29 one further):

1. **Suffix law.** At every N the failing rows are a contiguous suffix
   {f(N)..k-1}; the set is empty exactly at N >= NEXP = a0(k)-k.
2. **Count law (N-independence).** A failing row i carries exactly
   k+2-i negative Newton entries, the same number at every N where it
   fails - the failure set shrinks with N but per-row counts never
   change (except the anomalies of point 4). This is the row-side face
   of the K8490/K8491/K8492 threshold model.
3. **Exit law.** Row i exits (passes for good) at exit(i) = its last
   failing N + 1; exits are strictly increasing in i, consecutive gaps
   are in {1,2}, the first exit is 55 + start-gap, and the last exit is
   exactly NEXP. No row ever re-enters after exiting.
4. **Dipping-exit anomaly law.** Exactly 9 anomalous entries across the
   eight tables - k=28: {(60,24):2, (61,25):3}; k=31: {(69,26):4};
   k=33: {(56,15):7, (58,16):17, (60,17):7}; k=35: {(57,14):17,
   (74,23):5, (83,30):3}; k=29/30/32/34: none. Every anomaly sits at
   N = exit(r)-1, i.e. it is a partial recovery on the row's LAST
   failing N (count drops below k+2-r instead of the row passing
   cleanly). The k=28 pair is the "bundle split" published by K8492;
   the k=31 single anomaly is the {26:4} pinned by the a897218c xcheck;
   the three k=35 anomalies are NEW (first census).
5. **Stall <-> missing-exit bijection.** A (count-identical or
   count-deviant) stall at (N, N+1) happens exactly when no row exits
   at N+1. Identical stalls (same rows AND same counts) per k:
   0, 2, 4, 4, 7, 5, 10, 9 - the first seven reproduce the K8492
   published stall series exactly (k=29's "+1" is the trivial
   empty-empty pair (67,68) beyond NEXP, excluded here); k=35's 9 is
   the new forward value. Deviant stalls (same rows, differing counts)
   per k: 1, 0, 0, 1, 0, 3, 0, 3 - each deviant stall is exactly a
   missing exit whose N+1 carries an anomaly; an anomaly coinciding
   with another row's exit (k=28's (61,25)) is masked and creates no
   deviant stall.
6. **k=35 law breaks (NEW, finite).** (a) The band-start law
   f(55) = 48-k (K8492, confirmed here for k=28..34) BREAKS at k=35:
   f(55) = 14 != 13 - the top count grows by +1 instead of +2 for the
   first time. (b) The start gap (first exit - 55) leaves {1,2} for the
   first time: gap 3 at k=35, producing the first ever ADJACENT stall
   pair - (55,56) identical and (56,57) deviant, three consecutive N
   with the same row set.

Totals: 119 rows, 177 window N, 1614 bad entries, 41 identical + 8
deviant stalls, 9 anomalies.

## Gates (fail-closed, exit 1; ALL PASS ~4.5s, byte-identical rerun)

- **G1** literal integrity: window contiguity, empty-set law, suffix
  law, f(55) pins, band-start law (48-k for k<=34, the k=35 break).
- **G2** count law + anomaly census: every entry is k+2-r or a pinned
  anomaly; census counts pinned per k; anomaly counts are proper dips.
- **G3** exit law: per-row contiguity, strict increase, gaps in {1,2},
  first/last exit pins, every anomaly at exit(r)-1.
- **G4** stall census + bijection + mechanism (deviant stall iff
  anomaly at N+1 and no exit at N+1) + K8492 series cross-check.
- **G5** recompute: imports the eight published kit modules
  (verify_t{28..35}exact.py, git blob SHA pinned per module and
  re-verified at run time), machine-reads each g4 parameter block
  (apts/spts/base/eval points/window) with cross-checks against the
  module constants, rebuilds famP/famS with the module's own
  coefficient families, recomputes all eight failure tables, and
  requires 0 mismatches vs the embedded literals; also re-extracts
  the tables from the repo's published output jsons (provenance).
  This is a third independent reproduction of the tables (after the
  kits' own runs and the K8490/K8491/K8492 threshold model), here via
  the kits' native certificate construction.
- **G6** tamper battery: 10 single-entry mutations of the embedded
  tables (count change, anomaly removal/creation, row drop/add,
  early empty, stall break), each detected by the structure gates
  (10/10 in the recorded run).

Run (from a repo checkout at this commit):

```
python3 research/experiments/caps-m4row-entrans-20270102/scripts/verify_entrans.py .
```

The recorded run used a repo-mirroring layout of the eight published
kit scripts + output jsons fetched from main (byte-identical, blob
SHAs re-verified inside the run); any checkout containing the same
blobs reproduces the output byte-identically.

## Relations

- K8490/K8491/K8492 (threshold model): non-contradictory and
  complementary - their j=0 rule and bundle-split mechanism live in
  the threshold space; this kit is the row-side consequence anatomy.
  The identical-stall series for k=28..34 is reproduced from
  independent data (0 mismatches).
- K8493 (T35-EXACT): its en_scan_base121 table extends the anatomy;
  its README's solo/pair alternation remark corresponds to the tail
  of the k=35 exit sequence (exit(34)=88=NEXP solo, preceded by the
  (82,83) deviant stall).
- Verifies (third-party, kit-native recompute): the en_scan tables of
  K8483 (t28), K8484 (t29), K8485 (t30), K8486 (t31), K8487 (t32),
  K8488 (t33), K8489 (t34), K8493 (t35).

## Limitations

- Finite computation over the eight published tables (k=28..35);
  every statement above is a finite observation, NOT a universal
  claim about other k. The two k=35 law breaks show the k=28..34
  regularities are already unstable at the next k.
- T25..27 kits publish no en_scan table (their outputs predate the
  scan), so nothing below k=28 is verifiable this way.
- check.py/build.py not run (PC unreachable at publication time);
  generated-region regeneration deferred to consolidation.

## Contents

- `scripts/verify_entrans.py` - self-contained fail-closed verifier
  (structure gates run standalone with `--no-g5`).
- `output/entrans_verification.json` - recorded run (status ALL PASS,
  full anatomy dump: exits, gaps, stalls, anomalies, recompute params).
- `MANIFEST.sha256` - sha256 of README, script, output.
