#!/usr/bin/env python3
"""Probe the structure of chi(Ztilde(c,Q)) (ZT-CHAR) and the eps1-matrix.

Questions:
 X1: tangent condition t_a = -t(tau_a), and t(tau_a) = t(d - tau_a)?
 X2: eps1(a, sP) == [gamma_q * (-1)^{sP} * chi(t_a + t(sP)) == -1]  (disc law at pair level)
 X3: is chi(Zt(c,Q)) rank-1 in (c,Q)?  (all valid (c,Q): Q not c, d-c)
 X4: closed-form hunt for chi(Zt(c,Q)): test candidate factorizations
 X5: R(a,P) = base(P)^eps1(a,sP), base = -chN*(-1)^{P+sP}: rank-1 test
"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)


def main():
    for q in [5, 7, 11, 13, 17, 19, 23]:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        rows = r['rows']; pairs = r['pair_reps']
        ta = r['ta']; tgl = r['tgl']; gam = r['gamma_q']; chN = r['chN']
        eps1 = r['eps1']; tau_of = r['tau_of']; Zt = r['Zt']
        cstar = r['cstar_gfq']

        # X1: t_a + t(tau_a) == 0 mod q ; t(tau_a) == t(d - tau_a)
        x1a = x1b = 0
        for a in rows:
            if (ta[str(a)] + tgl[str(tau_of[a])]) % q != 0:
                x1a += 1
            if tgl[str(tau_of[a])] != tgl[str((d - tau_of[a]) % ncls)]:
                x1b += 1

        # X2: eps1(a,sP) == [gam*(-1)^{sP}*chi(t_a+t(sP)) == -1]
        x2_bad = x2_tot = x2_skip = 0
        for a in rows:
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q == tau_of[a]:
                    x2_skip += 1
                    continue
                tt = (ta[str(a)] + tgl[str(Q)]) % q
                if tt == 0:
                    x2_skip += 1
                    continue
                pred = 1 if (gam * ((-1) ** Q) * chi(q, tt)) == -1 else 0
                x2_tot += 1
                if pred != eps1[f"{a}|{Q}"]:
                    x2_bad += 1

        # X3: chi(Zt) rank-1 over valid (c,Q)
        chiZt = {}
        for c in range(ncls):
            for Q in pairs:
                if Q == c or Q == (d - c) % ncls:
                    continue
                z = Zt[f"{c}|{Q}"]
                if z in (None, 0):
                    continue
                chiZt[(c, Q)] = chi(q, z)
        keys = sorted(chiZt)
        x3_bad = 0
        # O(n^2) pair-of-pairs test: R(c,Q)R(c',Q') == R(c,Q')R(c',Q)
        byc = {}
        for (c, Q) in keys:
            byc.setdefault(c, {})[Q] = chiZt[(c, Q)]
        cs = sorted(byc)
        for i, c1 in enumerate(cs):
            for c2 in cs[i + 1:]:
                common = sorted(set(byc[c1]) & set(byc[c2]))
                for j, Q1 in enumerate(common):
                    for Q2 in common[j + 1:]:
                        if byc[c1][Q1] * byc[c2][Q2] != byc[c1][Q2] * byc[c2][Q1]:
                            x3_bad += 1
        # column-pair proportionality census (how many column pairs are NOT proportional)
        nonprop = 0
        tot_cp = 0
        Qs = sorted({Q for (_, Q) in keys})
        for i, Q1 in enumerate(Qs):
            for Q2 in Qs[i + 1:]:
                common = [c for c in cs if Q1 in byc[c] and Q2 in byc[c]]
                if len(common) < 2:
                    continue
                tot_cp += 1
                vals = {(byc[c][Q1], byc[c][Q2]) for c in common}
                if len(vals) > 1:
                    # proportional iff all ratios equal: (v1,v2) pairs must be
                    # all equal or all negated
                    vs = sorted(vals)
                    if not (len(vs) == 1 or (len(vs) == 2 and vs[0][0] == -vs[1][0] and vs[0][1] == -vs[1][1])):
                        nonprop += 1

        # X4: closed-form hunt.
        # candidates: chi(Zt(c,Q)) =? (-1)^{f(c)} * eps-like(Q-c, d-c-Q)
        # first: dump small q matrices for eyeball
        # test A: chi(Zt) == (-1)^c * eps[(Q-c)] * eps[(d-c-Q)] * const?
        eps = r['eps']
        x4a_bad = x4a_tot = 0
        consts = set()
        for (c, Q) in keys:
            u1 = (Q - c) % (q + 1)
            u2 = (d - c - Q) % (q + 1)
            if u1 == 0 or u2 == 0 or u1 > q or u2 > q:
                continue
            e1 = eps.get(str(u1)); e2 = eps.get(str(u2))
            if e1 in (None, 0) or e2 in (None, 0):
                continue
            x4a_tot += 1
            cand = ((-1) ** c) * e1 * e2
            consts.add(chiZt[(c, Q)] * cand)
        # test B: rank-1 extraction: A(c) := chiZt(c,Q0), B(Q) := chiZt(c0,Q)/chiZt(c0,Q0)
        # (only meaningful if x3_bad == 0)

        # X5: R(a,P) = base(P)^eps1(a,sP); base = -chN*(-1)^{P+sP}
        R = {}
        for a in rows:
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                e1 = eps1[f"{a}|{Q}"]
                base = -chN * ((-1) ** ((P + Q) % 2))
                R[(a, P)] = (base ** e1) if e1 else 1
        x5_bad = 0
        a0 = rows[0]; P0 = pairs[0]
        for a in rows:
            for P in pairs:
                if R[(a, P)] * R[(a0, P0)] != R[(a, P0)] * R[(a0, P)]:
                    x5_bad += 1
        # also: (−1)^eps1 alone rank-1?
        x5b_bad = 0
        for a in rows:
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                v = (-1) ** eps1[f"{a}|{Q}"]
                v0a = (-1) ** eps1[f"{a0}|{s_map(P0, h, d, ncls)}"]
                v0P = (-1) ** eps1[f"{a0}|{Q}"]
                va0 = (-1) ** eps1[f"{a}|{s_map(P0, h, d, ncls)}"]
                if v * v0a != v0P * va0:
                    x5b_bad += 1

        print(f"q={q}: X1 t/tau bad={x1a}/{x1b} | X2 eps1-disc bad={x2_bad}/{x2_tot} (skip {x2_skip}) | "
              f"X3 chiZt rank1 bad={x3_bad} ({len(keys)} entries, nonprop col-pairs {nonprop}/{tot_cp}) | "
              f"X4a eps-form consts={sorted(consts)[:4]} (tot {x4a_tot}) | "
              f"X5 R rank1 bad={x5_bad}, (-1)^eps1 rank1 bad={x5b_bad}")


if __name__ == "__main__":
    main()
