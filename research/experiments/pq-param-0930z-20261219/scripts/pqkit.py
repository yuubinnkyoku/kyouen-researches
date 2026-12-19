#!/usr/bin/env python3
# pqkit.py — PQ族 (m=pq) 2変数パラメータ化: 統合検証キット
# 2026-12-19 fast lane 0930z session (rebuilt after env reset).
#
# Performs, in one deterministic run:
#   1) census p<q<=200 (210 units), exact integer arithmetic:
#      TPQ1 structure check (Gaussian-integer enumeration == rung table),
#      W, D (fast exact span), failure, winner, stats, u-multiple check
#      -> outputs/pqcensus.jsonl
#   2) TPQ2 check: (t1,t2) exact Fraction model, W_model*m == W_census
#   3) Conjecture C(PQ): witness = one of S(a,4), a=1,2,3 with
#      span == W and span_rot == span. Checked on census (exact),
#      500 random rational (t1,t2) (exact, brute-force cross-check on 60),
#      120x120 float grid (14280 cells).
#   4) extended census p<q<=2000 (10731 units): failure stats, criterion
#      consistency, W mod 8/16, witness pair distribution.
#
# Definitions (proof.md): B(m) = {(x,y): x^2+y^2=m^2, x = 0 mod 4}, m odd.
# W = min 5-subset span, D = same in rotated coords (x-y, x+y),
# failure <=> gap = D - W == 0.

import sys, json, time, random
from fractions import Fraction
from math import sqrt
from itertools import combinations
from spanmin import span_min, span_min_bruteforce, WD

t0 = time.time()
lines = []
def P(s):
    lines.append(str(s)); print(s, flush=True)

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, n+1, i)))
    return [i for i in range(n + 1) if s[i]]

def gauss_rep(p):
    """A>B>=1 with A^2+B^2=p (p = 1 mod 4 prime)."""
    B = 1
    while True:
        a2 = p - B * B
        A = int(a2 ** 0.5)
        while A * A > a2: A -= 1
        while (A + 1) * (A + 1) <= a2: A += 1
        if A * A == a2 and A > B:
            return A, B
        B += 1

def rungspq(p, q):
    """TPQ1 rung table for m=pq: [(x,h)] for rungs 0..4, exact ints."""
    A, B = gauss_rep(p); C, D = gauss_rep(q)
    c1, d1 = A*A - B*B, 2*A*B
    c2, d2 = C*C - D*D, 2*C*D
    m = p * q
    return [(0, m),
            (d1 * q, c1 * q),
            (d2 * p, c2 * p),
            (c1 * d2 + d1 * c2, abs(c1 * c2 - d1 * d2)),
            (abs(d1 * c2 - c1 * d2), c1 * c2 + d1 * d2)], (A, B, C, D)

def points_from_rungs(rg):
    pts = set()
    for (x, h) in rg:
        pts.add((x, h)); pts.add((x, -h))
        if x != 0:
            pts.add((-x, h)); pts.add((-x, -h))
    return sorted(pts)

def tpq1_enum_points(p, q):
    """All (x,y), x^2+y^2=m^2, 4|x, via Gaussian enumeration."""
    A, B = gauss_rep(p); C, D = gauss_rep(q)
    m = p * q
    facs = [(A + B*1j, A - B*1j, 2), (C + D*1j, C - D*1j, 2)]
    zs = [1]
    for (f, fc, e) in facs:
        zs = [z * (f ** j) * (fc ** (e - j)) for z in zs for j in range(e + 1)]
    out = set()
    for z in zs:
        for eps in (1, -1, 1j, -1j):
            w = z * eps
            x, y = int(round(w.real)), int(round(w.imag))
            if x % 4 == 0 and x*x + y*y == m*m:
                out.add((x, y))
    return sorted(out)

def wd_of(p, q):
    rg, meta = rungspq(p, q)
    pts = points_from_rungs(rg)
    W, D = WD(pts)
    return rg, meta, pts, W, D

def winner_of(pts, W):
    for idx in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in idx]; ys = [pts[i][1] for i in idx]
        if max(max(xs)-min(xs), max(ys)-min(ys)) == W:
            return idx
    return None

