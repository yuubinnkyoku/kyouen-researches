#!/usr/bin/env python3
"""xr_minq_ext.py — extension of the K2543 minq search beyond M <= 2e6
(2145z session, new result).  Memory-lean revision B (the first 1e8 run
was OOM-killed at the ~1GB cgroup cap by materialising factor tuples).

For every q0 = 3..64 this script scans the RESTRICTED candidate family
    M = 2^s * prod(p_i^e_i),  p ≡ 1 (mod 4), prod(e_i+1) >= 5, s ∈ {0,1}
in increasing order up to BOUND (default 1e8) and reports the minimal M
with a primitive residue class mod q0 containing >= 5 representations.
Candidates are stored as bare integers (s is recovered as 1 iff
M % 4 == 2, since v2(M) ∈ {0,1} in the family) and factored on the fly by
trial division, so peak memory stays ~100 MB.

Justification that the minimum over the restricted family is the GLOBAL
minimum (hand-proved lemmas, machine-checked in xr_minq_indep.py at 2e6):
  INERT  q ≡ 3 (mod 4), q^2 | M  =>  reps(M) = q * reps(M/q^2); the scaling
         either preserves classes/counts/primitivity (gcd(q,q0)=1: M/q^2
         also works, so M is not minimal) or makes every class imprimitive
         (q | q0: M is useless).  Odd powers of q give r_2 = 0.
  TWO    reps(2M) = (1+i) reps(M), reps(4M) = 2 reps(M).  For odd q0 the
         scalings by (1+i) and 2 are class bijections preserving counts and
         primitivity, so M works <=> 2M works and 4M <=> M: the minimum is
         odd.  For even q0, v2(M) >= 2 puts every rep in a class with both
         coordinates even, i.e. imprimitive; so v2 <= 1.
  FIRSTHIT  the scan is in increasing M over a complete enumeration of the
         restricted family below any found value, so a found value is the
         global minimum; if nothing is found, no M <= BOUND works for q0
         (any working M reduces to a restricted M' <= M <= BOUND).

Pipeline per candidate M (sound necessary conditions, no false negatives):
  (1) congruence: M mod q0 ∈ S(q0) = {|u|^2 mod q0 : u primitive} for at
      least one still-unresolved q0 of the right parity;
  (2) pairwise-gcd: some pair of reps has gcd(|dx|,|dy|) >= 33 divisible
      by q0 (a 5-clique in one class forces >= 10 such pairs);
  (3) full class count for surviving (M, q0).

Also re-derives all q0 values already published at 2e6 (must match the
K2543 table exactly — cross-script consistency), then extends the missing
q0's.  REDUCE (q0' | q0 => minq' <= minq) and the LIFT law
(minq(2m) vs 2*minq(m), m odd) are re-reported on the extended table.

Usage: xr_minq_ext.py [BOUND] [PUBLISHED_TABLE] [OUTJSON]
stdlib only, deterministic.
"""
import sys
import json
import time
import os
from math import gcd, isqrt
from collections import Counter

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000_000
PUB = sys.argv[2] if len(sys.argv) > 2 else "published/minq-table.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else "xr/xr-minq-ext.json"
MLO = int(sys.argv[4]) if len(sys.argv) > 4 else 0
STATE = sys.argv[5] if len(sys.argv) > 5 else None

Q0MAX = 64
M5 = 5
GCD_MIN = 33  # smallest still-missing q0

t0 = time.time()

# ---------- sieve primes for candidate generation ----------
PMAX = BOUND // 25 + 10
sv = bytearray([1]) * (PMAX + 1)
sv[0:2] = b"\x00\x00"
for i in range(2, isqrt(PMAX) + 1):
    if sv[i]:
        sv[i * i:: i] = bytearray(len(sv[i * i:: i]))
P1 = [p for p in range(5, PMAX + 1) if sv[p] and p % 4 == 1]

# small primes for on-the-fly trial division (sqrt(1e8) = 1e4)
SMAX = isqrt(BOUND) + 1
sv2 = bytearray([1]) * (SMAX + 1)
sv2[0:2] = b"\x00\x00"
for i in range(2, isqrt(SMAX) + 1):
    if sv2[i]:
        sv2[i * i:: i] = bytearray(len(sv2[i * i:: i]))
SMALL = [p for p in range(2, SMAX + 1) if sv2[p]]


