#!/usr/bin/env python3
"""Tangent column closed form: identify vhat_a(tau_a)*vhat_a(ehat).

On tangent entries (Q = tau_a, P = tau_{ra}, ehat = (P+h) mod ncls):
  T3 = chN * (-1)^{m+isB} * chi(k1) * vhat_a(tau_a) * vhat_a(ehat)
  T3-CF: T3 = chi(k1) * (-1)^{cls(Y_{sigma(2)})+1} * gamma^{xi} * (-1)^P * u[P]
So vhat_a(tau_a)*vhat_a(ehat) = (-1)^{cls(Y_{sigma(2)})+1} * gamma^{xi} * (-1)^P
   * u[P] * chN * (-1)^{m+isB}
This is a closed form already (all named). Verify per entry (TAN-CF).
Also: compare against CPP-SEC form to find the correction pattern:
  ratio = vhat(tau_a)*vhat(ehat) / [Cq*(-1)^{cls(Y1)}*(-1)^Q*(-1)^{[Q>d]}]
  and census ratio vs isB / ehat==tau.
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
        xi = r['xi']; u = r['u']
        clsY = r['clsY']; sig = r['sig']
        kap = r['kappa']; tau_of = r['tau_of']; rho = r['rho']
        vhat = r['vhat_vals']; cstar = r['cstar_gfq']
        Cq = -gam * chi(q, (cstar * ((q + 1) // 2)) % q) if cstar else None

        def vh(a, c):
            return vhat.get(f"{a}|{c}")

        tancf_bad = tan_tot = 0
        ratio_census = {}
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q != tau_of[a]:
                    continue
                # tangent entry: P == tau_{ra}
                m = 1 if (P + h) >= ncls else 0
                isB = 1 if clsY[str(ra)][0] == P else 0
                ehat = (P + h) % ncls
                prod = vh(a, Q) * vh(a, ehat)
                # TAN-CF closed form
                rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] * chN * ((-1) ** (m + isB))
                tan_tot += 1
                if prod != rhs:
                    tancf_bad += 1
                # ratio vs CPP-SEC form
                cppsec = Cq * (-1) ** clsY[str(a)][0] * ((-1) ** Q) * (1 if Q <= d else -1)
                rat = prod * cppsec  # prod / cppsec (both +-1)
                key = (isB, 1 if ehat == Q else 0, rat)
                ratio_census[key] = ratio_census.get(key, 0) + 1
        print(f"q={q}: TAN-CF bad={tancf_bad}/{tan_tot} | (isB, ehat==tau, ratio)-census={dict(sorted(ratio_census.items()))}")


if __name__ == "__main__":
    main()
