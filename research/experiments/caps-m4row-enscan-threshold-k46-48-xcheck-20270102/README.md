# caps-m4row-enscan-threshold-k46-48-xcheck (2027-01-02, 0845z long-term lane)

Third-party independent xcheck of the published k=46..48 threshold kit
caps-m4row-enscan-threshold-k46-48-20270102 (K8510 provisional, 0745z
fast lane, commit 891f124a): the first computation of the k=46/47/48
en_scan tables and the first live test of the K8500..K8508 row
k-1/k-2/k-3/k-4 closed-form theorem predictions beyond their k <= 45
grid-verification domain.

Independent engine policy (sibling xcheck convention, same as the
0610z lane's k38/k39 xchecks): the published kit script is rerun for
byte-identity (X2) and imported ONLY for direct object comparison
(X4); every recomputed mathematical object goes through structurally
different code written for this kit - NumL via the from-scratch
integer-range product engine (not NumL_poly), Q_k via Lagrange
interpolation of NumL/W at integer points (not the polynomial
division Q_of), R_k / R_{k-1}' s-coefficients via direct binomial
expansion of the substitution v = (a-(k-1)+s)/(k-1) (not subst_lin),
a0 via an independent THRESH-FLIP power-comparison scan.

## How to run

    python3 scripts/xcheck_k46_48.py <k46_48_kit_dir> <repo_root> <k39_ref_json>

<k46_48_kit_dir> is a local copy of the published kit
(MANIFEST.sha256 must verify against its 8 files).
<repo_root> needs only the published T35-EXACT kit at
research/experiments/caps-m4row-t35exact-20270102/ (script + output
json; the script must hash to git blob SHA
3f36104fef5db16957c966242804072d8c0546fe and the output must be
ALL PASS). <k39_ref_json> is the published K8499 kit output
threshold_k39_report.json
(research/experiments/caps-m4row-enscan-threshold-k39-20270102/output/).
Wall ~65s single-core.

## Result: ALL PASS (3625 xcheck checks, plus 35,593 kit checks re-executed)

- X1 artifacts: MANIFEST sha256 8/8, T35 engine blob pin match,
  published report literals (status PASS; checks 5896/8075/8402/
  8729/4491; a0 175/180/184; NEXP 129/133/136; canonical base
  173/178/182; first-pass-law flags true).
- X2 rerun: all five modes (val39, k46, k47, k48, bases46) rerun
  fresh-cold against the pinned T35 engine, stdout byte-identical to
  the five published report JSONs. This re-executes every fail-closed
  gate of the kit, including the K8500..K8508 prediction verifications
  (row k-1 count 3 / k-2 count 4 / k-3 count 5 / k-4 count 6, exits
  129/133/136, 127/131/135, 126/130/134, 125/129/133, the segment
  dictionaries, the a0-k first-pass law at 13 consecutive k, and the
  G6 row-0 truncation soundness lemma for the k=46/47/48 objects).
- X3 independent a0: a0(46)=175, a0(47)=180, a0(48)=184 re-derived by
  an independent power-comparison scan with require()-checked
  minimality windows.
- X4 independent construction: R_46/R_45', R_47/R_46', R_48/R_47'
  s-coefficient lists rebuilt at 6 a-values per k (family-grid
  endpoints 58..59/103..104 etc. plus a0-neighborhood points outside
  the grid, 36 builder pairs total) via the Lagrange + binomial
  route, integrality require()-checked, all 36 entry-by-entry exact
  vs the kit builders (kit imported for comparison only).
- X5 tamper 3/3 fail-closed: T1 tampered k46 report (a0 175->176)
  detected by the X1 sha256 layer; T2 tampered T35 engine fails the
  kit's P0 blob pin (exit 1); T3 tampered k39 reference table (one
  count +1) fails the val39 mode with a table mismatch (exit 1);
  originals re-verified byte-identical after all tamper runs.
- Rerun of the whole xcheck is byte-identical (checked).

gaps_exact_report.json (the kit's 6th output) is covered by the X1
MANIFEST sha256 verification but is not rerun as a mode: the kit
README documents it as a helper-module artifact of the same engine,
not one of the five scan modes.

## Not claimed

- This xcheck re-executes and independently re-derives the kit's
  finite computations; it does not extend any claim beyond k=48.
- 11x11 empty board UNKNOWN; verdicts not consumed; WIN/LOSS
  adjudication is the chain owner's exclusive right.
- check.py / build.py not run (PC unreachable, scheduled task; no
  knowledge/research structure changed beyond new experiment + log
  files).

## Files

- `scripts/xcheck_k46_48.py` - the independent xcheck engine
  (stdlib only, fail-closed)
- `output/xcheck_k46_48_report.json` - machine report (status ALL
  PASS, 3625 checks)
- `MANIFEST.sha256`
