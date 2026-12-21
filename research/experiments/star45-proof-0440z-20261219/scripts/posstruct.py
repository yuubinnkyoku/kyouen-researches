#!/usr/bin/env python3
"""posstruct.py — structural addendum to the star45 kit (0440z, appendix).

1. IRREDUCIBILITY of the CC4 shared squarefree polynomial
   f = 1 + 4t - 28t^2 - 28t^3 + 70t^4 + 28t^5 - 28t^6 - 4t^7 + t^8:
   mod-p irreducibility certificates (x^(p^d) gcd tests + final division),
   Sturm real-root census of f over (-inf, 0), (0, 1), (1, inf).
   => f is irreducible over Q (irreducible mod 3/7/13/17/23), totally
   real, and its exactly-2 roots in (1, inf) are the two CC4 census
   points t ~ 1.702458769304 (i=4, sign -) and t ~ 7.179577995119
   (i=4, sign +): the two coincidence points are Q-conjugates.
2. (P0) certification from the kit reports: no pos set contains rung 0
   and no CC4/CC5 attribution has i = 0, hence 2*|H_0(t)| > W(t) on the
   whole valid line (real, not just rational) for k=4 and k=5.
3. pos=2 rung-pair census per k from the reports.
4. |H_0| pointwise-max sample check (finite support, 300+300 points).

Usage: python3 posstruct.py   (from the kit scripts/ directory)
"""
import sys, json, random
from math import gcd
from fractions import Fraction as Fr

sys.path.insert(0, "k4")
sys.path.insert(0, "k5")
import poly as P

F = [1, 4, -28, -28, 70, 28, -28, -4, 1]   # ascending, the CC4 shared poly
DEG = 8

# ---------- mod-p machinery ----------
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return trim(r)

def pmod(a, b, p):
    a = trim(a[:])
    db = len(b) - 1
    while len(a) - 1 >= db and any(a):
        shift = len(a) - 1 - db
        factor = a[-1] * pow(b[-1], -1, p) % p
        for i, c in enumerate(b):
            a[shift + i] = (a[shift + i] - factor * c) % p
        trim(a)
    return trim(a)

def ppowmod(base, e, mod, p):
    result = [1]
    b = base[:]
    while e:
        if e & 1:
            result = pmod(pmul(result, b, p), mod, p)
        b = pmod(pmul(b, b, p), mod, p)
        e >>= 1
    return result

def gcdp(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pmod(a, b, p)
    return a

def irreducible_mod(coeffs, p, deg):
    f = trim([c % p for c in coeffs])
    if len(f) - 1 != deg:
        return False
    for d in range(1, deg // 2 + 1):
        xpd = ppowmod([0, 1], p ** d, f, p)
        diff = xpd[:]
        while len(diff) < 2:
            diff.append(0)
        diff[1] = (diff[1] - 1) % p
        g = gcdp(f, trim(diff), p)
        if len(g) > 1:          # non-constant gcd (constants are units)
            return False
    xpd = ppowmod([0, 1], p ** deg, f, p)
    diff = xpd[:]
    while len(diff) < 2:
        diff.append(0)
    diff[1] = (diff[1] - 1) % p
    rem = pmod(trim(diff), f, p)
    return rem == [] or rem == [0]

report = {"poly": [str(c) for c in F], "deg": DEG}

# 1a. mod-p certificates
certs = {}
for p in [3, 5, 7, 11, 13, 17, 19, 23]:
    certs[p] = irreducible_mod(F, p, DEG)
report["mod_p_irreducible"] = {str(p): certs[p] for p in certs}
witnesses = [p for p in certs if certs[p]]
assert witnesses, "no mod-p irreducibility witness"
report["irreducible_over_Q"] = True
report["witness_primes"] = witnesses

# 1b. Sturm real-root census
fp = [Fr(c) for c in F]
ch = P.sturm_chain(fp)
BIG = Fr(10 ** 6)
report["real_roots"] = {
    "in_(1,inf)": P.count_roots(ch, Fr(1), BIG),
    "in_(0,1)": P.count_roots(ch, Fr(0), Fr(1)),
    "in_(-inf,0)": P.count_roots(ch, Fr(-BIG), Fr(0)),
}
assert report["real_roots"] == {"in_(1,inf)": 2, "in_(0,1)": 2, "in_(-inf,0)": 4}

# 2. (P0) + 3. pos-pair census from the kit reports
posstruct = {}
for kk, fn in ((4, "../outputs/star4-report.json"),
               (5, "../outputs/star5-report.json")):
    r = json.load(open(fn))
    sets = set()
    zero_in_set = 0
    for pmap in r["pos_map"]:
        for x in pmap["seq"]:
            s = tuple(sorted(x["set"]))
            sets.add(s)
            if 0 in s:
                zero_in_set += 1
    i0_attribs = [c for c in r["coincidences"]
                  if any(a["i"] == 0 for a in c["attribs"])]
    pairs2 = sorted(s for s in sets if len(s) == 2)
    posstruct["k%d" % kk] = {
        "pos_sets": sorted([list(s) for s in sets]),
        "pos2_pairs": [list(s) for s in pairs2],
        "zero_in_any_pos_set": zero_in_set,
        "i0_coincidence_attribs": len(i0_attribs),
        "P0_holds": zero_in_set == 0 and len(i0_attribs) == 0,
    }
    assert posstruct["k%d" % kk]["P0_holds"], "P0 failed for k=%d" % kk
report["pos_structure"] = posstruct
report["P0_statement"] = ("for k=4 and k=5, 2*|H_0(t)| > W(t) holds for "
                          "EVERY REAL t of the valid line: rung 0 never "
                          "reaches W/2 (no pos set contains 0 on any cell; "
                          "no CC attribution has i=0)")

# 4. |H_0| pointwise-max sample check (finite support)
def ev(p, x):
    return sum(Fr(c) * x ** i for i, c in enumerate(p))

maxcheck = {}
for kk, dirname, modname in ((4, "k4", "c4core"), (5, "k5", "k5core2")):
    sys.path.insert(0, dirname)
    M = __import__(modname).M
    sys.path.pop(0)
    H = [M["H%d" % j] for j in range(kk + 1)]
    rnd = random.Random(20261219 + kk)
    viol = 0
    n = 0
    while n < 300:
        b = rnd.randrange(2, 5000)
        a = rnd.randrange(b + 1, 40 * b)
        if gcd(a, b) != 1:
            continue
        n += 1
        t = Fr(a, b)
        vals = [abs(ev(H[j], t)) for j in range(kk + 1)]
        if vals[0] != max(vals):
            viol += 1
    maxcheck["k%d" % kk] = {"samples": n, "violations": viol}
report["H0_pointwise_max_samples"] = maxcheck

json.dump(report, open("../outputs/posstruct-report.json", "w"), indent=1)
print("POSSTRUCT OK")
print("irreducible over Q: witnesses", witnesses)
print("real roots:", report["real_roots"])
print("pos2 pairs k4:", posstruct["k4"]["pos2_pairs"])
print("pos2 pairs k5:", posstruct["k5"]["pos2_pairs"])
print("P0 k4/k5:", posstruct["k4"]["P0_holds"], posstruct["k5"]["P0_holds"])
print("H0 max samples:", maxcheck)
