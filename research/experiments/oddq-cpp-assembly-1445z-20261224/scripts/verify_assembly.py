#!/usr/bin/env python3
"""Consolidated verifier for the 1445z assembly results (K3196).

Checks (all recomputed from the model, 1100z outputs not used):
  ZC  : ZT-CHAR closed form
        chi(Ztilde(c,Q)) = (-1)^{c+m} * chi(Cstar) * eps[u1] * eps[u2],
        m = [Q<c] + [c+Q>d], u1 = (Q-c) mod (q+1), u2 = (d-c-Q) mod (q+1)
  X1  : tangent condition t_a + t(tau_a) = 0 and t(tau_a) = t(d-tau_a)
  X2  : eps1(a,sP) = [gamma_q * (-1)^{sP} * chi(t_a + t(sP)) = -1]  (disc law)
  UC  : u[P]*u[sP] = chN*(-1)^{P+sP} = (-1)^{xi(P)}  (both conventions agree)
  B1  : CPP per-entry on sec a-side entries
  B2  : CPP-SEC per-entry on sec a-side entries
  B3  : S(a,P) rank-1 over sec-only quadruples
  CC  : COMP-CF per entry: S(a,P) = (-1)^{[crossed_a]} * g(P)
  TC  : TAN-CF per entry on the tangent column
"""
import sys
import json
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)


def sgn(x, q):
    v = x % q
    return 1 if v == 1 else -1


