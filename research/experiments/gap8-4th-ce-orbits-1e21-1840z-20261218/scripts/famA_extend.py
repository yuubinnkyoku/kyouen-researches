#!/usr/bin/env python3
"""Session s11: Family A Pell column extension beyond the 1815z census.

The 1815z kit (K2631) enumerated Family A classes k <= 3000, m <= 1e12
(64 classes, exactly 3 counterexamples). This script extends the SAME
12 (k, s, a) columns to larger Pell solutions and decides, per class,
whether it is a new counterexample (W == 2w and D == 2w+4), using only
necessary/sufficient decision checks (feasibility of a (2w-2)-square,
box completion, rotated feasibility) - no full W/D needed per class.

Method (all deterministic):
  - Column (k, s, a): 4k^2+1 = a^2 * s, s squarefree, s == 5 mod 8.
  - Pell orbit: fundamental (w0, e0) = (isqrt(s-4), 1)  [s-4 is a square
    for all 12 columns], unit (t, u) = minimal t^2 - s u^2 == 4 (u odd),
    step (w, e) -> ((t*w + s*u*e)/2, (u*w + t*e)/2), keep odd-odd.
  - Class filter: w > 4k, m = a*s*e odd, m <= CAP.
  - Decisions per class:
      W_ge_2w  <=> not feasible(B, 2w-2, 5)
      W_le_2w  <=> exists Q in B outside {(c,+-H),(sx,+-b)} with
                  sx <= Qx <= sx+2w and -b <= Qy <= H
      D_le_2wp4 <=> feasible(rot(B), 2w+4, 5)
      D_le_2wp2 <=> feasible(rot(B), 2w+2, 5)   [gap <= 2 alarm]
  - COUNTEREXAMPLE <=> W_ge_2w and W_le_2w and D_le_2wp4 and not D_le_2wp2.
  - For counterexamples: exact W, D via full min_span + threat config dump.

Calibration: the 64 published classes are re-decided and compared with
famA-census-wd.jsonl values (hardcoded below).

Outputs: outputs/famA-extend.jsonl (incremental), progress file for resume.
"""
import sys, json, os, time, math
from math import isqrt, gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import min_span, _feasible

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "famA-extend.jsonl")
PROG = os.path.join(HERE, "..", "outputs", "famA-extend-progress.json")

CAP = 10 ** 21
MAX_POINTS = 8000
NEW_PER_COLUMN = 40

# ---- deterministic primality / factoring ----
_MR = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_prime(n):
    if n < 2:
        return False
    for p in _MR:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    if is_prime(n):
        return n
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1

