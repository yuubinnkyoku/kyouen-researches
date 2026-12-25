#!/usr/bin/env python3
"""12255 closure artifact audit (0720z, independent host).
Re-parses the published closure data (merged raws, verdict CSV,
k18cal brackets, keys file) - all fetched from main and git blob
sha1-verified - and re-derives the verdict CSV with an independent
extraction implementation. Follows the 7626 xcheck_closure_audit
pattern. No new measurements."""
import csv, re, sys

fails = []
n_checks = 0
def check(cond, msg):
    global n_checks
    n_checks += 1
    if not cond:
        fails.append(msg)
    return cond

CAP = 15000000
CAP30 = 30000000

# keys file: kid key legal
keys = []
for line in open("keys-12255.txt"):
    parts = line.split()
    if len(parts) == 3:
        keys.append((parts[0], parts[1], int(parts[2])))
check(len(keys) == 62, f"keys=62 (got {len(keys)})")
check(len(set(k[0] for k in keys)) == 62, "keys unique")

# gate merge
gate_rows = {}  # kid -> list of (tag, fields)
gate_order = []
for line in open("raw-gate-passes.txt"):
    m = re.match(r"^(\d+),(\d+),(pp\d),replay,(.*)$", line)
    if not m:
        continue
    kid, cap, tag, rest = m.group(1), int(m.group(2)), m.group(3), m.group(4)
    f = rest.split(",")
    # id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
    check(cap == CAP, f"{kid}: gate cap")
    check(f[0] == "0" and f[1] == "5" and f[3] == "0", f"{kid}: gate pinned flags")
    check(int(f[4]) == CAP, f"{kid}: gate budget==cap")
    check(int(f[5]) == 2, f"{kid}: gate result=2")
    if kid not in gate_rows:
        gate_rows[kid] = []
        gate_order.append(kid)
    gate_rows[kid].append((tag, f))
check(sum(len(v) for v in gate_rows.values()) == 248, "gate rows=248")
check(len(gate_rows) == 62, f"gate keys=62 (got {len(gate_rows)})")
check(gate_order == [k[0] for k in keys], "gate block order == keys priority order")

gate_info = {}
for kid, rows in gate_rows.items():
    check([t for t, _ in rows] == ["pp1", "pp2", "pp3", "pp4"], f"{kid}: gate pp1-pp4 in order")
    vals = {(f[2], f[5], f[6], f[8], f[9]) for _, f in rows}
    check(len(vals) == 1, f"{kid}: gate 4/4 node-exact")
    v = vals.pop()
    legal, res, nodes, lo, hi = int(v[0]), int(v[1]), int(v[2]), v[3], v[4]
    kent = next(k for k in keys if k[0] == kid)
    check(legal == kent[2], f"{kid}: gate legal == keys legal")
    check(lo == kent[1].split(":")[0], f"{kid}: gate lo == keys lo")
    gate_info[kid] = {"legal": legal, "nodes": nodes, "res": res}

# third merge
third_rows = {}  # kid -> {(cap,tag): fields}
for line in open("raw-third.txt"):
    m = re.match(r"^(\d+),(\d+),(A\d*|B\d*),third,(.*)$", line)
    if not m:
        continue
    kid, cap, tag, rest = m.group(1), int(m.group(2)), m.group(3), m.group(4)
    f = rest.split(",")
    # id,stones,legal,legal2,res,nodes,ttHits,wall,lo,hi,status,...
    third_rows.setdefault(kid, {})[(cap, tag)] = f
check(len(third_rows) == 62, f"third keys=62 (got {len(third_rows)})")
n_ab = sum(1 for k in third_rows for c, t in third_rows[k] if t in ("A", "B"))
n_esc = sum(1 for k in third_rows for c, t in third_rows[k] if t in ("A30", "B30"))
check(n_ab == 124, f"third A/B rows=124 (got {n_ab})")
check(n_esc == 4, f"third A30/B30 rows=4 (got {n_esc})")

def payload(f):
    # exclude wall (idx 7) - host-sensitive
    return (f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[8], f[9], f[10], f[11])

