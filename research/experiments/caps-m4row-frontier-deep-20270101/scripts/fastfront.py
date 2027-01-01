#!/usr/bin/env python3
"""Fast exact evaluator for the near-diagonal sign structure of the
caps m=4 row t=0 column, and deep frontier scans.

Mathematical core (the FRONT-DECOMP identity):

  d_k(0)|(a,v) = Delta^k NumL_a(.,v)(0) = k! * sum_{m>=k} b_m * S(m,k)

where b_m are the coefficients of the row polynomial NumL_a(t,v)
(classical identity sum_j (-1)^(k-j) C(k,j) j^m = k! S(m,k)).
On the diagonal a = k + j only m in [k, a+1] = [k, k+j+1] contribute,
i.e. the top j+2 coefficients of NumL. Each of the six products
t1..t6 is a product of linear factors, so

  b_{a+1-l} = sum_i c_i * LC_i * e_{m_i(l)}(R_i)

with R_i the ratio multisets (beta/alpha per factor) and LC_i the
leading coefficients. Working with the scale S = v(v+1) makes all
scaled ratios integral:

  (v+1)t - n  ->  -n*v      (scaled ratio)
  v t - i     ->  -i*(v+1)
  t - c       ->  -c*S
  t           ->  0

Term table (degrees, leading coefficients, scaled ratio multisets):

  t1 = 4 * prod_{n=4..a-1}((v+1)t-n) * prod_{i=0..3}(vt-i)
       deg a,   LC = (v+1)^(a-4) * v^4
       R1 = {-n*v : 4<=n<=a-1} U {-i(v+1) : 0<=i<=3}
  t2 = 2 * (t-1) * t * prod_{n=4..a-1}((v+1)t-n) * prod_{i=0..2}(vt-i)
       deg a+1, LC = (v+1)^(a-4) * v^3
       R2 = R1's interval U {-S, 0, -i(v+1) : 0<=i<=2}
  t3 = -2 * (vt) * prod_{n=1..a-1}((v+1)t-n)
       deg a,   LC = (v+1)^(a-1) * v
       R3 = {0} U {-n*v : 1<=n<=a-1}
  t4 = -1 * (t-a) * t * prod_{n=1..a-1}((v+1)t-n)
       deg a+1, LC = (v+1)^(a-1) * v
       R4 = R3 U {-a*S}
  t5 = -2 * prod_{i=0..a-1}(vt-i)
       deg a,   LC = v^a
       R5 = {-i(v+1) : 0<=i<=a-1}
  t6 = -1 * (t-1) * t * prod_{i=0..a-2}(vt-i)
       deg a+1, LC = v^(a-1)
       R6 = {-S, 0} U {-i(v+1) : 0<=i<=a-2}

Coefficient of t^(d-m) in a degree-d product = LC * e_m(R), so

  b_{a+1-l} = 4*LC1*e_{l-1}(R1) + 2*LC2*e_l(R2) - 2*LC3*e_{l-1}(R3)
            - LC4*e_l(R4) - 2*LC5*e_{l-1}(R5) - LC6*e_l(R6)

The scaled identity (all integers, S = v(v+1)):

  d_k(0)|(a,v) * S^(j+1) = k! * [ (v+1)^(a-4) * Pval(a)
                                + v^(a-1)     * Qval(a) ]

with Pval, Qval assembled below; sign(d) = sign(Pval-part + Qval-part)
scaled positively. Per-cell cost is O(j) big-integer operations
(incremental e-arrays + incremental Stirling column), independent of k.

FRONT-DECOMP theorem content: for fixed (j, v), Pval and Qval are
values of explicit polynomials P_j(a,v), Q_j(a,v) in a of degree
<= 2j+2 (proved via: near-diagonal Stirling S(m,m-r) is a polynomial
in m of degree 2r, and e_l of interval ratio multisets is a polynomial
in a of degree <= 2l via Faulhaber/Newton)."""

import sys
from math import comb

KLO = 10


def _add_element(E, x, jmax):
    """Add scaled element x to the multiset whose e-array is E
    (indices 0..jmax). In-place, O(jmax)."""
    for m in range(jmax, 0, -1):
        E[m] += x * E[m - 1]
    # e_0 stays 1


