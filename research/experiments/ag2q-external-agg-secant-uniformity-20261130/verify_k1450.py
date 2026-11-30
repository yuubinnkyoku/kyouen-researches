#!/usr/bin/env python3
"""
K1450 independent verifier: re-derives the external/secant/tangent aggregation
results with a deliberately different implementation stack:
  - reciprocal irreducible polynomials (x^h f(1/x)) instead of the probe's,
  - direction points built as D = l(Q)*P + l(P)*Q (ratio construction)
    instead of cross products,
  - R computed by per-direction pair grouping instead of per-subset counting,
  - Fermat-inverse self-consistency of each field.
Reads out/probe_extagg.json and cross-checks the published cells.
Deterministic; 2 runs must be byte-identical.
"""
import json, os, hashlib
from itertools import combinations

RECIP = {1: 0b11,          # x+1 (self-reciprocal)
         2: 0b111,         # x^2+x+1 (self-reciprocal)
         3: 0b1101,        # x^3+x^2+1   (reciprocal of x^3+x+1)
         4: 0b11001,       # x^4+x^3+1   (reciprocal of x^4+x+1)
         5: 0b101001,      # x^5+x^3+1   (reciprocal of x^5+x^2+1)
         6: 0b1101101,     # x^6+x^5+x^3+x^2+1 (reciprocal of x^6+x^4+x^3+x+1)
         7: 0b10010001}    # x^7+x^4+1   (reciprocal of x^7+x^3+1)


class GF2:
    def __init__(self, h):
        self.h = h
        self.q = 1 << h
        self.mod = RECIP[h]
        q = self.q
        self.mul_t = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                self.mul_t[a][b] = self._mul(a, b)
        # Fermat inverses: a^(q-2)
        self.inv_t = [0] * q
        for a in range(1, q):
            r = 1
            for _ in range(q - 2):
                r = self.mul_t[r][a]
            assert self.mul_t[r][a] == 1
            self.inv_t[a] = r

    def _mul(self, a, b):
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

    def mul(self, a, b):
        return self.mul_t[a][b]

    def inv(self, a):
        return self.inv_t[a]

    def tr(self, x):
        s = x
        for _ in range(self.h - 1):
            x = self.mul_t[x][x]
            s ^= x
        return s

    def sq(self, x):
        return self.mul_t[x][x]


def dir_key(F, P, Q, lf):
    """direction of chord PQ w.r.t. chart line lf (functional aX+bY+cZ),
    via D = lf(Q)*P + lf(P)*Q, then scale by first nonzero coordinate."""
    def ev(X):
        return F.mul(lf[0], X[0]) ^ F.mul(lf[1], X[1]) ^ F.mul(lf[2], X[2])
    a, b = ev(P), ev(Q)
    D = tuple(F.mul(b, P[i]) ^ F.mul(a, Q[i]) for i in range(3))
    assert any(D)
    i0 = next(i for i in range(3) if D[i])
    k = D[i0]
    ik = F.inv_t[k]
    return tuple(F.mul(D[i], ik) for i in range(3))


def hyperoval(F):
    pts = [(F.sq(t), t, 1) for t in range(F.q)]
    pts.append((1, 0, 0))
    pts.append((0, 1, 0))
    return pts


def brute_hist(F, idxs, pts, lf):
    n = len(pts)
    dk = {}
    for i, j in combinations(range(n), 2):
        dk[(i, j)] = dir_key(F, pts[i], pts[j], lf) if i in idxs and j in idxs else None
    hist = {0: 0, 1: 0, 3: 0}
    for quad in combinations(sorted(idxs), 4):
        i, j, k, l = quad
        h = 0
        if dk[(i, j)] == dk[(k, l)]:
            h += 1
        if dk[(i, k)] == dk[(j, l)]:
            h += 1
        if dk[(i, l)] == dk[(j, k)]:
            h += 1
        assert h != 2
        hist[h] += 1
    return hist