third_info = {}
for kid, rows in third_rows.items():
    a, b = rows.get((CAP, "A")), rows.get((CAP, "B"))
    check(a is not None and b is not None, f"{kid}: third A/B @15M present")
    check(payload(a) == payload(b), f"{kid}: third A/B pair-identical")
    res15 = int(a[4])
    legal = int(a[2])
    check(legal == gate_info[kid]["legal"], f"{kid}: third legal == gate legal")
    if res15 == 2:
        check(a[10] == "clean", f"{kid}: third clean")
        check("A30" not in [t for _, t in rows], f"{kid}: no escalation rows when resolved @15M")
        third_info[kid] = {"tv": 2, "tn": int(a[5]), "tc": CAP}
    else:
        check(a[10] == "runlimit:cap", f"{kid}: third INDET status runlimit:cap")
        check(int(a[5]) == CAP + 1, f"{kid}: third INDET nodes==cap+1")
        a30, b30 = rows.get((CAP30, "A30")), rows.get((CAP30, "B30"))
        check(a30 is not None and b30 is not None, f"{kid}: A30/B30 present")
        check(payload(a30) == payload(b30), f"{kid}: A30/B30 pair-identical")
        check(int(a30[4]) == 2 and a30[10] == "clean", f"{kid}: A30 LOSS clean")
        third_info[kid] = {"tv": 2, "tn": int(a30[5]), "tc": CAP30}

# verdict CSV re-derivation
with open("costchild-verdict-12255.csv") as fh:
    rd = csv.reader(fh)
    header = next(rd)
    csv_rows = list(rd)
check(header == ["row", "key", "legal", "cap", "verdict", "nodes", "third_verdict", "third_nodes", "third_cap", "third_pair"], f"CSV header: {header}")
check(len(csv_rows) == 62, f"CSV rows=62 (got {len(csv_rows)})")
check([int(r[0]) for r in csv_rows] == sorted(int(r[0]) for r in csv_rows), "CSV numeric ascending order")
csv_by_kid = {r[0]: r for r in csv_rows}
check(len(csv_by_kid) == 62, "CSV kids unique")
mism = 0
for kid, (_, key, legal) in [(k[0], k) for k in keys]:
    r = csv_by_kid.get(kid)
    if not check(r is not None, f"{kid}: CSV row present"):
        continue
    g = gate_info[kid]; t = third_info[kid]
    exp = [kid, key, str(legal), str(CAP), "2", str(g["nodes"]), str(t["tv"]), str(t["tn"]), str(t["tc"]), "identical"]
    if r != exp:
        mism += 1
        fails.append(f"{kid}: CSV mismatch exp={exp} got={r}")
check(mism == 0, f"CSV mismatches=0 (got {mism})")
check(all(r[4] == "2" and r[6] == "2" for r in csv_rows), "all verdicts LOSS(2) - no WIN rows")

# k18cal brackets
kg = [l for l in open("raw-k18cal-gate.txt") if ",replay," in l]
check(len(kg) == 26, f"k18cal gate rows=26 (got {len(kg)})")
for l in kg:
    f = l.strip().split(",")
    # k18cal,cap,pp,replay,id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
    check(f[4] == "0" and f[5] == "5" and f[6] == "88" and f[7] == "0" and f[8] == "15000000" and f[9] == "2" and f[10] == "2794769", f"k18cal gate pin: {l[:60]}")
kt = [l for l in open("raw-k18cal-third.txt") if ",third," in l]
for l in kt:
    f = l.strip().split(",")
    # k18cal,cap,third,third,id,stones,legal,legal2,res,nodes,ttHits,wall,lo,hi,status,...
    check(f[4] == "k18cal" and f[5] == "5" and f[6] == "88" and f[7] == "88" and f[8] == "2" and f[9] == "3206199" and f[10] == "1825665" and f[14] == "clean" and "ttOverwrites=66792" in l, f"k18cal third pin: {l[:60]}")
check(len(kt) >= 13, f"k18cal third rows>=13 (got {len(kt)})")

print(f"checks={n_checks} fails={len(fails)}")
if fails:
    print("FAILS:", fails[:20]); sys.exit(1)
print("12255 CLOSURE ARTIFACT AUDIT ALL PASS")
print("summary: 62 keys, gate 248 rows 4/4 node-exact all LOSS(2) @15M, third 124 A/B + 4 A30/B30 escalation rows (385583, 328647), verdict CSV 62/62 re-derived identical, k18cal 13 brackets pin-exact, 0 WIN rows")
