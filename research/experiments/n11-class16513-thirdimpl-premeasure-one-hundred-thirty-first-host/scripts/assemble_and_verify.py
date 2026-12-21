#!/usr/bin/env python3
"""Assemble results CSV for the class-16513 second-host measurement and
cross-verify against the parallel lane's raws (node-identity, wallS excluded).

Usage: assemble_and_verify.py <my_out_dir> <other_out_dir|-> [results_csv_path]
Exit 0 on full success, 1 otherwise. Handles INDET-at-30M rows (unresolved,
both raws retained, no B pass by protocol).
"""
import os, sys

MY = sys.argv[1]
OTHER = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
OUTCSV = sys.argv[3] if len(sys.argv) > 3 else None
ROWS = list(range(651, 704))

def parse(path):
    if not os.path.exists(path):
        return None
    with open(path) as f:
        line = f.read().strip()
    if not line.startswith("third,"):
        return None
    f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, rest = line.split(",", 12)
    tt = dict(kv.split("=") for kv in rest.split(","))
    return {
        "row": f2, "stones": f3, "legal": f4, "legal2": f5, "verdict": f6,
        "nodes": f7, "ttHits": f8, "wallS": f9, "lo": f10, "hi": f11,
        "status": f12, "ttOverwrites": tt.get("ttOverwrites", "?"),
        "quads": tt.get("quads", "?"),
        "line": line,
        "cmp": ",".join(line.split(",")[0:8] + line.split(",")[9:]),  # wallS excluded
    }

fails = []
indet15 = []
indet30 = []
results = []
for r in ROWS:
    a15 = parse(f"{MY}/{r}.A.15000000")
    a30 = parse(f"{MY}/{r}.A.30000000")
    b = parse(f"{MY}/{r}.B")
    resolving = None
    cap = None
    if a15 and a15["verdict"] in ("1", "2"):
        resolving, cap = a15, 15000000
    elif a30 and a30["verdict"] in ("1", "2"):
        resolving, cap = a30, 30000000
        if a15 is None:
            fails.append(f"row {r}: escalated to 30M but no 15M raw retained")
        else:
            indet15.append(r)
            if a15["verdict"] != "0":
                fails.append(f"row {r}: 30M resolving but 15M raw verdict={a15['verdict']} != 0")
    elif a15 and a15["verdict"] == "0" and a30 and a30["verdict"] == "0":
        indet30.append(r)
        indet15.append(r)
        results.append((r, a30, 30000000, "indet30m"))
        continue
    else:
        fails.append(f"row {r}: no resolving pass (15M verdict={a15['verdict'] if a15 else 'missing'}, 30M={a30['verdict'] if a30 else 'missing'})")
        continue
    if not b:
        fails.append(f"row {r}: missing B pass")
        continue
    if resolving["cmp"] != b["cmp"]:
        fails.append(f"row {r}: PAIR_MISMATCH")
        continue
    if resolving["legal"] != resolving["legal2"]:
        fails.append(f"row {r}: legal fields differ {resolving['legal']} vs {resolving['legal2']}")
    if resolving["quads"] != "95670":
        fails.append(f"row {r}: quads={resolving['quads']} != 95670")
    results.append((r, resolving, cap, "identical"))

xok = xtot = 0
if OTHER:
    for r, mine, cap, pair in results:
        other = parse(f"{OTHER}/{r}.A.{cap}") or parse(f"{OTHER}/{r}.B")
        xtot += 1
        if other and other["cmp"] == mine["cmp"]:
            xok += 1
        elif other is None:
            xtot -= 1  # other instance has not reached this row
        else:
            fails.append(f"row {r}: CROSS_MISMATCH vs other instance (cap={cap})")

if OUTCSV:
    with open(OUTCSV, "w") as f:
        f.write("row,key,legal,cap,verdict,nodes,ttHits,ttOverwrites,pair\n")
        for r, m, cap, pair in results:
            f.write(f"{r},{m['lo']}:{m['hi']},{m['legal']},{cap},{m['verdict']},{m['nodes']},{m['ttHits']},{m['ttOverwrites']},{pair}\n")

nw = sum(int(m["nodes"]) for _, m, _, _ in results)
wins = [r for r, m, _, _ in results if m["verdict"] == "1"]
loss = [r for r, m, _, _ in results if m["verdict"] == "2"]
print(f"rows accounted: {len(results)}/53  WIN(1): {len(wins)} rows {wins}")
print(f"LOSS(2): {len(loss)}  INDET15M escalated: {len(indet15)} rows {indet15}")
print(f"INDET at 30M (unresolved): {len(indet30)} rows {indet30}")
print(f"third-node sum: {nw}")
if OTHER:
    print(f"cross-check vs other instance: {xok}/{xtot} node-identical (wallS excluded)")
if fails:
    print("FAILURES:")
    for x in fails:
        print("  " + x)
    sys.exit(1)
print("ALL_PASS")
