# caps-m4row-rowkminus1-theorem (2027-01-02, 0545z fast lane)

Universal closed-form theorem for the LAST en_scan row (family row
k-1) of the caps m4 threshold program (K8490 single-scalar model).
This closes the K8496 next-candidate #1 ("row k-1 tie identity for
all k: can it be derived from the P/S structure?") with a full
universal proof, and explains five published finite observations at
once (tie identity, its base-invariance, prefix support at i=k-1,
row k-1 exit = NEXP with count 3, and the structure of THRESH-FLIP).

## Theorem chain (hand proofs below; machine verification in the kit)

**Lemma A (lead law).** For all integers `a >= 6`, `1 <= t <= a-1`:

- `NumL(a,t)` (published numerator, K8406) has degree exactly `a-1`:
  the `x^a` coefficient is `4t^a - 2t^a - 2t^a = 0` (terms t1, t3,
  t5) and the `x^{a-1}` coefficient is exactly `3·t^a·(a-5)`.
- `W(a,t) = prod_{m=0}^{a-t-1}(t·x - m)` has degree `a-t` and lead
  `t^{a-t}`.
- Hence, whenever the T-FACTOR division is exact — and it is, for
  ALL `a >= 2`, `1 <= t <= a-1`, by Lemma DIV-UNIV of K8423
  (proved there; re-verified on this kit's grid) — the quotient
  satisfies `lead(Q_t(a,·)) = 3·t^t·(a-5)`.

Published finite pins of the lead law: `lead(Q_31) = 3·31^31·(a-5)`
(T31 kit G1), `lead(Q_35) = 3·35^35·(a-5)` (T35 kit G1, re-pinned
here at a=40,55,71 through the blob-SHA-pinned module import).

**Theorem ROW-KMINUS1.** For all integers `k >= 3` (the algebra
holds for `k >= 2`; `k >= 3` kills the exact-tie degeneracy) and
`a >= k+1`, with the S-side convention (mult power = divisor = k-1):

```
P_{k-1}(a) = 3·k^k·(a-5)
S_{k-1}(a) = 3·(k-1)^k·(a-5)
```

where `P_i` / `S_i` are the s-coefficient families of
`R_k(a,s) = (k-1)^{k-1}·Q_k(a, (a-(k-1)+s)/(k-1))` and
`R'_{k-1}(a,s) = (k-1)^{k-1}·(s+1)·Q_{k-1}(a, (a-(k-1)+s)/(k-1))`.

**Corollaries (all k >= 3, all bases B >= 6).**

- **C1 (tie identity, with the exact value).**
  `S_{k-1} = mu_k·P_{k-1}` with `mu_k = ((k-1)/k)^k`, so the two
  threshold positions of row k-1 coincide at EVERY base:
  `t_{k-1,0} = t_{k-1,1} = ((k-1)/k)^k` — a base-free value.  This
  is the universal version of K8496 F3 (8/8 kits), K8498 (11/11
  bases), K8499 (12/12) and every prelim log k=36..44, and it
  explains WHY the identity is base-invariant.
- **C2 (prefix support at i = k-1).**
  `ncP[k-1] = [3k^k(B-5), 3k^k, 0, ..., 0]`,
  `ncS[k-1] = [3(k-1)^k(B-5), 3(k-1)^k, 0, ..., 0]`:
  exactly 2 nonzero positions at every base (the (k+1)-i law at
  i = k-1, universally).
- **C3 (failure criterion + no-tie lemma).** Row k-1 fails
  (nbad = 3: j=0 double-counted by the `s_0 <= 0` rule, plus j=1)
  iff `k^(N+k-1) < (k-1)^(N+k)` and passes (nbad = 0) iff
  `k^(N+k-1) > (k-1)^(N+k)`.  The exact equality
  `k^(M-1) = (k-1)^M` has NO integer solutions for k >= 3: gcd
  forces `k^{M-1} | (k-1)^M`, and gcd(k, k-1) = 1 forces
  `k^{M-1} = 1`, i.e. M = 1 < k+1.  So the two positions flip at
  the SAME N for every base.
- **C4 (row k-1 exit law + THRESH-FLIP reinterpretation).**
  With `a0(k) = min{A: k^(A-2) <= (k-1)^(A-1) and (k-1)^A <
  k^(A-1)}` (the published THRESH-FLIP): substituting `M = N+k`,
  `cond1(a0) <=> row k-1 fails at N = a0-k-1` and
  `cond2(a0) <=> row k-1 passes at N = a0-k`.  Hence row k-1
  fails exactly on `N <= a0(k)-k-1 = NEXP-1` and exits (first
  pass) exactly at `NEXP = a0(k)-k`, at EVERY base B >= 6, with
  count exactly 3 on its whole failing range.  The published
  a0(k) definition IS the row k-1 flip pair.  This is the
  universal version of the K8494 anatomy observation (row k-1
  exit = NEXP, 8/8 kits) and of the terminal-3-run structure of
  the k=38..44 prelim logs (the run's END and its count 3 are
  universal; the run's start depends on the other rows).
- **C5 (one-condition a0).** `a0(k) = min{A: k^(A-1) > (k-1)^A}`:
  the first THRESH-FLIP condition is implied by minimality of the
  second, because psi(A) = k^(A-1)/(k-1)^A is strictly increasing
  with psi(A+1)/psi(A) = k/(k-1), so the first value above 1
  cannot exceed k/(k-1).

## Hand proofs

**Lemma A.** All six NumL terms are scalar multiples of products of
linear forms `t·x + b`; for a product of n such factors the
`x^{n-1}` coefficient is `t^{n-1}·e_1(b)` (e_1 = sum of the b's).
Degrees: t1 = pr_N4·pr_tv4 (deg a), t2 = (t-1)t·pr_N4·pr_tv3
(deg a-1), t3 = (t·x)·pr_N1 (deg a), t4 = (t-a)t·pr_N1 (deg a-1),
t5 = pr_tva (deg a), t6 = (t-1)t·pr_tvm (deg a-1).  The `x^a`
coefficient is `4t^a - 2t^a - 2t^a = 0`.  The `x^{a-1}` coefficient
is `t^{a-1}·[4e_1(b1) - 2e_1(b3) - 2e_1(b5) + t(a-1)]` where the
degree-(a-1) leads of t2, t4, t6 contribute `2(t-1)t^{a-1}`,
`-(t-a)t^{a-1}`, `-(t-1)t^{a-1}` (net `t(a-1)·t^{a-1}`), and

```
e_1(b1) = sum_{j=4}^{a-1}(t-j) + sum_{i=0}^{3}(-i) = (a-4)t - a(a-1)/2
e_1(b3) = sum_{j=1}^{a-1}(t-j)               = (a-1)t - a(a-1)/2
e_1(b5) = sum_{i=0}^{a-1}(-i)                = -a(a-1)/2
```

so the bracket is `4(a-4)t - 2a(a-1) - 2(a-1)t + a(a-1) + a(a-1) +
t(a-1) = t(3a-15) = 3t(a-5)` and the `x^{a-1}` coefficient is
`3·t^a·(a-5)` (nonzero for a >= 6, t >= 1, a != 5).  W is a product
of a-t linear forms each with lead t.  Dividing leads gives
`lead(Q_t) = 3t^a(a-5)/t^{a-t} = 3·t^t·(a-5)`.  The kit verifies
every step of this bookkeeping per grid point: the independent
full-length NumL construction, the x^a cancellation, the e_1
formulas against direct summation, the bracket identity, and the
module equality (blob-SHA-pinned published engine).

**Theorem.** Write `Q_k(a,x) = sum_j c_j x^j` (degree k-1) and
`Q_{k-1}(a,x) = sum_j d_j x^j` (degree k-2).  Then

```
R_k(a,s)   = sum_j c_j (k-1)^{k-1-j} (a-k+1+s)^j
R'_{k-1}   = (s+1) sum_j d_j (k-1)^{k-1-j} (a-k+1+s)^j
```

The `s^{k-1}` coefficient of `R_k` receives a contribution only
from `j = k-1` (s-degree j <= k-1, and `(k-1)^{k-1-j} = 1` there):
`P_{k-1}(a) = c_{k-1}(a) = 3k^k(a-5)`.  For `R'_{k-1}` only
`j = k-2` reaches s-degree k-1, and the `s^{k-1}` coefficient of
`(s+1)(a-k+1+s)^{k-2}` is 1 (from `s·(a-k+1+s)^{k-2}`), so
`S_{k-1}(a) = d_{k-2}(a)·(k-1)^{k-1-(k-2)} = 3(k-1)^{k-1}(a-5)·(k-1)
= 3(k-1)^k(a-5)`.  The kit verifies both the closed forms and the
two extraction identities (`P_{k-1} = lead(Q_k)`,
`S_{k-1} = (k-1)·lead(Q_{k-1})`) on 783 (k,a) points, k=3..45.

**Corollaries.** C1/C2 are immediate from the closed forms (both
families are linear in a with common root 5; Newton coefficients of
a linear function over consecutive integers are [f(B), slope, 0..]).
C3: `nc_j(E^N_{k-1}) = k(k-1)^N·ncP_j·(r(N) - mu_k)` with
`r(N) = k^{N-1}/(k-1)^N`, `ncP_j > 0` (B >= 6), so both positions
are bad iff `r(N) < mu_k` iff `k^{N+k-1} < (k-1)^{N+k}` (no-tie
lemma kills the boundary case, so j=0's non-strict and j=1's
strict rules flip together; nbad = 1+1+1 = 3 while failing).
C4/C5: substitute M = N+k in the THRESH-FLIP conditions (see
above); the kit checks the boundary equivalences and the
one-condition form for k=3..45.

## Kit

```
python3 research/experiments/caps-m4row-rowkminus1-theorem-20270102/scripts/rowkminus1_theorem.py <repo_root>
```

`<repo_root>` needs the published t35 script (blob SHA
`3f36104fef5db16957c966242804072d8c0546fe`) and the published
K8494 anatomy json (blob SHA
`707dcae7c20fc444e334ec12e0a68f2faa3127e9`) at their repo paths.
Fail-closed; report json to stdout, STATUS to stderr; exit 1 on
any mismatch.

Recorded run: **PASS, 478,353 checks, ~1m45s**, rerun
byte-identical.  Gates: P0 provenance (blob pins + published-engine
regression: NumL(0)=0, T1 closed form, Q35 lead), G1 Lemma A (662
grid points, independent full-length engine vs published module,
0 mismatches), G2 closed forms (783 points, k=3..45),
G3 Newton rows + tie identity with exact value `((k-1)/k)^k` +
base sweep (canonical a0-2 plus 89/100/a0-17/a0+13/a0+28/200,
deduped, k=28..45), G4 failure-set law (two paths per (k,N),
N=55..NEXP, k=28..45; boundary equivalences; no-tie machine check;
C5), G5 published cross-validation (K8494 anatomy 8/8 kits row k-1
exit = NEXP = a0(k)-k; prelim literals k=41 run [105,109] and k=44
run [117,120] both ending at NEXP-1), G6 tamper 7/7 internal +
external: t35 blob tamper exits 1 at P0, entrans json tamper exits
1 at P0 (blob pin), restored run byte-identical.

## Limits

- The universal claims (Lemma A, Theorem ROW-KMINUS1, C1-C5) are
  hand-proved for all integers in the stated domains; the kit
  machine-verifies them on the recorded grids.  The T-FACTOR
  division exactness for ALL a >= 2 is cited from K8423 (DIV-UNIV,
  proved there) and re-verified on this grid.
- The TABLE-level first-pass law (ALL rows pass at NEXP) is NOT
  claimed: only the row k-1 side is universal.  Whether every
  other threshold is <= mu_k (which would prove the first-pass law
  and the "max exit at row k-1" observation universally) remains
  open — recorded as the next candidate.
- The terminal-run START (second-to-last row's exit) and all other
  rows' anatomy remain finite observations.
- check.py/build.py not run (PC unreachable, scheduled task); the
  generated-area rebuild is deferred to integration as usual.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's prerogative.
