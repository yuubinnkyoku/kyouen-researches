#!/usr/bin/env python3
"""Assembly residual probe v2: careful sec-only rank-1 test.

Per-entry pieces (all verified against extract data):
  CPP LHS = chN * sign_tf * V_a(Q) * u[Q]^e1 * u[P]^e2   (Q = sP)
  CPP-SEC: V_a(Q) = Cq * (-1)^{cls(Y1^a)} * (-1)^Q * (-1)^{[Q>d]} * (-1)^e1
  EPS-XOR + PAIR-UW: u[Q]^e1 u[P]^e2 = (chN (-1)^{P+Q})^e1 * u[P]^xi(P)
  => S(a,P) := sign_tf * (-chN (-1)^{P+Q})^{e1(a,Q)}  must be rank-1 on SEC
     entries (Q != tau_a), if CPP holds per-entry and CPP-SEC holds per-entry.

Checks:
  B1: CPP per-entry (sec entries only)
  B2: CPP-SEC per-entry (sec entries)
  B3: S rank-1 over sec-only quadruples
  B4: S factor identification vs named row/pair quantities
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
        chN = r['chN']; gam = r['gamma_q']
        eps1 = r['eps1']; xi = r['xi']; u = r['u']
        secdata = r['secdata']; clsY = r['clsY']; sig = r['sig']
        kap = r['kappa']; tau_of = r['tau_of']; rho = r['rho']
        vhat = r['vhat_vals']; cstar = r['cstar_gfq']
        Cq = -gam * chi(q, (cstar * ((q + 1) // 2)) % q) if cstar else None

        def vh(a, c):
            return vhat.get(f"{a}|{c}")

        def V_a(a, Q):
            return vh(a, Q) * vh(a, (d - Q) % ncls)

        b1_bad = b1_tot = 0
        b2_bad = b2_tot = 0
        S = {}
        secset = set()
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if P == tau_of[ra]:
                    m = 1 if (P + h) >= ncls else 0
                    isB = 1 if clsY[str(ra)][0] == P else 0
                    sign_tf = (-1) ** (m + isB)
                else:
                    c2 = secdata[f"{ra}|{P}"][0]
                    m = 1 if (c2 + h) >= ncls else 0
                    sign_tf = (-1) ** (m + crossed)
                e1 = eps1[f"{a}|{Q}"]
                e2 = 0 if secdata[f"{ra}|{P}"][0] == P else 1
                if Q != tau_of[a]:
                    # SEC entry for the a-side
                    secset.add((a, P))
                    base = -chN * ((-1) ** ((P + Q) % 2))
                    S[(a, P)] = sign_tf * ((base ** e1) if e1 else 1)
                    # B2: CPP-SEC per entry
                    lhs2 = V_a(a, Q) * ((-1) ** e1)
                    rhs2 = Cq * (-1) ** clsY[str(a)][0] * (-1) ** Q * (1 if Q <= d else -1)
                    b2_tot += 1
                    if lhs2 != rhs2:
                        b2_bad += 1
                    # B1: CPP per entry (sec a-side; ra-side may be tangent, ok:
                    # the formula below is valid for both ra-side cases)
                    lhs = chN * sign_tf * V_a(a, Q) * ((u[str(Q)] ** e1) if e1 else 1) * ((u[str(P)] ** e2) if e2 else 1)
                    rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)]
                    b1_tot += 1
                    if lhs != rhs:
                        b1_bad += 1
        # B3: rank-1 over sec-only quadruples
        b3_bad = b3_tot = 0
        seclist = sorted(secset)
        for i, (a1, P1) in enumerate(seclist):
            for (a2, P2) in seclist[i + 1:]:
                if a1 == a2 or P1 == P2:
                    continue
                if (a1, P2) in secset and (a2, P1) in secset:
                    b3_tot += 1
                    if S[(a1, P1)] * S[(a2, P2)] != S[(a1, P2)] * S[(a2, P1)]:
                        b3_bad += 1
        print(f"q={q}: B1 CPP bad={b1_bad}/{b1_tot} | B2 CPP-SEC bad={b2_bad}/{b2_tot} | "
              f"B3 S rank1 bad={b3_bad}/{b3_tot} | Cq={Cq}")
        # B4: factor identification for small q
        if q in (5, 7, 11):
            a0 = rows[0]
            P0 = None
            for P in pairs:
                if (a0, P) in secset:
                    P0 = P
                    break
            f = {a: S[(a, P0)] for a in rows if (a, P0) in secset}
            g = {P: S[(a0, P)] for P in pairs if (a0, P) in secset}
            print("  f(a)=", f)
            print("  g(P)=", g)
            print("  tau=", tau_of, " xi=", xi)


if __name__ == "__main__":
    main()
