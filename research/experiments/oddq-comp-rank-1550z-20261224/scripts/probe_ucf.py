#!/usr/bin/env python3
"""U-CF full test: does u[P] = (-1)^{[Q*>=h]+P+Q+[Q>d]} * chN * gamma_q * chi(c*/2)
hold for ALL pairs (both xi branches)?  Q = s_map(P), Q* = (d-Q)%ncls.

If yes on xi=1 pairs too, U-CF is a full closed form for the pair chart
product u[P] (previously only defined via the tangent row's deltas, and
constrained only by PAIR-UW u[P]u[sP]=chN(-1)^{P+sP}).
Also cross-check with PAIR-UW: u[P]*u[sP] == chN*(-1)^{P+sP}.
"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def s_map(P, h, d, ncls):
    return min((P + h) % ncls, (d - P - h) % ncls)


def main():
    primes = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23]
    for q in primes:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        xi = r['xi']; u = r['u']
        cstar = r['cstar_gfq']
        chi_csh = chi(q, (cstar * ((q + 1) // 2)) % q)
        C = chN * gam * chi_csh
        ucf_bad = uw_bad = x1_bad = 0
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            Qs = (d - Q) % ncls
            ucf = ((-1) ** ((1 if Qs >= h else 0) + P + Q + (1 if Q > d else 0))) * C
            if u[str(P)] != ucf:
                ucf_bad += 1
                if xi[str(P)] == 1:
                    x1_bad += 1
            sP = s_map(P, h, d, ncls)
            if u[str(P)] * u[str(sP)] != chN * ((-1) ** ((P + sP) % 2)):
                uw_bad += 1
        print(f"q={q}: U-CF {ucf_bad}/{len(pairs)} (xi=1 fails {x1_bad})  PAIR-UW {uw_bad}")


if __name__ == "__main__":
    main()
