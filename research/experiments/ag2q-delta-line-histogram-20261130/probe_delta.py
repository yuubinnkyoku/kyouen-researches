#!/usr/bin/env python3
"""
K1451 probe: diagonal-line structure of 4-subsets of the regular hyperoval.

H = {(t^2,t,1)} U {INF=(1,0,0), N=(0,1,0)} in PG(2,q), q=2^h. Every 4-subset
S (no 3 collinear) has exactly one diagonal line delta(S) (char 2: the three
diagonal points are collinear). Checks, for q = 2..64:

D1  Lemma V [EXHAUSTIVE]: S cap delta(S) = empty for ALL 4-subsets.
D2  delta(P(s),P(t),INF,N) = (1, s+t, s^2+st+t^2) projectively [hand-derived].
D3  par2 delta-image = external lines [h odd] / parabola chords [h even],
    bijectively (injective; sizes match) [hand-proven via Tr(st/(s+t)^2)=0].
D4  category image classes as exact set equalities:
    par3+N   -> external [h odd] / chords+INFlines [h even]
    par3+INF -> tangent family minus {Z=0}
    par4     -> whole tangent family (q+1 lines through N)
D5  per-line closed forms per category (values below).
D6  class totals uniform and equal to the chart N3 values:
    external lines:      (q+1)/3 [h odd] / 0 [h even]
    tangent family (through N): q(q-1)(q-2)/24 each
    other secants (chords + INFlines): (q-1)/3 [h even] / 0 [h odd]
D7  sum identity over all lines equals C(q+2,4).

Deterministic; 2 runs byte-identical; sorted JSON output.
"""
import json, os
from itertools import combinations

IRRED = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011,
         5: 0b100101, 6: 0b1011011}


class GF:
    def __init__(self, h):
        self.h = h
        self.q = 1 << h
        self.mod = IRRED[h]
        q = self.q
        inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul(a, b) == 1:
                    inv[a] = b
                    break
            else:
                raise AssertionError("mod poly not irreducible")
        self.inv_t = inv

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        r = 0
        mod, top = self.mod, self.q
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & top:
                a ^= mod
        return r

    def tr(self, x):
        y, s = x, x
        for _ in range(self.h - 1):
            y = self.mul(y, y)
            s ^= y
        return s

    def sq(self, x):
        return self.mul(x, x)


def xprod(F, p, q):
    m = F.mul
    return (m(p[1], q[2]) ^ m(p[2], q[1]),
            m(p[2], q[0]) ^ m(p[0], q[2]),
            m(p[0], q[1]) ^ m(p[1], q[0]))


def pg_key(F, v):
    k = next(c for c in v if c)
    ik = F.inv_t[k]
    m = F.mul
    return (m(v[0], ik), m(v[1], ik), m(v[2], ik))


def incident(F, pt, ln):
    m = F.mul
    return (m(pt[0], ln[0]) ^ m(pt[1], ln[1]) ^ m(pt[2], ln[2])) == 0


