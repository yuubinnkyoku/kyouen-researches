#!/usr/bin/env python3
# k56_check.py — self-contained check of the (56, 13887) hybrid kill (0150z lane).
# Implemented from the K2227 paper text only (budget-1 moment lemma + exact
# accounting lemma). No imports from other kit scripts.
#
# Board: board(13887) = [-13887, 13887], k = 56, budget-1
#   (#ext = 27775 - 56 = 27719 = C(56,3) - 1).
# Moment lemma (K2226): S = sum(T), sum(u) = S*k(k-3)/2 for the unique unused
#   triple u; sumT2 = 2n(n+1)(2n+1)/(3D) + 2*S^2*((k(k-3))^2/4 - (k-2))/D,
#   D = k^2-5k+8; |S| <= 6n/(k(k-3)); sumT2 must be a positive integer.
# Distribution c_r = #elements of T in residue class r (mod q) must satisfy
#   sum c_r = k, c_r <= tot[r],
#   sum c_r*r   = S     (mod q)
#   sum c_r*r^2 = sumT2 (mod q)
#   tri[s] = ext[(q-s)%q] + [s == sum(u) mod q]   for all s  (exact accounting)
# KILL at q iff no (c, S-candidate) passes all conditions.
# Full enumeration, no pruning: q=2 (57), q=3 (1653), q=4 (32509) compositions.
from math import comb

K, N = 56, 13887
D = K * K - 5 * K + 8


def S_candidates():
    smax = (6 * N) // (K * (K - 3))
    Acoef = (K * (K - 3)) ** 2 // 4 - (K - 2)
    out = []
    for S in range(-smax, smax + 1):
        num = 4 * (2 * N * (N + 1) * (2 * N + 1)) + 24 * S * S * Acoef
        if num % (12 * D) == 0 and num // (12 * D) > 0:
            out.append((S, num // (12 * D)))
    return out


def tot_classes(q):
    tot = [0] * q
    for x in range(-N, N + 1):
        tot[x % q] += 1
    return tot


def tri_counts(c, q):
    tri = [0] * q
    for a in range(q):
        if c[a] >= 3:
            tri[(3 * a) % q] += c[a] * (c[a] - 1) * (c[a] - 2) // 6
        if c[a] >= 2:
            for b in range(q):
                if b != a:
                    tri[(2 * a + b) % q] += c[a] * (c[a] - 1) // 2 * c[b]
    for a in range(q):
        for b in range(a + 1, q):
            for d in range(b + 1, q):
                tri[(a + b + d) % q] += c[a] * c[b] * c[d]
    return tri


def feasible(q, cands):
    """Full enumeration over all compositions (no pruning). Returns survivors."""
    tot = tot_classes(q)
    c = [0] * q
    surv = []

    def rec(idx, rem, m1, m2):
        if idx == q:
            if rem != 0:
                return
            for (S, sq) in cands:
                if (m1 - S) % q or (m2 - sq) % q:
                    continue
                su = (S * (K * (K - 3) // 2)) % q
                tri = tri_counts(c, q)
                if all(tri[s] == tot[s] - c[(q - s) % q] + (1 if s == su else 0)
                       for s in range(q)):
                    surv.append((tuple(c), S))
            return
        for v in range(min(rem, tot[idx]) + 1):
            c[idx] = v
            rec(idx + 1, rem - v, m1 + v * idx, m2 + v * idx * idx)
        c[idx] = 0

    rec(0, K, 0, 0)
    return surv


def boundary_status():
    """Independent re-verification of the k=41..56 boundary-board kills
    (chain-extension prerequisites)."""
    print("# boundary status k=41..56 (S-candidate integrality, independent)")
    for k in range(41, 57):
        nb = (comb(k, 3) + k - 1) // 2 if k % 4 == 1 else (comb(k, 3) + k - 2) // 2
        if k % 4 == 1:
            print(f"k={k}: budget-0 n0={nb} -> K2223 paper kill (out of scope here)")
            continue
        Dk = k * k - 5 * k + 8
        smax = (6 * nb) // (k * (k - 3))
        Ac = (k * (k - 3)) ** 2 // 4 - (k - 2)
        cands = []
        for S in range(-smax, smax + 1):
            num = 4 * (2 * nb * (nb + 1) * (2 * nb + 1)) + 24 * S * S * Ac
            if num % (12 * Dk) == 0 and num // (12 * Dk) > 0:
                cands.append((S, num // (12 * Dk)))
        if k == 56:
            print(f"k={k}: budget-1 n_b={nb} -> S-candidates {cands} (hybrid subject)")
        else:
            print(f"k={k}: budget-1 n_b={nb} -> "
                  + ("MOMENT-INTEGRALITY KILL (no S candidate)" if not cands
                     else f"SURVIVES: {cands}"))


def main():
    assert 2 * N + 1 - K == comb(K, 3) - 1, "not budget-1"
    print(f"# k56_check: k={K} n={N} budget-1 (ext={2*N+1-K} = C(56,3)-1) D={D}")
    cands = S_candidates()
    print(f"# moment S-candidates (full +-S): {cands}")
    for q in (2, 3, 4):
        surv = feasible(q, cands)
        print(f"q={q}: full-enumeration feasible (c,S) pairs = {len(surv)}")
        for s0 in surv[:6]:
            print(f"    e.g. c={list(s0[0])} S={s0[1]}")
    print("# verdict: q=3 has NO feasible distribution -> (56,13887) KILLED at q=3"
          if not feasible(3, cands) else "# verdict: q=3 feasible -> NOT killed")
    print()
    boundary_status()


if __name__ == '__main__':
    main()
