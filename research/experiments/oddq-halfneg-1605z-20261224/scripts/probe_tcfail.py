#!/usr/bin/env python3
"""TAN-CF failure-pattern probe (1605z): at q where chi(c*/2)=+1 (e.g. 29,
31), TAN-CF fails on some tangent entries. Identify the correction.

Per tangent entry (row a, its tangent P with s(P) = tau_a):
  prod = vhat_a(tau_a) * vhat_a(ehat),  ehat = (P+h) % ncls
  rhs  = (-1)^{cls(Y_{sigma(2)})+1} * gamma^{xi(P)} * (-1)^P * u[P]
         * chN * (-1)^{m2+isB}
  ratio = prod * rhs  (+1 = pass)
Candidates: ratio == (-chi(c*/2))^{xi(P)}?  == (-1)^{xi}?  isB/cls pattern?
"""
import sys
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from oddq_census_q19 import apply_patch
_F5 = ONM.GF4(5)
apply_patch(_F5)
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    return min((P + h) % ncls, (d - P - h) % ncls)


def main():
    for q in [int(x) for x in sys.argv[1:]] or [29]:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        rows = r['rows']; pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        xi = r['xi']; u = r['u']
        tau_of = r['tau_of']; rho = r['rho']; sig = r['sig']
        clsY = r['clsY']; vhat = r['vhat_vals']
        cstar = r['cstar_gfq']
        chi_csh = chi(q, (cstar * ((q + 1) // 2)) % q)
        print(f"q={q} d={d} chi(c*/2)={chi_csh} chN={chN} gamma={gam}")
        rows_out = []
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
                v1 = vhat.get(f"{a}|{Q}"); v2 = vhat.get(f"{a}|{ehat}")
                if v1 is None or v2 is None:
                    print(f"  row {a}: vhat None at tau/ehat")
                    continue
                prod = v1 * v2
                rhs = rowfac * (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] \
                    * chN * ((-1) ** (m2 + isB))
                ratio = prod * rhs
                x = xi[str(P)]
                cands = {
                    '(-chi_csh)^xi': ((-chi_csh) ** x),
                    '(-1)^xi': ((-1) ** x),
                    'chi_csh': chi_csh,
                    '-chi_csh': -chi_csh,
                    '1': 1,
                }
                fits = [k for k, v in cands.items() if v == ratio]
                rows_out.append((a, crossed, P, x, isB, m2, ratio, fits))
                print(f"  row {a:>2} crossed={crossed} P={P:>2} xi={x} isB={isB} "
                      f"m2={m2} ratio={ratio:+d} fits={fits}")
        # uniform correction?
        ratios = set(rt for *_, rt, _ in rows_out)
        print(f"  distinct ratios: {sorted(ratios)}")
        bad = [ro for ro in rows_out if ro[6] == -1]
        print(f"  failures: {len(bad)}/{len(rows_out)}; failing xi values: "
              f"{sorted(set(ro[3] for ro in bad))}, isB: "
              f"{sorted(set(ro[4] for ro in bad))}")


if __name__ == "__main__":
    main()
