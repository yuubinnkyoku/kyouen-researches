#!/usr/bin/env python3
"""xcheck_34849_closure.py -- independent third-party xcheck of the published
n11-34849 BATTERY COMPLETE closure (full-LOSS 62/62, ck35 commit 5a159fcb,
0909z lane 2026-12-29 09:31Z; kit research/experiments/n11-34849-battery-0020z-20261228).

Scratch parser: NO kit scripts (merge_raw_34849.sh / build_verdict_34849.py /
audit_34849.py) are imported or executed. Only the published raw artifacts on
main are re-parsed from scratch:
  keys-34849.txt, costchild-verdict-34849.csv,
  per-key gate-{kid}.txt / third-{kid}.txt / legal-{kid}.txt / done-{kid}.txt
  (62 kids x 4), raw-k18cal-gate.txt, raw-k18cal-third.txt.

NOTE: unlike the 26781 closure, no merged raw-gate-passes.txt / raw-third.txt
was published on main for 34849. merge_raw_34849.sh concatenates the per-key
files in keys-34849.txt order, so this xcheck reconstructs the merge from the
per-key files (X11) and cross-checks the claimed row counts 252g/126t.

Checks (X1..X11), all fail-closed:
  X1 keyset integrity: 62 keys, unique kids, CSV covers exactly the keyset,
     legal and key string agree between keys file and CSV.
  X2 gate structure: per kid exactly 4 fresh-cold pp passes @15M node-exact;
     15M INDET -> b1-b4 @30M node-exact (894313 only). No duplicate
     (kid,cap,tag) rows. Row fields id=0, stones=5, legal==keyset, is_or=0,
     budget==cap, lo/hi==key on every row. Total 252 rows.
  X3 third structure: A/B pair at the gate resolving cap pair-identical on
     every field except wall_s; third INDET at cap -> A30/B30 @30M
     pair-identical (117154 only). Resolving third status clean. Total 126.
  X4 two-impl concordance: resolving gate result == resolving third result
     == 2 on all 62 keys.
  X5 LOSS-only invariant: verdict 2 on all 62 CSV rows; zero result=1
     replay/third rows anywhere in the per-key raws.
  X6 CSV-raw consistency: CSV cap == done capres == gate resolving cap;
     verdict/nodes == gate resolving pass; third_verdict/third_nodes/
     third_cap == third resolving rows; third_pair identical on all rows.
  X7 k18cal pins: every raw-k18cal-gate replay row node-exact 2,794,769
     result=2; every raw-k18cal-third row 3,206,199 / ttHits 1,825,665 /
     ttOverwrites=66792 / clean.
  X8 done markers: 62 present; capres == gate resolving cap; res15 == the
     15M pp result (2 standard, 0 for the 894313 gate battery).
  X9 legal probes: 62 present; probe legal count == keyset legal; probe
     lo/hi == key.
  X10 escalation bookkeeping: exactly 1 gate-battery key (894313, b1-b4 @30M
     result 2, concordant with its third A/B @30M) and exactly 1
     third-escalation key (117154, A30/B30 @30M result 2 == gate result).
  X11 merge reconstruction: concatenating per-key files in keys order
     yields 252 gate rows / 126 third rows (the closure message claim).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
FAILS = []
PASSES = []


def check(name, cond, detail=""):
    if cond:
        PASSES.append(name)
    else:
        FAILS.append(name + (" :: " + detail if detail else ""))


def read_lines(fname):
    with open(os.path.join(HERE, fname)) as f:
        return f.read().splitlines()


def parse_gate(kid):
    """replay rows of gate-{kid}.txt -> list of dicts"""
    rows = []
    for line in read_lines(os.path.join("raw", "gate-%s.txt" % kid)):
        p = line.split(",")
        if len(p) >= 14 and p[3] == "replay":
            rows.append({
                "cap": int(p[1]), "tag": p[2], "id": int(p[4]), "stones": int(p[5]),
                "legal": int(p[6]), "is_or": int(p[7]), "budget": int(p[8]),
                "result": int(p[9]), "nodes": int(p[10]), "wall": p[11],
                "lo": p[12], "hi": p[13],
            })
    return rows


def parse_third(kid):
    rows = []
    for line in read_lines(os.path.join("raw", "third-%s.txt" % kid)):
        p = line.split(",")
        if len(p) >= 18 and p[3] == "third":
            rows.append({
                "cap": int(p[1]), "tag": p[2], "stones": int(p[5]),
                "legal": int(p[6]), "legal2": int(p[7]), "result": int(p[8]),
                "nodes": int(p[9]), "tthits": int(p[10]), "wall": p[11],
                "lo": p[12], "hi": p[13], "status": p[14], "quads": p[15],
                "ttov": p[16], "memo": p[17],
            })
    return rows


# ---------- load ----------
keys = {}
key_order = []
for line in read_lines("keys-34849.txt"):
    line = line.strip()
    if not line:
        continue
    kid, key, legal = line.split()
    keys[kid] = (key, int(legal))
    key_order.append(kid)

csv_rows = {}
with open(os.path.join(HERE, "costchild-verdict-34849.csv")) as f:
    for row in csv.DictReader(f):
        csv_rows[row["row"]] = row

gate = {kid: parse_gate(kid) for kid in key_order}
third = {kid: parse_third(kid) for kid in key_order}

k_gate = []
for line in read_lines(os.path.join("raw", "raw-k18cal-gate.txt")):
    p = line.split(",")
    if len(p) >= 14 and p[3] == "replay":
        k_gate.append(p)
k_third = []
for line in read_lines(os.path.join("raw", "raw-k18cal-third.txt")):
    p = line.split(",")
    if len(p) >= 18 and p[3] == "third":
        k_third.append(p)

# ---------- X1 keyset ----------
check("X1.1 keys file has 62 keys", len(keys) == 62, str(len(keys)))
check("X1.2 unique kids", len(keys) == len(key_order))
check("X1.3 CSV covers exactly the keyset", set(csv_rows) == set(keys),
      "csv-only=%s keys-only=%s" % (set(csv_rows) - set(keys), set(keys) - set(csv_rows)))
check("X1.4 legal agrees keys vs CSV",
      all(int(csv_rows[k]["legal"]) == keys[k][1] for k in keys))
check("X1.5 key string agrees keys vs CSV",
      all(csv_rows[k]["key"] == keys[k][0] for k in keys))

# ---------- X2 gate structure ----------
GATE_TAGS15 = ["pp1", "pp2", "pp3", "pp4"]
GATE_TAGS30 = ["b1", "b2", "b3", "b4"]


def node_exact(rs):
    return len({(r["result"], r["nodes"]) for r in rs}) == 1


total_gate_rows = 0
gate_resolve = {}
gate_battery_keys = []
for kid in key_order:
    rs = gate[kid]
    total_gate_rows += len(rs)
    seen = [(r["cap"], r["tag"]) for r in rs]
    check("X2.%s no duplicate (cap,tag)" % kid, len(seen) == len(set(seen)))
    for r in rs:
        check("X2.%s row fields id/stones/is_or" % kid,
              r["id"] == 0 and r["stones"] == 5 and r["is_or"] == 0)
        check("X2.%s row legal==keyset" % kid, r["legal"] == keys[kid][1])
        check("X2.%s row budget==cap" % kid, r["budget"] == r["cap"])
        check("X2.%s row lo/hi==key" % kid,
              r["lo"] == keys[kid][0].split(":")[0] and r["hi"] == keys[kid][0].split(":")[1])
    r15 = [r for r in rs if r["cap"] == 15000000]
    check("X2.%s 4 pp passes @15M" % kid,
          sorted(r["tag"] for r in r15) == GATE_TAGS15,
          str(sorted(r["tag"] for r in r15)))
    check("X2.%s 15M node-exact" % kid, node_exact(r15))
    res15 = r15[0]["result"] if r15 else None
    if res15 == 0:
        r30 = [r for r in rs if r["cap"] == 30000000]
        check("X2.%s 4 b passes @30M" % kid,
              sorted(r["tag"] for r in r30) == GATE_TAGS30)
        check("X2.%s 30M node-exact" % kid, node_exact(r30))
        gate_resolve[kid] = (30000000, r30[0]["result"], r30[0]["nodes"])
        gate_battery_keys.append(kid)
    else:
        gate_resolve[kid] = (15000000, res15, r15[0]["nodes"])
check("X2.rowcount per-key gate replay rows == 252", total_gate_rows == 252,
      str(total_gate_rows))

# ---------- X3 third structure ----------


def pair_identical(a, b):
    for f in ("cap", "stones", "legal", "legal2", "result", "nodes", "tthits",
              "lo", "hi", "status", "quads", "ttov", "memo"):
        if a[f] != b[f]:
            return False
    return True


total_third_rows = 0
third_resolve = {}
third_esc_keys = []
for kid in key_order:
    rs = third[kid]
    total_third_rows += len(rs)
    gcap, gres, gnodes = gate_resolve[kid]
    seen = [(r["cap"], r["tag"]) for r in rs]
    check("X3.%s no duplicate (cap,tag)" % kid, len(seen) == len(set(seen)))
    for r in rs:
        check("X3.%s row lo/hi==key" % kid,
              r["lo"] == keys[kid][0].split(":")[0] and r["hi"] == keys[kid][0].split(":")[1])
        check("X3.%s row legal==keyset" % kid, r["legal"] == keys[kid][1])
        check("X3.%s row legal2==legal" % kid, r["legal2"] == r["legal"])
    a = [r for r in rs if r["tag"] == "A"]
    b = [r for r in rs if r["tag"] == "B"]
    check("X3.%s A/B present" % kid, len(a) == 1 and len(b) == 1)
    if not (a and b):
        continue
    check("X3.%s A/B pair-identical" % kid, pair_identical(a[0], b[0]))
    check("X3.%s A/B at gate resolving cap" % kid, a[0]["cap"] == gcap,
          "cap=%d gcap=%d" % (a[0]["cap"], gcap))
    if a[0]["result"] == 0:
        check("X3.%s INDET is runlimit:cap" % kid, a[0]["status"] == "runlimit:cap")
        a30 = [r for r in rs if r["tag"] == "A30"]
        b30 = [r for r in rs if r["tag"] == "B30"]
        check("X3.%s A30/B30 present" % kid, len(a30) == 1 and len(b30) == 1)
        if a30 and b30:
            check("X3.%s A30/B30 pair-identical" % kid, pair_identical(a30[0], b30[0]))
            check("X3.%s A30 @30M" % kid, a30[0]["cap"] == 30000000)
            check("X3.%s A30 result == gate result" % kid, a30[0]["result"] == gres)
            check("X3.%s A30 status clean" % kid, a30[0]["status"] == "clean")
            third_resolve[kid] = (30000000, a30[0]["result"], a30[0]["nodes"])
        third_esc_keys.append(kid)
    else:
        check("X3.%s resolving status clean" % kid, a[0]["status"] == "clean")
        third_resolve[kid] = (a[0]["cap"], a[0]["result"], a[0]["nodes"])
check("X3.rowcount per-key third rows == 126", total_third_rows == 126,
      str(total_third_rows))

# ---------- X4 concordance ----------
for kid in key_order:
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X4.%s gate result == 2" % kid, gres == 2, "gres=%s" % gres)
    check("X4.%s third result == 2" % kid, tres == 2, "tres=%s" % tres)
check("X4.all concordant LOSS(2)",
      all(gate_resolve[k][1] == 2 and third_resolve[k][1] == 2 for k in key_order))

# ---------- X5 LOSS-only ----------
win_gate = [r for kid in gate for r in gate[kid] if r["result"] == 1]
win_third = [r for kid in third for r in third[kid] if r["result"] == 1]
check("X5.1 zero WIN(1) gate rows", not win_gate, str(len(win_gate)))
check("X5.2 zero WIN(1) third rows", not win_third, str(len(win_third)))
check("X5.3 all 62 CSV verdicts == 2",
      all(int(csv_rows[k]["verdict"]) == 2 for k in key_order))
check("X5.4 all 62 CSV third_verdicts == 2",
      all(int(csv_rows[k]["third_verdict"]) == 2 for k in key_order))

# ---------- X6 CSV-raw consistency ----------
for kid in key_order:
    row = csv_rows[kid]
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X6.%s CSV cap == gate resolving cap" % kid, int(row["cap"]) == gcap,
          "%s vs %s" % (row["cap"], gcap))
    check("X6.%s CSV verdict == gate result" % kid, int(row["verdict"]) == gres)
    check("X6.%s CSV nodes == gate nodes @resolving cap" % kid,
          int(row["nodes"]) == gnodes, "%s vs %s" % (row["nodes"], gnodes))
    check("X6.%s CSV third_verdict == third result" % kid,
          int(row["third_verdict"]) == tres)
    check("X6.%s CSV third_nodes == third A nodes" % kid,
          int(row["third_nodes"]) == tnodes)
    check("X6.%s CSV third_cap == resolving third cap" % kid,
          int(row["third_cap"]) == tcap, "%s vs %s" % (row["third_cap"], tcap))
    check("X6.%s CSV third_pair identical" % kid, row["third_pair"] == "identical")

# ---------- X7 k18cal pins ----------
for i, p in enumerate(k_gate):
    check("X7.gate row %d node-exact 2,794,769 result=2" % i,
          p[9] == "2" and p[10] == "2794769", ",".join(p[:12]))
check("X7.gate rowcount == 30", len(k_gate) == 30, str(len(k_gate)))
for i, p in enumerate(k_third):
    check("X7.third row %d 3,206,199/1,825,665/66,792 clean" % i,
          p[8] == "2" and p[9] == "3206199" and p[10] == "1825665"
          and p[14] == "clean" and "ttOverwrites=66792" in p[16], ",".join(p[:15]))
check("X7.third rowcount == 15", len(k_third) == 15, str(len(k_third)))

# ---------- X8 done markers ----------
for kid in key_order:
    dm = read_lines(os.path.join("raw", "done-%s.txt" % kid))
    check("X8.%s done marker present" % kid, len(dm) == 1)
    if not dm:
        continue
    m = dm[0]
    check("X8.%s done marker prefix" % kid, m.startswith("KEY_DONE %s " % kid))
    gcap, gres, gnodes = gate_resolve[kid]
    capres = None
    res15 = None
    for tok in m.split():
        if tok.startswith("capres="):
            capres = int(tok[7:])
        if tok.startswith("res15="):
            res15 = int(tok[6:])
    check("X8.%s capres == gate resolving cap" % kid, capres == gcap,
          "capres=%s gcap=%s" % (capres, gcap))
    r15 = [r for r in gate[kid] if r["cap"] == 15000000]
    check("X8.%s res15 == 15M pp result" % kid,
          res15 == (r15[0]["result"] if r15 else None))

# ---------- X9 legal probes ----------
for kid in key_order:
    lp = read_lines(os.path.join("raw", "legal-%s.txt" % kid))
    check("X9.%s legal probe present" % kid, len(lp) >= 1)
    if not lp:
        continue
    p = lp[0].split(",")
    check("X9.%s probe legal == keyset legal" % kid,
          len(p) > 4 and int(p[4]) == keys[kid][1], lp[0])
    check("X9.%s probe lo/hi == key" % kid,
          len(p) > 10 and p[9] == keys[kid][0].split(":")[0]
          and p[10] == keys[kid][0].split(":")[1], lp[0])

# ---------- X10 escalation bookkeeping ----------
check("X10.1 exactly 1 gate-battery key (894313)",
      sorted(gate_battery_keys) == ["894313"], str(sorted(gate_battery_keys)))
for kid in gate_battery_keys:
    gcap, gres, gnodes = gate_resolve[kid]
    check("X10.%s gate battery resolves LOSS(2)" % kid, gres == 2 and gcap == 30000000)
    tcap, tres, tnodes = third_resolve[kid]
    check("X10.%s battery third at 30M concordant" % kid,
          tcap == 30000000 and tres == gres)
check("X10.2 exactly 1 third-escalation key (117154)",
      sorted(third_esc_keys) == ["117154"], str(sorted(third_esc_keys)))
for kid in third_esc_keys:
    gcap, gres, gnodes = gate_resolve[kid]
    check("X10.%s escalation gate stays at 15M" % kid, gcap == 15000000)
    tcap, tres, tnodes = third_resolve[kid]
    check("X10.%s escalation A30 result == gate result" % kid, tres == gres)

# ---------- X11 merge reconstruction ----------
merged_gate = 0
merged_third = 0
for kid in key_order:
    for line in read_lines(os.path.join("raw", "gate-%s.txt" % kid)):
        p = line.split(",")
        if len(p) >= 14 and p[3] == "replay":
            merged_gate += 1
    for line in read_lines(os.path.join("raw", "third-%s.txt" % kid)):
        p = line.split(",")
        if len(p) >= 18 and p[3] == "third":
            merged_third += 1
check("X11.1 merged gate rows == 252 (closure claim)", merged_gate == 252,
      str(merged_gate))
check("X11.2 merged third rows == 126 (closure claim)", merged_third == 126,
      str(merged_third))
check("X11.3 CSV rowcount == 62", len(csv_rows) == 62, str(len(csv_rows)))

# ---------- summary ----------
print("XCHECK 34849 CLOSURE -- independent scratch parser, kit scripts not used")
print("keys=%d csv=%d gate_kids=%d third_kids=%d" % (
    len(keys), len(csv_rows), len(gate), len(third)))
print("gate rows=%d (expect 252) third rows=%d (expect 126)" % (
    total_gate_rows, total_third_rows))
print("gate-battery keys=%s third-escalation keys=%s" % (
    sorted(gate_battery_keys), sorted(third_esc_keys)))
print("PASS=%d FAIL=%d" % (len(PASSES), len(FAILS)))
if FAILS:
    print("FAILED CHECKS:")
    for f in FAILS[:40]:
        print("  " + f)
    sys.exit(1)
print("ALL CHECKS PASSED")