def main():
    res = {"checks": [], "pass": True}

    def chk(name, ok, detail):
        res["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            res["pass"] = False
            print("FAIL:", name, detail)

    per_q = {}
    for h in range(1, 7):
        F = GF(h)
        q = F.q
        pts = [(F.sq(t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
        n = len(pts)
        INF_i, N_i = n - 2, n - 1
        lines = {}
        for i, j in combinations(range(n), 2):
            lines[(i, j)] = xprod(F, pts[i], pts[j])
        all_lines = set()
        for z in range(q):
            for y in range(q):
                for x in range(q):
                    if (x, y, z) != (0, 0, 0):
                        all_lines.add(pg_key(F, (x, y, z)))
        sec_lines = {pg_key(F, v) for v in lines.values()}
        ext_lines = all_lines - sec_lines
        tang, infl, both, chords = set(), set(), set(), set()
        for L in sec_lines:
            hasN = incident(F, pts[N_i], L)
            hasI = incident(F, pts[INF_i], L)
            if hasN and hasI:
                both.add(L)
            elif hasN:
                tang.add(L)
            elif hasI:
                infl.add(L)
            else:
                chords.add(L)
        tang_all = tang | both
        nonN_sec = chords | infl

        V_ok = True
        par2_ok = True
        cat_line = {}
        for quad in combinations(range(n), 4):
            i, j, k, l = quad
            def dp(a, b, c, d):
                return xprod(F, lines[(min(a, b), max(a, b))],
                             lines[(min(c, d), max(c, d))])
            D1 = dp(i, j, k, l)
            D2 = dp(i, k, j, l)
            dl = pg_key(F, xprod(F, D1, D2))
            for t in quad:
                if incident(F, pts[t], dl):
                    V_ok = False
            cat = ("par2_inf1_n1" if INF_i in quad and N_i in quad else
                   "par3_inf0_n1" if N_i in quad else
                   "par3_inf1_n0" if INF_i in quad else "par4_inf0_n0")
            cat_line[(cat, dl)] = cat_line.get((cat, dl), 0) + 1
            if cat == "par2_inf1_n1":
                s, t = [x for x in quad if x < q]
                cand = pg_key(F, (1, s ^ t, F.sq(s) ^ F.mul(s, t) ^ F.sq(t)))
                if cand != dl:
                    par2_ok = False

        img = {L for (c, L) in cat_line if c == "par2_inf1_n1"}
        par2_inj = all(v == 1 for (c, L), v in cat_line.items()
                       if c == "par2_inf1_n1")
        hodd = h % 2 == 1
        cls = ext_lines if hodd else chords
        chk(f"D3_par2_image_class_q{q}", img == cls and par2_inj,
            {"image_size": len(img), "class": "external" if hodd else "chords",
             "class_size": len(cls), "injective": par2_inj})
        chk(f"D2_par2_formula_q{q}", par2_ok, {})
        chk(f"D1_lemmaV_q{q}", V_ok, {"subsets": (q+2)*(q+1)*q*(q-1)//24})

        def catimg(cat):
            return {L for (c, L) in cat_line if c == cat}
        # D4 image classes: expected image = lines of the class where the
        # D5 closed form is positive (small q degenerates to empty images).
        img3n = catimg("par3_inf0_n1")
        if hodd:
            exp3n = {L for L in ext_lines} if (q - 2) // 3 > 0 else set()
        else:
            exp3n = ({L for L in chords} if (q - 4) // 3 > 0 else set()) \
                | ({L for L in infl} if (q - 4) // 3 + 1 > 0 else set())
        chk(f"D4_par3N_image_q{q}", img3n == exp3n,
            {"ext": len(img3n & ext_lines), "chord": len(img3n & chords),
             "inf": len(img3n & infl)})
        img3i = catimg("par3_inf1_n0")
        exp3i = tang_all - both if (q - 1) * (q - 2) // 6 > 0 else set()
        chk(f"D4_par3INF_image_q{q}", img3i == exp3i,
            {"size": len(img3i), "expected": len(exp3i)})
        img4 = catimg("par4_inf0_n0")
        exp4 = ({L for L in tang_all - both}
                if (q - 1) * (q - 2) * (q - 4) // 24 > 0 else set()) \
            | ({L for L in both} if q * (q - 1) * (q - 2) // 24 > 0 else set())
        chk(f"D4_par4_image_q{q}", img4 == exp4,
            {"size": len(img4), "expected": len(exp4)})

        # D5 per-line closed forms
        def per(cat, L):
            return cat_line.get((cat, L), 0)
        c_3n_chord = (q - 4) // 3 if not hodd else None
        ok5 = True
        for L in ext_lines:
            v = per("par3_inf0_n1", L)
            if hodd and v != (q - 2) // 3:
                ok5 = False
            if not hodd and v != 0:
                ok5 = False
        for L in chords:
            v = per("par3_inf0_n1", L)
            if not hodd and v != (q - 4) // 3:
                ok5 = False
            if hodd and v != 0:
                ok5 = False
        for L in infl:
            v = per("par3_inf0_n1", L)
            if not hodd and v != (q - 4) // 3 + 1:
                ok5 = False
            if hodd and v != 0:
                ok5 = False
        chk(f"D5_par3N_perline_q{q}", ok5,
            {"h_odd_ext": (q - 2) // 3 if hodd else None,
             "h_even_chord": (q - 4) // 3 if not hodd else None,
             "h_even_infl": (q - 4) // 3 + 1 if not hodd else None})
        ok5b = all(per("par3_inf1_n0", L) == (q - 1) * (q - 2) // 6
                   for L in (tang_all - both))
        ok5b = ok5b and all(per("par3_inf1_n0", L) == 0 for L in both)
        chk(f"D5_par3INF_perline_q{q}", ok5b,
            {"per_line": (q - 1) * (q - 2) // 6})
        ok5c = all(per("par4_inf0_n0", L) == (q - 1) * (q - 2) * (q - 4) // 24
                   for L in (tang_all - both))
        ok5c = ok5c and all(per("par4_inf0_n0", L) == q * (q - 1) * (q - 2) // 24
                            for L in both)
        chk(f"D5_par4_perline_q{q}", ok5c,
            {"per_line": (q - 1) * (q - 2) * (q - 4) // 24,
             "both_line": q * (q - 1) * (q - 2) // 24})

        # D6 class totals (delta-count per line)
        tot = {}
        for (c, L), v in cat_line.items():
            tot[L] = tot.get(L, 0) + v
        c_ext = (q + 1) // 3 if hodd else 0
        c_tang = q * (q - 1) * (q - 2) // 24
        c_sec = (q - 1) // 3 if not hodd else 0
        ok6 = (all(tot.get(L, 0) == c_ext for L in ext_lines)
               and all(tot.get(L, 0) == c_tang for L in tang_all)
               and all(tot.get(L, 0) == c_sec for L in nonN_sec))
        chk(f"D6_class_totals_uniform_q{q}", ok6,
            {"external": c_ext, "tangent_family": c_tang,
             "other_secants": c_sec})
        # D7 sum identity
        s7 = (len(ext_lines) * c_ext + len(tang_all) * c_tang
              + len(nonN_sec) * c_sec)
        chk(f"D7_sum_identity_q{q}", s7 == (q + 2) * (q + 1) * q * (q - 1) // 24,
            {"sum": s7})

        per_q[str(q)] = {
            "q": q, "h": h,
            "ext_lines": len(ext_lines), "tangent_family": len(tang_all),
            "nonN_secants": len(nonN_sec),
            "class_totals": {"external": c_ext, "tangent_family": c_tang,
                             "other_secants": c_sec}}

    res["per_q"] = per_q
    out = json.dumps(res, sort_keys=True, indent=1, ensure_ascii=True)
    os.makedirs("out", exist_ok=True)
    with open("out/probe_delta.json", "w", newline="\n") as f:
        f.write(out + "\n")
    print("PROBE", "PASS" if res["pass"] else "FAIL",
          sum(1 for c in res["checks"] if c["ok"]), "/",
          len(res["checks"]))


if __name__ == "__main__":
    main()
