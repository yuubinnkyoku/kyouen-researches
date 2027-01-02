# 2027-01-02 0845z: caps m4 threshold k46-48 xcheck (0845z long-term lane)

Third-party independent xcheck of K8510 (provisional number; the
published kit caps-m4row-enscan-threshold-k46-48-20270102, 0745z fast
lane, commit 891f124a): the k=46/47/48 en_scan tables and the first
live test of the K8500..K8508 row k-1..k-4 closed-form theorem
predictions beyond k <= 45. Kit:
research/experiments/caps-m4row-enscan-threshold-k46-48-xcheck-20270102/

## What was done

Independent-engine policy (sibling xcheck convention of the 0610z
lane's k38/k39 xchecks): kit script rerun for byte-identity and
imported only for object comparison; all recomputed objects go
through structurally different code (integer-range-product NumL,
Lagrange-interpolated Q, binomial-substitution R coefficients,
independent THRESH-FLIP a0 scan).

- X1: kit MANIFEST sha256 8/8 verified; T35 engine git blob SHA pin
  3f36104f... verified; published report literals machine-read
  (status/checks/a0/NEXP/canonical base/first-pass flags).
- X2: all five modes (val39, k46, k47, k48, bases46) rerun
  fresh-cold, stdout byte-identical to the five published report
  JSONs; 35,593 kit checks re-executed, all gates PASS (this
  includes every K8500..K8508 prediction verification and the G6
  lemma for the k=46/47/48 objects).
- X3: a0(46)=175, a0(47)=180, a0(48)=184 independently re-derived
  (power comparison, minimality windows require()-checked).
- X4: 36 builder pairs (R_k and R_{k-1}' s-coefficients at 6
  a-values per k, k=46/47/48, family-grid endpoints plus
  a0-neighborhood points outside the grid) rebuilt via the
  independent route, all entry-by-entry exact vs the kit builders;
  integrality require()-checked.
- X5: tamper 3/3 fail-closed (tampered k46 report detected by
  sha256; tampered T35 engine fails the P0 blob pin; tampered k39
  reference table fails val39 with a table mismatch); originals
  re-verified byte-identical.
- Whole-xcheck rerun byte-identical.

Result: ALL PASS, 3625 xcheck checks, wall ~65s single core.

## Notes

- gaps_exact_report.json (6th kit output) is MANIFEST-verified but
  not rerun: the kit README documents it as a helper-module artifact
  of the same engine, not one of the five scan modes.
- The kit's K number is provisional (fast lane numbering); this
  xcheck references the kit by directory name and commit, not by K
  number.
- 11x11 empty board UNKNOWN. Verdicts not consumed; WIN/LOSS
  adjudication is the chain owner's exclusive right. check.py /
  build.py not run (PC unreachable, scheduled task; no knowledge or
  research structure changed beyond new experiment + log files).
