#!/usr/bin/env python3
"""xcheck_26781_closure.py -- independent third-party xcheck of the published
n11-26781 TERMINAL CLOSURE (full-LOSS 62/62, commit 2a7e4dee + corrigendum
903acbb8 + docs af03161a, 2136z lane 2026-12-28 22:19Z).

Scratch parser: NO kit scripts are imported or executed. Only the published
raw artifacts on main are re-parsed from scratch:
  keys-26781.txt, costchild-verdict-26781.csv, raw-gate-passes.txt,
  raw-third.txt, gate-810161.txt, third-810161.txt,
  raw-k18cal-gate.txt, raw-k18cal-third.txt.

Checks (X1..X9), all fail-closed:
  X1 keyset integrity: 62 keys, unique kids, CSV covers exactly the keyset,
     legal agrees between keys file and CSV.
  X2 gate structure: per kid exactly 4 fresh-cold pp passes @15M node-exact;
     15M INDET -> b1-b4 @30M node-exact; 30M INDET -> c1-c4 @60M node-exact
     (810161 only). No duplicate (kid,cap,tag) replay rows. Row count 264.
  X3 third structure: A/B pair at the resolving cap pair-identical on every
     field except tag and wall_s; third INDET at cap -> A30/B30 @30M
     pair-identical; 810161 ladder A/B+A30/B30 @30M INDET -> A60/B60 @60M
     INDET -> A100/B100 @100M result=2 pair-identical. Row count 134.
  X4 two-impl concordance: resolving gate result == resolving third result
     == 2 on all 62 keys.
  X5 LOSS-only invariant: verdict 2 on all 62 CSV rows; zero result=1
     replay/third rows anywhere in the merged raws.
  X6 CSV-raw consistency: CSV nodes == gate nodes at the resolving cap;
     third_nodes == third A nodes at the resolving third cap; third_cap
     matches the raw rows; third_pair == identical on all rows.
  X7 k18cal pins: every raw-k18cal-gate replay row node-exact 2,794,769
     result=2; every raw-k18cal-third row 3,206,199 / ttHits 1,825,665 /
     ttOverwrites 66,792 / clean.
  X8 810161 per-key file == merged rows: the replay/third field tuples in
     gate-810161.txt / third-810161.txt appear identically in the merged
     raws (merge is a pure concatenation).
  X9 escalation bookkeeping: exactly 2 keys with third A30/B30 escalation
     (537830, 789459) besides 810161; their A30/B30 pairs are
     pair-identical and result==gate result (accepted escalation records).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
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


# ---------- load ----------
keys = {}
key_order = []
for line in read_lines("keys.txt"):
    line = line.strip()
    if not line:
        continue
    kid, key, legal = line.split()
    keys[kid] = (key, int(legal))
    key_order.append(kid)

csv_rows = {}
with open(os.path.join(HERE, "verdict-csv.txt")) as f:
    for row in csv.DictReader(f):
        csv_rows[row["row"]] = row

gate_replay = {}   # (kid) -> list of dicts
for line in read_lines("raw-gate-passes.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "replay":
        kid, cap, tag = parts[0], int(parts[1]), parts[2]
        # fields: kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
        gate_replay.setdefault(kid, []).append({
            "cap": cap, "tag": tag, "stones": int(parts[5]), "legal": int(parts[6]),
            "is_or": int(parts[7]), "budget": int(parts[8]), "result": int(parts[9]),
            "nodes": int(parts[10]), "lo": parts[12], "hi": parts[13],
        })

third_rows = {}   # kid -> list
for line in read_lines("raw-third.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "third":
        kid, cap, tag = parts[0], int(parts[1]), parts[2]
        third_rows.setdefault(kid, []).append({
            "cap": cap, "tag": tag, "stones": int(parts[5]), "legal": int(parts[6]),
            "legal2": int(parts[7]), "result": int(parts[8]), "nodes": int(parts[9]),
            "tthits": int(parts[10]), "wall": parts[11], "lo": parts[12], "hi": parts[13],
            "status": parts[14], "quads": parts[15], "ttov": parts[16], "memo": parts[17],
        })

k_gate, k_third = [], []
for line in read_lines("raw-k18cal-gate.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "replay":
        k_gate.append(parts)
for line in read_lines("raw-k18cal-third.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "third":
        k_third.append(parts)

# ---------- X1 keyset ----------
check("X1.1 keys file has 62 keys", len(keys) == 62, str(len(keys)))
check("X1.2 unique kids", len(keys) == len(key_order))
check("X1.3 CSV covers exactly the keyset", set(csv_rows) == set(keys),
      "csv-only=%s keys-only=%s" % (set(csv_rows) - set(keys), set(keys) - set(csv_rows)))
legal_ok = all(int(csv_rows[k]["legal"]) == keys[k][1] for k in keys)
check("X1.4 legal agrees keys vs CSV", legal_ok)

# ---------- X2 gate structure ----------
GATE_TAGS15 = ["pp1", "pp2", "pp3", "pp4"]
GATE_TAGS30 = ["b1", "b2", "b3", "b4"]
GATE_TAGS60 = ["c1", "c2", "c3", "c4"]


def node_exact(rs):
    return len({(r["result"], r["nodes"]) for r in rs}) == 1


total_gate_rows = 0
gate_resolve = {}
for kid in key_order:
    rs = gate_replay.get(kid, [])
    total_gate_rows += len(rs)
    seen = [(r["cap"], r["tag"]) for r in rs]
    check("X2.%s no duplicate (cap,tag) for %s" % (kid, kid), len(seen) == len(set(seen)))
    r15 = [r for r in rs if r["cap"] == 15000000]
    check("X2.%s 4 pp passes @15M for %s" % (kid, kid),
          sorted(r["tag"] for r in r15) == GATE_TAGS15, str(sorted(r["tag"] for r in r15)))
    check("X2.%s 15M node-exact for %s" % (kid, kid), node_exact(r15))
    res15 = r15[0]["result"] if r15 else None
    if res15 == 0:
        r30 = [r for r in rs if r["cap"] == 30000000]
        check("X2.%s 4 b passes @30M for %s" % (kid, kid),
              sorted(r["tag"] for r in r30) == GATE_TAGS30)
        check("X2.%s 30M node-exact for %s" % (kid, kid), node_exact(r30))
        res30 = r30[0]["result"] if r30 else None
        if res30 == 0:
            r60 = [r for r in rs if r["cap"] == 60000000]
            check("X2.%s 4 c passes @60M for %s" % (kid, kid),
                  sorted(r["tag"] for r in r60) == GATE_TAGS60)
            check("X2.%s 60M node-exact for %s" % (kid, kid), node_exact(r60))
            gate_resolve[kid] = (60000000, r60[0]["result"], r60[0]["nodes"])
        else:
            gate_resolve[kid] = (30000000, res30, r30[0]["nodes"])
    else:
        gate_resolve[kid] = (15000000, res15, r15[0]["nodes"])
    # legal field on every gate row
    check("X2.%s gate legal==keyset for %s" % (kid, kid),
          all(r["legal"] == keys[kid][1] for r in rs))
check("X2.rowcount merged gate replay rows == 264", total_gate_rows == 264, str(total_gate_rows))

# ---------- X3 third structure ----------


def pair_identical(a, b):
    for f in ("cap", "stones", "legal", "legal2", "result", "nodes", "tthits",
              "lo", "hi", "status", "quads", "ttov", "memo"):
        if a[f] != b[f]:
            return False
    return True


total_third_rows = 0
third_resolve = {}
esc_keys = []
for kid in key_order:
    rs = third_rows.get(kid, [])
    total_third_rows += len(rs)
    gcap, gres, gnodes = gate_resolve[kid]
    # resolving cap for third: the gate resolving cap, except 810161 (third
    # ladder continues past the gate cap)
    if kid == "810161":
        a = [r for r in rs if r["tag"] == "A"][0]
        b = [r for r in rs if r["tag"] == "B"][0]
        check("X3.810161 A/B @30M pair-identical", pair_identical(a, b))
        check("X3.810161 A/B @30M INDET runlimit", a["result"] == 0 and a["status"] == "runlimit:cap")
        a30 = [r for r in rs if r["tag"] == "A30"][0]
        b30 = [r for r in rs if r["tag"] == "B30"][0]
        check("X3.810161 A30/B30 @30M pair-identical", pair_identical(a30, b30))
        check("X3.810161 A30/B30 INDET runlimit", a30["result"] == 0 and a30["status"] == "runlimit:cap")
        a60 = [r for r in rs if r["tag"] == "A60"][0]
        b60 = [r for r in rs if r["tag"] == "B60"][0]
        check("X3.810161 A60/B60 @60M pair-identical", pair_identical(a60, b60))
        check("X3.810161 A60/B60 INDET runlimit", a60["result"] == 0 and a60["status"] == "runlimit:cap")
        a100 = [r for r in rs if r["tag"] == "A100"][0]
        b100 = [r for r in rs if r["tag"] == "B100"][0]
        check("X3.810161 A100/B100 @100M pair-identical", pair_identical(a100, b100))
        check("X3.810161 A100 resolves LOSS(2) clean",
              a100["result"] == 2 and a100["status"] == "clean" and a100["nodes"] == 65071618)
        third_resolve[kid] = (100000000, 2, 65071618)
    else:
        cap_tags = {}
        for r in rs:
            cap_tags.setdefault(r["cap"], []).append(r["tag"])
        a = [r for r in rs if r["tag"] == "A"][0]
        b = [r for r in rs if r["tag"] == "B"][0]
        check("X3.%s A/B pair-identical" % kid, pair_identical(a, b))
        check("X3.%s A/B at gate resolving cap" % kid, a["cap"] == gcap,
              "cap=%d gcap=%d" % (a["cap"], gcap))
        if a["result"] == 0:
            check("X3.%s INDET is runlimit:cap" % kid, a["status"] == "runlimit:cap")
            a30 = [r for r in rs if r["tag"] == "A30"]
            b30 = [r for r in rs if r["tag"] == "B30"]
            check("X3.%s A30/B30 present" % kid, bool(a30) and bool(b30))
            check("X3.%s A30/B30 pair-identical" % kid, pair_identical(a30[0], b30[0]))
            check("X3.%s A30 result == gate result" % kid, a30[0]["result"] == gres)
            esc_keys.append(kid)
            third_resolve[kid] = (30000000, a30[0]["result"], a30[0]["nodes"])
        else:
            check("X3.%s resolving status clean" % kid, a["status"] == "clean")
            third_resolve[kid] = (a["cap"], a["result"], a["nodes"])
check("X3.rowcount merged third rows == 134", total_third_rows == 134, str(total_third_rows))

# ---------- X4 concordance ----------
for kid in key_order:
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X4.%s gate result == 2" % kid, gres == 2, "gres=%s" % gres)
    check("X4.%s third result == 2" % kid, tres == 2, "tres=%s" % tres)
check("X4.all concordant LOSS(2)",
      all(gate_resolve[k][1] == 2 and third_resolve[k][1] == 2 for k in key_order))

# ---------- X5 LOSS-only ----------
win_gate = [r for kid in gate_replay for r in gate_replay[kid] if r["result"] == 1]
win_third = [r for kid in third_rows for r in third_rows[kid] if r["result"] == 1]
check("X5.1 zero WIN(1) gate rows", not win_gate, str(len(win_gate)))
check("X5.2 zero WIN(1) third rows", not win_third, str(len(win_third)))
check("X5.3 all 62 CSV verdicts == 2",
      all(int(csv_rows[k]["verdict"]) == 2 for k in key_order))

# ---------- X6 CSV-raw consistency ----------
for kid in key_order:
    row = csv_rows[kid]
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X6.%s CSV nodes == gate nodes @resolving cap" % kid,
          int(row["nodes"]) == gnodes, "%s vs %s" % (row["nodes"], gnodes))
    check("X6.%s CSV verdict == gate result" % kid, int(row["verdict"]) == gres)
    check("X6.%s CSV third_verdict == third result" % kid, int(row["third_verdict"]) == tres)
    check("X6.%s CSV third_nodes == third A nodes" % kid, int(row["third_nodes"]) == tnodes)
    check("X6.%s CSV third_cap == resolving third cap" % kid, int(row["third_cap"]) == tcap,
          "%s vs %s" % (row["third_cap"], tcap))
    check("X6.%s CSV third_pair identical" % kid, row["third_pair"] == "identical")

# ---------- X7 k18cal pins ----------
for i, p in enumerate(k_gate):
    check("X7.gate row %d node-exact 2,794,769 result=2" % i,
          p[9] == "2" and p[10] == "2794769", ",".join(p[:12]))
for i, p in enumerate(k_third):
    check("X7.third row %d 3,206,199/1,825,665/66,792 clean" % i,
          p[8] == "2" and p[9] == "3206199" and p[10] == "1825665"
          and "ttOverwrites=66792" in p[16] and p[14] == "clean", ",".join(p[:15]))

# ---------- X8 810161 per-key file vs merged ----------
g810 = []
for line in read_lines("gate-810161.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "replay":
        g810.append(tuple(parts[0:3] + ["replay"] + parts[4:11] + parts[12:]))
m810 = []
for r in gate_replay.get("810161", []):
    m810.append(("810161", str(r["cap"]), r["tag"], "replay", "0", "5", str(r["legal"]),
                 str(r["is_or"]), str(r["budget"]), str(r["result"]), str(r["nodes"]), r["lo"], r["hi"]))
check("X8.1 gate-810161 replay tuples == merged (as sets)", set(g810) == set(m810),
      "per-key=%d merged=%d" % (len(g810), len(m810)))
t810 = []
for line in read_lines("third-810161.txt"):
    parts = line.split(",")
    if len(parts) >= 4 and parts[3] == "third":
        t810.append(tuple(parts[0:3] + ["third"] + parts[4:]))
mt810 = []
for r in third_rows.get("810161", []):
    mt810.append(("810161", str(r["cap"]), r["tag"], "third", "810161", str(r["stones"]),
                  str(r["legal"]), str(r["legal2"]), str(r["result"]), str(r["nodes"]),
                  str(r["tthits"]), r["wall"], r["lo"], r["hi"], r["status"], r["quads"],
                  r["ttov"], r["memo"]))
# compare ignoring wall_s (position 11 in the tuple)
t810_nowall = {t[:11] + t[12:] for t in t810}
mt810_nowall = {t[:11] + t[12:] for t in mt810}
check("X8.2 third-810161 tuples == merged ignoring wall_s", t810_nowall == mt810_nowall)

# ---------- X9 escalation bookkeeping ----------
check("X9.1 exactly 2 A30/B30 escalation keys besides 810161",
      sorted(esc_keys) == ["537830", "789459"], str(sorted(esc_keys)))
for kid in esc_keys:
    # accepted escalation records: third INDET at the 15M resolving cap ->
    # A30/B30 @30M pair-identical with result == gate result (checked in X3);
    # the gate itself stays at the 15M resolving cap for these keys.
    gcap, gres, gnodes = gate_resolve[kid]
    check("X9.%s escalation A30 result == gate result" % kid,
          third_resolve[kid][1] == gres)

# ---------- summary ----------
print("XCHECK 26781 CLOSURE -- independent scratch parser, kit scripts not used")
print("keys=%d csv=%d gate_kids=%d third_kids=%d" % (
    len(keys), len(csv_rows), len(gate_replay), len(third_rows)))
print("gate rows=%d (expect 264) third rows=%d (expect 134)" % (total_gate_rows, total_third_rows))
print("PASS=%d FAIL=%d" % (len(PASSES), len(FAILS)))
if FAILS:
    print("FAILED CHECKS:")
    for f in FAILS[:40]:
        print("  " + f)
    sys.exit(1)
print("ALL CHECKS PASSED")
