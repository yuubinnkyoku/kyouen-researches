# caps-m4row-exitgap-general (2027-01-02, 0945z fast lane, 3rd kit)

GENERAL exit-gap polynomial identity for the caps m4 threshold
program: the j-specific gap polynomials `Q_j` of K8527 are closed
off for ALL `j >= 3`, and a UNIVERSAL finite-completion bound
`C(j)` is proved for adjacent-exit gap tables.  Pure algebra about
the pattern-defined `D_j` (same standing as K8524's general Delta
identity); the exit corollary is conditional on the family law
closed forms + no-tie.

Status: ALL PASS, 6,105 machine checks (report in
`output/exitgap_general_report.json`; stdout byte-identical across
two consecutive runs, ~0.1 s; external tamper test: a one-digit
mutation of the frozen last-gap-possible j=7 value drives the kit
to FAIL, rc=1).  Provenance: blob-SHA-pinned published T35-EXACT
engine (P0, blob `3f36104fef5db16957c966242804072d8c0546fe`,
published output ALL PASS).

## Setup

As in K8527: `D_j(k) = c_j k^{j-1} + e_j S_{j-2}(k)`, `S_m(k) =
k^m + ... + k + 1`, `c_j = j+2` (odd) / `(j+2)/2` (even), `e_j =
2` (odd) / `1` (even), `c_1 = 1, e_1 = 0`;
`Delta_j = c_{j-1}(k-j+1) D_j - c_j k(k-j) D_{j-1}` (K8524,
hand-proved for all `j >= 3`); and the gap condition

```
delta_j >= 1  <=>  Q_j(k) := (k-1) Delta_j - c_j k (k-j) D_{j-1}(k) >= 0
```

(the exact rational identity `R_{j-1}/R_j = 1 + Delta_j/(k c_j
(k-j) D_{j-1})` of K8527-G1 is definitional and holds for every j
given the closed forms).

## F1 (general Q_j identity — hand proof, all j >= 3)

**Theorem.**  For every `j >= 3`:

```
Q_j(k) = -k^j + [j(j-1)(j+1)/2] k^{j-1} + (j-1)(j+2) (k^{j-1}+...+k^3)
         + j(j+2) k^2 - (j+1) k + (j^2 - 1)
```

(the middle sum runs over `k^3, ..., k^{j-1}` INCLUSIVE; it is
empty at j = 3, and at j = 4 it is the single term `k^3 = k^{j-1}`
which merges with the second summand).

*Proof.*  First collapse the definition: substituting
`Delta_j`,

```
Q_j = (k-1) c_{j-1}(k-j+1) D_j - c_j k(k-j) D_{j-1} [(k-1) + 1]
    = (k-1) c_{j-1}(k-j+1) D_j - c_j k^2 (k-j) D_{j-1}.
```

Now insert the family forms `D_j = c_j k^{j-1} + e_j S_{j-2}`,
`D_{j-1} = c_{j-1} k^{j-2} + e_{j-1} S_{j-3}`:

- Piece A (the `c c` parts):
  `c_{j-1} c_j k^{j-1} [(k-1)(k-j+1) - k(k-j)]`
  and `(k-1)(k-j+1) = k^2 - jk + (j-1)` while `k(k-j) = k^2 - jk`,
  so the bracket is `j-1`:
  `A = [(j+1)(j+2)/2] (j-1) k^{j-1}`.
- Piece B (the `c_{j-1} e_j` part): `(j+1) (k-1)(k-j+1) S_{j-2}`.
  Multiply the published K8524 expansion
  `(k-j+1) S_{j-2} = k^{j-1} + (2-j)(k^{j-2}+...+k) - (j-1)` by
  `(k-1)`, using `kT - T = k^{j-1} - k` for `T = k^{j-2}+...+k`:
  `(k-1)(k-j+1) S_{j-2} = k^j - (j-1) k^{j-1} - k + (j-1)`.
- Piece C (the `c_j e_{j-1}` part): `-(j+2) k^2 (k-j) S_{j-3}`.
  Multiply the published K8524 expansion
  `k(k-j) S_{j-3} = k^{j-1} - (j-1)(k^{j-2}+...+k^2) - jk` by `k`:
  `k^2 (k-j) S_{j-3} = k^j - (j-1)(k^{j-1}+...+k^3) - j k^2`.

Collecting (parity identities `c_{j-1}e_j = j+1`,
`c_j e_{j-1} = j+2`, `c_{j-1}c_j = (j+1)(j+2)/2`):

- `k^j`: `(j+1) - (j+2) = -1`;
- `k^{j-1}`: `[(j+1)(j+2)/2](j-1) - (j+1)(j-1) + (j+2)(j-1)
  = (j-1)(j+1) j/2`;
- `k^i, 3 <= i <= j-2`: `+(j+2)(j-1)` each — together with the
  `k^{j-1}` contribution of piece C this is the displayed
  `(j-1)(j+2)(k^{j-1}+...+k^3)`;
- `k^2`: `j(j+2)`;  `k^1`: `-(j+1)`;  `k^0`: `(j+1)(j-1) = j^2-1`.

QED.  The j = 3..6 instances are exactly the K8527 frozen forms
(`Q_3 = -k^3+27k^2-4k+8`, etc.); `Q_10 = -k^10 + 603k^9 +
108(k^8+...+k^3) + 120k^2 - 11k + 99`.  Machine echo: exact
polynomial identity `definition == collapsed == family form` for
`j = 3..40`, pattern constants vs the published table.

