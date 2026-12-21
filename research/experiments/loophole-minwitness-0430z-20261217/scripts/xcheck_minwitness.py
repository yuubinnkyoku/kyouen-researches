#!/usr/bin/env python3
"""xcheck_minwitness.py — minwitness_scan.js の独立再実装（Python・第2 vantage）。

Node 版との相違点（独立性）:
  - 言語: Python
  - F 列挙: bad[] sieve（3mod4 素因数マーク）による F membership + DFS による
    因数分解付き列挙の二重化（sieve 側は Node の DFS と独立の算法）
  - sqrt(-1): Tonelli-Shanks（Node 版は a^((p-1)/4) 单一指数）
  - ncut5: itertools.combinations 全列挙（出版 class_check.py と同型・Node 版は window 法）
  - 類解析・点計算は RC 理論に基づく独立記述

使用法:
  python3 xcheck_minwitness.py --q0 9            # 1分母の全走査
  python3 xcheck_minwitness.py --q0 63 --lo A --hi B   # 範囲分割実行
  python3 xcheck_minwitness.py --sieve-count 63   # bad[] sieve で F count のみ
  python3 xcheck_minwitness.py --mincheck         # q0=1..64 の ncut5min(minM) 再検証
"""
import sys, json, os
from math import isqrt
from itertools import combinations

HI_GLOBAL = 51642565

