#!/usr/bin/env python3
"""Build costchild-verdict CSV for the 14711 battery from raw transcripts.

Extraction rules (lane convention):
- gate verdict/nodes: from the resolving-cap pass (pp1 when cap=15M, b1 when cap=30M).
- third verdict/nodes: from the third A run at the resolving cap; if the third
  was INDET (runlimit:cap) at the gate's resolving cap, use the escalated 30M
  A30/B30 pair (recorded in raw-third.txt) and set third_cap=30000000; if the
  30M pair is still INDET and a supplementary 60M A60/B60 pair exists
  (recorded in raw-third.txt), use it and set third_cap=60000000.
- third_pair: identical iff the A and B lines (at the same cap/tag) match on
  all fields except wallS.
"""
import csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

keys = {}
with open(os.path.join(ROOT, "input", "keys-14711.txt")) as f:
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
    cap = re.search(r"capres=(\d+)", dm).group(1)
    gp = "b1" if cap == "30000000" else "pp1"
    gres, gnodes = gate[(kid, cap, gp)]
    # gate-side 60M supp consumption (the 947460 gate60-escalation fix
    # 674e94be, 34070 lineage; ported to 11868 in a74644d3; ported here
    # for the 144692 supp60, published while supp60 is still in flight so
    # the one-condition update is disclosed before the resolution lands):
    # if the resolving-cap gate pass is INDET and a resolving 60M c1
    # gate row exists, the gate verdict/nodes come from the 60M supp
    # pass (gp=c1) with an explicit note.
    if cap == "30000000" and gres == "0":
        c1 = gate.get((kid, "60000000", "c1"))
        if c1 is not None and c1[0] != "0":
            gres, gnodes = c1
            gp = "c1"
            notes.append((kid, "gate-INDET-at-30M-escalated-60M-supp"))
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
    if tA is None or tA[5] == "0":  # still INDET after the 30M escalation
        # supplementary 60M A60/B60 pair (disclosed addendum escalation)
        tA60 = third.get((kid, "60000000", "A60"))
        tB60 = third.get((kid, "60000000", "B60"))
        if tA60 is not None and tA60[5] != "0":
            tA, tB, tcap = tA60, tB60, "60000000"
            note = "third-INDET-at-30M-escalated-60M-supp"
    if tA is None or tB is None:
        print(f"ERROR: missing third pair for {kid}", file=sys.stderr)
        sys.exit(1)
    # pair-identical on all fields except wallS (index 8 within tA fields: third,row,stones,legal,legalD,res,nodes,?,wallS,...)
    def strip_wall(fields):
        return fields[:8] + fields[9:]
    pair = "identical" if strip_wall(tA) == strip_wall(tB) else "MISMATCH"
    tres = tA[5]
    # INDET third rows carry one extra field after res (the runlimit
    # budget, e.g. 30000001) before nodes; clean rows have nodes at [6].
    # Status is at a fixed offset from the end (...,lo,hi,status,quads,
    # ttOverwrites,memoPower), so use it to pick the right nodes field.
    tnodes = tA[7] if len(tA) > 9 and tA[-4] == "runlimit:cap" else tA[6]
    out_rows.append([kid, key, legal, cap, gres, gnodes, tres, tnodes, tcap, pair])
    if note:
        notes.append((kid, note))

out_path = os.path.join(ROOT, "output", "costchild-verdict-14711.csv")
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