def main():
    primes = [int(x) for x in sys.argv[1:7]] or [5, 7, 11, 13, 17, 19, 23]
    out = {}
    for q in primes:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        rows = r['rows']; pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        eps1 = r['eps1']; xi = r['xi']; u = r['u']
        secdata = r['secdata']; clsY = r['clsY']; sig = r['sig']
        kap = r['kappa']; tau_of = r['tau_of']; rho = r['rho']
        vhat = r['vhat_vals']; Zt = r['Zt']; eps = r['eps']
        ta = r['ta']; tgl = r['tgl']; cstar = r['cstar_gfq']; Cstar = r['Cstar']
        chiC = chi(q, Cstar) if Cstar not in (None, 0) else None
        Cq = -gam * chi(q, (cstar * ((q + 1) // 2)) % q) if cstar else None
        c = {}

        # ZC
        zc_bad = zc_tot = 0
        for cc in range(ncls):
            for Q in pairs:
                if Q == cc or Q == (d - cc) % ncls:
                    continue
                z = Zt[f"{cc}|{Q}"]
                if z in (None, 0):
                    continue
                u1 = (Q - cc) % (q + 1); u2 = (d - cc - Q) % (q + 1)
                if u1 == 0 or u2 == 0 or u1 > q or u2 > q:
                    continue
                e1 = eps.get(str(u1)); e2 = eps.get(str(u2))
                if e1 in (None, 0) or e2 in (None, 0):
                    continue
                m = (u1 + u2 - (d - 2 * cc)) // (q + 1)
                pred = sgn(((-1) ** (cc + m)) * ((e1 * e2) % q), q) * chiC
                zc_tot += 1
                if chi(q, z) != pred:
                    zc_bad += 1
        c['zc_bad'] = zc_bad; c['zc_tot'] = zc_tot

        # X1
        x1a = x1b = 0
        for a in rows:
            if (ta[str(a)] + tgl[str(tau_of[a])]) % q != 0:
                x1a += 1
            if tgl[str(tau_of[a])] != tgl[str((d - tau_of[a]) % ncls)]:
                x1b += 1
        c['x1_bad'] = x1a + x1b

        # X2 + UC
        x2_bad = x2_tot = 0
        uc_bad = 0
        for a in rows:
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q != tau_of[a]:
                    tt = (ta[str(a)] + tgl[str(Q)]) % q
                    if tt != 0:
                        pred = 1 if (gam * ((-1) ** Q) * chi(q, tt)) == -1 else 0
                        x2_tot += 1
                        if pred != eps1[f"{a}|{Q}"]:
                            x2_bad += 1
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            prod = u[str(P)] * u[str(Q)]
            if prod != chN * ((-1) ** ((P + Q) % 2)):
                uc_bad += 1
            if prod != (-1) ** xi[str(P)]:
                uc_bad += 10
        c['x2_bad'] = x2_bad; c['x2_tot'] = x2_tot; c['uc_bad'] = uc_bad

        # B1, B2, B3, CC
        def vh(a, cls):
            return vhat.get(f"{a}|{cls}")

        b1_bad = b1_tot = b2_bad = b2_tot = b3_bad = b3_tot = cc_bad = cc_tot = 0
        S = {}; secset = set()
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if P == tau_of[ra]:
                    m2 = 1 if (P + h) >= ncls else 0
                    isB = 1 if clsY[str(ra)][0] == P else 0
                    sign_tf = (-1) ** (m2 + isB)
                else:
                    c2 = secdata[f"{ra}|{P}"][0]
                    m2 = 1 if (c2 + h) >= ncls else 0
                    sign_tf = (-1) ** (m2 + crossed)
                e1 = eps1[f"{a}|{Q}"]
                e2 = 0 if secdata[f"{ra}|{P}"][0] == P else 1
                if Q != tau_of[a]:
                    secset.add((a, P))
                    base = -chN * ((-1) ** ((P + Q) % 2))
                    S[(a, P)] = sign_tf * ((base ** e1) if e1 else 1)
                    V = vh(a, Q) * vh(a, (d - Q) % ncls)
                    lhs2 = V * ((-1) ** e1)
                    rhs2 = Cq * (-1) ** clsY[str(a)][0] * ((-1) ** Q) * (1 if Q <= d else -1)
                    b2_tot += 1
                    if lhs2 != rhs2:
                        b2_bad += 1
                    lhs = chN * sign_tf * V * ((u[str(Q)] ** e1) if e1 else 1) * ((u[str(P)] ** e2) if e2 else 1)
                    rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)]
                    b1_tot += 1
                    if lhs != rhs:
                        b1_bad += 1
                    ux = u[str(P)] if xi[str(P)] else 1
                    g_P = (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] / (
                        chN * Cq * ((-1) ** Q) * (1 if Q <= d else -1) * ux)
                    cc_tot += 1
                    if S[(a, P)] != ((-1) ** crossed) * g_P:
                        cc_bad += 1
        seclist = sorted(secset)
        for i, (a1, P1) in enumerate(seclist):
            for (a2, P2) in seclist[i + 1:]:
                if a1 == a2 or P1 == P2:
                    continue
                if (a1, P2) in secset and (a2, P1) in secset:
                    b3_tot += 1
                    if S[(a1, P1)] * S[(a2, P2)] != S[(a1, P2)] * S[(a2, P1)]:
                        b3_bad += 1
        c['b1_bad'] = b1_bad; c['b1_tot'] = b1_tot
        c['b2_bad'] = b2_bad; c['b2_tot'] = b2_tot
        c['b3_bad'] = b3_bad; c['b3_tot'] = b3_tot
        c['cc_bad'] = cc_bad; c['cc_tot'] = cc_tot

        # TC
        tc_bad = tc_tot = 0
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q != tau_of[a]:
                    continue
                m2 = 1 if (P + h) >= ncls else 0
                isB = 1 if clsY[str(ra)][0] == P else 0
                ehat = (P + h) % ncls
                prod = vh(a, Q) * vh(a, ehat)
                rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] * chN * ((-1) ** (m2 + isB))
                tc_tot += 1
                if prod != rhs:
                    tc_bad += 1
        c['tc_bad'] = tc_bad; c['tc_tot'] = tc_tot
        c['Cq'] = Cq; c['chiCstar'] = chiC
        out[str(q)] = c
        print(f"q={q}: ZC {zc_bad}/{zc_tot} X1 {x1a+x1b} X2 {x2_bad}/{x2_tot} UC {uc_bad} "
              f"B1 {b1_bad}/{b1_tot} B2 {b2_bad}/{b2_tot} B3 {b3_bad}/{b3_tot} "
              f"CC {cc_bad}/{cc_tot} TC {tc_bad}/{tc_tot}")
    json.dump(out, open("outputs_assembly_q5_23.json", "w"), indent=1, sort_keys=True)
    print("written outputs_assembly_q5_23.json")


if __name__ == "__main__":
    main()
