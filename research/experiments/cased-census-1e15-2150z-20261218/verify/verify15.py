#!/usr/bin/env python3
"""Independent Python verification of the 1e15 case-D census (fast lane 2026-12-18).

Extends the published 1915z verify.py to m <= 1e15:
  - factorization: strip primes < 1000, then deterministic Miller-Rabin
    (valid < 3.3e24) + Pollard-Brent rho for the leftover (<= 1e15, so the
    leftover is 1, p, p^2 or p*q with p,q > 1000 -- all handled exactly),
  - two-square decomposition of p = 1 mod 4 primes by Cornacchia's algorithm
    (Tonelli-Shanks sqrt of -1), replacing the brute a-scan,
  - brute full-circle x-scan cross-check for every class with odd part M <= 1e6,
  - structural checks for ALL records (m^2 identity, fam side condition, bounds,
    squarefree parametrization s*a*b, rungs, n, configExists, nestedBest),
  - full independent W/D recomputation for a targeted subset
    (all famA; famB pure + gap0 + small-gap w2 + largest-n + seeded random).

Usage:
  python3 verify15.py structural famB-1e15.jsonl famA-1e15.jsonl
  python3 verify15.py wd famB-1e15.jsonl famA-1e15.jsonl [--slice i k]
"""
import json, sys, random
from math import isqrt
from bisect import insort_left, bisect_left
from itertools import combinations

MBOUND = 10**15
WMAX = 44721359   # floor(sqrt(2*1e15))
KMAX = 11180339   # floor(sqrt(1e15/8))