def R_by_grouping(F, idxs, pts, lf):
    per = {}
    for i, j in combinations(sorted(idxs), 2):
        d = dir_key(F, pts[i], pts[j], lf)
        per[d] = per.get(d, 0) + 1
    return sum(v * (v - 1) // 2 for v in per.values()), per


def closed(q, h):
    Ctot = q * (q + 1) * (q + 2) * (q - 1) // 24
    N3 = (q + 1) // 3 if h % 2 == 1 else 0
    N5 = q * (q + 1) * (q + 2) // 8 - 3 * N3
    return N3, N5, Ctot - N3 - N5


def main():
    res = {"checks": [], "all_ok": True}

    def ck(name, ok, detail=None):
        res["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            res["all_ok"] = False
            print("VERIFIER FAIL:", name, detail)

    probe = json.load(open("out/probe_extagg.json"))
    ck("probe_pass_flag", probe["pass"] is True,
       {"n_checks": len(probe["checks"])})

    for h in range(1, 6):  # q = 2..32 (full brute re-verification range)
        F = GF2(h)
        q = F.q
        pts = hyperoval(F)
        n = len(pts)
        c_ext = next(x for x in range(q) if F.tr(x) == 1)
        lf = (1, 1, c_ext)
        ck(f"V_field_selfcheck_q{q}",
           all(F.mul(a, F.inv(a)) == 1 for a in range(1, q)) and F.tr(c_ext) == 1)

        # external chart, all pairs valid
        hist = brute_hist(F, set(range(n)), pts, lf)
        N3, N5, N6 = hist[3], hist[1], hist[0]
        cf = closed(q, h)
        ck(f"V1_external_brute_matches_closed_q{q}",
           (N3, N5, N6) == cf,
           {"verifier": [N3, N5, N6], "closed": list(cf)})
        pj = probe["per_q"].get(str(q), {}).get("external_brute")
        if pj is not None:
            ck(f"V1b_matches_probe_q{q}",
               [N3, N5, N6] == [pj["N3"], pj["N5"], pj["N6"]],
               {"verifier": [N3, N5, N6], "probe": [pj["N3"], pj["N5"], pj["N6"]]})
        Rg, per = R_by_grouping(F, set(range(n)), pts, lf)
        ck(f"V2_R_grouping_q{q}",
           Rg == q * (q + 1) * (q + 2) // 8 and N5 + 3 * N3 == Rg
           and all(v == (q + 2) // 2 for v in per.values()) and len(per) == q + 1,
           {"R_grouped": Rg, "R_formula": q * (q + 1) * (q + 2) // 8,
            "sigma_min": min(per.values()), "sigma_max": max(per.values()),
            "n_dirs": len(per)})

        # secant chart X+Y=0: C drops P(0),P(1)
        Cidx = set(range(2, n))
        hist_s = brute_hist(F, Cidx, pts, (1, 1, 0))
        Rs, per_s = R_by_grouping(F, Cidx, pts, (1, 1, 0))
        if h % 2 == 1:
            n3s_, n5s_ = 0, q * (q - 1) * (q - 2) // 8
        else:
            n3s_, n5s_ = (q - 1) // 3, (q - 1) * (q - 4) * (q + 2) // 8
        ck(f"V3_secant_chart_q{q}",
           [hist_s[3], hist_s[1]] == [n3s_, n5s_]
           and Rs == q * (q - 1) * (q - 2) // 8
           and hist_s[1] + 3 * hist_s[3] == Rs
           and len(per_s) == q - 1
           and all(v == q // 2 for v in per_s.values()),
           {"verifier": [hist_s[3], hist_s[1], hist_s[0]],
            "k1449": [n3s_, n5s_], "R": Rs})

        # tangent chart Z=0: C = {P(t)}
        Cidx_t = set(range(q))
        hist_t = brute_hist(F, Cidx_t, pts, (0, 0, 1))
        Rt, per_t = R_by_grouping(F, Cidx_t, pts, (0, 0, 1))
        n3t_ = q * (q - 1) * (q - 2) // 24
        ck(f"V4_tangent_chart_q{q}",
           hist_t[3] == n3t_ and hist_t[1] == 0
           and Rt == q * (q - 1) * (q - 2) // 8
           and hist_t[1] + 3 * hist_t[3] == Rt
           and len(per_t) == q - 1
           and all(v == q // 2 for v in per_t.values()),
           {"verifier": [hist_t[3], hist_t[1], hist_t[0]], "R": Rt})

    # V5: published K1449 external table vs closed forms (independent arithmetic)
    published = [(2, 1, 1, 0, 0), (4, 2, 0, 15, 0), (8, 3, 3, 81, 126),
                 (16, 4, 0, 612, 2448), (32, 5, 11, 4455, 41910),
                 (64, 6, 0, 34320, 686400), (128, 7, 43, 268191, 11090646)]
    ck("V5_published_table_vs_closed_forms",
       all(closed(q, h) == (a, b, c) for (q, h, a, b, c) in published))

    # V6: the K1449 secant h-odd/h-even N5/N3 also satisfy R = q(q-1)(q-2)/8
    ok6 = True
    for (q, h, n3, n5, n6) in published[:6]:
        Rs = q * (q - 1) * (q - 2) // 8
        if h % 2 == 1:
            n3s_, n5s_ = 0, q * (q - 1) * (q - 2) // 8
        else:
            n3s_, n5s_ = (q - 1) // 3, (q - 1) * (q - 4) * (q + 2) // 8
        ok6 = ok6 and n5s_ + 3 * n3s_ == Rs
    ck("V6_k1449_secant_R_identity", ok6)

    res["n_checks"] = len(res["checks"])
    res["n_pass"] = sum(1 for c_ in res["checks"] if c_["ok"])
    out = json.dumps(res, sort_keys=True, indent=1, ensure_ascii=True)
    os.makedirs("out", exist_ok=True)
    with open("out/verify_k1450.json", "w", newline="\n") as f:
        f.write(out + "\n")
    print("VERIFIER", "ALL_OK" if res["all_ok"] else "FAIL",
          f"({res['n_pass']}/{res['n_checks']})")


if __name__ == "__main__":
    main()
