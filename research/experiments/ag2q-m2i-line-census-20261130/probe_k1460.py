#!/usr/bin/env python3
"""K1460 probe: full line census of M_{2^i} in PG(2, 2^h) via the additive map
phi_u(x) = x^{2^i} + u x.

Claims verified (proofs in PROOF.md):
  Lemma F:  phi_u is GF(2)-additive; ker(phi_u) = {0} u S_u, which is the
            1-dim F_{2^g}-subspace c*F_{2^g} when u in im(x^{2^i-1}) and {0}
            otherwise. Hence every fiber of phi_u has size 2^g (u in image,
            and then |im(phi_u)| = q/2^g) or 1 (u not in image, phi_u
            bijective).
  Theorem M (line census): a line lambda*X+mu*Y+nu*Z with lambda*mu != 0
            meets M_{2^i} in exactly |{t : t^{2^i} + u t = v}| points with
            u = mu/lambda, v = nu/lambda, i.e. exactly 2^g iff u in
            im(x^{2^i-1}) and v in im(phi_u), exactly 1 iff u not in the
            image, 0 otherwise. So there are NO lines with 3..2^g-1 points,
            and # (2^g)-point lines = (q-1)/(2^g-1) * q/2^g.
  Corollary: T = L_{2^g} * C(2^g,3) = q(q-1)(2^g-2)/6 (second proof of
            K1459 Theorem T). For g=1 every line meets M in 0 or 2 points
            (hyperoval, third proof of K1459 Theorem V).
  Secant count (g=1): #2-point lines = C(q+2,2).

Main implementation; verify_k1460.py is independent.
"""
import json, itertools, sys
from math import gcd

OUT = {}
def check(cid, desc, ok, detail=""):
    OUT.setdefault("checks", []).append(
        {"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {desc}" + (f"  | {detail}" if detail else ""))
    return ok

POLY1 = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011}

def build_gf(h, poly):
    q = 1 << h
    def rem(r):
        while r >= q:
            hb = r.bit_length() - 1
            r ^= poly << (hb - h)
        return r
    mul = []
    for a in range(q):
        row = [0]*q
        for b in range(q):
            r = 0; aa = a; bb = b
            while bb:
                if bb & 1: r ^= aa
                aa <<= 1; bb >>= 1
            row[b] = rem(r)
        mul.append(row)
    return {"h": h, "q": q, "mul": mul}

def pw(F, t, d):
    if t == 0: return 0 if d > 0 else 1
    q = F["q"]; mul = F["mul"]
    e = d % (q - 1)
    if e == 0: return 1
    r = 1; base = t
    while e:
        if e & 1: r = mul[r][base]
        base = mul[base][base]; e >>= 1
    return r

FIELDS = {h: build_gf(h, POLY1[h]) for h in range(3, 8)}

# ---------- N1: Lemma F, fiber uniformity ----------
ok = True; det1 = {}
for h in (4, 5, 6):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        d = 1 << i
        image_u = set(pw(F, t, (1 << i) - 1) for t in range(1, q))
        good = True
        for u in range(1, q):
            # fibers of phi_u
            fib = {}
            for x in range(q):
                v = pw(F, x, d) ^ mul[u][x]
                fib.setdefault(v, []).append(x)
            sizes = sorted(len(v) for v in fib.values())
            if u in image_u:
                if sizes != [(1 << g)] * (q >> g): good = False
                # kernel = fiber of 0 = {0} u S_u = c*F_{2^g} (additive subspace)
                ker = fib.get(0, [])
                if len(ker) != (1 << g): good = False
                if any((a ^ b) not in ker for a in ker for b in ker): good = False
            else:
                if sizes != [1] * q: good = False
        det1[f"h{h}i{i}"] = f"fiber-uniform g={g}"
        if not good: ok = False
check("N1", "Lemma F: phi_u additive with uniform fibers (2^g iff u in im(x^(2^i-1)), else bijective); kernel is an additive subspace (h=4,5,6 all i, all u)", ok, det1)