# ---------------- number theory ----------------
def sieve_small(n):
    b = bytearray([1]) * (n + 1)
    b[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if b[i]:
            b[i * i :: i] = b"\x00" * len(b[i * i :: i])
    return [i for i in range(2, n + 1) if b[i]]

SMALL = sieve_small(1000)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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

def pollard_brent(n):
    """Brent's cycle-finding rho; returns a nontrivial factor of composite n."""
    from math import gcd
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in range(1, 200):
        f = lambda v: (v * v + c) % n
        x = y = (2 + c) % n
        g, r, q = 1, 1, 1
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = f(y)
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = f(y)
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = f(ys)
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
    raise ValueError("rho exhausted " + str(n))

def factorize(n):
    """Exact factorization of n <= ~1e15 (also correct beyond, via recursion)."""
    f = {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            f[v] = f.get(v, 0) + 1
            continue
        r = isqrt(v)
        if r * r == v:
            stack.append(r)
            stack.append(r)
            continue
        d = pollard_brent(v)
        stack.append(d)
        stack.append(v // d)
    return f

def sqrt_m1(p):
    """x with x^2 = -1 mod p, p prime = 1 mod 4 (Euler criterion on a QNR)."""
    for a in range(2, 5000):
        if pow(a, (p - 1) // 2, p) == p - 1:
            return pow(a, (p - 1) // 4, p)
    raise ValueError("sqrt -1 fail " + str(p))

def two_square(p):
    """(x, y) with x^2 + y^2 = p, p prime = 1 mod 4, by Cornacchia."""
    r = sqrt_m1(p)
    r = min(r, p - r)
    a, b = p, r
    while b * b > p:
        a, b = b, a % b
    t = p - b * b
    x = isqrt(t)
    if x * x != t:
        raise ValueError("cornacchia fail " + str(p))
    return (b, x)

# ---------------- reps / rungs / points (published construction, Python) ----------------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

def gpow(z, e):
    r = (1, 0)
    b = z
    while e > 0:
        if e & 1:
            r = gmul(r, b)
        b = gmul(b, b)
        e >>= 1
    return r

def reps_gauss(m):
    f = factorize(m)
    D = 1
    p1 = []
    for p, e in f.items():
        if p % 4 == 3:
            D *= p**e
        elif p % 4 == 1:
            p1.append((p, e))
    cur = [(1, 0)]
    for p, e in p1:
        a, b = two_square(p)
        pi, piB = (a, b), (a, -b)
        ch = [gmul(gpow(pi, al), gpow(piB, 2 * e - al)) for al in range(2 * e + 1)]
        cur = [gmul(c, h) for c in cur for h in ch]
    return [(abs(D * x), abs(D * y)) for x, y in cur]

def reps_brute(M):
    reps = []
    M2 = M * M
    for x in range(0, M + 1):
        y2 = M2 - x * x
        y = isqrt(y2)
        if y * y == y2:
            reps.append((x, y))
    return reps

def rungs_from_reps(m, reps):
    rungs = {0: m}
    for x, y in reps:
        if x % 4 == 0 and y % 2 == 1:
            if x not in rungs:
                rungs[x] = y
            elif rungs[x] != y:
                raise ValueError(f"rung mismatch m={m} x={x}")
        if y % 4 == 0 and x % 2 == 1:
            if y not in rungs:
                rungs[y] = x
            elif rungs[y] != x:
                raise ValueError(f"rung mismatch m={m} y={y}")
    return rungs

def rungs_of(m):
    M = m
    while M % 2 == 0:
        M //= 2
    rungs = rungs_from_reps(m, reps_gauss(m))
    if M <= 1000000:
        rb = rungs_from_reps(m, reps_brute(M))
        if rb != rungs:
            raise ValueError(f"brute vs gauss rung mismatch m={m}")
    return rungs

def points_of(m):
    rungs = rungs_of(m)
    pts = []
    for x, h in rungs.items():
        if x == 0:
            pts.append((0, h))
            pts.append((0, -h))
        else:
            pts.extend([(x, h), (x, -h), (-x, h), (-x, -h)])
    return pts, rungs

# ---------------- W / D (published WDfast semantics, Python) ----------------
def exists5(ax, ay, order, T):
    n = len(order)
    win = []
    lo = 0
    for hi in range(n):
        val = ay[order[hi]]
        insort_left(win, val)
        while ax[order[hi]] - ax[order[lo]] > T:
            del win[bisect_left(win, ay[order[lo]])]
            lo += 1
        pos = bisect_left(win, val)
        j0 = max(pos - 4, 0)
        j1 = min(pos, len(win) - 5)
        for j in range(j0, j1 + 1):
            if win[j + 4] - win[j] <= T:
                return True
    return False

def min_span(ax, ay, n):
    order = sorted(range(n), key=lambda i: ax[i])
    hi = max(max(ax) - min(ax), max(ay) - min(ay))
    if not exists5(ax, ay, order, hi):
        return None
    if n <= 2000:
        cands = set()
        for i in range(n):
            ai = ax[i]
            for j in range(i + 1, n):
                d = ai - ax[j]
                cands.add(d if d >= 0 else -d)
        for i in range(n):
            ai = ay[i]
            for j in range(i + 1, n):
                d = ai - ay[j]
                cands.add(d if d >= 0 else -d)
        cands = sorted(cands)
        lo_i, hi_i = 0, len(cands) - 1
        while lo_i < hi_i:
            mid = (lo_i + hi_i) // 2
            if exists5(ax, ay, order, cands[mid]):
                hi_i = mid
            else:
                lo_i = mid + 1
        return cands[lo_i]
    lo_i, hi_i = 0, hi
    while lo_i < hi_i:
        mid = (lo_i + hi_i) // 2
        if exists5(ax, ay, order, mid):
            hi_i = mid
        else:
            lo_i = mid + 1
    return lo_i

def wd_brute(pts):
    n = len(pts)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    us = [p[0] - p[1] for p in pts]
    vs = [p[0] + p[1] for p in pts]
    W = D = float("inf")
    for c in combinations(range(n), 5):
        sp = max(max(xs[i] for i in c) - min(xs[i] for i in c),
                 max(ys[i] for i in c) - min(ys[i] for i in c))
        sr = max(max(us[i] for i in c) - min(us[i] for i in c),
                 max(vs[i] for i in c) - min(vs[i] for i in c))
        if sp < W:
            W = sp
        if sr < D:
            D = sr
    return W, D

def wd(pts):
    n = len(pts)
    if n < 5:
        return None
    if n <= 50:
        return wd_brute(pts)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    us = [p[0] - p[1] for p in pts]
    vs = [p[0] + p[1] for p in pts]
    W = min_span(xs, ys, n)
    D = min_span(us, vs, n)
    return W, D

# ---------------- record checks ----------------
def check_structural(rec):
    m, k, w, fam = rec["m"], rec["k"], rec["w"], rec["fam"]
    errs = []
    # pure integer identities, no factoring
    if m * m != (4 * k * k + 1) * (w * w + 4):
        errs.append("m^2 != (4k^2+1)(w^2+4)")
    if k % 2 != 1 or w % 2 != 1:
        errs.append("k/w parity")
    if m > MBOUND:
        errs.append("m > MBOUND")
    if fam == "B":
        if not (w < 4 * k):
            errs.append("famB: w >= 4k")
        if w > WMAX:
            errs.append("famB: w > WMAX")
    else:
        if not (w > 4 * k):
            errs.append("famA: w <= 4k")
        if k > KMAX:
            errs.append("famA: k > KMAX")
    # squarefree parametrization: 4k^2+1 = s*a^2, w^2+4 = s*b^2, m = s*a*b
    s = rec["s"]
    if factorize(s) != {q: 1 for q in factorize(s)}:
        errs.append("s not squarefree")
    Nk, Nw = 4 * k * k + 1, w * w + 4
    if Nk % s or Nw % s:
        errs.append("s does not divide 4k^2+1 / w^2+4")
    else:
        ak, bw = isqrt(Nk // s), isqrt(Nw // s)
        if ak * ak != Nk // s or bw * bw != Nw // s:
            errs.append("4k^2+1 or w^2+4 not s*square")
        elif s * ak * bw != m:
            errs.append("m != s*a*b")
        # famB rec.a2 = w-column square root (scan stores sf(w^2+4));
        # famA rec.a = k-column square root, rec.e = w-column square root
        if fam == "B" and rec.get("a2") not in (None, bw):
            errs.append("a2 mismatch")
        if fam == "A" and rec.get("a") not in (None, ak):
            errs.append("a mismatch")
        if fam == "A" and rec.get("e") not in (None, bw):
            errs.append("e mismatch")
    # rungs / n / configExists / nestedBest
    pts, rungs = points_of(m)
    if fam == "B":
        c, H, b, sx, span = 2 * k * w + 2, 4 * k - w, 4 * k + w, 2 * k * w - 2, 8 * k
    else:
        c, H, b, sx, span = 2 * k * w + 2, w - 4 * k, w + 4 * k, 2 * k * w - 2, 2 * w
    if rungs.get(c) != H:
        errs.append(f"rung c: {rungs.get(c)} != {H}")
    if rungs.get(sx) != b:
        errs.append(f"rung sx: {rungs.get(sx)} != {b}")
    n = len(pts)
    if n != rec["n"]:
        errs.append(f"n: {n} != {rec['n']}")
    if fam == "A":
        nb = sum(1 for x in rungs if x > c)
        if nb != rec.get("nb"):
            errs.append(f"nb: {nb} != {rec.get('nb')}")
    config_exists = False
    nested_best = None
    for p, h in rungs.items():
        if p in (c, sx):
            continue
        v = abs(p - c) + h
        if v <= H:
            config_exists = True
            if nested_best is None or v < nested_best:
                nested_best = v
    if config_exists != rec["configExists"]:
        errs.append(f"configExists: {config_exists} != {rec['configExists']}")
    if nested_best != rec.get("nestedBest"):
        errs.append(f"nestedBest: {nested_best} != {rec.get('nestedBest')}")
    return errs, (pts, rungs)

def check_wd(rec, pts):
    m, k, w, fam = rec["m"], rec["k"], rec["w"], rec["fam"]
    W, D = wd(pts)
    span = 8 * k if fam == "B" else 2 * w
    errs = []
    if W != rec["W"]:
        errs.append(f"W: {W} != {rec['W']}")
    if D != rec["D"]:
        errs.append(f"D: {D} != {rec['D']}")
    if D - W != rec["gap"]:
        errs.append(f"gap: {D - W} != {rec['gap']}")
    Wmod4 = ((W % 4) + 4) % 4
    if Wmod4 != rec["Wmod4"]:
        errs.append("Wmod4")
    if (W == span) != rec["WeqSpan"]:
        errs.append("WeqSpan")
    if fam == "B" and (W == 8 * k) != rec["Weq8k"]:
        errs.append("Weq8k")
    if fam == "A" and (W == 2 * w) != rec["Weq2w"]:
        errs.append("Weq2w")
    pure = (W == span) and Wmod4 == 0
    if pure != rec["pure"]:
        errs.append("pure")
    threat = Wmod4 == 2 and (D - W) <= 6
    if threat != rec["w2threatGap8"]:
        errs.append("w2threatGap8")
    g4v = Wmod4 == 2 and (D - W) <= 2
    if g4v != rec["gap4violation"]:
        errs.append("gap4violation")
    return errs

def load(path):
    return [json.loads(l) for l in open(path) if l.strip().startswith("{")]

def wd_targets(B):
    """Targeted famB subset for full W/D recomputation."""
    t = set()
    t |= {r["m"] for r in B if r["pure"]}
    t |= {r["m"] for r in B if r["gap"] == 0}
    t |= {r["m"] for r in B if r["w2"] and r["gap"] <= 10000}
    t |= {r["m"] for r in sorted(B, key=lambda r: -r["n"])[:20]}
    rng = random.Random(20261218)
    t |= {r["m"] for r in rng.sample(B, 100)}
    return t

def main():
    mode = sys.argv[1]
    B = load(sys.argv[2])
    A = load(sys.argv[3])
    all_recs = B + A
    if mode == "structural":
        ok = 0
        bad = 0
        for i, rec in enumerate(all_recs):
            try:
                errs, _ = check_structural(rec)
            except Exception as e:
                errs = [f"EXC {e}"]
            if errs:
                bad += 1
                print("FAIL " + json.dumps({k: rec[k] for k in ("fam", "m", "k", "w")}) + " " + "; ".join(errs), flush=True)
            ok += not errs
            if (i + 1) % 500 == 0:
                print(f"  ... {i + 1}/{len(all_recs)} structural ok={ok} bad={bad}", flush=True)
        print(f"STRUCTURAL: {len(all_recs)} records, pass={ok}, fail={bad}")
        sys.exit(1 if bad else 0)
    elif mode == "wd":
        targets = wd_targets(B)
        slice_i = slice_k = None
        if "--slice" in sys.argv:
            slice_i = int(sys.argv[sys.argv.index("--slice") + 1])
            slice_k = int(sys.argv[sys.argv.index("--slice") + 2])
        todo = [r for r in all_recs if r["fam"] == "A" or r["m"] in targets]
        if slice_i is not None:
            todo = [r for j, r in enumerate(todo) if j % slice_k == slice_i]
        ok = 0
        bad = 0
        for i, rec in enumerate(todo):
            try:
                _, (pts, _) = check_structural(rec)
                errs = check_wd(rec, pts)
            except Exception as e:
                errs = [f"EXC {e}"]
            if errs:
                bad += 1
                print("FAIL " + json.dumps({k: rec[k] for k in ("fam", "m", "k", "w", "n")}) + " " + "; ".join(errs), flush=True)
            ok += not errs
            if (i + 1) % 25 == 0:
                print(f"  ... {i + 1}/{len(todo)} wd ok={ok} bad={bad}", flush=True)
        print(f"WD: {len(todo)} records, pass={ok}, fail={bad}")
        sys.exit(1 if bad else 0)
    else:
        raise SystemExit("unknown mode")

if __name__ == "__main__":
    main()
