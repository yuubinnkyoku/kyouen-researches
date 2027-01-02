# caps-m4row-enscan-threshold-k46-48 (2027-01-02, 0745z fast lane)

First-time computation of the k = 46, 47, 48 en_scan tables of the
K8490..K8499 threshold program, BEFORE any T46/T47/T48-EXACT kit
exists, and the FIRST LIVE TEST of the row k-1/k-2/k-3/k-4
closed-form theorem kits (K8500, K8501/K8503, K8505/K8506,
K8507/K8508) beyond their k <= 45 grid-verification domain: every
falsifiable prediction of the three prediction logs (2c8b43ab row
k-2, 41349e2b row k-3, d4416ab4 row k-4) is verified exactly.

All arithmetic is exact (Fraction / integer) against the PUBLISHED
T35-EXACT kit engine, pinned by git blob SHA
3f36104fef5db16957c966242804072d8c0546fe (same provenance chain as
K8497/K8498/K8499).  Every gate is fail-closed.  Reruns are
byte-identical (checked for val39 and k46).

## How to run

    python3 scripts/k46_48_scan.py <repo_root> val39 <k39_ref_json>
    python3 scripts/k46_48_scan.py <repo_root> k46
    python3 scripts/k46_48_scan.py <repo_root> k47
    python3 scripts/k46_48_scan.py <repo_root> k48
    python3 scripts/k46_48_scan.py <repo_root> bases46

<repo_root> needs only the published T35 kit (script + output json)
at research/experiments/caps-m4row-t35exact-20270102/.  val39
additionally needs the published K8999-kit output
threshold_k39_report.json (repo path:
research/experiments/caps-m4row-enscan-threshold-k39-20270102/output/).
gaps_exact_report.json was produced by the same engine via the
importable helper module (exact Fractions for the near-tie gaps).

## Gates and results (all PASS)

  val39 (5896 checks): end-to-end validation of this pipeline
    against TWO published machine artifacts, zero transcription:
    the recomputed k=39 table (base 140, N=55..103, 792 bad
    entries) matches the published K8499 output model_table_39
    EXACTLY on every N and every row, and the recomputed k=35
    table (base 121, N=55..88) matches the published T35-EXACT
    output en_scan_base121 EXACTLY.

  k46 (8075 checks), k47 (8402), k48 (8729): per k, with
    a0 = 175/180/184 (THRESH-FLIP re-derivation with minimality
    window; a0(47), a0(48) FIRST COMPUTATIONS, matching the
    prediction logs), canonical base a0-2 = 173/178/182:

    P0/P1 provenance + a0; C1 construction (integrality, bivariate
    identity, deg_a); A2 model vs direct table ZERO mismatches over
    N=55..NEXP+6; first pass NEXP = a0-k = 129/133/136 (the a0-k
    first-pass law extends to k=36..48, 13 consecutive k);
    persistence: the table is all-clean on N=NEXP..NEXP+6; the
    model/direct Newton sign identity nc_direct = k*(k-1)^N * s is
    spot-verified exactly at 3 (N, i) points per k.

    PREDICTED (all verified, fail-closed):
      row k-1: count exactly 3 on the whole failing range, fails
        exactly on N <= NEXP-1, exits NEXP (K8500);
      row k-2: count exactly 4 throughout, exits 127/131/135
        (K8501/K8503);
      row k-3: count exactly 5 throughout, exits 126/130/134
        (K8505/K8506);
      row k-4: count exactly 6 throughout, exits 125/129/133
        (K8507/K8508) - the K8508 count-6 watch risk (canonical
        base below the open-quartic B4(k) domain) does NOT
        materialize at k=46..48, exactly as predicted;
      segments: k=46 [124]={42:6,43:5,44:4,45:3},
        [125]={45:3,44:4,43:5}, [126]={45:3,44:4},
        [127]=[128]={45:3}, [129]={};  k=47 [128]={43:6,...,46:3},
        [129]={46:3,45:4,44:5}, [130]={46:3,45:4},
        [131]=[132]={46:3}, [133]={};  k=48 [132]={44:6,...,47:3},
        [133]={47:3,46:4,45:5}, [134]={47:3,46:4}, [135]={47:3},
        [136]={}.

    MEASURED (new, recorded in the reports): full anatomy (exits,
    stalls, dips, start gap, terminal run), jmax census (lo, band
    break width, near-tie gaps), G6 row-0 truncation soundness
    (12th/13th/14th consecutive k), ncp laws.  See the session log
    for the headline readings.

  bases46 (4491 checks): k=46 base sweep over 21 bases.  Exit-table
    plateau: bases 155..200 (the k=45 plateau 130..190 re-centers
    upward past a0-2 = 173; the LOW edge moves up from 130 to 155).
    Full-table (count) equality only at 173/175; on the exit
    plateau the count diffs are confined to the dip points
    (N=60,72,84,89), as at k=39..45.  lo-row drift: 30@80, 29@100,
    28@120/140, 27@160..200 (flips at 120 and 160).

## Remark (exit permanence, finite + proof sketch)

At a fixed base with ncP >= 0 (machine-verified at the canonical
bases here), nbad(i, N) is nonincreasing in N: r(k, N) =
k^(N-1)/(k-1)^N is strictly increasing in N and every threshold
indicator {r < t_j} is monotone in r.  The direct-table Newton
coefficients equal k*(k-1)^N times the model s-values (exact
identity, spot-verified), so both readings agree for every N.
Hence the observed first pass is a PERMANENT pass for the
model/direct readings at the canonical base: no row ever re-fails
at N >= NEXP.  This makes the a0-k first-pass law a clean
"fails-below, clean-above" statement from a finite scan.  (This is
base-relative; the universal a >= a0 statements belong to the
T-kits / closed-form theorems.)

## Not claimed

- No universal claim about k >= 49 (anatomy, lo, break width,
  plateau, B1/B3/B4 domains are finite observations).
- The G6 lemma is proved (one integer comparison) only for the
  k=46/47/48 objects.
- 11x11 empty board UNKNOWN; verdicts not consumed.
- check.py / build.py not run (PC unreachable, scheduled task).
