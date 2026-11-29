#!/usr/bin/env python3
"""K1436 independent verifier (Python). Re-checks every claim in out/probe_q16.json
with a fully independent implementation: own GF(16) arithmetic, own PG(2,16) line
construction via collinearity (no slope parametrization shared with the Node probe),
own u computation, own arc/completeness checks, and an independent exhaustive
extension search for the non-extendable witness.
Fail-closed: any mismatch -> ok:false, exit 1."""
import json, sys

Q = 16
MOD = 0x13

def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= MOD
    return r

inv = {a: next(b for b in range(1, 16) if gmul(a, b) == 1) for a in range(1, 16)}
NINF = Q + 1
N = Q * Q + NINF
def pt(p):
    return (p % Q, p // Q) if p < Q * Q else None

def collinear(a, b, c):
    if a >= Q * Q or b >= Q * Q or c >= Q * Q:
        return False
    xa, ya = pt(a); xb, yb = pt(b); xc, yc = pt(c)
    if (xa == xb) != (xa == xc):
        return False
    if xa == xb:  # vertical
        return True
    return gmul(xb ^ xa, yc ^ ya) == gmul(yb ^ ya, xc ^ xa)

# lines: affine lines extended by their infinity point + l_inf
lines = []
seen = set()
for a in range(Q * Q):
    for b in range(a + 1, Q * Q):
        aff = sorted(p for p in range(Q * Q) if p not in (a, b) and collinear(a, b, p))
        if len(aff) != Q - 2:
            continue
        # direction
        xa, ya = pt(a); xb, yb = pt(b)
        if xa == xb:
            d = Q  # vertical
        else:
            d = gmul(yb ^ ya, inv[xb ^ xa])
        key = tuple(sorted(aff + [a, b]))
        if key in seen:
            continue
        seen.add(key)
        lines.append(aff + [a, b, Q * Q + d])
lines.append(list(range(Q * Q, N)))
assert len(lines) == Q * Q + Q + 1, len(lines)
for l in lines:
    assert len(set(l)) == Q + 1

pair_line = {}
for li, l in enumerate(lines):
    for p in l:
        for s in l:
            if p != s:
                assert pair_line.get((p, s), li) == li
                pair_line[(p, s)] = li

def is_arc(S):
    lis = []
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            lis.append(pair_line[(S[i], S[j])])
    return len(set(lis)) == len(lis)

INF_POINT = {li: next((p for p in l if p >= Q * Q), None) for li, l in enumerate(lines)}
# l_inf maps to None (secants of an affine cap never lie on l_inf)

def u_of(S):
    cov = set()
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            inf = INF_POINT[pair_line[(S[i], S[j])]]
            if inf is not None:
                cov.add(inf - Q * Q)
    return NINF - len(cov)

def complete_in_pg(S):
    blocked = set()
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            blocked.update(lines[pair_line[(S[i], S[j])]])
    return blocked | set(S) == set(range(N))

def extend_exhaustive(S, budget=20_000_000):
    """Return True if some 18-arc contains S (independent DFS)."""
    blocked0 = set()
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            blocked0.update(lines[pair_line[(S[i], S[j])]])
    blocked0 -= set(S)
    nodes = 0
    def dfs(cur, blocked):
        nonlocal nodes
        if len(cur) == 18:
            return True
        nodes += 1
        assert nodes <= budget
        inCur = set(cur)
        for p in range(N):
            if p in blocked or p in inCur:
                continue
            nb = set(blocked)
            for q in cur:
                nb.update(x for x in lines[pair_line[(p, q)]] if x != p and x != q)
            if dfs(cur + [p], nb):
                return True
        return False
    return dfs(list(S), blocked0)

d = json.load(open("out/probe_q16.json"))
ok = True
def chk(name, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + " " + str(detail))
    if not cond:
        ok = False

chk("line_count", len(lines) == 273)
chk("records", len(d["records"]) == sum(v["samples"] for v in d["summary"].values()))
per_target = {}
for r in d["records"]:
    per_target.setdefault(r["target"], []).append(r)
for t, recs in sorted(per_target.items()):
    ext = sum(1 for r in recs if r["witness"])
    chk(f"summary[{t}].extendable18", d["summary"][str(t)]["extendable18"] == ext, ext)
    for r in recs:
        S = r["S"]
        if not is_arc(S):
            chk(f"cap[{t},{r['seed']}]", False); break
        if u_of(S) != r["u"]:
            chk(f"u[{t},{r['seed']}]", False, (u_of(S), r["u"])); break
        if r["u"] not in (0, 2):
            chk(f"u_spectrum[{t},{r['seed']}]", False, r["u"]); break
        if r["witness"] is not None:
            W = r["witness"]
            if not (is_arc(W) and len(W) == 18 and set(S) <= set(W)):
                chk(f"witness[{t},{r['seed']}]", False); break
            winf = sum(1 for p in W if p >= Q * Q)
            if winf != r["u"]:
                chk(f"witness_inf_eq_u[{t},{r['seed']}]", False, (winf, r["u"])); break
    else:
        chk(f"target[{t}]_all_records", True, f"{len(recs)} ok")
# the non-extendable witness: complete 13-arc, no 18-arc contains it
fails = [r for r in d["records"] if r["witness"] is None]
chk("single_failure", len(fails) == 1, len(fails))
if len(fails) == 1:
    r = fails[0]
    S = r["S"]
    chk("fail_is_arc", is_arc(S))
    chk("fail_size13", len(S) == 13)
    chk("fail_u0", u_of(S) == 0)
    chk("fail_complete_in_pg", complete_in_pg(S))
    chk("fail_independent_no_extension", extend_exhaustive(S) is False)
# bonus: hyperoval structure of probe's regular hyperoval (parabola + nucleus)
conic = [gmul(x, x) * Q + x for x in range(Q)] + [Q * Q + Q]
chk("conic_arc", is_arc(conic))
nuc = [n for n in range(N) if n not in conic and is_arc(conic + [n])]
chk("nucleus_unique", len(nuc) == 1 and nuc[0] == d["nucleus"], nuc)
print(json.dumps({"overall": "ALL=PASS" if ok else "FAIL", "ok": ok}))
sys.exit(0 if ok else 1)
