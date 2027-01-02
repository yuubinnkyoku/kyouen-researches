# caps-m4row-gendelta-fullrev-exitcensus (2027-01-02, 0945z fast lane)

Extension kit riding the published row k-6 stage-2 kit (K8520/K8521,
commit dee3cf51).  Three primary deliverables: (1) the GENERAL
staircase-gap identity — hand proof for ALL j >= 3, closing the
limitation that K8519/K8521 explicitly recorded ("general identity
unproven", only j = 2..8 / j = 9 proved), (2) the FULL-REVERSAL
window law j = 3..10 (upgrade of the published top-pair reversal
records to a full-band law, with the j = 2 exception), and (3) the
adjacent-exit trichotomy census for rows k-3..k-6.  Plus a sibling
xcheck of the published row k-6 kit.

NOT claimed here (staked by the 1000z lane at 10:06Z, commit
2754319e): the family law j=10 closed-form verification and the
dominance window j=10.  This lane had independently completed both
BEFORE reading the stake; the concordant values are disclosed in
the log only (concordance witness, b82f045e precedent), not
published as deliverables.

Status: ALL PASS, 55,304 machine checks (report in
`output/gendelta_fullrev_exitcensus_report.json`; stdout
byte-identical across two consecutive runs, ~44 s; external tamper
test: a one-digit mutation of the frozen j=3 gap table drives the
kit to FAIL, rc=1).  Provenance: blob-SHA-pinned published T35-EXACT
engine (P0, blob `3f36104fef5db16957c966242804072d8c0546fe`) and
blob-SHA-pinned published row k-6 kit script (P1, blob
`d1e13b44d5194fcd7cd529310465d4965f7bd159`, re-executed to PASS with
stdout byte-identical to the published report).

## Theorem chain

**P1 (sibling xcheck of K8520/K8521).**  The published row k-6 kit
script re-executes to PASS (186,978 checks) with stdout
byte-identical to the published report — independent
reproducibility of the sibling lane's deliverable on this lane's
fresh local copy.

**F1 (GENERAL staircase-gap identity — hand proof, all j >= 3).**

Let `D_j(k) = c_j k^{j-1} + e_j S_{j-2}(k)` with
`S_m(k) = k^m + ... + k + 1`, `c_j = j+2` (j odd) / `(j+2)/2`
(j even), `e_j = 2` (j odd) / `1` (j even), `c_1 = 1, e_1 = 0`
(the recorded parity pattern, published for j = 1..9).  Define

```
Delta_j(k) = c_{j-1}(k-j+1) D_j(k) - c_j * k(k-j) D_{j-1}(k)
```

(the numerator of `t_{k-j,j} - t_{k-j+1,j-1}` up to a positive
factor).  Then for EVERY j >= 3:

```
Delta_j(k) = [j(j+3)/2] k^{j-1} + 2j (k^{j-2} + ... + k^2)
             + (3j+2) k - (j^2 - 1)          (j = 2: 3k - 1)
```

*Hand proof.*  Expand both products with the family form of
`D_j`:

```
Delta_j = c_{j-1} c_j [ (k-j+1) k^{j-1} - k(k-j) k^{j-2} ]
        + c_{j-1} e_j (k-j+1) S_{j-2}
        - c_j e_{j-1} * k(k-j) S_{j-3}
```

The bracket collapses: `(k-j+1)k^{j-1} - k(k-j)k^{j-2} =
k^{j-2}[(k-j+1)k - k(k-j)] = k^{j-1}`.  For the two S-terms use
the parity identities (all four parity combos of (j-1, j), j >= 3):

```
c_{j-1} c_j = (j+1)(j+2)/2,   c_{j-1} e_j = j+1,   c_j e_{j-1} = j+2
```

(each is immediate from the odd/even definitions; e.g. j odd
gives `c_{j-1}e_j = ((j+1)/2)*2 = j+1`, j even gives
`(j+1)*1 = j+1`).  So

```
Delta_j = [(j+1)(j+2)/2] k^{j-1}
        + (j+1)(k-j+1) S_{j-2} - (j+2) k(k-j) S_{j-3}
```

Now the two S-expansions (both verified by multiplying by k-1;
they hold for all j >= 3):

```
(k-j+1) S_{j-2} = k^{j-1} + (2-j)(k^{j-2} + ... + k) - (j-1)
k(k-j) S_{j-3}  = k^{j-1} - (j-1)(k^{j-2} + ... + k^2) - jk
```

Substituting and collecting (write `T = k^{j-2}+...+k`,
`U = k^{j-2}+...+k^2 = T - k`):

- `k^{j-1}` coefficient: `(j+1)(j+2)/2 + (j+1) - (j+2) =
  (j+1)(j+2)/2 - 1 = j(j+3)/2`;
- `U` coefficient: `(j+1)(2-j) + (j+2)(j-1) = (j+2-j^2) +
  (j^2+j-2) = 2j`;
- the leftover `T`-term contributes `(j+1)(2-j)k`, which merges
  with the `jk(j+2)` piece into `(3j+2)k`;
- constant: `-(j+1)(j-1) = -(j^2-1)`.

This is exactly the staircase-gap family form.  Positivity for
all `k >= 2` is immediate (all displayed coefficients are
positive at j >= 3, k >= 2; for j = 2, `3k-1 > 0`).  QED.

*Machine echo (fail-closed):* the exact polynomial identity
`delta_poly_gen(j) == delta_fam_poly(j)` for `j = 3..40`
(including `Delta_9 = 54k^8+18(k^7+...+k^2)+29k-80` and
`Delta_10 = 65k^9+20(k^8+...+k^2)+32k-99`, matching the published
Delta_9), positivity on `k = 2..200` per j, and the three parity
constants per j.  Given the family law closed forms (base-free,
machine-verified on k <= 60 for j <= 9, j = 10 staked by the
1000z lane), this proves the strict staircase
`t_{k-j,j} < t_{k-j+1,j-1}` for every `j >= 3` — no finite frame
remains in the deepest-rows staircase claim.  This closes the
K8521 limitation "全 j への一般恒等式は未証明".

**F2 (FULL-REVERSAL window law, j = 3..10).**  For every
`j = 3..10`, row k-j is STRICTLY full-band reversed

```
t_0 > t_1 > ... > t_j
```

at EVERY recorded base `B = k+2..200` on the whole slot range
below the dominance window, `k = j+1 .. w_j - 1`:

```
j=3: k=4..5    j=4: 5..8     j=5: 6..11    j=6: 7..13
j=7: 8..16     j=8: 9..18    j=9: 10..20   j=10: 11..22
```

At `k = w_j` the top pair is already non-reversed (the band
heals from the top, matching the B0inc chain-healing picture of
K8520).  `w_3..w_9` are the published dominance window starts
(K8505/K8507/K8518/K8520: 6, 9, 12, 14, 17, 19, 21); for j = 10
the window bottom `{11..22}` and the `k = 23` top-pair boundary
are established by this kit's own recorded-base sweep (the FULL
dominance window j=10 — `t_10 > t_9` for all `k >= 23` on the
frame — is the 1000z lane's staked item and is NOT claimed
here).  This upgrades the published top-pair reversal records
(K8507 D3' j=4 {6,7,8}, K8518 E3 j=5 {9,10,11}, K8520 H2 j=6
{9..13}) to a unified FULL-BAND law, extends them to the full
slot domains (e.g. j=6 down to k=7, j=5 down to k=6) and to
j = 7..10.  The degree-exactly-j premise of each window row is
machine-checked in the kit (family Newton coefficients).

