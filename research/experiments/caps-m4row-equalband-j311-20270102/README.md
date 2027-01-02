# caps-m4row-equalband-j311 (2027-01-02, 1300z fast lane)

Equal-band / one-step structure of the caps m4 adjacent-exit dictionary:
the **exit-delta asymptotics theorem** (hand proof, general j >= 3 under
the family law) and the **exact census extension** of the published
class-law censuses to k = 4000 for j = 3..11, with the **equal-band map**
(extended equal tables, consecutive-equal runs, densities, and the
exact delta-vs-rho sign at every scan point).

Stake: commit 442f6ae7 (13:08:06Z), claim on the 1000z candidate list
item 1 ("equal-band/one-step structure, {A} vs {delta}"), flagged
untouched by the 1000z collision record ba87669 and untouched by the
0945z / 1115z / long-term lanes.

## Status vocabulary (per repo convention)

- **proved** = hand proof for all j >= 3 under the family-law closed
  forms (the same caveat class as K8524 component 2: the closed forms
  are machine-verified per-row by the published kits; the c/e pattern
  itself is verified j <= 14, preregistered j = 15).
- **computed** = exact integer / rational machine verification over an
  explicitly listed finite domain (no float decisions anywhere in the
  census: every comparison is big-integer exact; floats appear only in
  the two explicitly-labelled echo gates G3(f) and the margin audit).
- **heuristic** = the ln-window density prediction, recorded as such.

## Setup and notation

For row k-j of the caps m4 threshold dictionary (published framework,
K8500/K8519 lineage):

- D_j(k) = c_j k^{j-1} + e_j S_{j-2}(k), S_m(k) = k^m + ... + k + 1,
  with the recorded parity pattern (odd j >= 3: c_j = j+2, e_j = 2;
  even j: c_j = (j+2)/2, e_j = 1; c_1 = 1, e_1 = 0).
- t_{k-j,j} = c_j (k-j) (k-1)^{k-1} / (k^{k-j+1} D_j(k)) (family law;
  machine-verified j <= 14 by the published row kits at 3 bases per k).
