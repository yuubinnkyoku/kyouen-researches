"""EXACT analysis of the 3-valued case for H_3 (q=7).

If x in R^400 satisfies H_3 (A x^{oj} = 3*1, j=1,2,3) and takes exactly three
distinct real values a,b,c, then on each line L the counts
m = (m_a, m_b, m_c) satisfy  sum m_i a_i^j = 3  (j=0,1,2,3).
For fixed distinct (a,b,c) the three equations j=0,1,2 give a Vandermonde system,
hence m is UNIQUE and therefore the SAME on every line.  So a 3-valued H_3
solution forces a partition of the point set into m_i-ovoids.

This script enumerates the integer triples m (sum 8) and solves the moment
system  sum_i m_i a_i^j = 3 (j=1,2,3)  exactly (Groebner + real root count).
"""
import itertools
import json

import sympy as sp

a, b, c = sp.symbols("a b c", real=True)


def moment_system(m):
    vals = (a, b, c)
    eqs = []
    for j in (1, 2, 3):
        eqs.append(sp.expand(sum(m[i] * vals[i] ** j for i in range(3)) - 3))
    return eqs


def solve_triple(m):
    """Return dict describing all real solutions of the moment system."""
    eqs = moment_system(m)
    G = sp.groebner(eqs, a, b, c, order="lex")
    unis = [p for p in G.polys if p.as_expr().free_symbols <= {c}
            and p.degree() > 0]
    info = {"m": list(m), "basis": [sp.sstr(p.as_expr()) for p in G.polys],
            "dim": len(G.polys) == 0}
    sols = []
    if unis:
        pc = sp.Poly(unis[0].as_expr(), c)
        nreal = pc.count_roots()
        info["elim_poly_in_c"] = sp.sstr(pc.as_expr())
        info["n_real_roots_c"] = int(nreal)
        if nreal:
            for r in pc.nroots(n=40, maxsteps=200):
                if abs(sp.im(r)) > sp.Float(10) ** -30:
                    continue
                rr = sp.re(r)
                ab = sp.solve([sp.nsimplify(e.subs(c, rr)) for e in eqs[:2]], [a, b],
                              dict=True)
                for s in ab:
                    if a in s and b in s:
                        sols.append((complex(s[a]), complex(s[b]), complex(rr)))
    # de-duplicate (a,b,c) up to the symmetry of equal multiplicities
    uniq = []
    for s in sols:
        key = tuple(sorted((round(s[0].real, 20), round(s[1].real, 20), round(s[2].real, 20))))
        if key not in [u[0] for u in uniq]:
            uniq.append((key, s))
    real_ok = []
    for key, s in uniq:
        vals = list(key)
        res = max(abs(sum(m[i] * vals[i] ** j for i in range(3)) - 3) for j in (1, 2, 3))
        distinct = len(set(round(v, 15) for v in vals)) == 3
        real_ok.append({"values": vals, "distinct": distinct, "residual": res})
    info["solutions"] = real_ok
    return info


def main():
    out = []
    # multisets of length 3 (allowing zeros), sums to 8, sorted
    seen = set()
    for m in itertools.combinations_with_replacement(range(9), 3):
        if sum(m) != 8:
            continue
        seen.add(m)
    for m in sorted(seen):
        rec = {"m": list(m)}
        if m[0] == 8:
            rec["note"] = "1-valued (constant x=3/8): killed by p2"
            out.append(rec)
            continue
        if (m == (0, 0, 8)):
            out.append(rec)
            continue
        if m[0] == 0:
            rec["note"] = "2-valued: excluded by Theorem 3 (PROOF12) - H_3 forces 0/1"
            out.append(rec)
            continue
        if 1 in m and m != (0, 0, 8):
            rec["needs"] = "1-ovoid (does not exist at q=7: K1528 CP, K=50 INFEASIBLE)"
        if 3 in m:
            rec["needs"] = "3-ovoid (= the open question)"
        info = solve_triple(m)
        rec.update(info)
        out.append(rec)
        print(json.dumps(rec, ensure_ascii=False)[:1200])
        print()
    with open("threevalued.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
