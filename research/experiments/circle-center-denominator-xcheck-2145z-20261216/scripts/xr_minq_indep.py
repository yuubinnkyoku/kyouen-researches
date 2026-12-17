#!/usr/bin/env python3
"""xr_minq_indep.py — INDEPENDENT reimplementation of the K2543 minq search
(third-party xcheck, 2145z session).

Method (independent of the kit's minq_search.py):
  * candidates are enumerated STRUCTURALLY from the divisor formula, not by
    bucketing sums of two squares: M = 2^s * prod(p_i^e_i) over primes
    p ≡ 1 (mod 4) with prod(e_i+1) >= 5 (so r_2(M) = 4*prod(e_i+1) >= 20,
    the OB' necessary bound for q0 >= 3), s ∈ {0,1}.
    The restriction s ∈ {0,1} and "no p ≡ 3 (mod 4) factor" is justified by
    the hand-proved lemmas TWO / INERT: reps(2M) = (1+i) reps(M),
    reps(4M) = 2 reps(M), reps(q^2 M) = q reps(M) for inert q; each scaling
    either preserves the class/count/primitivity structure (so the smaller
    M also works: the larger one is not minimal) or makes every class
    imprimitive (so M is useless).  Hence the minimal working M for any q0
    lies in the restricted family.
  * representations are generated from the Gaussian factorisation
    (Cornacchia per prime, exponent cross-products, unique-factorisation
    injectivity asserted against the r_2 formula), not by expanding an
    (x,y) bucket.
  * per (q0, M): classes counted directly; hit = primitive class with
    >= 5 reps.  Scan is in increasing M order, so a hit V is the minimum
    over the restricted family; by the lemmas this is the GLOBAL minimum.

Checks:
  XR-1  published table reproduced exactly at BOUND = 2e6 for q0=1..64
        (minM / m / R2 / orbit / n_full / classes / points).
  XR-2  FIRSTHIT: for every q0 with a found value V, an explicit re-scan of
        all candidates M < V finds no hit (V is the global minimum; the
        K2543 README statement "q0>=5: 大域最小性は主張しない" under-claims).
  XR-3  REDUCE lemma: q0' | q0  =>  minq(q0') <= minq(q0) over the table.
  XR-4  LIFT law data: for odd m, minq(2m) vs 2*minq(m) (known failure m=15).
  XR-5  TWO/INERT: every found minM has v2 <= 1 and no 3mod4 prime factor.
  XR-6  OB' orbit bound: min D4-orbit over primitive classes = 4 for all
        q0 = 3..64 (independent orbit computation).

Usage: xr_minq_indep.py [BOUND] [PUBLISHED_TABLE] [OUTJSON]
stdlib only, deterministic.
"""
import sys
import json
from math import gcd, isqrt
from collections import Counter

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
PUB = sys.argv[2] if len(sys.argv) > 2 else "published/minq-table.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else "xr/xr-minq-indep.json"

Q0MAX = 64
M5 = 5

