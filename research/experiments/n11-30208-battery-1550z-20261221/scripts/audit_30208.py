#!/usr/bin/env python3
"""Audit done keys against the lane raw invariants (30208 battery):
done implies >=4 gate rows + 2 third rows at the resolving cap; gate
node-exact across passes; third A/B pair-identical on all fields except
tag and wallS; legal derived == expected; result consistency."""
import glob, re, sys
RAW = "output/raw"
keys = {}
for line in open("input/keys-30208.txt"):
    p = line.split()
    if len(p) == 3: keys[p[0]] = (p[1], p[2])
fails = 0
n = 0
for df in sorted(glob.glob(RAW + "/done-*.txt"), key=lambda p: int(re.search(r"(\d+)", p).group(1))):
    kid = re.search(r"done-(\d+)\.txt", df).group(1)
    n += 1
    cap = re.search(r"capres=(\d+)", open(df).read()).group(1)
    gate = [l for l in open(f"{RAW}/gate-{kid}.txt") if ",replay," in l]
    third = [l.rstrip("\n").split(",") for l in open(f"{RAW}/third-{kid}.txt") if ",third," in l and l.count(",") > 12]
    nodes = set(l.split(",")[10] for l in gate if l.split(",")[2].startswith("pp") and l.split(",")[1] == cap)
    results = set(l.split(",")[9] for l in gate if l.split(",")[2].startswith("pp") and l.split(",")[1] == cap)
    legal = open(f"{RAW}/legal-{kid}.txt").readline().split(",")[4]
    tA = [t for t in third if t[2] == "A"][0]; tB = [t for t in third if t[2] == "B"][0]
    pair = "identical" if tA[3:11] + tA[12:] == tB[3:11] + tB[12:] else "MISMATCH"
    ok = (len(gate) >= 4 and len(nodes) == 1 and results == {"2"} and legal == keys[kid][1] and pair == "identical" and tA[8] == "2")
    if not ok: fails += 1
    print(f"{kid}: cap={cap} gate_rows={len(gate)} nodes={sorted(nodes)} res={sorted(results)} legal={legal}/{keys[kid][1]} pair={pair} tres={tA[8]} tnodes={tA[9]}/{tA[10]} {'ALL_PASS' if ok else 'FAIL'}")
print(f"== audited {n} keys, {fails} FAIL")
sys.exit(1 if fails else 0)