class DiagScan:
    """Incremental scanner along the diagonal a = k + j for fixed (j, v)."""

    def __init__(self, j, v, k_lo=KLO):
        self.j = j
        self.v = v
        self.k = k_lo
        self.a = k_lo + j
        self.jmax = j + 1  # max e index needed
        S = v * (v + 1)
        self.S = S
        v1 = v + 1
        # S powers
        self.Sp = [S ** m for m in range(self.jmax + 2)]
        a0 = self.a
        jmax = self.jmax
        z = [1] + [0] * jmax
        # R1
        E1 = list(z)
        for i in range(4):
            _add_element(E1, -i * v1, jmax)
        for n in range(4, a0):
            _add_element(E1, -n * v, jmax)
        # R2 (t-1)->-S, (t)->0, (vt-i) i=0..2
        E2 = list(z)
        _add_element(E2, -S, jmax)
        _add_element(E2, 0, jmax)
        for i in range(3):
            _add_element(E2, -i * v1, jmax)
        for n in range(4, a0):
            _add_element(E2, -n * v, jmax)
        # R3
        E3 = list(z)
        _add_element(E3, 0, jmax)
        for n in range(1, a0):
            _add_element(E3, -n * v, jmax)
        # R5
        E5 = list(z)
        for i in range(a0):
            _add_element(E5, -i * v1, jmax)
        # R6
        E6 = list(z)
        _add_element(E6, -S, jmax)
        _add_element(E6, 0, jmax)
        for i in range(a0 - 1):
            _add_element(E6, -i * v1, jmax)
        self.E1, self.E2, self.E3, self.E5, self.E6 = E1, E2, E3, E5, E6
        # leading coefficients at a0 (INCLUDING the NumL term
        # coefficients 4, 2, -2, -1, -2, -1)
        self.L1 = 4 * v1 ** (a0 - 4) * v ** 4
        self.L2 = 2 * v1 ** (a0 - 4) * v ** 3
        self.L3 = -2 * v1 ** (a0 - 1) * v
        self.L4 = -1 * v1 ** (a0 - 1)
        self.L5 = -2 * v ** a0
        self.L6 = -1 * v ** (a0 - 1)
        # LC-free prefactors for Pval/Qval (theorem decomposition)
        self.p1 = 4 * v ** 4
        self.p2 = 2 * v ** 3
        self.p3 = -2 * v1 ** 3 * v  # (v+1)^(a-1) = (v+1)^(a-4)*(v+1)^3
        self.p4 = -1 * v1 ** 3
        self.q5 = -2 * v          # v^a = v^(a-1)*v
        self.q6 = -1
        # Stirling column: col[r] = S2(k+r, k), r=0..j+1
        col = self._base_stirling(k_lo, jmax)
        self.col = col
        self.v1 = v1

    @staticmethod
    def _base_stirling(k, jmax):
        # full DP table up to n = k+jmax, columns 0..k
        n_hi = k + jmax
        S2 = [[0] * (k + 1) for _ in range(n_hi + 1)]
        S2[0][0] = 1
        for n in range(1, n_hi + 1):
            row = S2[n]
            prev = S2[n - 1]
            kkmax = min(n, k)
            for kk in range(1, kkmax + 1):
                row[kk] = kk * prev[kk] + prev[kk - 1]
            if n <= k:
                row[0] = 0
        return [S2[k + r][k] for r in range(jmax + 1)]

    def cell(self, want_decomp=False):
        """Exact scaled value D_int with d*S^(j+1) = k! * D_int.
        If want_decomp, also return (Pval, Qval) with
        d*S^(j+1) = k!*((v+1)^(a-4)*Pval + v^(a-1)*Qval)."""
        j, v, S = self.j, self.v, self.S
        jmax = self.jmax
        a, k = self.a, self.k
        E1, E2, E3, E5, E6 = self.E1, self.E2, self.E3, self.E5, self.E6
        col = self.col
        x4 = -a * S
        # E4 = E3 with extra element x4
        E4 = [E3[m] + x4 * (E3[m - 1] if m else 0) for m in range(jmax + 1)]
        Sp = self.Sp
        D = 0
        if want_decomp:
            P = 0
            Q = 0
            jmax = self.jmax
            p1, p2, p3, p4, q5, q6 = self.p1, self.p2, self.p3, self.p4, self.q5, self.q6
            for l in range(jmax + 1):
                s = jmax - l  # S^(j+1-l)
                sv = jmax + 1 - l  # S^(j+2-l)
                c = col[jmax - l]
                e1 = E1[l - 1] if l else 0
                e3 = E3[l - 1] if l else 0
                e5 = E5[l - 1] if l else 0
                P += (p1 * e1 * Sp[sv] + p2 * E2[l] * Sp[s]
                      + p3 * e3 * Sp[sv] + p4 * E4[l] * Sp[s]) * c
                Q += (q5 * e5 * Sp[sv] + q6 * E6[l] * Sp[s]) * c
            return P, Q
        L1, L2, L3, L4, L5, L6 = self.L1, self.L2, self.L3, self.L4, self.L5, self.L6
        for l in range(jmax + 1):
            s = jmax - l
            sv = jmax + 1 - l
            c = col[jmax - l]
            e1 = E1[l - 1] if l else 0
            e3 = E3[l - 1] if l else 0
            e5 = E5[l - 1] if l else 0
            D += (L1 * e1 * Sp[sv] + L2 * E2[l] * Sp[s]
                  + L3 * e3 * Sp[sv] + L4 * E4[l] * Sp[s]
                  + L5 * e5 * Sp[sv] + L6 * E6[l] * Sp[s]) * c
        return D

    def step(self):
        """Advance k -> k+1 (a -> a+1). O(j) big-int ops."""
        jmax = self.jmax
        v, v1, S = self.v, self.v1, self.S
        a = self.a  # old a
        # intervals gain one element each
        _add_element(self.E1, -a * v, jmax)      # n = a joins [4, a-1] -> [4, a]
        _add_element(self.E2, -a * v, jmax)
        _add_element(self.E3, -a * v, jmax)      # [1, a-1] -> [1, a]
        _add_element(self.E5, -a * v1, jmax)     # [0, a-1] -> [0, a]
        _add_element(self.E6, -(a - 1) * v1, jmax)  # [0, a-2] -> [0, a-1]
        # LCs
        self.L1 *= v1
        self.L2 *= v1
        self.L3 *= v1
        self.L4 *= v1
        self.L5 *= v
        self.L6 *= v
        # Stirling column: newcol[r] = S2(k+1+r, k+1)
        k1 = self.k + 1
        col = self.col
        newcol = [1]
        append = newcol.append
        prev = 1
        for r in range(1, jmax + 1):
            prev = k1 * prev + col[r]
            append(prev)
        self.col = newcol
        self.k = k1
        self.a = a + 1