def factor(n):
    f = {}
    if n <= 1:
        return f
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            f[v] = f.get(v, 0) + 1
            continue
        d = pollard(v)
        stack.append(d)
        stack.append(v // d)
    return f

# ---- Cornacchia for p = x^2 + y^2 (p prime 1 mod 4), x odd ----
def gauss_pair_big(p):
    if p == 2:
        return (1, 1)
    # find x0 with x0^2 = -1 mod p (first non-residue base; deterministic scan)
    a = 2
    while a < 5000:
        x0 = pow(a, (p - 1) // 4, p)
        if x0 * x0 % p == p - 1:
            break
        a += 1
    else:
        raise ValueError("no sqrt(-1) for %d" % p)
    r0, r1 = p, x0
    while r1 * r1 > p:
        r0, r1 = r1, r0 % r1
    b = isqrt(p - r1 * r1)
    assert r1 * r1 + b * b == p
    if r1 % 2 == 1:
        return (r1, b)
    return (b, r1)

def gmul(z1, z2):
    a, b = z1
    c, d = z2
    return (a * c - b * d, a * d + b * c)

def circle_points_factored(m, f):
    divs = [(1, 0)]
    for p, e in sorted(f.items()):
        if p % 4 == 3:
            real = p ** e
            divs = [(g[0] * real, g[1] * real) for g in divs]
        elif p == 2:
            continue
        else:
            a, b = gauss_pair_big(p)
            pi = (a, b)
            pib = (a, -b)
            pw = [(1, 0)]
            for _ in range(2 * e):
                pw.append(gmul(pw[-1], pi))
            pwb = [(1, 0)]
            for _ in range(2 * e):
                pwb.append(gmul(pwb[-1], pib))
            nd = []
            for g in divs:
                for al in range(2 * e + 1):
                    nd.append(gmul(gmul(g, pw[al]), pwb[2 * e - al]))
            divs = nd
    pts = set()
    for (a, b) in divs:
        for (x, y) in ((a, b), (-a, -b), (-b, a), (b, -a)):
            pts.add((x, y))
    return sorted(pts)

def coset_B_big(m, f):
    return [(x, y) for (x, y) in circle_points_factored(m, f) if x % 4 == 0]

# ---- feasibility (same semantics as kyouen_lib._feasible) ----
def feasible(pts, s, k=5):
    pts_sorted = sorted(pts)
    n = len(pts_sorted)
    for i in range(n):
        x0 = pts_sorted[i][0]
        j = i
        ys = []
        while j < n and pts_sorted[j][0] <= x0 + s:
            ys.append(pts_sorted[j][1])
            j += 1
        if len(ys) >= k:
            ys.sort()
            lo = 0
            for hi in range(len(ys)):
                while ys[hi] - ys[lo] > s:
                    lo += 1
                if hi - lo + 1 >= k:
                    return True
    return False

# ---- columns ----
# 12 published columns (1815z census, k <= 3000) + 3 new columns beyond it
# (next solutions of (2k)^2 - s*a^2 = -1 for the CE-rich s=5 family and s=13):
#   k=6119:   (2k,a) = (12238, 5473),  s=5
#   k=11691:  (2k,a) = (23382, 6485),  s=13
#   k=109801: (2k,a) = (219602, 98209), s=5
COLUMNS = [(1, 5, 1), (9, 13, 5), (19, 5, 17), (35, 29, 13), (91, 53, 25),
           (189, 85, 41), (341, 5, 305), (559, 173, 85), (855, 229, 113),
           (1241, 293, 145), (1729, 365, 181), (2331, 445, 221),
           (6119, 5, 5473), (11691, 13, 6485), (109801, 5, 98209)]

# published classes (m, k, w, W, COUNTEREXAMPLE) from famA-census-wd.jsonl
PUBLISHED = {
 65:(1,29,60,False), 1165:(1,521,1044,False), 20905:(1,9349,5566,False),
 375125:(1,167761,154078,False), 6731345:(1,3010349,1028462,False),
 120789085:(1,54018521,6069420,False), 2167472185:(1,969323029,1938646060,False),
 38893710245:(1,17393796001,3084260742,False), 697919312225:(1,312119004989,12483184040,False),
 25:(1,11,40,False), 445:(1,199,400,False), 7985:(1,3571,7144,False),
 143285:(1,64079,128160,False), 2571145:(1,1149851,2299704,False),
 46137325:(1,20633239,5078944,False), 827900705:(1,370248451,223995648,False),
 14856075365:(1,6643838879,13287677760,False), 266581455865:(1,119218851371,41986042784,False),
 77285:(9,4287,6120,False), 100315865:(9,5564523,18696994,False),
 130209915485:(9,7222746567,9102605376,False), 7085:(9,393,1636,False),
 9196265:(9,510117,2040532,False), 11936744885:(9,662131473,2648525956,False),
 19805:(19,521,3626,False), 355385:(19,9349,29646,False), 6377125:(19,167761,829562,False),
 114432865:(19,3010349,6020698,True), 2053414445:(19,54018521,22493618,False),
 36847027145:(19,969323029,6604750786,False), 661193074165:(19,17393796001,14291382408,False),
 7565:(19,199,1432,False), 135745:(19,3571,24408,False), 2435845:(19,64079,436696,False),
 43709465:(19,1149851,7834904,False), 784334525:(19,20633239,30067388,False),
 14074311985:(19,370248451,740496902,True), 252553281205:(19,6643838879,45269634904,False),
 264277:(35,3775,81250,False), 7125677:(35,101785,203570,True),
 5180357377:(35,73997555,1595157746,False), 139677520177:(35,1995189565,9084883692,False),
 3377425:(91,18557,312056,False), 172182425:(91,946043,5594390,False),
 447502056325:(91,2458765393,19196186166,False),
 23715425:(189,62739,359310,False), 1968094505:(189,5206581,35317200,False),
 6376025:(341,9349,206184,False), 114413125:(341,167761,10003500,False),
 2053060225:(341,3010349,32862020,False), 36840670925:(341,54018521,382850660,False),
 661079016425:(341,969323029,89642243304,False), 2435425:(341,3571,331336,False),
 43701925:(341,64079,5924884,False), 784199225:(341,1149851,106338424,False),
 14071884125:(341,20633239,357675400,False), 252509715025:(341,370248451,3394209830,False),
 427459645:(559,382343,10893372,False), 73093099445:(559,65378417,1026236156,False),
 1327515977:(855,776325,50049128,False), 301340278577:(855,176222355,1039109030,False),
 3585266665:(1241,1444507,242687064,False), 8681271325:(1729,2510489,21340152,False),
 19256442725:(2331,4130511,24561782,False),
}

def unit_of(s):
    u = 1
    while True:
        t2 = 4 + s * u * u
        t = isqrt(t2)
        if t * t == t2 and t % 2 == 1 and u % 2 == 1:
            return (t, u)
        u += 2

def decide_class(m, k, w, e, s, a, full=False):
    """Return decision dict for one Family A class."""
    f = factor(m)
    B = coset_B_big(m, f)
    nB = len(B)
    rec = {"m": m, "k": k, "w": w, "e": e, "n": nB}
    if nB < 5:
        rec["status"] = "tiny"
        return rec
    if nB > MAX_POINTS:
        rec["status"] = "skipped_too_many_points"
        return rec
    c = 2 + 2 * k * w
    H = w - 4 * k
    b = w + 4 * k
    sx = 2 * k * w - 2
    assert c * c + H * H == m * m and sx * sx + b * b == m * m
    assert c % 4 == 0 and sx % 4 == 0
    two_w = 2 * w
    # W side
    w_ge = not feasible(B, two_w - 2, 5)
    others = [Q for Q in B if not (Q[0] in (c, sx) and abs(Q[1]) in (H, b))]
    box = [Q for Q in others if sx <= Q[0] <= sx + two_w and -b <= Q[1] <= H]
    w_le = len(box) > 0
    rec["W_ge_2w"] = w_ge
    rec["W_le_2w"] = w_le
    # D side
    rot = [(x - y, x + y) for (x, y) in B]
    d_le4 = feasible(rot, two_w + 4, 5)
    d_le2 = feasible(rot, two_w + 2, 5)
    rec["D_le_2wp4"] = d_le4
    rec["D_le_2wp2"] = d_le2
    ce = w_ge and w_le and d_le4 and not d_le2
    rec["COUNTEREXAMPLE"] = ce
    rec["status"] = "decided"
    if ce or full:
        W = min_span(B, 5)
        D = min_span(rot, 5)
        rec["W"] = W
        rec["D"] = D
        rec["gap"] = D - W
        if ce:
            rec["threat_box"] = [[q[0], q[1]] for q in box[:4]]
    return rec

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "extend"
    t0 = time.time()
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                r = json.loads(line)
                if r.get("status") in ("decided", "tiny"):
                    done.add(r["m"])
            except Exception:
                pass
    out = open(OUT, "a")
    if mode == "calibrate":
        bad = 0
        n = 0
        for (m, (k, w, Wpub, CEpub)) in sorted(PUBLISHED.items()):
            if m in done:
                continue
            # find e from m = a*s*e
            s, a = [(ss, aa) for (kk, ss, aa) in COLUMNS if kk == k][0]
            e = m // (a * s)
            rec = decide_class(m, k, w, e, s, a)
            exp_ce = CEpub
            got_ce = rec.get("COUNTEREXAMPLE", None)
            # expected W side from published W
            exp_side = "eq" if Wpub == 2 * w else ("lt" if Wpub < 2 * w else "gt")
            if got_ce is None:
                got_side = "skip"
            else:
                got_side = "eq" if (rec["W_ge_2w"] and rec["W_le_2w"]) else ("lt" if not rec["W_ge_2w"] else "gt")
            ok = (got_side == exp_side) and (got_ce is None or got_ce == exp_ce)
            n += 1
            if not ok:
                bad += 1
                print("MISMATCH", m, "exp", exp_side, exp_ce, "got", got_side, got_ce, rec)
            out.write(json.dumps(rec) + "\n")
            out.flush()
            print(f"cal {m} k={k} side={got_side} ce={got_ce} ok={ok} el={time.time()-t0:.0f}s", flush=True)
            if time.time() - t0 > 260:
                print("checkpoint stop")
                return
        print(f"calibration done: {n} checked, {bad} mismatches")
        return
    if mode in ("exact", "exactall"):
        # exact W/D: "exact" = only D_le_2wp2 classes; "exactall" = all
        # decided classes with |B| <= 810 lacking exact values
        outf = os.path.join(HERE, "..", "outputs", "famA-extend-exact.jsonl")
        seen = set()
        if os.path.exists(outf):
            for line in open(outf):
                try:
                    seen.add(json.loads(line)["m"])
                except Exception:
                    pass
        ex = open(outf, "a")
        cols = {k: (s, a) for (k, s, a) in COLUMNS}
        for line in open(OUT):
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("status") != "decided":
                continue
            if mode == "exact" and not r.get("D_le_2wp2"):
                continue
            if mode == "exactall" and (r.get("n", 0) > 810 or "W" in r):
                continue
            if r["m"] in seen or "W" in r:
                continue
            s, a = cols[r["k"]]
            e = r["m"] // (a * s)
            rec = decide_class(r["m"], r["k"], r["w"], e, s, a, full=True)
            ex.write(json.dumps(rec) + "\n")
            ex.flush()
            print(f"exact m={r['m']} k={r['k']} W={rec.get('W')} D={rec.get('D')} "
                  f"gap={rec.get('gap')} el={time.time()-t0:.0f}s", flush=True)
            if time.time() - t0 > 260:
                print("checkpoint stop")
                return
        print("exact pass done")
        return
    # extend mode
    for (k, s, a) in COLUMNS:
        t, u = unit_of(s)
        w0 = isqrt(s - 4)
        assert w0 * w0 == s - 4
        w, e = w0, 1
        new_count = 0
        while new_count < NEW_PER_COLUMN:
            # step
            w, e = (t * w + s * u * e) // 2, (u * w + t * e) // 2
            if w % 2 == 1 and e % 2 == 1 and w > 4 * k:
                m = a * s * e
                if m > CAP:
                    break
                if m in PUBLISHED or m in done:
                    continue
                rec = decide_class(m, k, w, e, s, a)
                out.write(json.dumps(rec) + "\n")
                out.flush()
                new_count += 1
                print(f"ext m={m} k={k} w={w} n={rec.get('n')} ce={rec.get('COUNTEREXAMPLE')} "
                      f"Wside={('ge' if rec.get('W_ge_2w') else 'lt') + ('+le' if rec.get('W_le_2w') else '')} "
                      f"el={time.time()-t0:.0f}s", flush=True)
                if rec.get("COUNTEREXAMPLE"):
                    print("*** NEW COUNTEREXAMPLE ***", m, k, w)
                if time.time() - t0 > 260:
                    print("checkpoint stop")
                    return
        print(f"column k={k} done ({new_count} new)", flush=True)
    print("all columns done")

if __name__ == "__main__":
    main()
