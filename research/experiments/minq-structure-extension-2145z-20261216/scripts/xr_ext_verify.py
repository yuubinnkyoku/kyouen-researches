#!/usr/bin/env python3
"""xr_ext_verify.py — independent below-witness re-scan for the 28 NEW
minq values found by xr_minq_ext.py (2145z session).

For every q0 whose minq value was NOT already published at 2e6 (i.e. the
28 values first found here), this script re-scans the restricted family
    M = 2^s * prod(p^e), p ≡ 1 (mod 4), prod(e+1) >= 5, s ∈ {0,1}
for all M < V (= the reported minq) and asserts that NO primitive class
mod q0 reaches 5 representations, using ONLY the congruence prefilter
M mod q0 ∈ S(q0) (S recomputed here independently) — the pairwise-gcd
prefilter of xr_minq_ext.py is NOT used.  It also re-verifies the witness
at M = V (class primitive, >= 5 reps, lifted points lattice, center
reduced) and re-checks TWO (odd q0 -> odd M) and INERT (no 3mod4 factor).

This is the XR-2 style global-minimum confirmation extended to the new
values; together with the increasing-order FIRSTHIT scan it makes every
entry of the extended table a proven global minimum.

Usage: xr_ext_verify.py EXTABLE OUTJSON
stdlib only, deterministic.
"""
import sys
import json
from math import gcd, isqrt
from collections import Counter

EXT = json.load(open(sys.argv[1] if len(sys.argv) > 1
                     else "xr/xr-minq-ext-1e8-run1.json"))
OUT = sys.argv[2] if len(sys.argv) > 2 else "xr/xr-ext-verify.json"

tab = {int(q): r for q, r in EXT["results"].items()}
pub = json.load(open("published/minq-table.json"))["results"]
NEWQ = sorted(q for q in tab if pub[str(q)] is None)
VMAX = max(tab[q]["minM"] for q in NEWQ)

# ---------- primes ----------
PMAX = VMAX // 25 + 10
sv = bytearray([1]) * (PMAX + 1)
sv[0:2] = b"\x00\x00"
for i in range(2, isqrt(PMAX) + 1):
    if sv[i]:
        sv[i * i:: i] = bytearray(len(sv[i * i:: i]))
P1 = [p for p in range(5, PMAX + 1) if sv[p] and p % 4 == 1]
SMALL = [p for p in range(2, isqrt(VMAX) + 2) if sv[p]]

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


def factor_of(M):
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
                    return None
            elif p != 2:
                facs.append((p, e))
    if M > 1:
        if M % 4 == 3:
            return None
        if M % 4 == 1:
            facs.append((M, 1))
    return facs


def gen_cands(bound):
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


# independent S(q0)
S = {}
for q0 in NEWQ:
    S[q0] = set((a * a + b * b) % q0
                for a in range(q0) for b in range(q0)
                if gcd(gcd(a, b), q0) == 1 and not (a == 0 and b == 0))

# targets: q0 -> V (only q0 with V > current M matter)
targets = {q: tab[q]["minM"] for q in NEWQ}
active = dict(targets)
CANDS = gen_cands(VMAX)
print(f"candidates <= {VMAX}: {len(CANDS)}", file=sys.stderr, flush=True)

fails = []
hits = {}
n_full = 0
for M in CANDS:
    if not active:
        break
    if M % 4 == 2:
        s, Mold = 1, M // 2
    else:
        s, Mold = 0, M
    surv = [q for q, V in active.items() if M <= V
            and not (q % 2 == 1 and s == 1) and (M % q) in S[q]]
    if not surv:
        continue
    facs = factor_of(Mold)
    reps = reps_of(facs, s)
    for q0 in surv:
        n_full += 1
        cnt = Counter()
        for (x, y) in reps:
            cnt[(x % q0, y % q0)] += 1
        good = [(u, c) for u, c in cnt.items()
                if c >= 5 and gcd(gcd(u[0], u[1]), q0) == 1]
        if good:
            hits[q0] = (M, [list(u) for u, _ in good])
            del active[q0]
            if M < targets[q0]:
                fails.append(("HIT-BELOW-V", q0, M, targets[q0]))

# every target must have been hit exactly at V
for q0, V in targets.items():
    if q0 not in hits:
        fails.append(("NO-HIT", q0, V))
    elif hits[q0][0] != V:
        fails.append(("WRONG-V", q0, hits[q0][0], V))

# structural re-checks on the witnesses (TWO / INERT / primitivity)
for q0, V in targets.items():
    r = tab[q0]
    if q0 % 2 == 1 and V % 2 == 0:
        fails.append(("TWO-VIOLATION", q0, V))
    if V % 4 == 0:
        fails.append(("V2-LE-1", q0, V))
    f = factor_of(V if V % 2 == 1 else V // 2)
    if f is None or any(p % 4 == 3 for p, _ in f):
        fails.append(("INERT-VIOLATION", q0, V))
    # witness re-verification from the table's own points
    w0 = r["center"]
    if gcd(gcd(w0[0], w0[1]), q0) != 1:
        fails.append(("CENTER-NOT-REDUCED", q0))
    for P in r["points"]:
        z = (P[0] * q0 - w0[0], P[1] * q0 - w0[1])
        if z[0] * z[0] + z[1] * z[1] != V:
            fails.append(("RADIUS", q0, P))
            break
    if len(set(map(tuple, r["points"]))) != len(r["points"]) or r["m"] < 5:
        fails.append(("POINTS", q0))

log = {"meta": {"script": "xr_ext_verify.py",
                "new_q0": NEWQ, "vmax": VMAX,
                "n_candidates": len(CANDS), "n_fullchecks": n_full},
       "allPass": not fails, "fails": fails[:20],
       "hits": {str(q): hits[q][0] for q in hits}}
with open(OUT, "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")
print(f"allPass={not fails} new_q0={len(NEWQ)} fullchecks={n_full} "
      f"fails={len(fails)}")
sys.exit(0 if not fails else 1)
