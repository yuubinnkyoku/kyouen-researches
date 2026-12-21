#!/usr/bin/env python3
"""Independent recomputation of the 1245z gate's S2 leave-one-out
boundary claim (1215z xcheck session; own implementation)."""
import csv, statistics, sys

rows = []
with open("fetched/input/lane-rows-census-1155z.csv", newline="") as f:
    for r in csv.DictReader(f):
        rows.append((r["lane"], int(r["row"]), r["result"],
                     int(r["gate_nodes"]), int(r["cap"]), int(r["third_nodes"])))

clean = [r for r in rows if r[2] != "0"
         and r[5] < 0.99 * r[4] and r[3] < 0.99 * r[4]]

bylane = {}
for r in clean:
    bylane.setdefault(r[0], []).append(r[5] / r[3])

facts = []
def fact(name, got, expect):
    facts.append((got == expect, name, got, expect))

# LOO z per row
hits = []
for lane, ratios in sorted(bylane.items()):
    for j, x in enumerate(ratios):
        others = ratios[:j] + ratios[j+1:]
        if len(others) < 10:
            continue
        m, s = statistics.mean(others), statistics.pstdev(others)
        if not s:
            continue
        z = (x - m) / s
        if abs(z) > 4.0:
            hits.append((lane, j, round(x, 4), round(z, 2)))

fact("LOO boundary row count", len(hits), 3)
expect_hits = [("181st-class19299", 1.2060, 4.02),
               ("212th-class23960", 1.1815, 4.14),
               ("216th-class5746", 1.2427, 4.56)]
for (lane, ratio4, z2) in expect_hits:
    match = [h for h in hits if h[0] == lane]
    fact("LOO %s present" % lane, bool(match), True)
    if match:
        fact("LOO %s ratio" % lane, match[0][2], ratio4)
        fact("LOO %s z" % lane, match[0][3], z2)

# README claim: 5746 r5426 census-form z is 3.87 (just under 4)
v = bylane["216th-class5746"]
m, s = statistics.mean(v), statistics.pstdev(v)
r5426 = [r for r in clean if r[0] == "216th-class5746" and r[1] == 5426][0]
x = r5426[5] / r5426[3]
fact("census-form z of 216th r5426", round((x - m) / s, 2), 3.87)
# lane n for the boundary rows (README: n=58/55/56)
for lane, n in (("181st-class19299", 58), ("212th-class23960", 55), ("216th-class5746", 56)):
    fact("clean n for %s" % lane, len(bylane[lane]), n)

ok = sum(1 for f in facts if f[0])
for f in facts:
    print(("OK   " if f[0] else "BAD  ") + "%s: got=%s expect=%s" % (f[1], f[2], f[3]))
print("XLOO1215Z_OK=%d BAD=%d" % (ok, len(facts) - ok))
sys.exit(0 if ok == len(facts) else 1)
