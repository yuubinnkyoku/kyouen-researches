#!/usr/bin/env python3
"""
K1451 independent verifier: re-checks the core K1451 claims with an
INDEPENDENT GF(2^h) implementation (reciprocal irreducible polynomials,
different from the probe's). For q = 2..32 checks:

V1  Lemma V: S cap delta(S) = empty for all 4-subsets of H.
V2  par2 delta-formula (1, s+t, s^2+st+t^2) [projectively].
V3  class totals uniform (delta-count per line):
    external (q+1)/3 [h odd] / 0 [h even]; tangent family through N:
    q(q-1)(q-2)/24 each; other secants (q-1)/3 [h even] / 0 [h odd].
V4  D5 spot values per category x class (per-line counts and the two
    par2-image bijection sizes).
V5  sum identity = C(q+2,4).
"""
import json, os
from itertools import combinations

# reciprocal irreducible polynomials (independent of probe's list)
IRRED_INV = {1: 0b11, 2: 0b111, 3: 0b1101, 4: 0b11001,
             5: 0b101001, 6: 0b1101101}


class GF2:
    def __init__(self, h):
        self.h = h
        self.q = 1 << h
        self.mod = IRRED_INV[h]
        q = self.q
        if h == 1:
            # GF(2): trivial field, no generator needed
            self.exp = [1]
            self.log = {1: 0}
            self.ord = 1
            self.inv_t = [0, 1]
            return
        exp = [0] * (2 * q)
        x = 1
        for i in range(2 * q - 1):
            exp[i] = x
            x = self._rawmul(x, 2)
            if x == 1:
                self.ord = i + 1
                break
        else:
            raise AssertionError("no cycle")
        if self.ord != q - 1:
            # 2 is not primitive under this modulus: find a primitive g
            for g in range(3, q):
                x, o = g, 1
                while True:
                    x = self._rawmul(x, g)
                    if x == g:
                        break
                    o += 1
                if o == q - 1:
                    break
            else:
                raise AssertionError("no primitive element")
            x = 1
            for i in range(q - 1):
                exp[i] = x
                x = self._rawmul(x, g)
            self.ord = q - 1
        log = {}
        for i in range(self.ord):
            log[exp[i]] = i
        self.exp, self.log = exp, log
        self.inv_t = [0] + [exp[(self.ord - log[a]) % self.ord]
                            for a in range(1, q)]

    def _rawmul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & self.q:
                a ^= self.mod
        return r

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.ord]


