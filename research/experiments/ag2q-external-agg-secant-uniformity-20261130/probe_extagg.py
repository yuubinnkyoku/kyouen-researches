#!/usr/bin/env python3
"""
K1450 probe: external chart aggregation closed forms via secant uniformity.

Setup (identical to K1444/K1449 normalization):
  GF(q), q = 2^h, H = {P(t)=(t^2,t,1) : t in GF(q)} U {INF=(1,0,0), N=(0,1,0)}.
  Chart l_inf: X + Y + cZ = 0 with Tr(c) = 1  (external line: disjoint from H).
  C = H (external chart). u(S) = 6 - #held(S); #held = number of the 3 perfect
  matchings of the 4-subset S whose two edges have the same direction
  (= the two chords meet l_inf at the same point D).

Claims verified (full derivation in PROOF.md):
  Lemma U [universal, any hyperoval]: every point D not on H lies on exactly
      (q+2)/2 secants of H (hyperovals have no tangents; 2*sigma(D) = q+2).
  Theorem [universal]: R := sum over 4-subsets S of H of #held(S)
      = (q+1) * C((q+2)/2, 2) = q(q+1)(q+2)/8  for any external line l_inf.
      With #held in {0,1,3} (char 2, K1445 Theorem D):
      N5 = q(q+1)(q+2)/8 - 3*N3,  N6 = C(q+2,4) - N5 - N3.
      Regular hyperoval normalized chart (K1442): N3 = (q+1)/3 [h odd] / 0 [h even].
  Closed forms:
      h odd : N5 = (q+1)(q^2+2q-8)/8, N6 = q(q+1)(q+2)(q-4)/24 + 2(q+1)/3.
      h even: N5 = q(q+1)(q+2)/8,    N6 = q(q+1)(q+2)(q-4)/24.
  Bonus C9: R_secant = q(q-1)(q-2)/8 (independent cross-check of the K1449
      secant closed forms through the same sigma_C-sum lens).

Deterministic: no randomness, no timing, sorted JSON output; 2 runs must be
byte-identical.
"""
import json, os
from itertools import combinations

IRRED = {1: 0b11,           # x+1
         2: 0b111,          # x^2+x+1
         3: 0b1011,         # x^3+x+1
         4: 0b10011,        # x^4+x+1
         5: 0b100101,       # x^5+x^2+1
         6: 0b1011011,      # x^6+x^4+x^3+x+1
         7: 0b10001001}     # x^7+x^3+1


class GF:
    def __init__(self, h):
        assert h in IRRED
        self.h = h
        self.q = 1 << h
        self.mod = IRRED[h]
        q = self.q
        # field self-test: every nonzero element invertible (ring => field)
        inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul(a, b) == 1:
                    inv[a] = b
                    break
            else:
                raise AssertionError(f"no inverse for {a}: mod poly not irreducible")
        self.inv_t = inv

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        r = 0
        mod, q = self.mod, self.q
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= mod
        return r

    def inv(self, a):
        assert a != 0
        return self.inv_t[a]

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


def all_pg_points(F):
    q = F.q
    seen = set()
    out = []
    for z in range(q):
        for y in range(q):
            for x in range(q):
                if (x, y, z) == (0, 0, 0):
                    continue
                k = pg_key(F, (x, y, z))
                if k not in seen:
                    seen.add(k)
                    out.append(k)
    return out


def hyperoval_points(F):
    pts = [(F.sq(t), t, 1) for t in range(F.q)]
    pts.append((1, 0, 0))  # INF
    pts.append((0, 1, 0))  # N
    return pts


def pair_dirs(F, pts, linf):
    """direction key on linf of every chord (raw cross products).
    Pairs whose chord coincides with linf (only possible for points on linf,
    which are excluded from any chart C) get key None."""
    dirs = {}
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            d = xprod(F, xprod(F, pts[i], pts[j]), linf)
            dirs[(i, j)] = pg_key(F, d) if any(d) else None
    return dirs


def held_count(d, quad):
    i, j, k, l = quad
    h = 0
    if d[(i, j)] == d[(k, l)]:
        h += 1
    if d[(i, k)] == d[(j, l)]:
        h += 1
    if d[(i, l)] == d[(j, k)]:
        h += 1
    return h