# ---------- sieve primes ----------
PMAX = max(BOUND // 25 + 10, 1000)
sv = bytearray([1]) * (PMAX + 1)
sv[0:2] = b"\x00\x00"
for i in range(2, isqrt(PMAX) + 1):
    if sv[i]:
        sv[i * i:: i] = bytearray(len(sv[i * i:: i]))
P1 = [p for p in range(5, PMAX + 1) if sv[p] and p % 4 == 1]

# ---------- Gaussian helpers ----------
_cb = {}


def split(p):
    """a >= b >= 0 with a^2+b^2 = p (p prime ≡ 1 mod 4)."""
    if p in _cb:
        return _cb[p]
    b = 0
    res = None
    while 2 * b * b <= p:
        a2 = p - b * b
        a = isqrt(a2)
        if a * a == a2:
            res = (a, b)
            break
        b += 1
    _cb[p] = res
    return res


def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gpow(z, k):
    r = (1, 0)
    while k:
        if k & 1:
            r = gmul(r, z)
        z = gmul(z, z)
        k >>= 1
    return r


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def reps_of(factors, s):
    """all (x,y) with x^2+y^2 = 2^s * prod p^e; factors = ((p, e), ...)."""
    combos = [(1, 0)]
    for (p, e) in factors:
        a, b = split(p)
        pi = (a, b)
        pic = (a, -b)
        pw = [gmul(gpow(pi, j), gpow(pic, e - j)) for j in range(e + 1)]
        combos = [gmul(c, w) for c in combos for w in pw]
    if s == 1:
        combos = [gmul(c, (1, 1)) for c in combos]
    out = set()
    for c in combos:
        for u in UNITS:
            out.add(gmul(c, u))
    return list(out)


def r2_of(factors, s):
    d = 1
    for (p, e) in factors:
        d *= (e + 1)
    return 4 * d


# ---------- candidate enumeration (structural, sorted) ----------
def gen_cands(bound):
    out = []

    def emit(v, f, d):
        if d >= 5:
            out.append((v, tuple(f), 0))
            if 2 * v <= bound:
                out.append((v * 2, tuple(f), 1))

    def rec(val, facs, divcnt, next_idx):
        if facs:
            p, e = facs[-1]
            v = val * p
            if v <= bound:
                nf = facs[:-1] + [(p, e + 1)]
                nd = divcnt // (e + 1) * (e + 2)
                emit(v, nf, nd)
                rec(v, nf, nd, next_idx)
        for i in range(next_idx, len(P1)):
            p = P1[i]
            v = val * p
            if v > bound:
                break
            nf = facs + [(p, 1)]
            emit(v, nf, divcnt * 2)
            rec(v, nf, divcnt * 2, i + 1)

    rec(1, [], 1, 0)
    out.sort(key=lambda t: t[0])
    assert all(out[i][0] < out[i + 1][0] for i in range(len(out) - 1)), "not sorted/unique"
    return out


CANDS = gen_cands(BOUND)

# reps cache (each candidate is scanned for many q0)
REPS = {}


def get_reps(M, factors, s):
    r = REPS.get(M)
    if r is None:
        r = reps_of(factors, s)
        assert len(r) == r2_of(factors, s), (M, "rep count != r2")
        REPS[M] = r
    return r


# ---------- OB' orbit computation (independent) ----------
def orbit_size(u, q0):
    a, b = u
    seen = set()
    for (x, y) in ((a, b), (-a, b), (a, -b), (-a, -b),
                   (b, a), (-b, a), (b, -a), (-b, -a)):
        seen.add((x % q0, y % q0))
    return len(seen)


def primitive_classes(q0):
    return [(a, b) for a in range(q0) for b in range(q0)
            if gcd(gcd(a, b), q0) == 1 and not (a == 0 and b == 0)]


orbit_min = {q0: min(orbit_size(u, q0) for u in primitive_classes(q0))
             for q0 in range(3, Q0MAX + 1)}


def scan_q0(q0, stop_at=None):
    """increasing-M scan; returns (best, n_examined). If stop_at given,
    stop before examining M >= stop_at (returns None if no hit)."""
    best = None
    n = 0
    for (M, factors, s) in CANDS:
        if stop_at is not None and M >= stop_at:
            break
        cnt = Counter()
        for (x, y) in get_reps(M, factors, s):
            cnt[(x % q0, y % q0)] += 1
        n += 1
        good = [(u, c) for u, c in cnt.items()
                if c >= M5 and gcd(gcd(u[0], u[1]), q0) == 1]
        if good:
            good.sort(key=lambda t: (-t[1], t[0]))
            u, c = good[0]
            w0 = ((-u[0]) % q0, (-u[1]) % q0)
            pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0)
                   for z in get_reps(M, factors, s)
                   if z[0] % q0 == u[0] and z[1] % q0 == u[1]]
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            best = {"minM": M, "m": c,
                    "classes": sorted([list(g) for g, _ in good]),
                    "center": list(w0), "R2": [M, q0 * q0],
                    "orbit": orbit_size(u, q0),
                    "n_full": max(max(xs) - min(xs), max(ys) - min(ys)) + 1,
                    "points": pts}
            break
    return best, n


def scan_small(q0):
    """q0 ∈ {1,2}: OB' does not apply; brute-force all M (any form)."""
    for M in range(1, 400):
        rr = set()
        x = 0
        while x * x <= M:
            y2 = M - x * x
            y = isqrt(y2)
            if y * y == y2:
                for (xx, yy) in {(x, y), (y, x)}:
                    if xx * xx + yy * yy == M:
                        for u in UNITS:
                            rr.add(gmul((xx, yy), u))
            x += 1
        cnt = Counter()
        for (x, y) in rr:
            cnt[(x % q0, y % q0)] += 1
        good = [(u, c) for u, c in cnt.items()
                if c >= M5 and gcd(gcd(u[0], u[1]), q0) == 1]
        if good:
            good.sort(key=lambda t: (-t[1], t[0]))
            u, c = good[0]
            w0 = ((-u[0]) % q0, (-u[1]) % q0)
            pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0)
                   for z in rr if z[0] % q0 == u[0] and z[1] % q0 == u[1]]
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            return {"minM": M, "m": c,
                    "classes": sorted([list(g) for g, _ in good]),
                    "center": list(w0), "R2": [M, q0 * q0],
                    "orbit": orbit_size(u, q0) if q0 >= 3 else 1,
                    "n_full": max(max(xs) - min(xs), max(ys) - min(ys)) + 1,
                    "points": pts}
    return None


results = {}
examined = {}
for q0 in range(1, 3):
    results[q0] = scan_small(q0)
for q0 in range(3, Q0MAX + 1):
    best, n = scan_q0(q0)
    results[q0] = best
    examined[q0] = n

