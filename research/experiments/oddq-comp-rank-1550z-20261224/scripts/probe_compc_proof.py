#!/usr/bin/env python3
"""COMP-CF proof-structure probe (1550z session, discovery chain).

Derivation tested (all quantities from anchor_full.extract, recomputed):

  S(a,P) := (-1)^{m(c2)+crossed} * base^{eps1(a,Q)},  base = -chN*(-1)^{P+Q}
  COMP-CF claims S(a,P) = (-1)^{crossed} * g(P), i.e.
      X(a,P) := (-1)^{m(c2(ra,P))} * base^{eps1(a,Q)}  is a-independent.

  T1c (C3, K3183 proved): c2(ra,P) = ec1(a,Q) + h  (mod ncls)
  where ec1 = ext-class of pair Q in row a. Since eps1(a,Q)=0 <=>
  ec1 = (d-Q)%ncls and eps1(a,Q)=1 <=> ec1 = Q, and m(c) = [c >= h],
  2h = ncls:
      (-1)^{m(c2)} = (-1)^{1+m(ec1)}   (WRAP lemma, arithmetic)
  Hence  X(a,P) = X0(P) if eps1=0,  X1(P) if eps1=1, with
      X0(P) = -(-1)^{m((d-Q)%ncls)}
      X1(P) = (-1)^{m(Q)} * chN * (-1)^{P+Q}
  both PAIR-ONLY. Rank-1 (row-independence) of the assembly residual
  follows from T1c + wrap arithmetic + PAIR-EQ (X0 = X1).

Checks: D1 derivation, D2 PAIR-EQ (where both eps1 groups non-empty),
D3 G-EQ (g(P) = X0 = X1), D4 group sizes.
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
        rows = r['rows']; pairs = r['pair_reps']
        chN = r['chN']; gam = r['gamma_q']
        eps1 = r['eps1']; xi = r['xi']; u = r['u']
        secdata = r['secdata']; tau_of = r['tau_of']; rho = r['rho']
        cstar = r['cstar_gfq']
        Cq = -gam * chi(q, (cstar * ((q + 1) // 2)) % q)

        d1_bad = d2_bad = d3_bad = 0
        d2_tot = d3_tot = 0
        groups = {P: set() for P in pairs}
        X = {}
        for a in rows:
            ra = rho[a]
            for P in pairs:
                Q = s_map(P, h, d, ncls)
                if Q == tau_of[a]:
                    continue  # tangent entry, not in the sec CC domain
                c2 = secdata[f"{ra}|{P}"][0]
                m2 = 1 if c2 + h >= ncls else 0
                e1 = eps1[f"{a}|{Q}"]
                base = -chN * ((-1) ** ((P + Q) % 2))
                X[(a, P)] = ((-1) ** m2) * (base if e1 else 1)
                groups[P].add(e1)
        X0 = {}; X1 = {}
        for P in pairs:
            Q = s_map(P, h, d, ncls)
            X0[P] = -((-1) ** (1 if (d - Q) % ncls >= h else 0))
            X1[P] = ((-1) ** (1 if Q >= h else 0)) * chN * ((-1) ** ((P + Q) % 2))
        for (a, P), x in X.items():
            Q = s_map(P, h, d, ncls)
            e1 = eps1[f"{a}|{Q}"]
            pred = X0[P] if e1 == 0 else X1[P]
            if x != pred:
                d1_bad += 1
        both = 0
        for P in pairs:
            if len(groups[P]) == 2:
                both += 1
                d2_tot += 1
                if X0[P] != X1[P]:
                    d2_bad += 1
            Q = s_map(P, h, d, ncls)
            gP = (gam ** xi[str(P)]) * ((-1) ** P) * u[str(P)] / (
                chN * Cq * ((-1) ** Q) * (1 if Q <= d else -1) * (
                    u[str(P)] if xi[str(P)] else 1))
            gP = 1 if gP > 0 else -1
            d3_tot += 1
            if X0[P] != gP:
                d3_bad += 1
            if X1[P] != gP:
                d3_bad += 10
        print(f"q={q}: D1 {d1_bad}  PAIR-EQ {d2_bad}/{d2_tot} (both-groups {both}/{len(pairs)})  "
              f"G-EQ {d3_bad}/{d3_tot}  groupsizes " +
              " ".join(f"{len(groups[P])}" for P in pairs))


if __name__ == "__main__":
    main()