def main():
    res = {"checks": [], "pass": True}

    def chk(name, ok, detail):
        res["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            res["pass"] = False
            print("FAIL:", name, detail)

    for h in range(1, 6):
        F = GF2(h)
        q = F.q
        pts = [(F.mul(t, t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
        n = len(pts)
        INF_i, N_i = n - 2, n - 1

        def norm(v):
            k = next(c for c in v if c)
            ik = F.inv_t[k]
            return (F.mul(v[0], ik), F.mul(v[1], ik), F.mul(v[2], ik))

        def cross(p, r):
            m = F.mul
            return (m(p[1], r[2]) ^ m(p[2], r[1]),
                    m(p[2], r[0]) ^ m(p[0], r[2]),
                    m(p[0], r[1]) ^ m(p[1], r[0]))

        def inc(pt, L):
            m = F.mul
            return (m(pt[0], L[0]) ^ m(pt[1], L[1]) ^ m(pt[2], L[2])) == 0

        pair = {}
        for i, j in combinations(range(n), 2):
            pair[(i, j)] = cross(pts[i], pts[j])
        all_lines = {norm((x, y, z))
                     for x in range(q) for y in range(q) for z in range(q)
                     if (x, y, z) != (0, 0, 0)}
        sec = {norm(v) for v in pair.values()}
        ext = all_lines - sec
        tang, both, chords, infl = set(), set(), set(), set()
        for L in sec:
            hn, hi = inc(pts[N_i], L), inc(pts[INF_i], L)
            if hn and hi:
                both.add(L)
            elif hn:
                tang.add(L)
            elif hi:
                infl.add(L)
            else:
                chords.add(L)
        tang_all = tang | both
        nonN = chords | infl

        V1 = V2 = True
        cat_line = {}
        for quad in combinations(range(n), 4):
            i, j, k, l = quad
            a = pair[(min(i, j), max(i, j))]
            b = pair[(min(k, l), max(k, l))]
            D1 = cross(a, b)
            c = pair[(min(i, k), max(i, k))]
            d = pair[(min(j, l), max(j, l))]
            D2 = cross(c, d)
            dl = norm(cross(D1, D2))
            if any(inc(pts[t], dl) for t in quad):
                V1 = False
            cat = ("par2" if INF_i in quad and N_i in quad else
                   "par3N" if N_i in quad else
                   "par3I" if INF_i in quad else "par4")
            cat_line[(cat, dl)] = cat_line.get((cat, dl), 0) + 1
            if cat == "par2":
                s, t = sorted(x for x in quad if x < q)
                if dl != norm((1, s ^ t,
                               F.mul(s ^ t, s ^ t) ^ F.mul(s, t))):
                    V2 = False
        chk(f"V1_lemmaV_q{q}", V1, {})
        chk(f"V2_par2_formula_q{q}", V2, {})

        hodd = h % 2 == 1
        c_ext = (q + 1) // 3 if hodd else 0
        c_tang = q * (q - 1) * (q - 2) // 24
        c_sec = 0 if hodd else (q - 1) // 3
        tot = {}
        for (c, L), v in cat_line.items():
            tot[L] = tot.get(L, 0) + v
        ok3 = (all(tot.get(L, 0) == c_ext for L in ext)
               and all(tot.get(L, 0) == c_tang for L in tang_all)
               and all(tot.get(L, 0) == c_sec for L in nonN))
        chk(f"V3_class_totals_q{q}", ok3,
            {"ext": c_ext, "tang": c_tang, "sec": c_sec})
        ok4 = True
        for L in ext:
            v = cat_line.get(("par3N", L), 0)
            if v != ((q - 2) // 3 if hodd else 0):
                ok4 = False
        for L in chords:
            if cat_line.get(("par3N", L), 0) != (0 if hodd else (q - 4) // 3):
                ok4 = False
        for L in infl:
            if cat_line.get(("par3N", L), 0) != \
                    (0 if hodd else (q - 4) // 3 + 1):
                ok4 = False
        for L in tang_all - both:
            if cat_line.get(("par3I", L), 0) != (q - 1) * (q - 2) // 6:
                ok4 = False
            if cat_line.get(("par4", L), 0) != \
                    (q - 1) * (q - 2) * (q - 4) // 24:
                ok4 = False
        for L in both:
            if cat_line.get(("par3I", L), 0) != 0:
                ok4 = False
            if cat_line.get(("par4", L), 0) != q * (q - 1) * (q - 2) // 24:
                ok4 = False
        par2_img = {L for (c, L) in cat_line if c == "par2"}
        par2_inj = all(v == 1 for (c, L), v in cat_line.items() if c == "par2")
        exp_img = ext if hodd else chords
        ok4 = ok4 and par2_img == exp_img and par2_inj
        chk(f"V4_category_values_q{q}", ok4, {"par2_image": len(par2_img)})
        s5 = (len(ext) * c_ext + len(tang_all) * c_tang + len(nonN) * c_sec)
        chk(f"V5_sum_q{q}", s5 == (q + 2) * (q + 1) * q * (q - 1) // 24,
            {"sum": s5})

    out = json.dumps(res, sort_keys=True, indent=1, ensure_ascii=True)
    os.makedirs("out", exist_ok=True)
    with open("out/verify_delta.json", "w", newline="\n") as f:
        f.write(out + "\n")
    print("VERIFY", "ALL_OK" if res["pass"] else "FAIL",
          sum(1 for c in res["checks"] if c["ok"]), "/",
          len(res["checks"]))


if __name__ == "__main__":
    main()