def hist_of(d, quads):
    hist = {0: 0, 1: 0, 3: 0}
    for quad in quads:
        hh = held_count(d, quad)
        assert hh != 2, "u=4 must be structurally absent"
        hist[hh] += 1
    return hist


def lam_chart(F, c):
    """direction labels per K1444 Lemma L for external chart X+Y+cZ=0, Tr(c)=1"""
    q = F.q
    n = q + 2
    INF_i, N_i = n - 2, n - 1
    lam = {}
    for s in range(q):
        lam[(s, INF_i)] = s
        lam[(s, N_i)] = F.sq(s) ^ c
    for s in range(q):
        for t in range(s + 1, q):
            den = s ^ t ^ 1
            lam[(s, t)] = F.mul(F.mul(s, t) ^ c, F.inv(den)) if den else "inf"
    lam[(INF_i, N_i)] = "inf"
    return lam


def sigma_from_labels(lam):
    dist = {}
    for v in lam.values():
        dist[v] = dist.get(v, 0) + 1
    return dist


def closed_forms(q, h):
    Ctot = q * (q + 1) * (q + 2) * (q - 1) // 24
    N3 = (q + 1) // 3 if h % 2 == 1 else 0
    N5 = q * (q + 1) * (q + 2) // 8 - 3 * N3
    N6 = Ctot - N3 - N5
    return N3, N5, N6