EXCEPTION: j = 2 has NO full-reversal window — at k = 3 the
support `{0..2}` itself is base-dependent (it fails exactly at
base 5 and holds at 6..40 on the probed range), and k = 4..8 are
not full-band reversed at any recorded base (support full
throughout `k+2..200` there).

**F3 (adjacent-exit trichotomy census).**  With the published
base-free closed forms and inequality conventions (N2/N3/N4 with
`>=`, N5/N6 with `>`), for `j = 3..6`, `k = 9..60`:

```
N_j* vs N_{j-1}*:   one-step (N_j* = N_{j-1}* - 1)  |  equal  |  gap

j=3: 46 one-step; equal {52, 58};  gap {9, 14, 18, 23}
j=4: 50 one-step; equal {};        gap {10, 17}
j=5: 42 one-step; equal {};        gap {9, 10, 11, 13, 16, 24, 28, 33, 52, 58}
j=6: 41 one-step; equal {};        gap {9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51}
```

The only adjacent-exit EQUALITIES on the frame are
`N_3* = N_2*` at `k = 52, 58` — the SAME ks as the K8508
`[N5*,N4*)` segment's new isomorphic row k-4 dips: those dips are
empty segments of the staircase seen from the adjacent row.  The
row k-j dip ks sit inside the (j+1)-gap set or end one step
short of it (`k = 59` for j = 6: `N_6* = N_5* - 1`, the exit
lands exactly on the row k-5 dip step — the K8520 structural
note, placed here in the trichotomy frame).  The j=5 gap set
contains 52, 58 as well: at those ks the row k-4 dip deepens the
gap by one more step.

## Claim decomposition

- Machine-verified on recorded grids (fail-closed, blob-pinned
  engine, P1 sibling xcheck): the general Delta identity echo
  (j=3..40, positivity k=2..200, parity constants, pattern
  constants vs the published table), the full-reversal windows
  j=3..10 (degree premise, support, and strict full-band
  reversal at every recorded base k+2..200 per k in the window,
  plus the non-reversed top pair at k=w_j), the j=2 exception
  record, the exit trichotomy census (closed-form comparison,
  published inequality conventions), tamper detection 6/6,
  external tamper test 1/1.
- Hand-proved for all j >= 3 (this README, F1): the general
  staircase-gap identity (an unconditional polynomial theorem
  about the pattern-defined D_j); hence, GIVEN the family law
  closed forms, the strict staircase
  `t_{k-j,j} < t_{k-j+1,j-1}` for every `j >= 3`.
- NOT claimed: the family law c/e pattern itself for j >= 10
  (j=10 is the 1000z lane's staked verification; j >= 11 remains
  PREDICTION: c_11 = 13, e_11 = 2); the full dominance window
  j=10 (staked); a base-free hand proof of the full-reversal
  windows or of the dominance windows (recorded-base evidence
  only); the trichotomy beyond k = 60 or j >= 7; any claim about
  11x11 (status UNKNOWN); verdicts not consumed; check.py /
  build.py not run (PC unreachable this session).

## Files

- `scripts/gendelta_fullrev_exitcensus.py` - the verifier (P0 +
  P1 + G1..G4).
- `output/gendelta_fullrev_exitcensus_report.json` - PASS report,
  55,304 checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