- R_j(k) := c_j (k-j) (k-1)^{k-1} / (k^{k-j} D_j(k)) and
  A_j(k) := ln R_j(k) / L(k), L(k) := ln(k/(k-1)).
  The exit is N_j*(k) = min{N >= 1 : N > A_j(k)} = floor(A_j)+1
  (no-tie; ties are separately excluded by the published no-tie gates
  and by this kit's per-point no-tie flag).
- Exit delta: delta_j(k) := A_{j-1}(k) - A_j(k)
  = ln(R_{j-1}/R_j)/L(k).
- Exit class law (published K8527/K8531):
  N_{j-1}* - N_j* = floor(delta_j) + 1 - [{A_{j-1}} > {delta_j}],
  where {x} is the fractional part; hence on the delta < 1 band
  (post-gap), **equal (diff 0) <=> {A_{j-1}} > delta_j**.
- N_j := c_j c_{j-1} = (j+1)(j+2)/2 (parity identity, K8524).

## Theorem A (proved): the exit-delta limit

For every j >= 3, on the domain where the family closed forms for
rows j-1 and j hold,

  delta_j(k) ---> rho_j := 1 - 1/N_j = 1 - 2/((j+1)(j+2))   (k -> inf).

Proof. From the closed forms,

  R_{j-1}/R_j = c_{j-1}(k-j+1) D_j / (c_j (k-j) k D_{j-1})
              = 1 + x(k),  x(k) = Delta_j(k) / (k c_j (k-j) D_{j-1}),

where Delta_j = c_{j-1}(k-j+1) D_j - c_j k (k-j) D_{j-1} is exactly
the K8524 staircase polynomial

  Delta_j(k) = (N_j - 1) k^{j-1} + 2j (k^{j-2} + ... + k^2)
               + (3j+2) k - (j^2 - 1)        (j >= 4; j = 3:
               9k^2 + 11k - 8, the U-sum being empty).

Both sides are polynomials, so x(k) is a rational function with

  x(k) = [(N-1) k^{j-1} (1 + O(1/k))] / [N k^j (1 + O(1/k))]
       = ((N-1)/N)(1/k) (1 + O(1/k)).

Also ln(1+x) = x + O(x^2) = x + O(k^-2) and L(k) = (1/k)(1 + O(1/k)).
Hence delta_j = ln(1+x)/L = [(N-1)/N + O(1/k)] / (1 + O(1/k))
-> (N-1)/N. ∎

## Theorem B (proved): first-order coefficient

On the same domain, for j >= 4 (j = 3 variant below),

  delta_j(k) = rho_j + beta_j/k + O(k^-2),
  beta_j = (j-1) - 1/(2 N_j) + (2j+3)/(2 N_j^2) > 0.

Proof. Write x(k) = x_1/k + x_2/k^2 + O(k^-3) from the top two
polynomial coefficients on each side (all explicit):

  - Delta_j: a_0 = N-1 (k^{j-1}), a_1 = 2j (k^{j-2}).
  - den = k c_j (k-j) D_{j-1} = c_j c_{j-1} k^{j-1}(k-j)
    + c_j e_{j-1} k(k-j) S_{j-3}:
    b_0 = N (k^j), and using the K8524 S-expansion
    k(k-j) S_{j-3} = k^{j-1} - (j-1)(k^{j-2}+...+k^2) - jk
    together with c_j e_{j-1} = j+2:
    b_1 = -N j + (j+2)  (k^{j-1}).

  x_1 = a_0/b_0 = (N-1)/N = rho_j,
  x_2 = (a_1 b_0 - a_0 b_1)/b_0^2
      = [2jN + (N-1)(Nj - (j+2))]/N^2
      = j + (j+2-2N)/N^2.

Then with ln(1+x) = x - x^2/2 + O(k^-3) and 1/L = k(1 - 1/(2k) +
O(k^-2)):

  delta_j = [x_1 + (x_2 - x_1^2/2)/k + O(k^-2)] (1 - 1/(2k) + O(k^-2))
          = x_1 + [x_2 - x_1^2/2 - x_1/2]/k + O(k^-2),

  beta = x_2 - x_1^2/2 - x_1/2
       = j + (j+2-2N)/N^2 - (N-1)^2/(2N^2) - (N-1)/(2N)
       = (j-1) - 1/(2N) + (2j+3)/(2N^2)      (2N^2-common-denominator
       collection: 2jN^2 - 2N^2 - N + 2j + 3 both ways). ∎

j = 3 variant: the U-sum is empty, so a_1 = 3j+2 = 11 (not 2j);
den = 5k(k-3)(2k+1) = 10k^3 - 25k^2 - 15k gives b_0 = 10, b_1 = -25
(the b_1 formula -Nj+(j+2) = -25 still holds); x_2 = 335/100,
x_1 = 9/10, beta_3 = 499/200. ∎

Positivity: for j >= 3, N_j >= 10, so beta_j > (j-1) - 1/20 >= 1.95 > 0.

## Corollary C (proved + computed echo)

delta_j approaches rho_j **from above** (beta_j > 0), so the equal
threshold 1 - delta_j rises to 1/N_j **from below**. Consequently the
equal-band density is < 1/N_j at every finite k, which explains the
equal-count deficits recorded in the published censuses (e.g. j = 7:
3 equal points in the published post-gap window k = 223..494 vs the
naive 1/N_j = 1/36 equidistribution expectation 272/36 = 7.6; the
first-order ln-window correction
272/36 - beta_7 ln(494/223) = 7.56 - 4.77 = 2.8, matching 3).

Machine echo (exact, computed): at ALL 29,465 scan points the exact
sign of delta_j(k) - rho_j was decided by big-integer comparison of
(R_{j-1}/R_j)^{N_j} vs (k/(k-1))^{N_j - 1}: **all +1** (zero
exceptions). This is an exact finite verification of the corollary on
the whole scanned range, not a proof of it; the proof is the beta_j
positivity above (which is unconditional in k, given the closed
forms).

## What the machine gates verify (all exact unless labelled echo)

- **P0 provenance**: blob-SHA pins of the published T35-EXACT engine
  (3f36104f...), the K8527 exitclass-law report (7905033a...,
  196,315 checks) and the K8531 exitclass-j711 report (2fa0debb...,
  166,035 checks), plus their PASS status.
- **P1 anchor**: the nine closed forms t_{k-j,j} (j = 3..11)
  re-anchored to the published engine at base k+12 for every
  k = 12..60 (441 row-anchors; j = 3..6 previously anchored in the
  K8527 kit, j = 7..11 in the K8531 kit; here uniform in one gate).
- **G1 identity** (K8524 echo, extended to the j = 3..6 rows):
  R_{j-1}/R_j = 1 + Delta_j/(k c_j (k-j) D_{j-1}) and Delta_j > 0
  exactly, j = 3..11, k = 12..200.
- **G3 asymptotics**: (a) Delta_j == staircase family as a polynomial
  identity, j = 3..11 (independent echo of the K8524 hand proof);
  (b) the three parity identities per j; (c) lead(Delta_j) = N_j - 1;
  (d) beta_j by independent series-coefficient extraction from the
  explicit polynomials == the closed form of Theorem B, and > 0;
  (e) exact delta-vs-rho sign map (all +1, see Corollary C);
  (f) float echo only: |k(delta_hat - rho_j) - beta_j| < 1 for all
  scan points k >= 3000 (max 0.0351).
- **G4 join**: the published census domains re-derived with this
  kit's machinery, byte-for-byte against the pinned published frozen
  tables: j = 3..6, k = 9..200 (K8527 gap/equal tables, trichotomy;
  768 points) and j = 7..11, k = 12..C(j)-1 (K8531
  gap/equal/multigap/sat tables and class counts; 5,677 points), plus
  the exact Q_j < 0 sweep on (last-gap-possible, scan start).
- **G2 census extension** (the main computed result): 29,465 points,
  j = 3..6 k = 201..4000 and j = 7..11 k = C(j)..4000
  (C = 495/745/1067/1470/1963, all > last-gap-possible
  26/48/88/145/222/322/448/603/790, so floor(delta) = 0 and the
  classes are exactly {equal, one-step}):
  - the class-law prediction == the integer exit difference
    N_{j-1}* - N_j* at EVERY point (zero mismatches);
  - per-point exact Q_j < 0, Q2_j < 0 (delta < 1 both routes),
    A > 0 both rows (no saturation), no tie;
  - every part line's cheap exact facts re-verified in the verify
    phase; a deterministic sample (k = 0 mod 97, all equal points,
    boundary points) fully recomputed;
  - frozen aggregate tables (equal tables, stats) re-derived and
    compared.
- **G5 structure** (frozen findings, computed): see below.
- **G6 tamper**: 7/7 fail-closed.

Total: **448,929 checks PASS**; fresh-cold rerun from an empty parts
directory byte-identical (report and parts).

## Equal-band map (computed; frozen tables in the report JSON)

Per j, on the scan range (start..4000):

| j | N_j | rho_j | equal pts | one-step pts | density | 1/N_j | first/last equal | max consec-equal | max one-step run |
|---|-----|-------|-----------|--------------|---------|-------|-------------------|------------------|------------------|
| 3 | 10 | 0.9 | 335 | 3465 | 0.0882 | 0.1000 | 224 / 3998 | 6 (2930-2935, 3028-3033) | 92 |
| 4 | 15 | 14/15 | 248 | 3552 | 0.0653 | 0.0667 | 216 / 3984 | 4 (2936-2939) | 84 |
| 5 | 21 | 20/21 | 157 | 3643 | 0.0413 | 0.0476 | 257 / 3994 | 4 (2940-2943, 3020-3023) | 92 |
| 6 | 28 | 27/28 | 126 | 3674 | 0.0332 | 0.0357 | 226 / 3945 | 2 (2944-2945, 3018-3019, 3067-3068) | 157 |
| 7 | 36 | 35/36 | 86 | 3420 | 0.0245 | 0.0278 | 651 / 3987 | 3 (2946-2948, 3015-3017) | 156 |
| 8 | 45 | 44/45 | 58 | 3198 | 0.0178 | 0.0222 | 782 / 3980 | 0 | 297 |
| 9 | 55 | 54/55 | 53 | 2881 | 0.0181 | 0.0182 | 1125 / 3973 | 2 (2950-2951, 3012-3013) | 401 |
| 10 | 66 | 65/66 | 34 | 2497 | 0.0134 | 0.0152 | 1525 / 3901 | 0 | 356 |
| 11 | 78 | 77/78 | 13 | 2025 | 0.0064 | 0.0128 | 2038 / 3997 | 0 | 455 |

Structure observations (computed; explanations heuristic where noted):

1. **All densities < 1/N_j**, consistent with Corollary C, and
   increasing toward 1/N_j with j... except the approach is not
   monotone in the window (j = 9 density 0.0181 is already within
   0.7% of 1/55).
2. **Consecutive-equal runs**: the longest are 6 consecutive equal
   points (j = 3 at 2930-2935 and 3028-3033; also 5-runs at
   2889-2891+..., 3072-3075). Clusters around k ~ 2900-3100 appear
   in every j = 3..9 row (e.g. j = 5: 2940-2943; j = 7: 2946-2948;
   j = 9: 2950-2951). Heuristic: {A_{j-1}(k)} advances by roughly
   ln k - 1 + (row-dependent corrections) per unit k, i.e. it is an
   orbit of a rotation with slowly varying angle, NOT an i.i.d.
   sequence; near k ~ e^8 ~ 2981 the local increment is close to an
   integer, producing runs. This is a heuristic reading, not a
   theorem.
3. **The ln-window count prediction is a heuristic and can be off
   by ~ +-25%**: integrating the first-order density
   1/N - beta_j/k over the window predicts 372.5 (j = 3, observed
   335), 244.4 (j = 4, obs 248), 169.0 (j = 5, obs 157), 120.8
   (j = 6, obs 126), 84.9 (j = 7, obs 86), 60.6 (j = 8, obs 58),
   42.8 (j = 9, obs 53), 29.3 (j = 10, obs 34), 19.0 (j = 11, obs
   13). The deviations are the O(k^-2) term plus the non-uniformity
   of the fractional-part orbit; the prediction is recorded as a
   heuristic, NOT as a theorem.
4. **Max one-step runs** grow with j (92 to 455), consistent with
   the shrinking equal density.
5. Zero multi-gaps and zero saturations anywhere in the scan
   (exact).

## Not claimed

- Theorem A/B are algebraic consequences of the family closed forms;
  they do not prove the closed forms (those remain machine-verified
  per-row, j <= 14, with the c/e pattern itself unproved beyond the
  verified rows; j = 15 preregistered by the 1115z lane).
- The equal-band density statements beyond "density < 1/N_j on the
  scanned finite range" are not proved; equidistribution-type claims
  about {A_{j-1}(k)} are explicitly NOT made.
- The delta-vs-rho exact sign is verified on the scanned range only;
  the all-k statement is the proved Corollary C.
- 11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
  adjudication is the chain owner's exclusive right.
- check.py / build.py not run (PC unreachable in this session).

## Reproduction

```
python3 scripts/equalband_j311.py <repo_root> --parts-dir parts --chunk I 40   # I = 0..39
python3 scripts/equalband_j311.py <repo_root> --parts-dir parts                 # verify
```

The scan writes parts/part_I.tsv atomically (idempotent; ~4.5 min
single-thread, ~2.5 min on 2 lanes). The verify phase re-checks every
line's cheap exact facts, recomputes the deterministic sample, and
compares the frozen tables; it prints the report JSON on stdout and
"STATUS: PASS (448929 checks)" on stderr. A fresh-cold rerun from an
empty parts directory reproduced the report byte-identically.

Requires the published pinned inputs (K8531 kit layout):
research/experiments/caps-m4row-t35exact-20270102/ (engine + output),
caps-m4row-exitclass-law-20270102/output/exitclass_law_report.json,
caps-m4row-exitclass-j711-20270102/output/exitclass_j711_report.json.
