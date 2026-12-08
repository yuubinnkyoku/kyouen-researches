#!/usr/bin/env python3
"""reparse_219th.py -- independent re-derivation of the 219th kit
(class-23960 segment 2056-2110) verdicts from the published raws.

From-scratch parser; kit assemble/consolidate scripts NOT used.
Raw formats (kit raw-gate-passes/raw-third, WITH row,cap,pass prefix):
  gate: row,cap,pass,replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
  third: row,cap,side,third,row,stones,legal,legal2,result,nodes,second,wall_s,key_lo,key_hi,clean,...
Compares against output/results-gate-23960.csv (published assembler output).
"""
import sys, collections

BASE = "/home/user/kwork/rp219"
facts = {}
for line in open(f"{BASE}/input/rows2056-2110-facts.txt"):
    parts = line.strip().split(",")
    if len(parts) == 3:
        facts[parts[0]] = (parts[1], parts[2])  # key:cap, legal

gate = collections.defaultdict(lambda: collections.defaultdict(dict))   # row -> cap -> {pass: fields}
third = collections.defaultdict(lambda: collections.defaultdict(dict))  # row -> cap -> {side: fields}
for part in ("part1of2", "part2of2"):
    for line in open(f"{BASE}/output/raw-gate-passes.txt.{part}", errors="replace"):
        p = line.strip().split(",")
        if len(p) >= 14 and p[3] == "replay":
            gate[p[0].lstrip("r")][int(p[1])][p[2]] = p[4:]
for line in open(f"{BASE}/output/raw-third.txt", errors="replace"):
    p = line.strip().split(",")
    if len(p) >= 4 and p[3] == "third":
        third[p[0].lstrip("r")][int(p[1])][p[2]] = p[4:]

bad = []
rows_out = []
gsum = tsum = 0
gmax = tmax = ("", 0)
for row in sorted(facts, key=int):
    keycap, legal = facts[row]
    gp = gate.get(row, {})
    if not gp:
        bad.append(f"{row}: no gate passes in raw")
        continue
    cap = max(gp)
    passes = gp[cap]
    sigs = {",".join(v[2:7]) for v in passes.values()}
    if len(passes) != 4 or len(sigs) != 1:
        bad.append(f"{row}: gate not 4/4 node-exact ({len(passes)} passes, {len(sigs)} sigs) at cap {cap}")
    f = list(passes.values())[0]
    if f"{f[8]}:{f[9]}" != keycap:
        bad.append(f"{row}: gate key {f[8]}:{f[9]} != facts {keycap}")
    if f[2] != legal:
        bad.append(f"{row}: gate legal {f[2]} != facts {legal}")
    gres, gnodes = int(f[5]), int(f[6])
    gsum += gnodes
    if gnodes > gmax[1]: gmax = (row, gnodes)
    tp = third.get(row, {})
    tres = tnodes = None
    if tp:
        tcap = max(tp)
        a, b = tp[tcap]["A"], tp[tcap]["B"]
        na, nb = a[:7] + a[8:], b[:7] + b[8:]
        if na != nb:
            bad.append(f"{row}: third A/B not node-identical at cap {tcap}")
        tres, tnodes = int(a[4]), int(a[5])
        if f"{a[8]}:{a[9]}" != keycap:
            bad.append(f"{row}: third key mismatch")
        if a[2] != legal:
            bad.append(f"{row}: third legal mismatch")
        if tres != gres:
            bad.append(f"{row}: two-impl disagreement gate={gres} third={tres}")
        tsum += tnodes
        if tnodes > tmax[1]: tmax = (row, tnodes)
    rows_out.append((row, cap, gres, gnodes, tres, tnodes))

# compare vs published results CSV
csv = {}
for i, line in enumerate(open(f"{BASE}/output/results-gate-23960.csv")):
    if i == 0: continue
    p = line.strip().split(",")
    if len(p) >= 8:
        csv[p[0]] = (int(p[4]), int(p[5]), int(p[6]) if p[6] else None, int(p[7]) if p[7] else None, p[9])
mismatch = 0
for row, cap, gres, gnodes, tres, tnodes in rows_out:
    c = csv.get(row)
    if c is None:
        bad.append(f"{row}: missing from results CSV"); continue
    if (gres, gnodes, tres, tnodes) != (c[0], c[1], c[2], c[3]):
        bad.append(f"{row}: CSV mismatch rederived=({gres},{gnodes},{tres},{tnodes}) csv={c[:4]}")
        mismatch += 1

win = [r for r, cap, g, n, t, tn in rows_out if g == 1]
loss = [r for r, cap, g, n, t, tn in rows_out if g == 2]
indef = [r for r, cap, g, n, t, tn in rows_out if g == 0]
print(f"rows re-derived: {len(rows_out)} (facts rows: {len(facts)})")
print(f"WIN {len(win)} {win}")
print(f"LOSS {len(loss)}")
print(f"INDEF {len(indef)} {indef}")
print(f"two-impl pairs: {sum(1 for r in rows_out if r[4] is not None)}; disagreements: counted in BAD")
print(f"gate node sum {gsum}; max {gmax[1]} (r{gmax[0]})")
print(f"third node sum {tsum}; max {tmax[1]} (r{tmax[0]})")
print(f"CSV mismatches: {mismatch}")
esc = [(r, cap) for r, cap, g, n, t, tn in rows_out if cap == 30000000]
print(f"30M gate escalations: {esc}")
print(f"REPARSE_BAD={len(bad)}")
for b in bad: print("BAD:", b)
sys.exit(1 if bad else 0)
