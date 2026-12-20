#!/usr/bin/env python3
"""Build costchild-verdict CSV for the 11735 battery from raw transcripts.

Extraction rules (lane convention):
- gate verdict/nodes: from the resolving-cap pass (pp1 when cap=15M, b1 when cap=30M).
- third verdict/nodes: from the third A run at the resolving cap; if the third
  was INDET (runlimit:cap) at the gate's resolving cap, use the escalated 30M
  A30/B30 pair (recorded in raw-third.txt) and set third_cap=30000000.
- third_pair: identical iff the A and B lines (at the same cap/tag) match on
  all fields except wallS.
"""
import csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

keys = {}
with open(os.path.join(ROOT, "input", "keys-11735.txt")) as f:
    for line in f:
        parts = line.split()
        if len(parts) == 3:
            keys[parts[0]] = (parts[1], parts[2])

done = sorted(
    int(re.match(r"done-(\d+)\.txt", os.path.basename(p)).group(1))
    for p in glob.glob(os.path.join(RAW, "done-*.txt"))
)

gate = {}  # (kid, cap, tag) -> {res, nodes}
with open(os.path.join(RAW, "raw-gate-passes.txt")) as f:
    for row in csv.reader(l for l in f if ",replay," in l):
        # row: kid, cap, tag, "replay", id, stones, legal, is_or, budget, result, nodes, ...
        gate[(row[0], row[1], row[2])] = (row[9], row[10])

third = {}  # (kid, cap, tag) -> list of fields 4.. (after prefix)
with open(os.path.join(RAW, "raw-third.txt")) as f:
    for line in f:
        parts = line.rstrip("\n").split(",")
        if len(parts) > 12 and parts[3] == "third":
            third[(parts[0], parts[1], parts[2])] = parts[3:]

out_rows = []
notes = []
for kid in done:
    kid = str(kid)
    key, legal = keys[kid]
    with open(os.path.join(RAW, f"done-{kid}.txt")) as f:
        dm = f.read()
    m = re.search(r"capres=(\d+)", dm)
    if m:
        cap = m.group(1)
    else:
        # 0-byte done marker (2026-12-20 dual-driver incident): derive the
        # resolving cap from the audited gate rows instead. res15==["0"] means
        # all four 15M passes were INDET -> battery at 30M; otherwise 15M.
        res15 = sorted({v[0] for (k, c, t), v in gate.items() if k == kid and c == "15000000"})
        if res15 == ["0"]:
            cap = "30000000"
        elif res15 == ["2"] or res15 == ["1"]:
            cap = "15000000"
        else:
            print(f"ERROR: ambiguous gate results for {kid}: {res15}", file=sys.stderr)
            sys.exit(1)
        notes.append((kid, "done-marker-0byte-capres-derived-from-gate"))
    gp = "b1" if cap == "30000000" else "pp1"
    gres, gnodes = gate[(kid, cap, gp)]
    # third at resolving cap
    tA = third.get((kid, cap, "A"))
    tB = third.get((kid, cap, "B"))
    tcap = cap
    note = ""
    if tA is None or tA[5] == "0":  # missing or INDET (result is field 5 within tA)
        # escalate to 30M A30/B30 if present
        tA30 = third.get((kid, "30000000", "A30"))
        tB30 = third.get((kid, "30000000", "B30"))
        if tA30 is not None:
            tA, tB, tcap = tA30, tB30, "30000000"
            note = "third-INDET-at-gate-cap-escalated-30M"
    if tA is None or tB is None:
        print(f"ERROR: missing third pair for {kid}", file=sys.stderr)
        sys.exit(1)
    # pair-identical on all fields except wallS (index 8 within tA fields: third,row,stones,legal,legalD,res,nodes,?,wallS,...)
    def strip_wall(fields):
        return fields[:8] + fields[9:]
    pair = "identical" if strip_wall(tA) == strip_wall(tB) else "MISMATCH"
    tres = tA[5]
    tnodes = tA[6]
    out_rows.append([kid, key, legal, cap, gres, gnodes, tres, tnodes, tcap, pair])
    if note:
        notes.append((kid, note))

out_path = os.path.join(ROOT, "output", "costchild-verdict-11735.csv")
with open(out_path, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["row", "key", "legal", "cap", "verdict", "nodes", "third_verdict", "third_nodes", "third_cap", "third_pair"])
    w.writerows(out_rows)

print(open(out_path).read())
for kid, note in notes:
    print(f"NOTE {kid}: {note}")
# summary checks
bad = [r for r in out_rows if r[9] != "identical" or r[4] != r[6]]
print("rows:", len(out_rows), "gate==third verdict mismatches or pair mismatches:", len(bad))
for r in bad:
    print("BAD:", r)