def factor_of(M):
    """factor M by trial division; return (factors[(p,e)...] for p≡1 mod4,
    ok) where ok is False if any p≡3 mod4 has an odd exponent (cannot
    happen for candidates, kept as an assertion)."""
    facs = []
    for p in SMALL:
        if p * p > M:
            break
        if M % p == 0:
            e = 0
            while M % p == 0:
                M //= p
                e += 1
            if p % 4 == 3:
                if e % 2 == 1:
                    return None, False
            else:
                facs.append((p, e))
    if M > 1:
        if M % 4 == 3:
            return None, False  # single large 3mod4 factor, odd exponent
        if M % 4 == 1:
            facs.append((M, 1))
        # M == 2 impossible here (candidates are odd or 2*odd; the 2 is
        # stripped before calling)
    return facs, True


def gen_cands(bound):
    """all M in the restricted family, as bare sorted ints.
    Enumerates multisets of primes ≡ 1 (mod 4) in lexicographic order;
    every multiset with product <= bound is visited exactly once."""
    out = []

    def emit(v, d):
        if d >= 5:
            out.append(v)
            if 2 * v <= bound:
                out.append(2 * v)

    def rec2(val, divcnt, next_idx, stack):
        if stack:
            p, e = stack[-1]
            v = val * p
            if v <= bound:
                emit(v, divcnt // (e + 1) * (e + 2))
                rec2(v, divcnt // (e + 1) * (e + 2), next_idx,
                     stack[:-1] + [(p, e + 1)])
        for i in range(next_idx, len(P1)):
            p = P1[i]
            v = val * p
            if v > bound:
                break
            emit(v, divcnt * 2)
            rec2(v, divcnt * 2, i + 1, stack + [(p, 1)])

    rec2(1, 1, 0, [])
    out.sort()
    return out


_cb = {}


def split(p):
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


def orbit_size(u, q0):
    a, b = u
    seen = set()
    for (x, y) in ((a, b), (-a, b), (a, -b), (-a, -b),
                   (b, a), (-b, a), (b, -a), (-b, -a)):
        seen.add((x % q0, y % q0))
    return len(seen)


# S(q0) for all q0 = 3..64
S = {}
for q0 in range(3, Q0MAX + 1):
    S[q0] = set((a * a + b * b) % q0
                for a in range(q0) for b in range(q0)
                if gcd(gcd(a, b), q0) == 1 and not (a == 0 and b == 0))

pub = json.load(open(PUB))
pubres = pub["results"]
PUBVAL = {q: (pubres[str(q)]["minM"] if pubres[str(q)] else None)
          for q in range(3, Q0MAX + 1)}

found = {}
unresolved = set(range(3, Q0MAX + 1))
n_repgen = 0
n_fullcheck = 0
if STATE and os.path.exists(STATE):
    with open(STATE) as f:
        st = json.load(f)
    found = {int(k): v for k, v in st["found"].items()}
    unresolved = set(st["unresolved"])
    n_repgen = st.get("n_repgen", 0)
    n_fullcheck = st.get("n_fullcheck", 0)
    print(f"[state] loaded {len(found)} found, {len(unresolved)} unresolved",
          file=sys.stderr, flush=True)
n_cands = 0

CANDS = gen_cands(BOUND)
n_cands = len(CANDS)
print(f"[{time.time()-t0:.0f}s] candidates generated: {n_cands}",
      file=sys.stderr, flush=True)

last_ckpt = time.time()
lastM = MLO - 1
for ci, M in enumerate(CANDS):
    if M < MLO:
        continue
    if not unresolved:
        break
    lastM = M
    if M % 4 == 2:
        s = 1
        Mold = M // 2
    else:
        s = 0
        Mold = M
    # (1) congruence prefilter
    surv = []
    for q0 in unresolved:
        if q0 % 2 == 1 and s == 1:
            continue  # TWO: odd q0 minimum is odd
        if (M % q0) in S[q0]:
            surv.append(q0)
    if not surv:
        continue
    facs, ok = factor_of(Mold)
    assert ok and facs is not None, ("bad candidate", M)
    # re-verify divisor count >= 5 (generation invariant)
    d = 1
    for (p, e) in facs:
        d *= (e + 1)
    assert d >= 5, (M, facs)
    # (2) reps + pairwise-gcd prefilter
    reps = reps_of(facs, s)
    n_repgen += 1
    k = len(reps)
    pairs_g = set()
    for i in range(k):
        xi, yi = reps[i]
        for j in range(i + 1, k):
            g = gcd(abs(reps[j][0] - xi), abs(reps[j][1] - yi))
            if g >= GCD_MIN:
                pairs_g.add(g)
    if not pairs_g:
        continue
    # (3) full class count for surviving q0's divisible by some pair gcd
    for q0 in surv:
        if not any(g % q0 == 0 for g in pairs_g):
            continue
        n_fullcheck += 1
        cnt = Counter()
        for (x, y) in reps:
            cnt[(x % q0, y % q0)] += 1
        good = [(u, c) for u, c in cnt.items()
                if c >= M5 and gcd(gcd(u[0], u[1]), q0) == 1]
        if good:
            good.sort(key=lambda t: (-t[1], t[0]))
            u, c = good[0]
            w0 = ((-u[0]) % q0, (-u[1]) % q0)
            pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0)
                   for z in reps
                   if z[0] % q0 == u[0] and z[1] % q0 == u[1]]
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            found[q0] = {"minM": M, "m": c,
                         "classes": sorted([list(g) for g, _ in good]),
                         "center": list(w0), "R2": [M, q0 * q0],
                         "orbit": orbit_size(u, q0),
                         "n_full": max(max(xs) - min(xs), max(ys) - min(ys)) + 1,
                         "points": pts}
            unresolved.discard(q0)
    if (ci + 1) % 200000 == 0:
        print(f"[{time.time()-t0:.0f}s] {ci+1}/{n_cands} unresolved={len(unresolved)}",
              file=sys.stderr, flush=True)
    if STATE and time.time() - last_ckpt > 90:
        tmp = STATE + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"found": {str(q): v for q, v in found.items()},
                      "unresolved": sorted(unresolved),
                      "n_repgen": n_repgen, "n_fullcheck": n_fullcheck,
                      "MLO_done": M}, f)
        os.replace(tmp, STATE)
        last_ckpt = time.time()
        print(f"[ckpt] M<={M} unresolved={len(unresolved)}",
              file=sys.stderr, flush=True)

