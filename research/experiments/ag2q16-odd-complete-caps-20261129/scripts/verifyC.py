#!/usr/bin/env python3
"""Impl C (third independent, pure Python): GF elements as coefficient tuples.

Arithmetic: polynomial tuples reduced against the modulus polynomial via
explicit long division — no tables (impl A), no log/exp (impl B), no bitwise
shift trick. Verification: triple cross products and per-external-point
pair scans, all in tuple arithmetic. Independent of ag2.py and verifyB2.py."""
import json, sys

def polymod_tuple(c, m):
    c = list(c)
    dm = len(m) - 1
    while len(c) - 1 >= dm and any(c):
        shift = (len(c) - 1) - dm
        for i, v in enumerate(m):
            c[i + shift] ^= v
        while c and c[-1] == 0:
            c.pop()
    return tuple(c)

def tup_mul(a, b, m):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] ^= x * y
    while r and r[-1] == 0:
        r.pop()
    return polymod_tuple(tuple(r or [0]), m)

def tup_of(v):
    return tuple((v >> i) & 1 for i in range(v.bit_length())) or (0,)

def int_of(t):
    return sum(b << i for i, b in enumerate(t))

def find_mod(h):
    def is_irr(p):
        for d in range(1, h // 2 + 1):
            for q in range((1 << d) + 1, 1 << (d + 1), 2):
                if int_of(polymod_tuple(tup_of(p), tup_of(q))) == 0:
                    return False
        return True
    for p in range((1 << h) + 1, 1 << (h + 1), 2):
        if is_irr(p):
            return p
    raise AssertionError

class GFTup:
    def __init__(self, h, mod):
        self.h = h
        self.m = tup_of(mod)
        self.q = 1 << h
    def mul(self, a, b):
        return int_of(tup_mul(tup_of(a), tup_of(b), self.m))

def verify(h, mod, pts_xy):
    gf = GFTup(h, mod)
    q = 1 << h
    S = set(tuple(p) for p in pts_xy)
    k = len(pts_xy)
    trip = 0
    for i in range(k):
        for j in range(i + 1, k):
            for l in range(j + 1, k):
                (x1, y1), (x2, y2), (x3, y3) = pts_xy[i], pts_xy[j], pts_xy[l]
                if gf.mul(x1 ^ x2, y1 ^ y3) == gf.mul(y1 ^ y2, x1 ^ x3):
                    trip += 1
    unatt = 0
    for xe in range(q):
        for ye in range(q):
            if (xe, ye) in S:
                continue
            ok = False
            for i in range(k):
                for j in range(i + 1, k):
                    (x1, y1), (x2, y2) = pts_xy[i], pts_xy[j]
                    if gf.mul(x1 ^ x2, y1 ^ ye) == gf.mul(y1 ^ y2, x1 ^ xe):
                        ok = True
                        break
                if ok:
                    break
            if not ok:
                unatt += 1
    return {"k": k, "collinear_triples": trip, "unattacked_external_count": unatt,
            "cap_ok": trip == 0, "complete_ok": unatt == 0}

def addable_points(h, mod, pts_xy):
    gf = GFTup(h, mod)
    q = 1 << h
    S = set(tuple(p) for p in pts_xy)
    k = len(pts_xy)
    addable = []
    for xe in range(q):
        for ye in range(q):
            if (xe, ye) in S:
                continue
            attacked = False
            for i in range(k):
                for j in range(i + 1, k):
                    (x1, y1), (x2, y2) = pts_xy[i], pts_xy[j]
                    if gf.mul(x1 ^ x2, y1 ^ ye) == gf.mul(y1 ^ y2, x1 ^ xe):
                        attacked = True
                        break
                if attacked:
                    break
            if not attacked:
                addable.append([xe, ye])
    return addable

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    cone = json.load(open(sys.argv[2]))
    results = {}
    for h in (4, 5):
        mod = find_mod(h)
        results[f"mod_h{h}"] = mod
        for k, rec in data[f"h{h}"]["witnesses"].items():
            v = verify(h, mod, [tuple(p) for p in rec["xy"]])
            assert v["cap_ok"] and v["complete_ok"], v
            results[f"h{h}_k{k}"] = v
            print("implC h", h, "mod", mod, "k", k, v)
    mod = find_mod(4)
    T = [tuple(p) for p in cone["T_xy"]]
    S = [tuple(p) for p in cone["results"][0]["S_xy"]]
    vT = verify(4, mod, T)
    assert vT["cap_ok"] and vT["complete_ok"], vT
    addS = addable_points(4, mod, S)
    removed = tuple(cone["results"][0]["removed_xy"])
    assert len(addS) == 1 and tuple(addS[0]) == removed, (addS, removed)
    results["q16_T"] = vT
    results["q16_S_addable"] = addS
    print("implC q16 T complete ok; S addable set =", addS, "(must equal removed point)")
    json.dump(results, open("out/verifyC_results.json", "w"), indent=1)
    print("wrote out/verifyC_results.json")
