#!/usr/bin/env python3
"""Assemble results.json from out/ run logs (ag2q17-q19 kit)."""
import json, re, sys, hashlib, pathlib
O = pathlib.Path("out")
res = {"ecc": {}, "capcount": {}, "leafcount": {}, "greedy": {}, "sa": {}}
def rd(f):
    p = O / f
    return p.read_text() if p.exists() else ""
for f in sorted(O.glob("ecc_q*_run*.log")):
    t = rd(f.name)
    m = re.search(r"EXHAUSTED leaves=(\d+) complete=(\d+)", t)
    if m:
        q, k = re.match(r"ecc_q(\d+)_k(\d+)", f.name).groups()
        res["ecc"][f"q{q}_k{k}_" + f.name.split("_")[-1].replace(".log","")] = {
            "leaves": int(m.group(1)), "complete": int(m.group(2))}
for f in sorted(O.glob("capcount_q*.log")):
    t = rd(f.name)
    q = re.match(r"capcount_q(\d+)", f.name).group(1)
    cen = {}
    for line in t.strip().splitlines():
        d, c = line.split()
        cen[int(d)] = int(c)
    if cen: res["capcount"][f"q{q}"] = cen
for f in sorted(O.glob("leafcount_*.log")):
    t = rd(f.name)
    m = re.search(r"LEAVES (\d+)", t)
    if m:
        tag = f.name.replace("leafcount_","").replace(".log","")
        res["leafcount"][tag] = int(m.group(1))
for f in sorted(O.glob("greedy_*.log")):
    t = rd(f.name).strip()
    if t.startswith("["):
        tag = f.name.replace("greedy_","").replace(".log","")
        res["greedy"][tag] = json.loads(t)
for f in sorted(O.glob("sa_q*.log")):
    t = rd(f.name)
    tag = f.name.replace(".log","")
    vals = [l for l in t.splitlines() if l.strip() and l.strip() != "NOTFOUND"]
    res["sa"][tag] = vals
print(json.dumps(res, indent=1))