# ---------- TPQ2 model ----------
def rungs_from_t(t1, t2):
    """Exact Fraction rungs (x_i, h_i), normalized (m=1).
    Canonical t >= 1 (t = A/B); t and 1/t give the same class."""
    def sc(t):
        t = t if t >= 1 else 1 / t
        return (Fraction(2*t, t*t+1), Fraction(t*t-1, t*t+1))
    s1, c1 = sc(t1); s2, c2 = sc(t2)
    return [(Fraction(0), Fraction(1)),
            (s1, c1), (s2, c2),
            (s1*c2 + c1*s2, abs(c1*c2 - s1*s2)),
            (abs(s1*c2 - c1*s2), c1*c2 + s1*s2)]

# ---------- C(PQ) criterion ----------
PAIRS = [(1, 4), (2, 4), (3, 4)]

def crit_parts(rg, W):
    wit = []
    for (a, b) in PAIRS:
        xa, ha = rg[a]; xb, hb = rg[b]
        sp = max(2 * max(xa, xb), 1 - min(ha, hb))
        Pa, Qa = xa + ha, xa - ha
        Pb, Qb = xb + hb, xb - hb
        spr = max(Pa, Pb) + max(Qa, Qb)
        if sp == W and spr == sp:
            wit.append((a, b))
    return (len(wit) > 0), wit