def sieve_bytearray(limit):
    """Eratosthenes sieve, returns bytearray is_prime (1 = prime)."""
    isp = bytearray([1]) * (limit + 1)
    isp[0] = isp[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if isp[i]:
            isp[i * i :: i] = bytearray(len(range(i * i, limit + 1, i)))
    return isp

def primes_of(isp, limit, residue):
    out = []
    idx = 2
    while True:
        idx = isp.find(b"\x01", idx)
        if idx < 0 or idx > limit:
            break
        if idx % 4 == residue:
            out.append(idx)
        idx += 1
    return out

_cache = {}
def sqrt_m1(p):
    """Tonelli-Shanks: x with x^2 ≡ -1 (mod p), p ≡ 1 mod 4 prime."""
    if p in _cache:
        return _cache[p]
    n = p - 1
    if pow(n, (p - 1) // 2, p) != 1:
        raise ValueError("p-1 not QR")
    Q, S = n, 0
    while Q % 2 == 0:
        Q //= 2
        S += 1
    # find z: QNR
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    M, c, t, R = S, pow(z, Q, p), pow(n, Q, p), pow(n, (Q + 1) // 2, p)
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (M - i - 1), p)
        M, c = i, b * b % p
        t = t * c % p
        R = R * b % p
    assert R * R % p == n
    _cache[p] = R
    return R

def cornacchia(p):
    """(a,b) with a^2+b^2 = p, p ≡ 1 mod 4 prime."""
    x = sqrt_m1(p)
    r0, r1 = p, x
    while r1 * r1 >= p:
        r0, r1 = r1, r0 % r1
    b2 = p - r1 * r1
    b = isqrt(b2)
    assert b * b == b2
    return (max(r1, b), min(r1, b))

def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

def gen_reps(fac, s):
    base = [(1, 0)]
    for (p, e) in fac:
        a, b = cornacchia(p)
        pi, pc = (a, b), (a, -b)
        powpi = [(1, 0)]
        powpc = [(1, 0)]
        for k in range(1, e + 1):
            powpi.append(gmul(powpi[-1], pi))
            powpc.append(gmul(powpc[-1], pc))
        base = [gmul(gmul(g, powpi[k]), powpc[e - k]) for g in base for k in range(e + 1)]
    if s == 1:
        base = [(g[0] - g[1], g[0] + g[1]) for g in base]
    out, seen = [], set()
    for (x, y) in base:
        for u in ((x, y), (-x, -y), (-y, x), (y, -x)):
            if u not in seen:
                seen.add(u)
                out.append(u)
    prodEE = 1
    for (_, e) in fac:
        prodEE *= e + 1
    assert len(out) == 4 * prodEE, (len(out), 4 * prodEE)
    return out

def ncut5_comb(pts):
    best = None
    for T in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in T]
        ys = [pts[i][1] for i in T]
        v = max(max(xs) - min(xs), max(ys) - min(ys)) + 1
        if best is None or v < best:
            best = v
    return best

def analyze(reps, q0):
    groups = {}
    for z in reps:
        key = (z[0] % q0, z[1] % q0)
        groups.setdefault(key, []).append(z)
    classes = []
    ncut5min = None
    for rho, gz in groups.items():
        if len(gz) < 5:
            continue
        from math import gcd
        if gcd(gcd(rho[0], rho[1]), q0) != 1:
            continue
        w0x, w0y = (q0 - rho[0]) % q0, (q0 - rho[1]) % q0
        pts = [((z[0] + w0x) // q0, (z[1] + w0y) // q0) for z in gz]
        assert all((z[0] + w0x) % q0 == 0 and (z[1] + w0y) % q0 == 0 for z in gz)
        v = ncut5_comb(pts)
        classes.append({"rho": list(rho), "size": len(gz), "ncut5": v})
        if ncut5min is None or v < ncut5min:
            ncut5min = v
    return ncut5min, classes

def factorize(M):
    n, s = M, 0
    while n % 2 == 0:
        n //= 2
        s += 1
    fac = []
    d = 3
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            fac.append((d, e))
        d += 2
    if n > 1:
        fac.append((n, 1))
    return fac, s

def main():
    args = sys.argv[1:]
    def flag(name):
        return name in args
    def val(name):
        return int(args[args.index(name) + 1])

    loo = {e["q0"]: e for e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../inputs/loophole-witnesses.json")))}

    if flag("--mincheck"):
        minq = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../inputs/minq-table.json")))
        first = {r["q0"]: r["first"] for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../inputs/first-table-merged.json")))["rows"]}
        rows = []
        for q0 in range(1, 65):
            if q0 <= 2:
                minM = None
                for M in range(1, 101):
                    fac, s = factorize(M)
                    if s > 1 or any(p % 4 != 1 for p, _ in fac):
                        continue
                    reps = gen_reps(fac, s)
                    ncm, cls = analyze(reps, q0)
                    if cls:
                        minM = M
                        break
            else:
                minM = minq[str(q0)]
                fac, s = factorize(minM)
                reps = gen_reps(fac, s)
                ncm, cls = analyze(reps, q0)
            nfull = min(
                max(max(p[0] for p in pts_of(reps, q0, cl["rho"])) - min(p[0] for p in pts_of(reps, q0, cl["rho"])),
                    max(p[1] for p in pts_of(reps, q0, cl["rho"])) - min(p[1] for p in pts_of(reps, q0, cl["rho"]))) + 1
                for cl in cls)
            rows.append({"q0": q0, "first": first[q0], "minM": minM, "ncut5min_at_minM": ncm,
                         "nfull_star": nfull, "side": "first" if ncm == first[q0] else ("nfull*" if ncm == nfull else "INTERMEDIATE")})
        json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../outputs/xcheck-mincheck.json"), "w"), indent=1)
        print("mincheck rows:", len(rows), "intermediate:", sum(1 for r in rows if r["side"] == "INTERMEDIATE"))
        return

    if flag("--sieve-count"):
        q0 = val("--sieve-count")
        cfg = loo[q0]
        hi = cfg["witnessM"]
        isp = sieve_bytearray(hi)
        p3 = primes_of(isp, hi, 3)
        bad = bytearray(hi + 1)
        for p in p3:
            bad[p :: p] = b"\x01" * ((hi - p) // p + 1)
        lo = cfg["minM"]
        cnt = 0
        for M in range(lo, hi + 1):
            if M % 2 == 0:
                if M % 4 == 0:
                    continue
                v = M // 2
            else:
                v = M
            if not bad[v]:
                cnt += 1
        print(json.dumps({"q0": q0, "sieveFCount": cnt, "publishedFCount": None}))
        return

    q0 = val("--q0")
    cfg = loo[q0]
    lo = flag("--lo") and val("--lo") or cfg["minM"]
    hi = flag("--hi") and val("--hi") or cfg["witnessM"]

    # DFS enumeration of F members (odd) up to hi, process those in [lo, hi] (M = v or 2v)
    isp = sieve_bytearray(isqrt(hi) + 1)
    # primes 1mod4 up to hi: need full sieve up to hi for the DFS prime list
    isp_full = sieve_bytearray(hi)
    p1 = primes_of(isp_full, hi, 1)

    fCount = 0
    primCount = 0
    landscape = []
    witnesses = []
    prodBelow5WithPrim = 0

    def process(v, fac):
        nonlocal fCount, primCount, prodBelow5WithPrim
        prodEE = 1
        for (_, e) in fac:
            prodEE *= e + 1
        for s in (0, 1):
            M = v if s == 0 else 2 * v
            if not (lo <= M <= hi):
                continue
            fCount += 1
            reps = gen_reps(fac, s)
            ncm, cls = analyze(reps, q0)
            if cls:
                primCount += 1
                if prodEE < 5:
                    prodBelow5WithPrim += 1
                landscape.append({"M": M, "prodEE": prodEE, "ncut5min": ncm,
                                  "classes": cls})
                if ncm == cfg["first"]:
                    witnesses.append(M)

    def dfs(idx, val_, fac):
        for i in range(idx, len(p1)):
            p = p1[i]
            if val_ * p > hi:
                break
            v = val_
            e = 0
            while True:
                v *= p
                e += 1
                if v > hi:
                    break
                fac.append((p, e))
                if v >= lo // 2:
                    process(v, fac)
                dfs(i + 1, v, fac)
                fac.pop()

    dfs(0, 1, [])
    landscape.sort(key=lambda r: r["M"])
    witnesses.sort()
    out = {"q0": q0, "first": cfg["first"], "minM": cfg["minM"], "witnessM": cfg["witnessM"],
           "lo": lo, "hi": hi, "fCount": fCount, "primCount": primCount,
           "prodBelow5WithPrim": prodBelow5WithPrim, "landscape": landscape,
           "witnesses": witnesses, "Mstar": witnesses[0] if witnesses else None}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../outputs/xcheck-scan-q%d.json" % q0)
    json.dump(out, open(path, "w"), indent=1)
    print("q0=%d fCount=%d primCount=%d landscape=%d Mstar=%s prodBelow5WithPrim=%d" % (q0, fCount, primCount, len(landscape), out["Mstar"], prodBelow5WithPrim))

def pts_of(reps, q0, rho):
    w0x, w0y = (q0 - rho[0]) % q0, (q0 - rho[1]) % q0
    return [((z[0] + w0x) // q0, (z[1] + w0y) // q0) for z in reps
            if z[0] % q0 == rho[0] % q0 and z[1] % q0 == rho[1] % q0]

if __name__ == "__main__":
    main()
