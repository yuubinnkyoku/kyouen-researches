# caps-m4row-rowkminus4-theorem (2027-01-02, 0630z fast lane)

Stage-1 universal closed-form theorem for the FOURTH-LAST en_scan row
(family row k-4) of the caps m4 threshold program (K8490
single-scalar model).  One level deeper than the K8505 row k-3
theorem; the fourth step of the en_scan tail.

Status: ALL PASS, 19,261 machine checks (report in
`output/rowkminus4_report.json`; stdout byte-identical across two
consecutive runs, ~2 s).  Provenance: the verifier imports the
blob-SHA-pinned published T35 engine
(`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py`,
blob `3f36104fef5db16957c966242804072d8c0546fe`) and re-checks its
published output status.

## Theorem chain

**Lemma D (fourth lead law).** For all integers `t >= 4`,
`a >= t+1`: the `x^{t-4}` coefficient of the T-FACTOR quotient
`Q_t(a, x)` is

```
c_{t-4}(a) = t^{t-3} (t-1)(t-2)(t-3)
             (-4a^4 + 16t a^3 - 2(9t^2+11t-10) a^2
              + (9t^3+19t^2+4t-24) a
              - (57t^3-419t^2+1378t-1592)) / 48
```

(quartic in `a`).  Machine-verified at 246 grid points
(`t = 5..45`, six `a` per `t` including the boundary `a = t+1`)
against the pinned engine's full polynomial division (exact
integer / Fraction arithmetic, no floating point).  Like Lemma C,
the expansion is computer-algebra-assisted (sympy interpolation
from exact engine values, then independent grid verification);
NOT claimed as a by-hand bookkeeping derivation.

**Theorem ROW-KMINUS4.** For all integers `k >= 6`, `a >= k+1`,
with the same P/S conventions as K8500/K8501/K8505 (mult power =
divisor = k-1; `P_i` / `S_i` are the s-coefficient families of
`R_k` and `R'_{k-1} = (s+1)-shifted Q_{k-1}`):

```
P_{k-4}(a) = (k-1)^3 c_{k-4}(a)
           + (k-1)^2 (k-3)(a-k+1) c_{k-3}(a)
           + (k-1) C(k-2,2)(a-k+1)^2 c_{k-2}(a)
           + C(k-1,3)(a-k+1)^3 c_{k-1}(a)

S_{k-4}(a) = (k-1)^4 d_{k-5}(a)
           + (k-1)^3 (1 + (k-4)(a-k+1)) d_{k-4}(a)
           + (k-1)^2 (a-k+1)((k-3) + C(k-3,2)(a-k+1)) d_{k-3}(a)
           + (k-1)(a-k+1)^2(C(k-2,2) + C(k-2,3)(a-k+1)) d_{k-2}(a)
```

where `c_j` are the top coefficients of `Q_k` (Lemmas A/B/C/D at
`t = k`) and `d_j` those of `Q_{k-1}` (the same lemmas at
`t = k-1`).  Both are quartic in `a`.  This is the `m = 4`
instance of the now-thrice-confirmed general extraction pattern

```
P_{k-m}(a) = sum_{j=k-m}^{k-1} C(j, k-m) (k-1)^{k-1-j}
             (a-k+1)^{j-k+m} c_j
```

(observed at `m = 1, 2, 3, 4`; a proof of the general `m` case is
an open next rung).  Verified at 160 points (`k = 6..45`) against
the engine adapters.

**D1' (base-free top threshold).** A quartic family's Newton
position-4 coefficient is `24*e4` (fourth finite difference),
base-free, so

```
t_{k-4,4} = e4S/e4P = 3(k-1)^{k-1}(k-4)
                        / (k^{k-3}(3k^3+k^2+k+1))
```

is base-free, and `t_{k-4,4} < mu_k = ((k-1)/k)^k` for ALL
`k >= 6` because the ratio is `3k^3(k-4)/((k-1)(3k^3+k^2+k+1))`
and `3k^3(k-4) < (k-1)(3k^3+k^2+k+1)` reduces to `10k^3 > 1`
(expand: `(k-1)(3k^3+k^2+k+1) = 3k^4-2k^3-1`).  Verified at six
bases per `k = 6..45` plus the closed-form inequality.

