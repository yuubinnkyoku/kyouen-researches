#!/usr/bin/env python3
"""Impl B (independent): exp/log GF, cross-product collinearity, brute checks.

Same field structure as impl A (smallest irreducible poly, re-derived here
with an independent primitive check), but arithmetic is log/exp-based and no
line tables are built: every query is answered from first principles."""
import json, sys

def primitive_irr(h):
    N = 1 << h
    def polymod(a, b):
        while a and a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length() - b.bit_length())
        return a
    def is_irr(p):
        for d in range(1, h // 2 + 1):
            for q in range(1 << d, 1 << (d + 1)):
                if q & 1 and polymod(p, q) == 0:
                    return False
        return True
    def order_of_x(p):
        cur, o = 2, 0
        for i in range(1, N):
            cur <<= 1
            if (cur >> h) & 1:
                cur ^= p
            if cur == 2:
                o = i
                break
        return o
    for p in range((1 << h) + 1, 1 << (h + 1), 2):
        if is_irr(p) and order_of_x(p) == N - 1:
            return p
    raise AssertionError("no primitive irreducible found")

class GFLog:
    def __init__(self, h, mod):
        self.h, self.mod, self.N = h, mod, 1 << h
        N = self.N
        self.exp = [0] * (2 * N)
        self.log = [-1] * N
        cur = 1
        for i in range(N - 1):
            self.exp[i] = cur
            self.log[cur] = i
            cur <<= 1
            if (cur >> h) & 1:
                cur ^= mod
        for i in range(N - 1, 2 * N):
            self.exp[i] = self.exp[i - (N - 1)]
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

def verify(h, mod, pts_xy):
    gf = GFLog(h, mod)
    N = 1 << h
    S = set(tuple(p) for p in pts_xy)
    k = len(pts_xy)
    trip = 0
    for i in range(k):
        for j in range(i + 1, k):
            for l in range(j + 1, k):
                (x1, y1), (x2, y2), (x3, y3) = pts_xy[i], pts_xy[j], pts_xy[l]
                if gf.mul(x1 ^ x2, y1 ^ y3) == gf.mul(y1 ^ y2, x1 ^ x3):
                    trip += 1
    unattacked = []
    for xe in range(N):
        for ye in range(N):
            if (xe, ye) in S:
                continue
            ok = False
            for i in range(k):
                for j in range(i + 1, k):
                    (x1, y1), (x2, y2) = pts_xy[i], pts_xy[j]
                    dx, dy = x1 ^ x2, y1 ^ y2
                    if gf.mul(dx, y1 ^ ye) == gf.mul(dy, x1 ^ xe):
                        ok = True
                        break
                if ok:
                    break
            if not ok:
                unattacked.append([xe, ye])
    h1 = h2 = over2 = 0
    for m in range(N):
        for b in range(N):
            c = sum(1 for (x, y) in S if gf.mul(m, x) == y ^ b)
            if c == 1: h1 += 1
            elif c == 2: h2 += 1
            elif c > 2: over2 += 1
    for c in range(N):
        cc = sum(1 for (x, y) in S if x == c)
        if cc == 1: h1 += 1
        elif cc == 2: h2 += 1
        elif cc > 2: over2 += 1
    hs2 = k * (k - 1) // 2
    hs1 = k * (N + 1) - 2 * hs2
    return {"k": k, "collinear_triples": trip,
            "unattacked_external_count": len(unattacked),
            "cap_ok": trip == 0, "complete_ok": len(unattacked) == 0,
            "sechist": {"h1": h1, "h2": h2, "over2": over2,
                         "formula_h1": hs1, "formula_h2": hs2,
                         "match": (h1, h2) == (hs1, hs2)}}

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    results = {}
    mods = {}
    for h in (4, 5):
        mod = primitive_irr(h)
        mods[f"h{h}"] = mod
        for k, rec in data[f"h{h}"]["witnesses"].items():
            v = verify(h, mod, [tuple(p) for p in rec["xy"]])
            assert v["cap_ok"] and v["complete_ok"] and v["sechist"]["match"], v
            results[f"h{h}_k{k}"] = v
            print("h", h, "mod", mod, "k", k, "trip", v["collinear_triples"],
                  "unatt", v["unattacked_external_count"], "sechist", v["sechist"]["match"])
    json.dump({"mods": mods, "results": results}, open("out/verifyB_results.json", "w"), indent=1)
    print("wrote out/verifyB_results.json")
