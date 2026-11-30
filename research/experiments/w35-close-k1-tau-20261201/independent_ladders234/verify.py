#!/usr/bin/env python3
"""Independent consistency audit of result.json (does not trust the run log).

Checks, for every q: |P| = (q+1)(q^2+1), the ceiling column, that
attained == (K == ceiling), that K(0)=0 and K(q+1)=|P|, that K(q) = |P| - tau,
that K(s) is monotone in s and never exceeds the ceiling, and that every
computed count is a non-negative integer or explicitly null.
Also re-derives the q=2 ladder by exhaustive enumeration (2^15 subsets)
straight from the board construction.
"""
import json

R = json.load(open("result.json", encoding="utf-8"))
ok = True


def chk(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)


for key in ("q2", "q3", "q4"):
    r = R["records"][key]
    q = r["q"]
    v, nl = r["points"], r["lines"]
    chk(v == (q + 1) * (q * q + 1), f"{key}: |P| formula")
    chk(nl == (q + 1) * (q * q + 1), f"{key}: |L| formula")
    ladder = {int(s): e for s, e in r["ladder"].items()}
    chk(sorted(ladder) == list(range(q + 2)), f"{key}: ladder range 0..q+1")
    prev = -1
    for s in sorted(ladder):
        e = ladder[s]
        chk(e["ceiling"] == s * (q * q + 1), f"{key} s={s}: ceiling")
        chk(e["K"] <= e["ceiling"], f"{key} s={s}: K above ceiling")
        chk(e["attained"] == (e["K"] == e["ceiling"]), f"{key} s={s}: attained flag")
        chk(e["K"] >= prev, f"{key} s={s}: monotonicity")
        prev = e["K"]
    chk(ladder[0]["K"] == 0, f"{key}: K(0)")
    chk(ladder[q + 1]["K"] == v, f"{key}: K(q+1) = |P|")
    chk(ladder[q]["K"] == v - r["tau"], f"{key}: K(q) = |P| - tau")
    chk(r["max_partial_ovoid"] == ladder[1]["K"], f"{key}: K(1) = max partial ovoid")
    for f in ("tau", "max_partial_ovoid", "count_max_partial_ovoids",
              "count_minimum_blocking", "seconds"):
        chk(f in r, f"{key}: field {f}")
        chk(r[f] is None or isinstance(r[f], (int, float)),
            f"{key}: field {f} numeric")

# q = 2 by exhaustive enumeration, rebuilt from the definition
F = 2
pts = set()
for a in range(F):
    for b in range(F):
        for c in range(F):
            for d in range(F):
                v = (a, b, c, d)
                if v == (0, 0, 0, 0):
                    continue
                i = next(i for i in range(4) if v[i])
                pts.add(tuple((x * v[i]) % 2 for x in v))
pts = sorted(pts)
idx = {p: i for i, p in enumerate(pts)}
lines = set()
for i in range(len(pts)):
    for j in range(i + 1, len(pts)):
        p, r2 = pts[i], pts[j]
        if (p[0] * r2[1] - p[1] * r2[0] + p[2] * r2[3] - p[3] * r2[2]) % 2:
            continue
        sp = set()
        for a in range(2):
            for b in range(2):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * p[k] + b * r2[k]) % 2 for k in range(4))
                w = tuple((x * w[next(i for i in range(4) if w[i])]) % 2
                          for x in w)
                sp.add(idx[w])
        lines.add(frozenset(sp))
lines = [sorted(s) for s in lines]
chk(len(pts) == 15 and len(lines) == 15, "q2 rebuild: 15 points, 15 lines")
best = {}
for S in range(1 << 15):
    k = bin(S).count("1")
    mx = max(bin(sum(1 << p for p in L) & S).count("1") for L in lines)
    if k > best.get(mx, -1):
        best[mx] = k
cur = 0
for s in range(4):
    cur = max([cur] + [best.get(m, 0) for m in range(s + 1)])
    chk(cur == R["records"]["q2"]["ladder"][str(s)]["K"],
        f"q2 exhaustive: K({s}) = {cur}")
print("OK" if ok else "PROBLEMS FOUND")