## F2 (universal threshold — hand proof, all j >= 3)

**Theorem.**  `Q_j(k) < 0` for all `k >= C(j) :=
(3 j^3 - 7 j + 10)/2` (an integer for every j).

*Proof.*  Cap every term of F1 by its `k^{j-1}` ceiling (k >= 1):
the middle sum has `j-3` terms each `<= k^{j-1}`;
`j(j+2)k^2 <= j(j+2) k^{j-1}` (j >= 3); `j^2-1 <= (j^2-1)k^{j-1}`;
`-(j+1)k <= 0`.  So

```
Q_j(k) <= k^{j-1} [ -k + j(j-1)(j+1)/2 + (j-1)(j+2)(j-3)
                     + j(j+2) + (j^2-1) ] - (j+1) k
       = k^{j-1} [C(j) - k] - (j+1) k
```

(the bracket collects to `(3j^3-7j+10)/2`: `(j^3-j)/2 +
(j^3-2j^2-5j+6) + (j^2+2j) + (j^2-1)`).  For `k >= C(j)` the
first factor is `<= 0` and `-(j+1)k < 0`.  QED.

Machine echo: `C(j)` integrality and negativity on
`[C(j), C(j)+100]` for `j = 3..40` (the hand proof covers the
whole tail).  Data (scan 9..5000, all far below C(j)): last
gap-possible k = 26, 48, 88, 145 (j = 3..6, = K8527), 222 (j=7),
322 (j=8), 448, 603, 790, 1012 (j = 9..12).

## F3 (Q2 reduction — hand proof, all j >= 3)

**Theorem.**  `Q2_j = (k-1)^2 Delta_j - (2k-1) k c_j (k-j)
D_{j-1}` (the double-gap condition of K8527) reduces EXACTLY to

```
Q2_j = (k-1) Q_j - k^2 c_j (k-j) D_{j-1}
```

with `deg Q2_j = j+1` and leading coefficient `-(j^2+3j+4)/2`.

*Proof.*  `(k-1) Q_j = (k-1)^2 Delta_j - (k-1) c_j k(k-j)
D_{j-1}` by the definition of `Q_j`; subtracting
`k^2 c_j (k-j) D_{j-1}` gives `(k-1)^2 Delta_j - c_j k(k-j)
D_{j-1} [(k-1) + k] = Q2_j` since `(k-1)+k = 2k-1`.  The leading
coefficient follows from F1 plus the leading terms of
`k^2 c_j (k-j) D_{j-1}` (`= [(j+1)(j+2)/2] k^{j+1} + ...`):
`-1 - (j+1)(j+2)/2 = -(j^2+3j+4)/2`.  QED.

Corollary: `Q2_j < 0` for `k >= C(j)` (both pieces negative:
`(k-1)Q_j < 0` by F2, and `k > j`).  Machine echo: exact identity
`j = 3..40`, lead coefficient, negativity on `[C(j), C(j)+50]`;
j = 3..6 instances = the K8527 frozen Q2 forms.  Data: last
`Q2 >= 0` at None (j = 3..5), 10, 12, 14, 16, 18, 20, 22
(j = 6..12; scan 9..5000).

## Corollary (conditional): universal gap-table completion

GIVEN the family law closed forms for the row pair (j-1, j) and
the no-tie lemma (K8521), the K8527 class law applies, gaps force
`delta_j >= 1` i.e. `Q_j >= 0`, and double gaps force
`Q2_j >= 0`.  By F2/F3 both are impossible for `k >= C(j)`.
So for EVERY `j >= 3` the adjacent-exit gap table is FINITELY
COMPLETE: a census up to `k = C(j) - 1` completes it for all k.
Census completion bounds: j = 7: 494, j = 8: 744 (the 1000z
lane's current exit-law territory — recorded for them as an
application target, not executed here).

## Claim decomposition

- Machine-verified (fail-closed, blob-pinned engine provenance):
  the general Q_j identity (definition == collapsed == family,
  j = 3..40), pattern constants vs the published table, the
  j = 3..6 instances vs the K8527 frozen forms, the explicit
  Q_10, C(j) integrality + negativity echoes (j = 3..40), the
  last-gap-possible data table (j = 3..12, scan 9..5000), the Q2
  reduction identity + lead coefficient + negativity echoes +
  data (j = 3..12), tamper 6/6, external tamper 1/1.
- Hand-proved (this README): F1 (general Q_j closed form), F2
  (universal threshold C(j)), F3 (Q2 reduction) — all
  unconditional polynomial theorems about the pattern-defined
  D_j.
- NOT claimed: the family law closed forms themselves (the
  corollary is conditional on them; j = 10 verified by K8523,
  j = 11 staked by the 1000z lane); the class law beyond its
  machine-echoed frame (j = 3..6, k = 9..200) — its proof is
  general but its premises are per-j; j = 7/8 exit censuses
  (the 1000z lane's territory); whether the last-gap-possible
  values follow a closed pattern (data only); any claim about
  11x11 (status UNKNOWN); verdicts not consumed; check.py /
  build.py not run (PC unreachable this session).

## Files

- `scripts/exitgap_general.py` - the verifier (P0 + G1..G4).
- `output/exitgap_general_report.json` - PASS report, 6,105
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
