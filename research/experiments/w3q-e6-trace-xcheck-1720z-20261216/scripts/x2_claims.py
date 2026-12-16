"""X2 for maru-131 (K2536/K2537): every numeric claim of the kit README vs model.json.

Usage: python3 x2_claims.py <path-to-w3q-e6-trace-set-20261217>

The kit README is auto-generated from output/model.json, so the tables inherit
from the model; this script re-derives each claimed number from model.json and
checks the prose claims that are hardcoded in make_readme.py (test count).
"""
import json
import os
import sys
from collections import Counter, defaultdict

KIT = sys.argv[1] if len(sys.argv) > 1 else "."
m = json.load(open(os.path.join(KIT, "output", "model.json")))
readme = open(os.path.join(KIT, "README.md"), encoding="utf-8").read()
ok = []


def chk(name, cond, detail=""):
    ok.append((name, bool(cond), detail))


# 1. trace table
tm = {int(k): v for k, v in m["trace_multiplicities"].items()}
chk("trace table 9 rows", tm == {-2: 80, -1: 3465, 0: 11664, 1: 20820, 2: 13104,
                                 3: 2430, 4: 240, 5: 36, 7: 1}, str(tm))
chk("sum 51840", sum(tm.values()) == 51840)
chk("t=6 absent", 6 not in tm)
chk("trace_set sorted", m["trace_set"] == [-2, -1, 0, 1, 2, 3, 4, 5, 7])

# 2. characters
c = m["characters"]
chk("char norms", (c["norm_chi27"], c["norm_chiNS"], c["pairing"], c["norm_chi20"],
                  c["norm_reflection"], c["trivial_parts_are_one"]) == (3, 2, 2, 1, 1, 1), str(c))

# 3. 25 classes
rows = m["classes"]
chk("25 classes", len(rows) == 25)
chk("class sizes sum", sum(r["size"] for r in rows) == 51840)
pft = {(d["fixes"], d["trace"]): d["count"] for d in m["pairs_fixes_trace"]}
agg = Counter()
for r in rows:
    agg[(r["cycle_type"].count(1), r["trace"])] += r["size"]
chk("class-size aggregation == pairs counts", dict(agg) == pft, "agg=%s" % sorted(agg.items()))
ci = m["class_info"]
chk("4 ambiguous cycle types", len(ci["ambiguous_cycle_types"]) == 4, str(ci["ambiguous_cycle_types"]))
chk("20 distinct cycle types", ci["distinct_cycle_types"] == 20, str(ci["distinct_cycle_types"]))
# character sums over the group via the class table
chk("sum tr_NS over group == 51840 (=<chiNS,1> x |G|)",
    sum(r["trace"] * r["size"] for r in rows) == 51840)
chk("sum fixes over group == 51840 (=<chi27,1> x |G|)",
    sum(r["cycle_type"].count(1) * r["size"] for r in rows) == 51840)

# 4. spectrum by q
sp = m["spectrum_by_q"]
for q in (4, 5, 7, 8, 9, 11, 13, 16):
    v = sp[str(q)]
    chk("q=%d 9 distinct values" % q, len(v) == 9 and len(set(v)) == 9)
    chk("q=%d min (q-1)^2" % q, min(v) == (q - 1) ** 2)
    chk("q=%d max q^2+7q+1" % q, max(v) == q * q + 7 * q + 1)
    chk("q=%d q^2+6q+1 absent" % q, (q * q + 6 * q + 1) not in v)
    chk("q=%d values == 1+q^2+q*t" % q,
        v == sorted(1 + q * q + q * t for t in [-2, -1, 0, 1, 2, 3, 4, 5, 7]))

# 5. geometry
g = m["geometry"]
chk("fermat 45/369/4545 t=7",
    [g["fermat"][k]["points"] for k in ("4", "16", "64")] == [45, 369, 4545]
    and all(g["fermat"][k]["trace"] == 7 for k in ("4", "16", "64")))
chk("witness5 16/576 t=-2",
    [g["witness5"][k]["points"] for k in ("5", "25")] == [16, 576]
    and all(g["witness5"][k]["trace"] == -2 for k in ("5", "25")))
chk("min4 9/225/4545 t=(-2,-2,7)",
    [g["min4"][k]["points"] for k in ("4", "16", "64")] == [9, 225, 4545]
    and [g["min4"][k]["trace"] for k in ("4", "16", "64")] == [-2, -2, 7])
chk("embedding trap 273 vs 225",
    g["embedding_trap"] == {"naive_points": 273, "correct_points": 225}, str(g["embedding_trap"]))

# 6. rational lines
rl = g["rational_lines"]
chk("rat lines min4 0 / fermat 27 / witness5 0",
    rl["min4"]["rational_lines"] == 0 and rl["fermat"]["rational_lines"] == 27
    and rl["witness5"]["rational_lines"] == 0, str(rl))
chk("pg3 line counts 357 and 806",
    rl["min4"]["lines_in_pg3"] == 357 and rl["witness5"]["lines_in_pg3"] == 806, str(rl))

# 7. order3 / coverage / gates
chk("order3", m["order3"] == {"count": 80, "orders": [3], "squared_traces": [-2]}, str(m["order3"]))
chk("coverage", m["coverage"] == {"t7_count": 1, "fix27_count": 1}, str(m["coverage"]))
chk("41 gates 0 failed", m["gates_total"] == 41 and m["gates_failed"] == 0)
chk("dead_ends sum 5.0", m["dead_ends"] == {"sum": 5.0})

# 8. README prose numeric claims
chk("README: sum 51840 stated", "和 = 51840" in readme)
chk("README: 41 gates stated", "ゲート 41 個、失敗 0 個" in readme)
chk("README: mutants 5/6 stated", "変異 6 個中 5 個が kill" in readme)
chk("README: naive 273 stated", "#X = 273" in readme)
# the test count is hardcoded in make_readme.py; the suite runs 26 tests
chk("README: test count claim (25) vs actual suite (26) -- ERRATUM",
    "テスト 25 個" in readme and "テスト 26 個" not in readme,
    "test_trace.py has 26 test methods; unittest reports 'Ran 26 tests'")

fails = [x for x in ok if not x[1]]
print("X2 checks: %d total, %d PASS, %d FAIL" % (len(ok), len(ok) - len(fails), len(fails)))
for n, c, d in fails:
    print("FAIL:", n, d)
for n, c, d in ok:
    if "ERRATUM" in n:
        print("ERRATUM:", n, "--", d)