def scan(j, v, k_hi, k_lo=KLO, record_values=False):
    """Scan k in [k_lo, k_hi] on the diagonal a = k+j for fixed v.
    Returns dict: frontier (first k with d<0 or None), n_cells,
    mono_violations (list of k where d>0 strictly after a negative),
    zeros (list of k where d==0), and (if record_values) values dict
    k -> D_int (scaled: d*S^(j+1) = k!*D_int)."""
    sc = DiagScan(j, v, k_lo)
    frontier = None
    neg_seen = False
    mono_viol = []
    zeros = []
    values = {} if record_values else None
    n = 0
    while sc.k <= k_hi:
        D = sc.cell()
        n += 1
        if record_values:
            values[sc.k] = D
        if D < 0:
            if not neg_seen:
                frontier = sc.k
                neg_seen = True
        elif D == 0:
            zeros.append(sc.k)
        else:
            if neg_seen:
                mono_viol.append(sc.k)
        if sc.k < k_hi:
            sc.step()
        else:
            break
    return {"j": j, "v": v, "k_lo": k_lo, "k_hi": k_hi,
            "frontier": frontier, "n_cells": n,
            "mono_violations": mono_viol, "zeros": zeros,
            "values": values}


def decomp_at(j, v, k_lo, ks):
    """Exact (Pval, Qval) at the listed k values (fresh scanner)."""
    sc = DiagScan(j, v, k_lo)
    out = {}
    wanted = set(ks)
    while sc.k <= max(ks):
        if sc.k in wanted:
            P, Q = sc.cell(want_decomp=True)
            out[sc.k] = (P, Q)
        if sc.k < max(ks):
            sc.step()
        else:
            break
    return out


if __name__ == "__main__":
    import time
    t0 = time.time()
    r = scan(10, 1, 200)
    print({kk: vv for kk, vv in r.items() if kk != "values"}, "in",
          round(time.time() - t0, 2), "s")