**D2' (support law at i = k-4).** `ncP[k-4]` and `ncS[k-4]` have
support exactly `{0,1,2,3,4}` at EVERY base (a quartic has 5
Newton positions), and `ncP[0..4] > 0` on the whole recorded
grid (240 (k, base) points, `k = 6..45`).  The universal
`(k+1)-i` support law now has machine instances at
`i = k-1, k-2, k-3, k-4`.

**D3' (dominance, base-free).** `t_4 > t_3` (Newton positions 4
vs 3 of the same row k-4) iff

```
G(k) = 3k^4 - 12k^3 - 100k^2 - 103k - 118 > 0
```

Hand proof: `ncS[4]ncP[3] - ncS[3]ncP[4]` is base-free because
the `B`-terms cancel (`ncS[3] = 6(e3S + e4S(4B+6)/24)`,
`ncP[3] = 6(e3P + e4P(4B+6)/24)`; the cross terms
`e4S e4P (4B+6)/4` cancel pairwise), leaving
`144(e4S e3P - e3S e4P)`, and with the closed forms

```
e4P = k^{k-3}(k-1)(k-2)(k-3)(3k^3+k^2+k+1)/12
e4S = (k-1)^{k-1}(k-1)(k-2)(k-3)(k-4)/4
e3P = -k^k (k-1)(k-2)(k-3)(k+9)/4
e3S = -(k-1)^{k-2}(k-3)(k-2)(k-1)^2(3k^2+15k-118)/12
```

the Wronskian analog factors completely:

```
ncS[4]ncP[3] - ncS[3]ncP[4]
  = (k-1)^{k+1} k^{k-3} (k-2)^2 (k-3)^2 G(k)
```

so with `ncP[3], ncP[4] > 0` (grid-verified) the sign of `G(k)`
decides the dominance, at every base.  `G(8) = -1198 < 0`,
`G(9) = 1790 > 0`, and `G'(k) = 12k^3-36k^2-200k-103` with
`G''(k) = 36k^2-72k-200 > 0` for `k >= 7`, so `G' > 0` on
`[8, inf)` and `G` is strictly increasing there with a single
root in `(8,9)`: **`t_4 > t_3` iff `k >= 9`**, and `k = 6,7,8`
are REVERSED (`t_3 > t_4` at every base).  This is the same
"small-k reversal then permanent dominance" type as row k-3's
`t_3 > t_2 iff k >= 6` (K8505 D3), one `k` later — the reversal
window widening by one step per row depth is a recorded
structural observation (conjecture for `m >= 5`, not proved).
The identity itself and both dominance directions are
machine-verified at 4 bases per `k = 6..45`; `G` signs on
`{6,7,8}` and `[9,59]`; `G' > 0` on `[8,59]`.

**D6' (four-row staircase).** For ALL `k >= 6`:

```
t_{k-4,4} < t_{k-3,3} < t_{k-2,2} < mu_k
```

The new inequality is
`3k(k-4)(5k^2+2k+2) < 5(k-3)(3k^3+k^2+k+1)`, which reduces to

```
14k^3 + 8k^2 + 14k + 15 > 0
```

(expand both sides: LHS `15k^4-54k^3-18k^2-24k`, RHS
`15k^4-40k^3-10k^2-10k-15`; difference
`14k^3+8k^2+14k+15`, all coefficients positive).  The remaining
steps are the published K8505 D6 and K8501 C1.  Hence the
THRESHOLD-CROSSING order

```
N4*(k) <= N3(k) <= N2(k) <= NEXP(k)
```

is universal for the four deepest rows, where
`N4*(k) = min{N >= 1: r(N) >= t_{k-4,4}}`
(base-free).  Note: this is a threshold-crossing statement; the
EXIT law for row k-4 (exit == N4*) is NOT claimed here (see
below).  Verified `k = 6..59` plus both polynomial signs on
`[1,59]`.