# ---------- N2: Theorem M line census for g>=2 (h=4,6) ----------
ok = True; det2 = {}
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        if g < 2: continue
        d = 1 << i
        image_u = set(pw(F, t, (1 << i) - 1) for t in range(1, q))
        hist = {}
        for u in range(1, q):
            for v in range(q):
                k = sum(1 for t in range(q) if pw(F, t, d) ^ mul[u][t] ^ v == 0)
                hist[k] = hist.get(k, 0) + 1
        Lbig = (q - 1) // ((1 << g) - 1) * (q >> g)
        expect = {1: (q - 1 - (q - 1) // ((1 << g) - 1)) * q,
                  (1 << g): Lbig,
                  0: (q - 1) // ((1 << g) - 1) * (q - (q >> g))}
        if hist != expect: ok = False
        T = hist.get(1 << g, 0) * ((1 << g) * ((1 << g) - 1) * ((1 << g) - 2) // 6)
        predT = q * (q - 1) * ((1 << g) - 2) // 6
        if T != predT: ok = False
        det2[f"h{h}i{i}"] = f"hist={hist} L_2^g={Lbig} T={T}"
check("N2", "Theorem M: census of lambda*mu!=0 lines for g>=2: only 0/1/2^g-point lines; L_{2^g}=(q-1)/(2^g-1)*q/2^g; census-derived T matches K1459 closed form (h=4,6 all i with g>=2)", ok, det2)

# ---------- N3: g=1 census: every line 0 or 2 points (third proof of Thm V) ----------
ok = True; det3 = {}
for h, ilist in [(3, [1, 2]), (4, [1, 3]), (5, [1, 2, 3, 4]), (6, [1, 5]), (7, [1, 2, 3])]:
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in ilist:
        assert gcd(i, h) == 1
        d = 1 << i
        hist = {0: 0, 2: 0}
        for u in range(1, q):
            for v in range(q):
                k = sum(1 for t in range(q) if pw(F, t, d) ^ mul[u][t] ^ v == 0)
                hist[k] = hist.get(k, 0) + 1
        if set(hist) - {0, 2}: ok = False
        # secant count: every 2-point line is a secant of the q+2 point set
        n2 = hist.get(2, 0) + 2 * q + 1  # lambda=0 (q) + mu=0 (q) + Z=0 (1)
        if n2 != (q + 2) * (q + 1) // 2: ok = False
        det3[f"h{h}i{i}"] = f"hist={hist} secants={n2} expect C(q+2,2)={(q+2)*(q+1)//2}"
check("N3", "g=1: every lambda*mu!=0 line meets M in 0 or 2 points; total secants = C(q+2,2) (h=3..7, representative i with gcd=1)", ok, det3)

# ---------- N4: incidence sum ----------
ok = True
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        d = 1 << i
        s = 0
        for u in range(1, q):
            for v in range(q):
                s += sum(1 for t in range(q) if pw(F, t, d) ^ mul[u][t] ^ v == 0)
        s += 4 * q + 2  # lambda=0 (q lines x 2 pts) + mu=0 (q x 2) + Z=0 (2)
        if s != (q + 2) * (q + 1): ok = False
check("N4", "total incidences = (q+2)(q+1) for g>=2 fields too (h=4,6 all i)", ok)

# ---------- N5: no line with 3..2^g-1 points, exhaustive over ALL lines ----------
ok = True; det5 = {}
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        d = 1 << i
        bad = 0
        for u in range(1, q):
            for v in range(q):
                k = sum(1 for t in range(q) if pw(F, t, d) ^ mul[u][t] ^ v == 0)
                if 2 < k < (1 << g) or k > (1 << g): bad += 1
        if bad: ok = False
        det5[f"h{h}i{i}"] = f"bad={bad}"
check("N5", "no line has 3..2^g-1 points or more than 2^g points (all (u,v) pairs, h=4,6 all i)", ok, det5)

OUT["experiment"] = "ag2q-m2i-line-census-20261130"
OUT["kit"] = "probe_k1460.py"
OUT["summary"] = f"{sum(1 for c in OUT['checks'] if c['status']=='PASS')}/{len(OUT['checks'])} PASS"
with open("out/probe_k1460.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(OUT["summary"])
sys.exit(0 if all(c["status"] == "PASS" for c in OUT["checks"]) else 1)
