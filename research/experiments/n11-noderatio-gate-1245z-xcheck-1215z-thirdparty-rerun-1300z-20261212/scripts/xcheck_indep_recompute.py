#!/usr/bin/env python3
# Independent re-derivation of the 1245z gate facts (2nd implementation).
# Rules per the published script's documented definitions:
#   nearcap: third>=0.99*cap OR gate>=0.99*cap ; indet: result=="0"
#   sd: population (pstdev) ; MIN_LANE_N=10 ; band [1.09,1.25] ; |z|>4
import csv, math
CSV = "input/lane-rows-census-1155z.csv"
rows = []
with open(CSV, newline="") as f:
    for r in csv.DictReader(f):
        rows.append((r["lane"], int(r["row"]), r["result"],
                     int(r["gate_nodes"]), int(r["cap"]), int(r["third_nodes"])))
print(f"INDEP2 rows={len(rows)}")
indet = [r for r in rows if r[2] == "0"]
resolved = [r for r in rows if r[2] != "0"]
nearcap = [r for r in resolved if r[5] >= 0.99 * r[4] or r[3] >= 0.99 * r[4]]
clean = [r for r in resolved if r[5] < 0.99 * r[4] and r[3] < 0.99 * r[4]]
print(f"INDEP2 indet={len(indet)} nearcap={len(nearcap)} clean={len(clean)}")
ratios = {r[:2]: r[5] / r[3] for r in clean}
out_band = [k for k, v in ratios.items() if not (1.09 <= v <= 1.25)]
print(f"INDEP2 clean out-of-pooled-band rows={len(out_band)}")
lanes = {}
for c in clean:
    lanes.setdefault(c[0], []).append(ratios[c[:2]])
def pstd(vs):
    m = sum(vs) / len(vs)
    return math.sqrt(sum((v - m) ** 2 for v in vs) / len(vs))
flagz = []
for lane, vs in lanes.items():
    if len(vs) < 10: continue
    m, s = sum(vs) / len(vs), pstd(vs)
    for v in vs:
        if s > 0 and abs((v - m) / s) > 4: flagz.append((lane, v))
print(f"INDEP2 census-form FLAG-Z rows={len(flagz)}")
means = [sum(v)/len(v) for v in lanes.values()]
sds = [pstd(v) for v in lanes.values()]
print(f"INDEP2 lanes={len(lanes)} means [{min(means):.4f},{max(means):.4f}] sds [{min(sds):.4f},{max(sds):.4f}]")
loo = []
for lane, vs in lanes.items():
    for j, v in enumerate(vs):
        others = [x for i, x in enumerate(vs) if i != j]
        if len(others) < 10: continue
        m, s = sum(others) / len(others), pstd(others)
        if s > 0 and abs((v - m) / s) > 4:
            rown = [c[1] for c in clean if c[0] == lane][j]
            loo.append((lane, rown, round(v, 4), round((v - m) / s, 2)))
print(f"INDEP2 LOO |z|>4 rows={len(loo)}")
for t in sorted(loo, key=lambda t: -t[3]):
    print(f"INDEP2 LOO {t[0]} r{t[1]} ratio={t[2]:.4f} z={t[3]}")
pinned = [("181st-class19299", 6796, 1.2060, 4.02), ("212th-class23960", 2086, 1.1815, 4.14), ("216th-class5746", 5426, 1.2427, 4.56)]
ok = len(loo) == 3 and all(any(t[0]==p[0] and t[1]==p[1] and t[2]==p[2] and t[3]==p[3] for t in loo) for p in pinned)
print(f"INDEP2 pinned-boundary-3rows-match={'OK' if ok else 'BAD'}")
# screen demo independent classification
with open("input/screen-demo-1245z.csv", newline="") as f:
    demo = [(r["lane"], int(r["row"]), r["result"], int(r["gate_nodes"]), int(r["cap"]), int(r["third_nodes"])) for r in csv.DictReader(f)]
for (lane, rown, res, g, cap, t) in demo:
    ratio = t / g
    if res == "0": cls = "INDET-EXCL"
    elif t >= 0.99*cap or g >= 0.99*cap: cls = "NEARCAP-EXCL"
    elif not (1.09 <= ratio <= 1.25): cls = "FLAG-POOLED"
    else:
        vs = lanes.get(lane, [])
        cls = "PASS"
        if len(vs) >= 10:
            m, s = sum(vs)/len(vs), pstd(vs)
            if s > 0 and abs((ratio-m)/s) > 4: cls = "FLAG-Z"
        elif lane not in lanes:
            cls = "PASS (unknown lane, pooled-only)" if 1.09 <= ratio <= 1.25 else "FLAG-POOLED"
    print(f"INDEP2 demo {lane} r{rown} ratio={ratio:.4f} -> {cls}")