**D4' (no-tie, hand proof, all cases).** `r(N) = t_{k-4,4}` iff

```
k^{N+k-4}(3k^3+k^2+k+1) = 3(k-4)(k-1)^{N+k-1}      (*')
```

has NO integer solutions (`k >= 6, N >= 1`).  Hand proof (all
cases), with `A = 3k^3+k^2+k+1` and the three polynomial
divisibility engines

```
A - 1   = k   * (3k^2 + k + 1)
A - 6   = (k-1) * (3k^2 + 4k + 5)
A - 213 = (k-4) * (3k^2 + 13k + 53)
```

(so `A ≡ 1 mod k`, `A ≡ 6 mod (k-1)`):

- (i) odd prime `p >= 5` dividing `k`: `v_p(LHS) =
  (N+k-4)v_p(k) >= 3 > 0` while `p ∤ 3(k-4)(k-1)` (consecutive,
  and `p | k, p | k-4` would force `p | 4`), so `v_p(RHS) = 0`.
  Contradiction.  Hence all odd prime divisors of `k` are 3.
- (ii) odd prime `p >= 5` dividing `k-1`: `v_p(RHS) >= N+k-1 >=
  k >= 6 > 0` while `A ≡ 6 (mod p)` gives `v_p(A) = 0` and
  `p ∤ k`, so `v_p(LHS) = 0`.  Contradiction.  Hence all odd
  prime divisors of `k-1` are 3.
- `k` odd: `k = 3^b` with `b >= 2` (`k >= 9`), so `v_3(LHS) =
  (N+k-4)b >= 12` while `k ≡ 0 (mod 3)` gives `v_3(k-4) =
  v_3(k-1) = 0`, so `v_3(RHS) = 1`.  Contradiction.
- `k` even: `k-1` is odd with only the prime 3, so `k-1 = 3^d`.
  If `3 | k` then `k-1 ≡ 2 (mod 3)` forces `d = 0`, i.e.
  `k = 2 < 6`.  So `k = 2^a`, `a >= 3`, and `2^a - 3^d = 1`
  requires `3^d ≡ 7 (mod 8)`, but `3^d mod 8 ∈ {3, 1}`.
  Contradiction.  No solutions.

This is SIMPLER than K8505's D4 (no `k = 2^alpha` `v_2` endgame
is needed, and the `71 | gcd(A, k-4)` coincidence case that the
`A ≡ 213 (mod (k-4))` engine exposes never has to be entered).
Machine echo: the three divisibility engines verified on
`k = 6..45` (exact quotients), a wide sweep `k = 6..45 x
N = 1..200` (0 solutions), and the window check around `N4*`
with the crossing inequalities `r(N4*-1) < t_4 < r(N4*)`.  The
`N4*` table for `k = 6..45` is recorded in the report (e.g.
`N4*(28) = 61`, one step below the published `N3(28) = 62`).

## Scope and what is NOT claimed

- The EXIT law for row k-4 (exit == N4*) is NOT claimed: it
  needs the increasing-chain base table `B0inc4(k)` (`t0 < t1 <
  t2 < t3 < t4`; note `t3 < t4` FAILS at `k = 6,7,8` by D3', so
  the chain structure has a genuinely new small-k regime) and
  the count-6 domain (the quartic `h4_k(B) = S_{k-4}(B) - r(N)
  P_{k-4}(B)`, the K8503/K8506 analog).  Both are recorded as
  stage-2 candidates.  (The no-tie ingredient is now proved,
  D4'.)
- The full Taylor table (e2/e1/e0 of both families) is not
  fitted here; only `e4` (`eps_P/eps_S`) and `e3` are, since
  they carry D1' and D3'.
- The general-`m` extraction formula is observed at `m <= 4`
  only.
- 11x11 status UNKNOWN; verdicts not consumed.  check.py /
  build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus4_theorem.py` - the verifier (P0 + G1..G7).
- `output/rowkminus4_report.json` - PASS report, 19,261 checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
