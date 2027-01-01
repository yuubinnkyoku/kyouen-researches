# 2027-01-01 0820z fast lane (continued 3, second result): Lemma BRACKET-DECOMP (K8419)

## Context

While writing the K8418 (T6-EXACT) evidence section, the bracket
decomposition B6 = 15d_4+40d_3+45d_2+24d_1 was discovered
empirically.  Comparing with K8414's BRACKET
(10NumL(3)-10NumL(2)+5NumL(1) = 10d_3+20d_2+15d_1) revealed the
coefficient pattern (k-1-j)*C(k,j), which then verified against the
k=7 case (solved by linear algebra: 21d_5+70d_4+105d_3+84d_2+35d_1)
and turned out to be a universal algebraic identity, not a
coincidence of the NumL structure.

## What was done

1. Stated the general lemma for arbitrary f(0)=0 sequences:
   D_k = f(k) - k f(k-1) + sum_{j=1}^{k-2} (k-1-j) C(k,j) D_j.
2. Hand proof via the shift operator u = E-1: the polynomial
   R_k(u) = (1+u)^k - k(1+u)^(k-1) + sum c_j u^j - u^k has all
   non-constant coefficients zero by the absorption identity
   C(k,i)(k-i) = k C(k-1,i); the residual constant -(k-1)
   annihilates f(0)=0.
3. Machine verification: operator coefficient identity k in
   [2,40] (exact Fractions); 400 seeded random sequences
   k in [2,13]; the NumL engine grid k in [2,9] x a in [7,30]
   x v in [0,30]; the k in {5,6,7} instances vs raw NumL
   combinations (K8414/K8418 cross-ties + k=7 forward-tie).
4. Drew the induction-skeleton consequence for K-EXACT-FIXED:
   the general-k program reduces to per-k G-k-POS certificates
   (base a0 = 2k-2, constant k((k-1)/k)^(k-1) exact at a0 -
   the k=5/k=6 pattern) plus finitely many explicit small-a
   polynomials.

## Kit

caps-m4row-bracketdecomp-20270101: 4 gates ALL PASS, 13,116
checks, ~1.2 s, deterministic md5 05a17cd50811972534b84a2900803e1e,
tamper 2/2 fail-closed.

## Status

K8419 published. Open next: T7-EXACT using B7 (the bracket side is
now free; the work is the G7-POS lemma with certificates at a=12
and explicit polynomials for a in {8,9,10,11}), and the general
G-k-POS certificate program.
