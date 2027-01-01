# caps-m4row-bracketdecomp-20270101 (K8419)

Lemma BRACKET-DECOMP: the bracket of d_k is a positive combination of
the lower differences, universally. Fast lane, 2027-01-01 (0820z
session, continuation 3, second result).

## Lemma BRACKET-DECOMP (universal algebra, hand proof)

Let f: Z>=0 -> Z with f(0) = 0 and
D_k := sum_{j=0}^{k} (-1)^(k-j) C(k,j) f(j) (k-th difference at 0).
Then for all k >= 2:

    D_k = f(k) - k*f(k-1) + sum_{j=1}^{k-2} (k-1-j)*C(k,j)*D_j.

Proof: with the shift operator E, (Ef)(n) = f(n+1), and u = E-1,
D_k = (u^k f)(0). Consider

    R_k(u) := (1+u)^k - k(1+u)^(k-1)
              + sum_{j=1}^{k-2} (k-1-j) C(k,j) u^j - u^k.

For 1 <= i <= k-2 the u^i coefficient of R_k is
C(k,i) - k*C(k-1,i) + (k-1-i)*C(k,i) = C(k,i)*(k-i) - k*C(k-1,i) = 0
(by the absorption identity C(k,i)*(k-i) = k*C(k-1,i)); for i = k-1:
k - k = 0; for i = k: 1 - 1 = 0. The constant term is 1 - k. Hence
R_k(u) = -(k-1) identically, and applying R_k(E-1) to f at 0 gives

    D_k - f(k) + k*f(k-1) - sum_{j=1}^{k-2}(k-1-j)C(k,j)D_j
       = -(k-1)*f(0) = 0.                                   QED

## Consequences

1. With f(t) = NumL_a(a,t,v) (NumL(0) = 0), D_k = d_k(0)|(a,v):

       d_k = NumL(k) - k*NumL(k-1) + B_k,
       B_k = sum_{j=1}^{k-2} (k-1-j)*C(k,j)*d_j,

   with ALL bracket coefficients positive integers. Instances:
   - k=5: B5 = 10d_3 + 20d_2 + 15d_1
          = 10NumL(3) - 10NumL(2) + 5NumL(1)   (K8414's BRACKET;
     the K8414 proof used it without the general formula).
   - k=6: B6 = 15d_4 + 40d_3 + 45d_2 + 24d_1   (K8418's bracket
     decomposition, discovered empirically there; this lemma
     explains it and generalizes it).
   - k=7: B7 = 21d_5 + 70d_4 + 105d_3 + 84d_2 + 35d_1
          = 21NumL(5) - 35NumL(4) + 35NumL(3) - 21NumL(2)
            + 7NumL(1)   (ready for T7-EXACT).

2. Induction skeleton for K-EXACT-FIXED (general k): if
   (a) d_j >= 0 plane-wide for all j <= k-2 (induction on the
   T_j-EXACT theorems, base j <= 6 now proved), and
   (b) NumL(k) - k*NumL(k-1) > 0 in the out regime v >= band_{k-1}+1
   for a >= 2k-2 (G-k-POS via PAIR-(k,k-1):
   (k-1)(kv-m) - k((k-1)v-m) = m >= 0, certificate base a0 = 2k-2
   with the exponential constant k*((k-1)/k)^(k-1) exact at a0 -
   the pattern observed at k=5 (a0=8, 320/125) and k=6 (a0=10,
   625/216)),
   then d_k > 0 outside band_k for all a >= 2k-2 (and a < 2k-2
   slices need explicit per-a polynomial closure; a = k+1 carries
   the exception pattern v in {1,2}).

   This reduces the general K-EXACT-FIXED program to: one G-k-POS
   lemma per k (Taylor certificates at a = 2k-2) plus finitely many
   explicit small-a polynomials - the T2..T6-EXACT proofs are the
   base cases, and the remaining per-k work is now modular.

## Verifier

`scripts/verify_bracketdecomp.py` (stdlib only, exact Fraction
arithmetic, deterministic, fail-closed). Gates (ALL PASS, ~1.2 s,
13,116 checks):

- G1-COEF 39: the operator coefficient identity R_k(u) == -(k-1)
  exactly, k in [2,40] (all u^i coefficients vanish by the
  absorption identity; machine-checked per k).
- G2-RANDOM 4,800: 400 deterministic seeded random f(0)=0
  sequences, k in [2,13].
- G3-ENGINE 5,952: the NumL engine grid, k in [2,9] x a in [7,30]
  x v in [0,30] (d_k vs the decomposition, exact integers).
- G4-INST 2,325: the k in {5,6,7} bracket instances vs raw NumL
  combinations (K8414/K8418 cross-ties + the k=7 forward-tie).

Tamper tests 2/2 fail-closed (engine +1, coefficient formula
(k-1-j) -> (k-j)). Deterministic md5
05a17cd50811972534b84a2900803e1e (byte-identical across reruns).

## Relations

- Explains K8414's BRACKET and K8418's B6 as instances; generalizes
  the bracket machinery of the whole T-k-EXACT program.
- Depends on nothing (pure algebra); the engine gate ties to the
  K8406 NumL definition.
- Open: G-k-POS for k >= 7 (per-k Taylor certificates at a=2k-2);
  the a=k+1 exception pattern (v in {1,2} negative) for k >= 7;
  whether the out-regime threshold is exactly 2k-2 for all k
  (k=6 needed a >= 10 = 2k-2 and failed at a in {8,9}; k=5 needed
  a >= 8 = 2k-2 and failed at a=7).
