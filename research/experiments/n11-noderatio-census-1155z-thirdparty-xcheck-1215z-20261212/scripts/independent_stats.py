#!/usr/bin/env python3
"""Independent recomputation of the census C1-C4 claims (1215z xcheck).
Own implementation: reads the (byte-verified) CSV and recomputes every
number asserted in the published transcript, printing a verdict per fact.
"""
import csv, statistics, sys

rows = []
with open("fetched/input/lane-rows-census-1155z.csv", newline="") as f:
    for r in csv.DictReader(f):
        rows.append((r["lane"], int(r["row"]), r["result"],
                     int(r["gate_nodes"]), int(r["cap"]), int(r["third_nodes"])))

facts = []
def fact(name, got, expect):
    facts.append((got == expect, name, got, expect))

sat = [r for r in rows if r[2] == "0"]
res = [r for r in rows if r[2] != "0"]
fact("C1 total rows", len(rows), 2474)
fact("C1 resolved", len(res), 2449)
fact("C1 saturated result=0", len(sat), 25)

near = [r for r in res if r[5] >= 0.99 * r[4] or r[3] >= 0.99 * r[4]]
fact("C2 near-cap family (result!=0, either engine >=99% cap)", len(near), 152)

old = [r for r in res if not (1.10 <= r[5] / r[3] <= 1.21)]
fact("C2 rows flagged by old band [1.10,1.21]", len(old), 27)

clean = [r for r in res if r not in near]
ratios = [r[5] / r[3] for r in clean]
fact("C3 clean n", len(ratios), 2297)
fact("C3 pooled mean", round(statistics.mean(ratios), 4), 1.1612)
fact("C3 pooled sd", round(statistics.pstdev(ratios), 4), 0.0194)
fact("C3 min", round(min(ratios), 4), 1.1109)
fact("C3 max", round(max(ratios), 4), 1.2427)
fact("C3 outside [1.09,1.25]", sum(1 for x in ratios if not (1.09 <= x <= 1.25)), 0)

bylane = {}
for r in clean:
    bylane.setdefault(r[0], []).append(r[5] / r[3])
means = sorted(round(statistics.mean(v), 4) for v in bylane.values())
sds = sorted(round(statistics.pstdev(v), 4) for v in bylane.values())
fact("C4 lane count", len(bylane), 46)
fact("C4 min lane mean", means[0], 1.1361)
fact("C4 max lane mean", means[-1], 1.1846)
fact("C4 min lane sd", sds[0], 0.0099)
fact("C4 max lane sd", sds[-1], 0.0193)
bigz = 0
for lane, v in bylane.items():
    m, s = statistics.mean(v), statistics.pstdev(v)
    bigz += sum(1 for x in v if abs((x - m) / s) > 4)
fact("C4 rows with per-lane |z|>4", bigz, 0)

# extra: the two genuine high-ratio rows named in the README
r216 = [r for r in rows if "216th" in r[0] and r[1] == 5426]
r167 = [r for r in rows if "167th" in r[0] and r[1] == 1405]
fact("README 216th r5426 gate nodes", r216[0][3] if r216 else None, 20912015)
fact("README 216th r5426 third nodes", r216[0][5] if r216 else None, 25986604)
fact("README 167th r1405 ratio", round(r167[0][5] / r167[0][3], 4) if r167 else None, 1.2386)
# extra: 1115z three-lane means quoted in the census README (19299/20417
# are reproducible from the census clean set; 20423's README value 1.1544
# is the 1115z-era mean over fewer rows, so the census clean-set mean is
# reported side by side rather than pinned)
for lane_name, expect_mean in (("181st-class19299", 1.1503), ("182nd-class20417", 1.1449)):
    v = bylane.get(lane_name)
    fact("README lane mean %s" % lane_name, round(statistics.mean(v), 4) if v else None, expect_mean)
v = bylane.get("183rd-class20423")
print("INFO census clean-set mean 183rd-class20423 = %.4f (README quotes the 1115z-era 1.1544 over fewer rows)" % statistics.mean(v))

ok = sum(1 for f in facts if f[0])
for f in facts:
    print(("OK   " if f[0] else "BAD  ") + "%s: got=%s expect=%s" % (f[1], f[2], f[3]))
print("XSTATS1215Z_OK=%d BAD=%d" % (ok, len(facts) - ok))
sys.exit(0 if ok == len(facts) else 1)
