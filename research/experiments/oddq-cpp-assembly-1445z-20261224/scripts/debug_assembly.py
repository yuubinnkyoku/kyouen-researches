#!/usr/bin/env python3
"""Debug the transfer reconstruction against E, piece by piece, q=5."""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    i1 = (P + h) % ncls
    i2 = (d - P - h) % ncls
    return min(i1, i2)


def main():
    q = 5
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    rows = r['rows']; pairs = r['pair_reps']
    chN = r['chN']; gam = r['gamma_q']
    eps1 = r['eps1']; xi = r['xi']; u = r['u']
    secdata = r['secdata']; clsY = r['clsY']; sig = r['sig']
    kap = r['kappa']; tau_of = r['tau_of']; rho = r['rho']
    vhat = r['vhat_vals']; E = r['E']; T3 = r['T3']
    print("extract check counters: c1_bad", r['c1_bad'], "c3_bad", r['c3_bad'],
          "c4_bad", r['c4_bad'], "c5_bad", r['c5_bad'], "c6_bad", r['c6_bad'])
    print("gamma_q", gam, "chN", chN, "xi", xi, "u", u)
    print("tau_of", tau_of, "rho", rho)
    print("sig", sig, "clsY", clsY, "kap", kap)

    def vh(a, c):
        return vhat.get(f"{a}|{c}")

    for a in rows:
        ra = rho[a]
        crossed = 1 if sig[str(a)] == 'swap' else 0
        ck1 = chi(q, kap[str(a)][0])
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            # D1: E[a][Q] == vhat(a, sc1)*u[Q]^eps1(a,Q)
            sc1, ec1 = secdata[f"{a}|{Q}"]
            e1 = eps1[f"{a}|{Q}"]
            d1 = vh(a, sc1) * ((u[str(Q)] ** e1) if e1 else 1)
            ok1 = (d1 == E[f"{a}|{Q}"])
            # D2: E[ra][P] transfer
            if P == tau_of[ra]:
                m = 1 if (P + h) >= ncls else 0
                isB = 1 if clsY[str(ra)][0] == P else 0
                ehat = (P + h) % ncls
                d2 = chN * ((-1) ** (m + isB)) * ck1 * vh(a, ehat)
                tag = "TAN"
            else:
                c2 = secdata[f"{ra}|{P}"][0]
                m = 1 if (c2 + h) >= ncls else 0
                e2 = 0 if c2 == P else 1
                # ec for row a: secclasses(a, Q)[1]
                d2 = chN * ((-1) ** (m + crossed)) * ck1 * vh(a, ec1) * ((u[str(P)] ** e2) if e2 else 1)
                tag = "SEC"
            ok2 = (d2 == E[f"{ra}|{P}"])
            print("a=%s P=%s Q=%s %s: D1 %s (E[a][Q]=%s, d1=%s) D2 %s (E[ra][P]=%s, d2=%s)" % (
                a, P, Q, tag, 'OK' if ok1 else 'BAD', E["%s|%s" % (a, Q)], d1,
                'OK' if ok2 else 'BAD', E["%s|%s" % (ra, P)], d2))
            if not (ok1 and ok2):
                # T3 direct comparison
                lhs = d1 * d2
                print(f"   T3={T3[f'{a}|{P}']} lhs={lhs}")


if __name__ == "__main__":
    main()