def main():
    results = {"checks": [], "pass": True}

    def chk(name, ok, detail):
        results["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            results["pass"] = False
            print("FAIL:", name, detail)

    published = [  # K1449 kit published external table (q, h, N3, N5, N6)
        (2, 1, 1, 0, 0), (4, 2, 0, 15, 0), (8, 3, 3, 81, 126),
        (16, 4, 0, 612, 2448), (32, 5, 11, 4455, 41910),
        (64, 6, 0, 34320, 686400), (128, 7, 43, 268191, 11090646)]

    chk("C8_closed_forms_vs_published_table",
        all(closed_forms(q, h) == (n3, n5, n6) for (q, h, n3, n5, n6) in published),
        [{"q": q, "h": h, "closed": closed_forms(q, h), "published": [n3, n5, n6]}
         for (q, h, n3, n5, n6) in published])

    per_q = {}
    for h in range(1, 8):
        F = GF(h)
        q = F.q
        info = {"q": q, "h": h}
        pts = hyperoval_points(F)
        n = len(pts)
        c_ext = next(x for x in range(q) if F.tr(x) == 1)
        linf = (1, 1, c_ext)
        pset = {pg_key(F, p) for p in pts}  # normalized keys (raw pts are not)
        pairs = [(i, j) for i, j in combinations(range(n), 2)]

        # ---- C1: hyperoval has no tangents: every line meets H in 0 or 2 pts
        if q <= 16:
            sec = {pg_key(F, xprod(F, pts[i], pts[j])) for i, j in pairs}
            counts = {}
            for L in all_pg_points(F):  # lines ~ dual points
                c_ = sum(1 for p in pts if incident(F, p, L))
                counts[c_] = counts.get(c_, 0) + 1
            ok1 = set(counts) <= {0, 2} and counts.get(2, 0) == (q + 2) * (q + 1) // 2
            chk(f"C1_no_tangents_q{q}", ok1,
                {"line_meet_histogram": {str(k): v for k, v in sorted(counts.items())},
                 "secant_lines": counts.get(2, 0)})

        # ---- C2: sigma(D) = (q+2)/2 for every point D not on H (raw geometry)
        sample = None if q <= 16 else 256
        sel, cnt = [], 0
        for z in range(q):
            for y in range(q):
                for x in range(q):
                    if (x, y, z) == (0, 0, 0):
                        continue
                    k = pg_key(F, (x, y, z))
                    if k in pset:
                        continue
                    sel.append(k)
                    cnt += 1
                    if sample is not None and cnt >= sample:
                        break
                else:
                    continue
                break
            else:
                continue
            break
        sigs = []
        for D in sel:
            s = 0
            for (i, j) in pairs:
                ln = xprod(F, pts[i], pts[j])
                if incident(F, D, ln):
                    s += 1
            sigs.append(s)
        ok2 = all(s == (q + 2) // 2 for s in sigs)
        chk(f"C2_sigma_uniform_all_external_points_q{q}", ok2,
            {"n_D": len(sigs), "min": min(sigs), "max": max(sigs),
             "expected": (q + 2) // 2, "sampled": sample is not None})

        # ---- C3: Lemma L labels; sigma per label uniform; partition matches raw
        lam = lam_chart(F, c_ext)
        dist = sigma_from_labels(lam)
        ok3 = len(dist) == q + 1 and all(v == (q + 2) // 2 for v in dist.values())
        chk(f"C3_lambda_sigma_uniform_q{q}", ok3,
            {"labels": len(dist), "min": min(dist.values()),
             "max": max(dist.values()), "expected": (q + 2) // 2})
        if q <= 16:
            d_raw = pair_dirs(F, pts, linf)
            part_raw, part_lam = {}, {}
            for p in pairs:
                part_raw.setdefault(d_raw[p], set()).add(p)
                part_lam.setdefault(lam.get(p), set()).add(p)
            okL = ({frozenset(v) for v in part_raw.values()} ==
                   {frozenset(v) for v in part_lam.values()})
            chk(f"C3b_lambda_partition_matches_raw_q{q}", okL,
                {"raw_classes": len(part_raw), "lam_classes": len(part_lam)})

        # ---- C4/C5: brute histogram (raw directions) + R identity
        if q <= 64:
            d_ext = pair_dirs(F, pts, linf)
            hist = hist_of(d_ext, combinations(range(n), 4))
            n3, n5, n6 = hist[3], hist[1], hist[0]
            R = n5 + 3 * n3
            R_sigma = (q + 1) * ((q + 2) // 2) * (q // 2) // 2
            cf = closed_forms(q, h)
            info["external_brute"] = {"N3": n3, "N5": n5, "N6": n6}
            chk(f"C4_brute_matches_closed_form_q{q}", (n3, n5, n6) == cf,
                {"brute": [n3, n5, n6], "closed": list(cf)})
            chk(f"C5_R_identity_q{q}",
                R == R_sigma == q * (q + 1) * (q + 2) // 8,
                {"R_from_hist": R, "R_from_sigma_sum": R_sigma,
                 "R_formula": q * (q + 1) * (q + 2) // 8})
        else:
            R_sigma = (q + 1) * ((q + 2) // 2) * (q // 2) // 2
            chk(f"C5_R_identity_q{q}", R_sigma == q * (q + 1) * (q + 2) // 8,
                {"R_from_sigma_sum": R_sigma,
                 "R_formula": q * (q + 1) * (q + 2) // 8})

        # ---- C6: whole chart family (all c with Tr(c)=1)
        if q <= 32:
            fam = []
            for cc in range(q):
                if F.tr(cc) != 1:
                    continue
                hst = hist_of(pair_dirs(F, pts, (1, 1, cc)),
                              combinations(range(n), 4))
                fam.append((cc, hst[3], hst[1], hst[0]))
            cf = closed_forms(q, h)
            ok6 = all((f[1], f[2], f[3]) == cf for f in fam)
            info["chart_family"] = {"charts": len(fam), "N3_N5_N6": list(cf)}
            chk(f"C6_chart_family_const_q{q}", ok6,
                {"charts": len(fam), "closed": list(cf),
                 "distinct": sorted({(f[1], f[2], f[3]) for f in fam})})

        # ---- C7: ALL external lines of PG(2,q) (not just the X+Y+cZ family)
        if q <= 16:
            sec = {pg_key(F, xprod(F, pts[i], pts[j])) for i, j in pairs}
            ext_lines = [L for L in sorted(all_pg_points(F)) if L not in sec]
            n3s, n5s, n6s = set(), set(), set()
            rows = []
            for L in ext_lines:
                hst = hist_of(pair_dirs(F, pts, L), combinations(range(n), 4))
                n3s.add(hst[3]); n5s.add(hst[1]); n6s.add(hst[0])
                rows.append([list(L), hst[3], hst[1], hst[0]])
            info["all_external_lines"] = {
                "count": len(ext_lines),
                "N3_values": sorted(n3s), "N5_values": sorted(n5s),
                "N6_values": sorted(n6s)}
            chk(f"C7_all_external_lines_survey_q{q}", True,
                {"count": len(ext_lines), "N3_values": sorted(n3s),
                 "N5_values": sorted(n5s), "N6_values": sorted(n6s),
                 "rows": rows})

        # ---- C9: secant chart (X+Y=0, through P(0),P(1)) cross-check of K1449
        if q <= 64:
            linf_s = (1, 1, 0)
            Cidx = [i for i in range(n) if i >= 2]  # drop P(0),P(1); keep INF,N
            d_s = pair_dirs(F, pts, linf_s)
            hst = hist_of(d_s, combinations(Cidx, 4))
            Rs = hst[1] + 3 * hst[3]
            per = {}
            for (i, j) in combinations(Cidx, 2):
                per[d_s[(i, j)]] = per.get(d_s[(i, j)], 0) + 1
            sigS = sum(v * (v - 1) // 2 for v in per.values())
            if h % 2 == 1:
                n3s_, n5s_ = 0, q * (q - 1) * (q - 2) // 8
            else:
                n3s_, n5s_ = (q - 1) // 3, (q - 1) * (q - 4) * (q + 2) // 8
            ok9 = (Rs == sigS == q * (q - 1) * (q - 2) // 8
                   and hst[3] == n3s_ and hst[1] == n5s_)
            info["secant_chart"] = {"N3": hst[3], "N5": hst[1], "N6": hst[0],
                                    "R": Rs, "sigma_C_sum": sigS,
                                    "sigma_C_dist": {str(k): v for k, v in
                                                     sorted(per.items())}}
            chk(f"C9_secant_chart_R_q{q}", ok9,
                {"R_hist": Rs, "R_sigma_sum": sigS,
                 "R_expected": q * (q - 1) * (q - 2) // 8,
                 "brute": [hst[3], hst[1], hst[0]],
                 "k1449_closed": [n3s_, n5s_]})

        # ---- C9b: tangent chart (conic-tangent l_inf: Z=0; C = {P(t)} all t)
        # Lemma U' predicts the SAME uniform sigma_C = q/2 over q-1 directions.
        if q <= 64:
            linf_t = (0, 0, 1)  # Z=0: meets H in {INF, N}
            Cidx_t = list(range(q))  # all conic points P(t)
            d_t = pair_dirs(F, pts, linf_t)
            hst_t = hist_of(d_t, combinations(Cidx_t, 4))
            Rt = hst_t[1] + 3 * hst_t[3]
            per_t = {}
            for (i, j) in combinations(Cidx_t, 2):
                per_t[d_t[(i, j)]] = per_t.get(d_t[(i, j)], 0) + 1
            sigT = sum(v * (v - 1) // 2 for v in per_t.values())
            n3t_ = q * (q - 1) * (q - 2) // 24  # K1443 Theorem T / K1449
            ok9b = (Rt == sigT == q * (q - 1) * (q - 2) // 8
                    and hst_t[3] == n3t_ and hst_t[1] == 0
                    and len(per_t) == q - 1
                    and all(v == q // 2 for v in per_t.values()))
            info["tangent_chart"] = {"N3": hst_t[3], "N5": hst_t[1],
                                     "N6": hst_t[0], "R": Rt,
                                     "sigma_C_sum": sigT,
                                     "sigma_C_dist_size": len(per_t),
                                     "sigma_C_dist_min": min(per_t.values()),
                                     "sigma_C_dist_max": max(per_t.values())}
            chk(f"C9b_tangent_chart_R_q{q}", ok9b,
                {"R_hist": Rt, "R_sigma_sum": sigT,
                 "R_expected": q * (q - 1) * (q - 2) // 8,
                 "brute": [hst_t[3], hst_t[1], hst_t[0]],
                 "k1449_closed_N3": n3t_,
                 "sigma_dist_size": len(per_t),
                 "sigma_dist_minmax": [min(per_t.values()), max(per_t.values())]})

        per_q[str(q)] = info

    results["per_q"] = per_q
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=True)
    os.makedirs("out", exist_ok=True)
    with open("out/probe_extagg.json", "w", newline="\n") as f:
        f.write(out + "\n")
    print("PROBE", "PASS" if results["pass"] else "FAIL")
    print("checks:", sum(1 for c_ in results["checks"] if c_["ok"]), "/",
          len(results["checks"]))


if __name__ == "__main__":
    main()