# ---------- consistency with published (2e6) values ----------
cons = []
for q in range(3, Q0MAX + 1):
    pv = PUBVAL[q]
    fv = found.get(q, {}).get("minM")
    if pv is not None:
        cons.append({"q0": q, "pub": pv, "ext": fv, "match": pv == fv})
    else:
        cons.append({"q0": q, "pub": None, "ext": fv})

# ---------- REDUCE on extended table ----------
tab = {q: found[q]["minM"] for q in found}
tab[1] = 5
tab[2] = 10
reduce_ok = True
reduce_bad = []
for q in tab:
    for d in range(2, q):
        if q % d == 0 and d in tab and tab[d] > tab[q]:
            reduce_ok = False
            reduce_bad.append([d, q, tab[d], tab[q]])

# ---------- LIFT law on extended table ----------
lift = []
for m in range(1, Q0MAX // 2 + 1):
    if m % 2 == 1 and m in tab and 2 * m in tab:
        lift.append({"m": m, "minq_m": tab[m], "minq_2m": tab[2 * m],
                     "2x": 2 * tab[m], "law_holds": tab[2 * m] == 2 * tab[m]})

allpass = all(c["match"] for c in cons if c["pub"] is not None)

log = {
    "meta": {"script": "xr_minq_ext.py", "BOUND": BOUND,
             "n_candidates": n_cands, "n_repgen": n_repgen,
             "n_fullcheck": n_fullcheck},
    "allPass": allpass,
    "consistency_2e6": cons,
    "results": {str(q): found.get(q) for q in sorted(found)},
    "reduce": {"pass": reduce_ok, "bad": reduce_bad[:10]},
    "lift": lift,
}
with open(OUT, "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")
if STATE:
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"found": {str(q): v for q, v in found.items()},
                   "unresolved": sorted(unresolved),
                   "n_repgen": n_repgen, "n_fullcheck": n_fullcheck,
                   "MLO_done": lastM}, f)
    os.replace(tmp, STATE)

newf = [c for c in cons if c["pub"] is None]
print(f"allPass={allpass} BOUND={BOUND} candidates={n_cands} repgen={n_repgen} fullcheck={n_fullcheck} elapsed={time.time()-t0:.0f}s")
print(f"published 2e6 values reproduced: {sum(1 for c in cons if c['pub'] is not None and c['match'])}/{sum(1 for c in cons if c['pub'] is not None)}")
print(f"previously-missing q0 resolved: {sum(1 for c in newf if c['ext'] is not None)}/{len(newf)}")
for c in newf:
    if c["ext"] is not None:
        r = found[c["q0"]]
        print(f"  q0={c['q0']}: minM={c['ext']} m={r['m']} R2={r['R2'][0]}/{r['R2'][1]} n_full={r['n_full']} orbit={r['orbit']} GLOBAL-MIN")
    else:
        print(f"  q0={c['q0']}: none <= {BOUND}")
print(f"reduce pass={reduce_ok}")
lawfail = [l for l in lift if not l["law_holds"]]
print(f"lift law: {len(lift) - len(lawfail)}/{len(lift)} hold; failures: {[(l['m'], l['minq_2m'], l['2x']) for l in lawfail]}")
sys.exit(0 if allpass else 1)
