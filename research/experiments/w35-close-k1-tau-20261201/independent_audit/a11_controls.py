"""W(3,7) m=2/m=4 control runs, near-miss type counts, and 3-flip minimum.

Read-only.
"""
import glob
import json
import os
import struct
from statistics import median

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
M2 = os.path.join(ROOT, "research/experiments/w35-2ovoid-class-20261201/independent_w37_m2")
M3 = os.path.join(ROOT, "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3")

print("== m=2 control (independent_w37_m2)")
d = json.load(open(os.path.join(M2, "result.json"), encoding="utf-8"))
print("  top:", list(d))
for k in ("m", "size", "found", "seeds_tried", "seeds_solved",
          "tabu_steps_to_first_solution", "best_penalty", "line_histogram"):
    if k in d:
        print(f"  {k}: {d[k]}")
runs = json.load(open(os.path.join(M2, "runs_m2_plain.json"), encoding="utf-8"))
print("  runs type:", type(runs).__name__, "len:", len(runs))
seq = runs if isinstance(runs, list) else runs.get("runs", [])
print("  sample run:", json.dumps(seq[0], ensure_ascii=False)[:400] if seq else None)
steps = []
solved = 0
for r in seq:
    if isinstance(r, dict):
        st = r.get("steps") or r.get("steps_to_solve") or r.get("tabu_steps")
        ok = r.get("solved", r.get("found", r.get("bestF") == 0))
        if ok:
            solved += 1
            if st is not None:
                steps.append(st)
print(f"  solved {solved}/{len(seq)}; median steps {median(steps) if steps else None}; n_steps {len(steps)}")

print()
print("== m=4 control (independent_w37_m2)")
try:
    d4 = json.load(open(os.path.join(M2, "runs_m4_sanity.json"), encoding="utf-8"))
    print("  type:", type(d4).__name__)
    print("  content:", json.dumps(d4, ensure_ascii=False)[:800])
except Exception as e:
    print("  ERR", e)

print()
print("== near-miss type counts + 3-flip min (m=3 saved configs)")
board = json.load(open(os.path.join(M3, "board.json"), encoding="utf-8"))
lines = board["lines"]
n = 400
line_of_point = [[] for _ in range(n)]
pair_line = {}
for li, L in enumerate(lines):
    for p in L:
        line_of_point[p].append(li)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            a, b = L[i], L[j]
            pair_line[(a, b) if a < b else (b, a)] = li


def g(c):
    return 4 * (c - 3) * (c - 3)


rows = []
for fn in sorted(glob.glob(os.path.join(M3, "bestz_m3_*.bin"))):
    data = open(fn, "rb").read()
    pos = 0
    while pos < len(data):
        seed, fval, step, size = struct.unpack_from("<iiqi", data, pos)
        pos += 20
        bits = list(data[pos:pos + 400])
        pos += 400
        rows.append((os.path.basename(fn), seed, size, bits))

typeA = sum(1 for r in rows if r[2] == 151)
typeB = sum(1 for r in rows if r[2] == 149)
print(f"  configs {len(rows)}; |S|=151: {typeA}; |S|=149: {typeB}")


def corrections(c, d1):
    corr = {}
    for (a, b), li in pair_line.items():
        if a > b:
            a, b = b, a
        da = -1 if bits[a] else 1
        db = -1 if bits[b] else 1
        x = c[li]
        true = g(x + da + db) - g(x)
        singles = (g(x + da) - g(x)) + (g(x + db) - g(x))
        corr[(a, b)] = true - singles
    return corr


def min3(bits):
    c = [sum(bits[p] for p in L) for L in lines]
    d1 = []
    for p in range(n):
        dp = -1 if bits[p] else 1
        d1.append(sum(g(c[li] + dp) - g(c[li]) for li in line_of_point[p]))
    corr = corrections(c, d1)
    best = None
    arg = None
    for a in range(n):
        da = -1 if bits[a] else 1
        for b in range(a + 1, n):
            db = -1 if bits[b] else 1
            dab = d1[a] + d1[b] + corr.get((a, b), 0)
            for cc in range(b + 1, n):
                dc = -1 if bits[cc] else 1
                li_ab = pair_line.get((a, b))
                li_ac = pair_line.get((a, cc))
                li_bc = pair_line.get((b, cc))
                if li_ab is not None and li_ab == li_ac == li_bc:
                    x = c[li_ab]
                    true = g(x + da + db + dc) - g(x)
                    singles = ((g(x + da) - g(x)) + (g(x + db) - g(x))
                               + (g(x + dc) - g(x)))
                    val = d1[a] + d1[b] + d1[cc] - singles + true
                else:
                    val = dab + d1[cc]
                    if li_ac is not None:
                        val += corr[(a, cc) if a < cc else (cc, a)]
                    if li_bc is not None:
                        val += corr[(b, cc) if b < cc else (cc, b)]
                if best is None or val < best:
                    best = val
                    arg = (a, b, cc)
    return best, arg


for idx in (0, 1, len(rows) // 2):
    fn, seed, size, bits = rows[idx]
    best, arg = min3(bits)
    print(f"  {fn} seed {seed} size {size}: min3 = {best} at {arg}")
