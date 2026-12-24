#!/usr/bin/env python3
"""COMP closed-form verification + tangent column analysis.

COMP-CF (sec): S(a,P) = (-1)^{[crossed_a]} * g(P) with
  g(P) = gamma^{xi(P)} * (-1)^P * u[P] / (chN*Cq*(-1)^Q*(-1)^{[Q>d]}*u[P]^{xi(P)})
Verify per entry.

Tangent column (Q = tau_a, P = tau_{ra}):
  T3 = chN * (-1)^{m(P)+isB} * chi(k1) * vhat_a(tau_a) * vhat_a(ehat),
  ehat = (P+h) mod ncls in {tau_a, d-tau_a}.
  - census: which ehat occurs
  - does CPP-SEC extend to the tangent pair?
    vhat_a(tau_a)*vhat_a(d-tau_a) =? Cq*(-1)^{cls(Y1^a)}*(-1)^{tau_a}*(-1)^{[tau_a>d]}
  - per-entry T3-CF check on the tangent column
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
        vhat = r['vhat_vals']; T3 = r['T3']; cstar = r['cstar_gfq']
        Cq = -gam * chi(q, (cstar * ((q + 1) // 2)) % q) if cstar else None

        def vh(a, c):
            return vhat.get(f"{a}|{c}")

        comp_bad = comp_tot = 0
        tan_ehat_eq_tau = tan_ehat_eq_dtau = 0
        tan_cppsec_bad = tan_tot = 0
        tan_t3cf_bad = 0
        for a in rows:
            ra = rho[a]
            crossed = 1 if sig[str(a)] == 'swap' else 0
            cls2 = clsY[str(a)][0] if crossed else clsY[str(a)][1]
            rowfac = (-1) ** (cls2 + 1)
            ck1 = chi(q, kap[str(a)][0])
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
                    # sec: COMP-CF per entry
                    base = -chN * ((-1) ** ((P + Q) % 2))
                    S = sign_tf * ((base ** e1) if e1 else 1)
                    ux = u[str(P)] if xi[str(P)] else 1
                    g_P = (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] / (
                        chN * Cq * ((-1) ** Q) * (1 if Q <= d else -1) * ux)
                    if S != ((-1) ** crossed) * g_P:
                        comp_bad += 1
                    comp_tot += 1
                else:
                    # tangent column
                    ehat = (P + h) % ncls
                    if ehat == Q:
                        tan_ehat_eq_tau += 1
                    elif ehat == (d - Q) % ncls:
                        tan_ehat_eq_dtau += 1
                    # CPP-SEC extension at the tangent pair
                    vprod = vh(a, Q) * vh(a, (d - Q) % ncls)
                    rhs = Cq * (-1) ** clsY[str(a)][0] * ((-1) ** Q) * (1 if Q <= d else -1)
                    tan_tot += 1
                    if vprod != rhs:
                        tan_cppsec_bad += 1
                    # per-entry T3-CF on tangent column:
                    # T3 = chN*sign_tf*ck1*vhat(tau_a)*vhat(ehat)  (transfer form)
                    lhs = chN * sign_tf * ck1 * vh(a, Q) * vh(a, ehat)
                    rhs2 = ck1 * rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)]
                    if lhs != rhs2:
                        tan_t3cf_bad += 1
        print(f"q={q}: COMP-CF bad={comp_bad}/{comp_tot} | tangent: ehat=tau {tan_ehat_eq_tau}, "
              f"ehat=d-tau {tan_ehat_eq_dtau} | CPP-SEC-at-tangent bad={tan_cppsec_bad}/{tan_tot} | "
              f"tangent T3-CF bad={tan_t3cf_bad}")


if __name__ == "__main__":
    main()