def main():
    P("== PQ kit (m=pq, 2-variable parameterization) ==")
    pr1mod4 = [p for p in sieve(2000) if p % 4 == 1 and p >= 5]

    # ---------- 1) census p<q<=200 ----------
    P("1) census p<q<=200 (exact ints)")
    recs = []
    census = [(p, q) for p in pr1mod4 if p <= 200 for q in pr1mod4 if p < q <= 200]
    for (p, q) in census:
        rg, (A, B, C, D), pts, W, D_ = wd_of(p, q)
        enum = tpq1_enum_points(p, q)
        tpq1 = (len(pts) == 18 and sorted(pts) == sorted(enum))
        m = p * q
        win = winner_of(pts, W)
        rec = {"tag": "PQ:%d*%d" % (p, q), "n": len(pts), "W": W, "D": D_,
               "gap": D_ - W, "failure": W == D_,
               "meta": {"p": p, "q": q, "A": A, "B": B, "C": C, "D": D,
                        "t1": "%d/%d" % (A, B), "t2": "%d/%d" % (C, D)},
               "tpq1": tpq1, "Wmod8": W % 8, "Wmod16": W % 16,
               "winner": sorted(pts[i][0] for i in win)}
        recs.append(rec)
    nfail = sum(1 for r in recs if r["failure"])
    ntpq1 = sum(1 for r in recs if r["tpq1"])
    P("   units %d, tpq1 structure OK %d, failures %d" % (len(recs), ntpq1, nfail))
    with open("outputs/pqcensus.jsonl", "w") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
    # brute-force cross-check on 12 units
    okb = 0
    for (p, q) in census[:12]:
        rg, meta, pts, W, D_ = wd_of(p, q)
        Wb = span_min_bruteforce(pts)
        rot = [(x - y, x + y) for (x, y) in pts]
        Db = span_min_bruteforce(rot)
        okb += (W == Wb and D_ == Db)
    P("   brute-force cross-check (12 units): %d/12 OK" % okb)
    # u-multiple check
    oku = 0
    for (p, q) in [(5, 13), (13, 17), (17, 29)]:
        rg, meta, pts, W, D_ = wd_of(p, q)
        for u in (3, 7, 21):
            ptsu = [(u*x, u*y) for (x, y) in pts]
            Wu, Du = WD(ptsu)
            oku += (len(ptsu) == 18 and Wu == u*W and Du == u*D_)
    P("   u-multiple check (3 units x u in {3,7,21}): %d/9 OK" % oku)

    # ---------- 2) TPQ2 ----------
    P("2) TPQ2: exact (t1,t2) model == census/m")
    ok2 = 0
    for r in recs:
        t1 = Fraction(*map(int, r["meta"]["t1"].split("/")))
        t2 = Fraction(*map(int, r["meta"]["t2"].split("/")))
        rgm = rungs_from_t(t1, t2)
        ptm = points_from_rungs(rgm)
        m = r["meta"]["p"] * r["meta"]["q"]
        Wm, Dm = WD(ptm)
        ok2 += (Wm * m == r["W"] and Dm * m == r["D"])
    P("   TPQ2 exact: %d/%d OK" % (ok2, len(recs)))

    # ---------- 3) C(PQ) ----------
    P("3) Conjecture C(PQ)")
    okc = 0
    for r in recs:
        rg, meta, pts, W, D_ = wd_of(r["meta"]["p"], r["meta"]["q"])
        crit, wit = crit_parts(rg, W)
        okc += (crit == r["failure"] and (wit != []) == r["failure"])
    P("   census exact: %d/%d OK" % (okc, len(recs)))
    random.seed(20261219)
    okr = 0; okrb = 0
    for i in range(500):
        t1 = Fraction(random.randint(11, 10**4), random.randint(10, 10**3))
        t2 = Fraction(random.randint(11, 10**4), random.randint(10, 10**3))
        rgm = rungs_from_t(t1, t2)
        ptm = points_from_rungs(rgm)
        W, D_ = WD(ptm)
        crit, wit = crit_parts(rgm, W)
        okr += (crit == (W == D_))
        if i % 8 == 0:
            Wb = span_min_bruteforce(ptm)
            rot = [(x - y, x + y) for (x, y) in ptm]
            Db = span_min_bruteforce(rot)
            okrb += (Wb == W and Db == D_ and crit == (W == D_))
    P("   random rational 500 (fast WD): %d/500 OK; brute cross %d/63 OK" % (okr, okrb))
    N = 120; okf = 0; badf = 0
    for i in range(N):
        s1 = (i + 0.5) / N
        for j in range(N):
            s2 = (j + 0.5) / N
            if abs(s1 - s2) < 1e-9:
                continue
            c1 = sqrt(1 - s1*s1); c2 = sqrt(1 - s2*s2)
            rg = [(0.0, 1.0), (s1, c1), (s2, c2),
                  (s1*c2 + c1*s2, abs(c1*c2 - s1*s2)),
                  (abs(s1*c2 - c1*s2), c1*c2 + s1*s2)]
            pts = points_from_rungs(rg)
            W, D_ = WD(pts)
            failure = abs(D_ - W) <= 1e-9
            wit = []
            for (a, b) in PAIRS:
                xa, ha = rg[a]; xb, hb = rg[b]
                sp = max(2 * max(xa, xb), 1 - min(ha, hb))
                spr = max(xa+ha, xb+hb) + max(xa-ha, xb-hb)
                if abs(sp - W) <= 1e-9 and abs(spr - sp) <= 1e-9:
                    wit.append((a, b))
            if failure == (len(wit) > 0): okf += 1
            else: badf += 1
    P("   float grid 120x120 (14280 cells): %d OK, %d bad" % (okf, badf))

    # ---------- 4) extended census p<q<=2000 ----------
    P("4) extended census p<q<=2000")
    ext = [(p, q) for p in pr1mod4 for q in pr1mod4 if p < q]
    nf = 0; mism = 0; w8 = {}; w16 = {}; wpairs = {}
    for (p, q) in ext:
        rg, meta, pts, W, D_ = wd_of(p, q)
        failure = (W == D_)
        crit, wit = crit_parts(rg, W)
        if failure != crit: mism += 1
        if failure:
            nf += 1
            w8[W % 8] = w8.get(W % 8, 0) + 1
            w16[W % 16] = w16.get(W % 16, 0) + 1
            wpairs[tuple(wit)] = wpairs.get(tuple(wit), 0) + 1
    P("   units %d, failures %d (%.2f%%), criterion mismatches %d"
      % (len(ext), nf, 100.0 * nf / len(ext), mism))
    P("   failure W mod 8: %s   mod 16: %s" % (dict(w8), dict(w16)))
    P("   witness pairs: %s" % dict(sorted(wpairs.items(), key=lambda kv: -kv[1])))

    P("elapsed: %.1fs" % (time.time() - t0))
    ok_all = (ntpq1 == len(recs) and okb == 12 and oku == 9 and ok2 == len(recs)
              and okc == len(recs) and okr == 500 and okrb == 63 and badf == 0
              and mism == 0)
    P("PQKIT OK" if ok_all else "PQKIT MISMATCH")
    with open("outputs/pqkit.log", "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
