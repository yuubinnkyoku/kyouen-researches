#!/usr/bin/env python3
"""Fresh anchored sweep for AG(2,3)/Hesse embeddings in PG(2,q).

Independent implementation (vs K1383's published JS search):
- anchors a=(1,0,0), b=(0,1,0), d=(0,0,1)
- c=(1,g,0), g_=(1,0,d_), e=(1+t, g, t*d_)
- f = (b x g_) x (d x e), h = (a x f) x (b x e), i = (a x e) x (b x d)
- valid iff: 12 designated triples collinear, 36 pairs distinct,
  the other 72 triples non-collinear (=> every line meets S in {0,1,3},
  3-point lines exactly the designated ones, STS pair covering).
Reports per-q: per-(g,d_) count of valid e (uniformity), anchored total,
formula total |PGL(3,q)|*m/432, and cross-check t^2+t+1=0 on valid candidates.
"""
import sys
from fields import PrimeField, ExtField

QS = {
    3: ("prime", 3, None),
    4: ("ext", 2, (1, 1, 1)),
    5: ("prime", 5, None),
    7: ("prime", 7, None),
    8: ("ext", 2, (1, 1, 0, 1)),
    9: ("ext", 3, (1, 0, 1)),
    11: ("prime", 11, None),
    13: ("prime", 13, None),
    16: ("ext", 2, (1, 1, 0, 0, 1)),
    17: ("prime", 17, None),
    19: ("prime", 19, None),
    23: ("prime", 23, None),
    25: ("ext", 5, (2, 0, 1)),
    27: ("ext", 3, (1, 2, 0, 1)),
    32: ("ext", 2, (1, 0, 1, 0, 0, 1)),
}

PUBLISHED = {3: 13, 4: 280, 5: 0, 7: 26068, 8: 0, 9: 98280, 11: 0, 13: 3752476}


def makeF(q):
    kind, p, irr = QS[q]
    return PrimeField(p) if kind == "prime" else ExtField(p, irr)