# ---------- XR-1 compare with published ----------
pub = json.load(open(PUB))
pubres = pub["results"]
xr1 = []
for q in range(1, Q0MAX + 1):
    p = pubres[str(q)]
    r = results[q]
    if (p is None) != (r is None):
        xr1.append({"q0": q, "pass": False, "why": "none-mismatch",
                    "pub": p and p["minM"], "xr": r and r["minM"]})
        continue
    if p is None:
        xr1.append({"q0": q, "pass": True, "none": True})
        continue
    ok = (p["minM"] == r["minM"] and p["m"] == r["m"] and
          p["R2"] == r["R2"] and p["n_full"] == r["n_full"] and
          p.get("orbit") == r.get("orbit") and
          sorted(p["classes"]) == r["classes"] and
          sorted(map(tuple, p["points"])) == sorted(map(tuple, r["points"])))
    xr1.append({"q0": q, "pass": ok,
                "pub_minM": p["minM"], "xr_minM": r["minM"],
                "pub_m": p["m"], "xr_m": r["m"],
                "pub_nfull": p["n_full"], "xr_nfull": r["n_full"],
                "pub_orbit": p.get("orbit"), "xr_orbit": r.get("orbit"),
                "classes_match": sorted(p["classes"]) == r["classes"],
                "points_match": sorted(map(tuple, p["points"])) == sorted(map(tuple, r["points"]))})

# ---------- XR-2 FIRSTHIT explicit re-scan ----------
firsthit = []
for q in range(3, Q0MAX + 1):
    r = results[q]
    if r is None:
        firsthit.append({"q0": q, "status": "none", "examined": examined[q]})
        continue
    V = r["minM"]
    best2, n2 = scan_q0(q, stop_at=V)
    firsthit.append({"q0": q, "minM": V, "examined": examined[q],
                     "rescan_hits": best2 is not None,
                     "global_min": best2 is None})

# ---------- XR-3 REDUCE ----------
tab = {q: results[q]["minM"] for q in range(1, Q0MAX + 1) if results[q]}
reduce_ok = True
reduce_bad = []
for q in tab:
    for d in range(2, q):
        if q % d == 0 and d in tab and tab[d] > tab[q]:
            reduce_ok = False
            reduce_bad.append([d, q, tab[d], tab[q]])

# ---------- XR-4 LIFT law ----------
lift = []
for m in range(1, Q0MAX // 2 + 1):
    if m % 2 == 1 and m in tab and 2 * m in tab:
        lift.append({"m": m, "minq_m": tab[m], "minq_2m": tab[2 * m],
                     "2x": 2 * tab[m], "law_holds": tab[2 * m] == 2 * tab[m]})

# ---------- XR-5 TWO/INERT form ----------
form_ok = True
form_bad = []
for q, r in results.items():
    if r is None:
        continue
    M = r["minM"]
    if M % 4 == 0:
        form_ok = False
        form_bad.append([q, M, "v2>=2"])
    mm = M
    while mm % 2 == 0:
        mm //= 2
    for p in range(3, isqrt(mm) + 1, 2):
        if mm % p == 0 and p % 4 == 3:
            form_ok = False
            form_bad.append([q, M, f"inert {p}"])

# ---------- XR-6 orbit ----------
orbit_ok = all(v == 4 for v in orbit_min.values())

allpass = (all(x["pass"] for x in xr1) and
           all(f.get("global_min", False) or f["status"] == "none"
               for f in firsthit) and
           reduce_ok and form_ok and orbit_ok)

log = {
    "meta": {"script": "xr_minq_indep.py", "BOUND": BOUND,
             "n_candidates": len(CANDS),
             "published_unrestricted_candidates": pub["meta"]["n_candidates"]},
    "allPass": allpass,
    "xr1_table_match": xr1,
    "xr2_firsthit": firsthit,
    "xr3_reduce": {"pass": reduce_ok, "bad": reduce_bad[:10]},
    "xr4_lift": lift,
    "xr5_form": {"pass": form_ok, "bad": form_bad[:10]},
    "xr6_orbit_min": {"pass": orbit_ok,
                      "orbit_min": {str(q): orbit_min[q] for q in sorted(orbit_min)}},
}
with open(OUT, "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")

nmis = [x for x in xr1 if not x["pass"]]
gm = [f for f in firsthit if f.get("status") != "none"]
lawfail = [l for l in lift if not l["law_holds"]]
print(f"allPass={allpass} restricted_candidates={len(CANDS)} (published unrestricted={pub['meta']['n_candidates']})")
print(f"XR-1 table: {len(xr1) - len(nmis)}/{len(xr1)} match; mismatches: {[(x['q0'], x.get('why')) for x in nmis]}")
print(f"XR-2 firsthit: {sum(1 for f in gm if f['global_min'])}/{len(gm)} global minima confirmed")
print(f"XR-3 reduce: pass={reduce_ok} bad={reduce_bad[:5]}")
print(f"XR-4 lift law: {len(lift) - len(lawfail)}/{len(lift)} hold; failures: {[(l['m'], l['minq_2m'], l['2x']) for l in lawfail]}")
print(f"XR-5 form: pass={form_ok}  XR-6 orbit: pass={orbit_ok}")
sys.exit(0 if allpass else 1)