class Sweep:
    def __init__(self, q):
        self.q = q
        self.F = makeF(q)
        F = self.F
        self.one = 1 if isinstance(F, PrimeField) else (1,)
        self.zero = 0 if isinstance(F, PrimeField) else (0,)
        self.nelts = F.size
        # element list with 0 first
        if isinstance(F, PrimeField):
            self.elts = list(range(F.p))
        else:
            self.elts = list(F.elts())
            # normalize order: put (0,) first
            self.elts.sort(key=lambda x: (0 if x == (0,) else 1,))
        self.idx = {e: i for i, e in enumerate(self.elts)}

    # point = (x,y,z) tuple of field elements
    def cross(self, P, Q):
        F = self.F
        return (F.sub(F.mul(P[1], Q[2]), F.mul(P[2], Q[1])),
                F.sub(F.mul(P[2], Q[0]), F.mul(P[0], Q[2])),
                F.sub(F.mul(P[0], Q[1]), F.mul(P[1], Q[0])))

    def det3(self, P, Q, R):
        F = self.F
        t = self.zero
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            term = F.mul(F.mul(P[i], Q[j]), R[k])
            t = F.add(t, term)
            term2 = F.mul(F.mul(P[i], Q[k]), R[j])
            t = F.sub(t, term2)
        return t

    def iszero(self, v):
        return v == self.zero or (isinstance(v, tuple) and not any(c != 0 for c in v))

    def run(self):
        F, one, zero = self.F, self.one, self.zero
        q = self.q
        a = (one, zero, zero)
        b = (zero, one, zero)
        d = (zero, zero, one)
        nonzero = [e for e in self.elts if not self.iszero(e)]
        assert len(nonzero) == q - 1
        DESIGN = [("a","b","c"),("d","e","f"),("g","h","i"),
                  ("a","d","g"),("b","e","h"),("c","f","i"),
                  ("a","e","i"),("b","f","g"),("c","d","h"),
                  ("a","f","h"),("b","d","i"),("c","e","g")]
        # combinatorial check: the 12 triples cover all 36 pairs exactly once
        pairs = {}
        for tri in DESIGN:
            for x in range(3):
                for y in range(x + 1, 3):
                    pr = tuple(sorted((tri[x], tri[y])))
                    pairs[pr] = pairs.get(pr, 0) + 1
        assert len(pairs) == 36 and all(v == 1 for v in pairs.values()), "STS check"
        allnames = "abcdefghi"
        ALL_TRIPLES = [(allnames[x], allnames[y], allnames[z])
                       for x in range(9) for y in range(x + 1, 9)
                       for z in range(y + 1, 9)]
        design_set = set(tuple(sorted(t)) for t in DESIGN)
        others = [t for t in ALL_TRIPLES if tuple(sorted(t)) not in design_set]
        assert len(ALL_TRIPLES) == 84 and len(others) == 72

        per_gd = {}
        anchored = 0
        t_of_valid = set()
        for gm in nonzero:
            c = (one, gm, zero)
            for dm in nonzero:
                g_ = (one, zero, dm)
                cnt = 0
                for t in nonzero:
                    e = (F.add(one, t), gm, F.mul(t, dm))
                    f = self.cross(self.cross(b, g_), self.cross(d, e))
                    h = self.cross(self.cross(a, f), self.cross(b, e))
                    i = self.cross(self.cross(a, e), self.cross(b, d))
                    # quick filter: the 3 condition dets
                    if not self.iszero(self.det3(g_, h, i)):
                        continue
                    if not self.iszero(self.det3(c, f, i)):
                        continue
                    if not self.iszero(self.det3(c, d, h)):
                        continue
                    pts = {"a": a, "b": b, "c": c, "d": d, "e": e,
                           "f": f, "g": g_, "h": h, "i": i}
                    ok = True
                    # all 12 designated collinear
                    for tri in DESIGN:
                        if not self.iszero(self.det3(pts[tri[0]], pts[tri[1]], pts[tri[2]])):
                            ok = False
                            break
                    if not ok:
                        continue
                    # distinctness
                    for x in range(9):
                        if not ok:
                            break
                        for y in range(x + 1, 9):
                            L = self.cross(pts[allnames[x]], pts[allnames[y]])
                            if all(self.iszero(comp) for comp in L):
                                ok = False
                                break
                    if not ok:
                        continue
                    # other 72 triples non-collinear
                    for tri in others:
                        if self.iszero(self.det3(pts[tri[0]], pts[tri[1]], pts[tri[2]])):
                            ok = False
                            break
                    if not ok:
                        continue
                    cnt += 1
                    # consistency: t^2+t+1 = 0 (theorem cross-check)
                    t2 = F.add(F.add(F.mul(t, t), t), one)
                    assert self.iszero(t2), "valid candidate with t^2+t+1 != 0"
                    t_of_valid.add(self.idx[t])
                per_gd[(self.idx[gm], self.idx[dm])] = cnt
                anchored += cnt
        counts = set(per_gd.values())
        # count formula
        N = q * q + q + 1
        m_obs = (anchored // ((q - 1) * (q - 1))) if (q - 1) > 0 else 0
        assert anchored == m_obs * (q - 1) ** 2 or len(counts) > 1
        pgl = (q * q * q) * (q + 1) * (q - 1) ** 2 * (q * q + q + 1)
        total = pgl * (anchored // ((q - 1) ** 2)) // 432 if anchored else 0
        # careful: anchored/((q-1)^2) = m(q); total = N(N-1)(N-q-1)*(q-1)^2*m/432
        return {
            "q": q, "anchored": anchored, "per_gd_counts": sorted(counts),
            "m": anchored // ((q - 1) ** 2) if anchored == (q - 1) ** 2 * (anchored // (q - 1) ** 2) else None,
            "uniform": len(counts) == 1,
            "total": total,
            "valid_t_indices": sorted(t_of_valid),
            "pgl": pgl,
        }


def main():
    import json
    out = {}
    for q in sorted(QS):
        if len(sys.argv) > 1:
            qs = [int(x) for x in sys.argv[1:]]
        else:
            qs = sorted(QS)
        if q not in qs:
            continue
        r = Sweep(q).run()
        m = r["anchored"] // (r["q"] - 1) ** 2 if r["anchored"] == (r["q"] - 1) ** 2 * (r["anchored"] // (r["q"] - 1) ** 2) else "?"
        print("q=%d anchored=%d uniform=%s counts=%s m=%s total=%d%s" % (
            q, r["anchored"], r["uniform"], r["per_gd_counts"][:5], m, r["total"],
            ("  [matches K1383 published %d]" % PUBLISHED[q]) if q in PUBLISHED and PUBLISHED[q] == r["total"] else
            ("  [MISMATCH vs published %d]" % PUBLISHED[q]) if q in PUBLISHED else ""))
        out[str(q)] = {k: v for k, v in r.items()}
    with open("sweep_results.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("written sweep_results.json")


if __name__ == "__main__":
    main()
