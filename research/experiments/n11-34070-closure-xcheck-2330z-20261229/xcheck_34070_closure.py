#!/usr/bin/env python3
"""xcheck_34070_closure.py -- independent third-party xcheck of the published
n11-34070 STOP_AT_WIN TERMINAL closure (32/62 = 30 LOSS(2) + 2 WIN(1)
dual-service concordance 885619/562666, closure commit 9c25e412,
2100z lane 2026-12-29 22:52Z; kit research/experiments/n11-34070-battery-1345z-20261227).

Scratch parser: NO kit scripts (merge_raw_34070.sh / build_verdict_34070.py /
audit_34070.py / measure_one_34070.sh) are imported or executed. Only the
published raw artifacts on main are re-parsed from scratch:
  keys-34070.txt, costchild-verdict-34070.csv,
  per-key gate-{kid}.txt / third-{kid}.txt / legal-{kid}.txt / done-{kid}.txt,
  raw-gate-passes.txt, raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt,
  stop-first-win.txt, audit-end-2100z.log, k18cal-end-2100z.log,
  supp60-885619-2100z-r2.log, supp60-562666-2100z-r2.log.

Checks (X1..X13), all fail-closed:
  X1 keyset integrity: 62 keys, unique kids; CSV rows are exactly the done
     subset; legal and key strings agree between keys file and CSV.
  X2 done markers: exactly 32; format KEY_DONE {kid} capres= res15=;
     capres/res15 consistent with the gate raws.
  X3 gate structure: per done kid 4 fresh-cold pp passes @15M node-exact;
     res15==0 -> b1-b4 @30M node-exact; b INDET budget-exact or b WIN ->
     c1-c4 @60M node-exact (947460, 956122, 885619, 562666). Row fields
     id=0, stones=5, legal==keyset, is_or=0, budget==cap, lo/hi==key.
  X4 third structure: A/B pair-identical (all fields except wall); INDET
     runlimit:cap -> A30/B30; still INDET -> A60/B60 @60M pair-identical
     clean. Resolving third status clean. 956067 resolves at A30/B30 @30M.
  X5 two-impl (dual-service) concordance: resolving gate result == resolving
     third result on all 32 keys. WIN keys 885619/562666: gate b1-b4 @30M
     AND c1-c4 @60M both result=1 node-exact (25,239,085 / 25,183,684);
     third A60/B60 @60M result=1 clean pair-identical (32,269,379 /
     30,566,870). The @30M third rows (A/B, A30/B30) are pair-identical
     INDET runlimit:cap and are NOT verdicts.
  X6 verdict composition: exactly 30 CSV rows verdict=2 and exactly 2 rows
     verdict=1, and the WIN rows are exactly {885619, 562666}; zero
     result=1 rows anywhere else in the per-key raws.
  X7 CSV-raw consistency: CSV cap == done capres; verdict/nodes == the
     resolving gate pass (highest-cap resolving pass); third_verdict /
     third_nodes / third_cap == the resolving third rows; third_pair
     identical on all 32 rows.
  X8 k18cal pins: every raw-k18cal-gate replay row node-exact 2,794,769
     result=2; every raw-k18cal-third row 3,206,199 / ttHits 1,825,665 /
     ttOverwrites 66,792 / clean; k18cal-end log carries K18CAL_END and
     forbidden quadruples 95670.
  X9 legal probes: 32 present; probe legal == keyset legal; lo/hi == key.
  X10 STOP_AT_WIN semantics: stop-first-win.txt lists exactly the 2 WIN
     keys; done set == 32; audit REMAINING list == keyset minus done (30);
     no done markers exist for remaining keys.
  X11 audit-end consistency: PASS=30 FAIL=2; FAIL lines exactly the 2 WIN
     keys with the 3 designed flags; every PASS line capres/res15/result/
     nodes == the last gate pass at capres.
  X12 merge reconstruction: raw-gate-passes.txt == concatenation of the
     per-key gate files in keys order (160 replay rows); raw-third.txt ==
     concatenation of the per-key third files (82 third rows).
  X13 supp60 logs: both supp60-*-2100z-r2.log show GATE60 c1-c4 done and
     THIRD60 A60/B60 done for the named key.
"""
import csv
import os
import re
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


def raw_lines(fname):
    with open(os.path.join(RAW, fname)) as f:
        return f.read().splitlines()


def parse_gate(kid):
    rows = []
    for line in raw_lines("gate-%s.txt" % kid):
        p = line.split(",")
        if len(p) >= 14 and p[3] == "replay":
            rows.append({
                "cap": int(p[1]), "tag": p[2], "id": int(p[4]),
                "stones": int(p[5]), "legal": int(p[6]), "is_or": int(p[7]),
                "budget": int(p[8]), "result": int(p[9]), "nodes": int(p[10]),
                "wall": p[11], "lo": p[12], "hi": p[13],
            })
    return rows


def parse_third(kid):
    rows = []
    for line in raw_lines("third-%s.txt" % kid):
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


def node_exact(rs):
    return len({(r["result"], r["nodes"]) for r in rs}) == 1


def pair_identical(a, b):
    for f in ("cap", "stones", "legal", "legal2", "result", "nodes", "tthits",
              "lo", "hi", "status", "quads", "ttov", "memo"):
        if a[f] != b[f]:
            return False
    return True


# ---------- load ----------
keys = {}
key_order = []
for line in read_lines("keys-34070.txt"):
    line = line.strip()
    if not line:
        continue
    kid, key, legal = line.split()
    keys[kid] = (key, int(legal))
    key_order.append(kid)

csv_rows = {}
with open(os.path.join(HERE, "costchild-verdict-34070.csv")) as f:
    for row in csv.DictReader(f):
        csv_rows[row["row"]] = row
done_kids = list(csv_rows.keys())

gate = {kid: parse_gate(kid) for kid in done_kids}
third = {kid: parse_third(kid) for kid in done_kids}

# ---------- X1 keyset ----------
check("X1.1 keys file has 62 keys", len(keys) == 62, str(len(keys)))
check("X1.2 unique kids", len(keys) == len(key_order))
check("X1.3 CSV rows are a subset of the keyset", set(csv_rows) <= set(keys),
      "csv-only=%s" % (set(csv_rows) - set(keys)))
check("X1.4 CSV has 32 rows", len(csv_rows) == 32, str(len(csv_rows)))
check("X1.5 legal agrees keys vs CSV",
      all(int(csv_rows[k]["legal"]) == keys[k][1] for k in csv_rows))
check("X1.6 key string agrees keys vs CSV",
      all(csv_rows[k]["key"] == keys[k][0] for k in csv_rows))

# ---------- X2 done markers ----------
for kid in done_kids:
    dm = raw_lines("done-%s.txt" % kid)
    check("X2.%s done marker present" % kid, len(dm) == 1)
    if not dm:
        continue
    m = dm[0]
    mo = re.match(r"^KEY_DONE (\S+) capres=(\d+) res15=(\d+) ", m)
    check("X2.%s marker format" % kid, mo is not None and mo.group(1) == kid, m)

# ---------- X3 gate structure ----------
GATE_TAGS = {"15M": ["pp1", "pp2", "pp3", "pp4"],
             "30M": ["b1", "b2", "b3", "b4"],
             "60M": ["c1", "c2", "c3", "c4"]}
total_gate_rows = 0
gate_resolve = {}
for kid in done_kids:
    rs = gate[kid]
    total_gate_rows += len(rs)
    seen = [(r["cap"], r["tag"]) for r in rs]
    check("X3.%s no duplicate (cap,tag)" % kid, len(seen) == len(set(seen)))
    for r in rs:
        check("X3.%s row fields id/stones/is_or" % kid,
              r["id"] == 0 and r["stones"] == 5 and r["is_or"] == 0)
        check("X3.%s row legal==keyset" % kid, r["legal"] == keys[kid][1])
        check("X3.%s row budget==cap" % kid, r["budget"] == r["cap"])
        check("X3.%s row lo/hi==key" % kid,
              r["lo"] == keys[kid][0].split(":")[0]
              and r["hi"] == keys[kid][0].split(":")[1])
    r15 = [r for r in rs if r["cap"] == 15000000]
    check("X3.%s 4 pp passes @15M" % kid,
          sorted(r["tag"] for r in r15) == GATE_TAGS["15M"],
          str(sorted(r["tag"] for r in r15)))
    check("X3.%s 15M node-exact" % kid, node_exact(r15))
    res15 = r15[0]["result"] if r15 else None
    if res15 != 0:
        check("X3.%s standard resolve result!=0" % kid, res15 in (1, 2))
        gate_resolve[kid] = (15000000, res15, r15[0]["nodes"])
        continue
    r30 = [r for r in rs if r["cap"] == 30000000]
    check("X3.%s 4 b passes @30M" % kid,
          sorted(r["tag"] for r in r30) == GATE_TAGS["30M"],
          str(sorted(r["tag"] for r in r30)))
    check("X3.%s 30M node-exact" % kid, node_exact(r30))
    res30 = r30[0]["result"] if r30 else None
    if res30 != 0:
        gate_resolve[kid] = (30000000, res30, r30[0]["nodes"])
        continue
    r60 = [r for r in rs if r["cap"] == 60000000]
    check("X3.%s 4 c passes @60M" % kid,
          sorted(r["tag"] for r in r60) == GATE_TAGS["60M"],
          str(sorted(r["tag"] for r in r60)))
    check("X3.%s 60M node-exact" % kid, node_exact(r60))
    res60 = r60[0]["result"] if r60 else None
    check("X3.%s 60M resolves" % kid, res60 in (1, 2), str(res60))
    gate_resolve[kid] = (60000000, res60, r60[0]["nodes"])
check("X3.rowcount per-key gate replay rows == 160", total_gate_rows == 160,
      str(total_gate_rows))

# ---------- X4 third structure ----------
total_third_rows = 0
third_resolve = {}
for kid in done_kids:
    rs = third[kid]
    total_third_rows += len(rs)
    for r in rs:
        check("X4.%s row lo/hi==key" % kid,
              r["lo"] == keys[kid][0].split(":")[0]
              and r["hi"] == keys[kid][0].split(":")[1])
        check("X4.%s row legal==keyset" % kid, r["legal"] == keys[kid][1])
        check("X4.%s row legal2==legal" % kid, r["legal2"] == r["legal"])
        check("X4.%s row quads==95670" % kid, r["quads"] == "quads=95670")
    seen = [(r["cap"], r["tag"]) for r in rs]
    check("X4.%s no duplicate (cap,tag)" % kid, len(seen) == len(set(seen)))
    a = [r for r in rs if r["tag"] == "A"]
    b = [r for r in rs if r["tag"] == "B"]
    check("X4.%s A/B present" % kid, len(a) == 1 and len(b) == 1)
    if not (a and b):
        continue
    check("X4.%s A/B pair-identical" % kid, pair_identical(a[0], b[0]))
    cur = a[0]
    if cur["result"] == 0:
        check("X4.%s INDET is runlimit:cap" % kid, cur["status"] == "runlimit:cap")
        a30 = [r for r in rs if r["tag"] == "A30"]
        b30 = [r for r in rs if r["tag"] == "B30"]
        check("X4.%s A30/B30 present" % kid, len(a30) == 1 and len(b30) == 1)
        if not (a30 and b30):
            continue
        check("X4.%s A30/B30 pair-identical" % kid, pair_identical(a30[0], b30[0]))
        cur = a30[0]
        if cur["result"] == 0:
            check("X4.%s A30 INDET is runlimit:cap" % kid,
                  cur["status"] == "runlimit:cap")
            a60 = [r for r in rs if r["tag"] == "A60"]
            b60 = [r for r in rs if r["tag"] == "B60"]
            check("X4.%s A60/B60 present" % kid, len(a60) == 1 and len(b60) == 1)
            if not (a60 and b60):
                continue
            check("X4.%s A60/B60 pair-identical" % kid,
                  pair_identical(a60[0], b60[0]))
            check("X4.%s A60 @60M" % kid, a60[0]["cap"] == 60000000)
            cur = a60[0]
    check("X4.%s resolving status clean" % kid, cur["status"] == "clean")
    check("X4.%s resolving result in {1,2}" % kid, cur["result"] in (1, 2))
    third_resolve[kid] = (cur["cap"], cur["result"], cur["nodes"])
check("X4.rowcount per-key third rows == 82", total_third_rows == 82,
      str(total_third_rows))

# ---------- X5 dual-service concordance ----------
WIN_KEYS = ["885619", "562666"]
WIN_GATE_NODES = {"885619": 25239085, "562666": 25183684}
WIN_THIRD_NODES = {"885619": 32269379, "562666": 30566870}
for kid in done_kids:
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X5.%s gate result == third result" % kid, gres == tres,
          "gres=%s tres=%s" % (gres, tres))
for kid in WIN_KEYS:
    rs = gate[kid]
    b30 = [r for r in rs if r["cap"] == 30000000]
    c60 = [r for r in rs if r["cap"] == 60000000]
    check("X5.%s gate b1-b4 @30M result=1 node-exact %d" % (kid, WIN_GATE_NODES[kid]),
          len(b30) == 4 and node_exact(b30) and b30[0]["result"] == 1
          and b30[0]["nodes"] == WIN_GATE_NODES[kid],
          str([(r["result"], r["nodes"]) for r in b30]))
    check("X5.%s gate c1-c4 @60M result=1 node-exact %d" % (kid, WIN_GATE_NODES[kid]),
          len(c60) == 4 and node_exact(c60) and c60[0]["result"] == 1
          and c60[0]["nodes"] == WIN_GATE_NODES[kid],
          str([(r["result"], r["nodes"]) for r in c60]))
    ts = third[kid]
    ind = [r for r in ts if r["tag"] in ("A", "B", "A30", "B30")]
    check("X5.%s @30M third rows all INDET runlimit:cap" % kid,
          all(r["result"] == 0 and r["status"] == "runlimit:cap" for r in ind),
          str([(r["tag"], r["result"], r["status"]) for r in ind]))
    a60 = [r for r in ts if r["tag"] == "A60"]
    b60 = [r for r in ts if r["tag"] == "B60"]
    check("X5.%s third A60/B60 result=1 clean node-exact %d" % (kid, WIN_THIRD_NODES[kid]),
          len(a60) == 1 and len(b60) == 1 and pair_identical(a60[0], b60[0])
          and a60[0]["result"] == 1 and a60[0]["status"] == "clean"
          and a60[0]["nodes"] == WIN_THIRD_NODES[kid]
          and a60[0]["cap"] == 60000000,
          str([(r["tag"], r["result"], r["nodes"], r["status"]) for r in a60 + b60]))
    check("X5.%s gate nodes @30M == @60M (cap-independence)" % kid,
          b30[0]["nodes"] == c60[0]["nodes"])

# ---------- X6 verdict composition ----------
win_rows = [k for k in csv_rows if int(csv_rows[k]["verdict"]) == 1]
loss_rows = [k for k in csv_rows if int(csv_rows[k]["verdict"]) == 2]
check("X6.1 exactly 2 WIN CSV rows == {885619, 562666}",
      sorted(win_rows) == sorted(WIN_KEYS), str(sorted(win_rows)))
check("X6.2 exactly 30 LOSS CSV rows", len(loss_rows) == 30, str(len(loss_rows)))
check("X6.3 all third_verdicts match verdicts",
      all(int(csv_rows[k]["third_verdict"]) == int(csv_rows[k]["verdict"])
          for k in csv_rows))
win_gate_rows = [(kid, r["tag"]) for kid in done_kids for r in gate[kid]
                 if r["result"] == 1]
win_third_rows = [(kid, r["tag"]) for kid in done_kids for r in third[kid]
                  if r["result"] == 1]
exp_gate = sorted([(k, t) for k in WIN_KEYS
                   for t in ["b1", "b2", "b3", "b4", "c1", "c2", "c3", "c4"]])
exp_third = sorted([(k, t) for k in WIN_KEYS for t in ["A60", "B60"]])
check("X6.4 WIN(1) gate rows exactly the 16 WIN-key battery rows",
      sorted(win_gate_rows) == exp_gate, str(sorted(win_gate_rows)))
check("X6.5 WIN(1) third rows exactly the 4 WIN-key A60/B60 rows",
      sorted(win_third_rows) == exp_third, str(sorted(win_third_rows)))

# ---------- X7 CSV-raw consistency ----------
for kid in done_kids:
    row = csv_rows[kid]
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    dm = raw_lines("done-%s.txt" % kid)[0]
    capres = int(re.search(r"capres=(\d+)", dm).group(1))
    res15 = int(re.search(r"res15=(\d+)", dm).group(1))
    check("X7.%s CSV cap == done capres" % kid, int(row["cap"]) == capres,
          "%s vs %s" % (row["cap"], capres))
    check("X7.%s CSV verdict == resolving gate result" % kid,
          int(row["verdict"]) == gres)
    check("X7.%s CSV nodes == resolving gate nodes" % kid,
          int(row["nodes"]) == gnodes, "%s vs %s" % (row["nodes"], gnodes))
    check("X7.%s CSV third_verdict == resolving third result" % kid,
          int(row["third_verdict"]) == tres)
    check("X7.%s CSV third_nodes == resolving third nodes" % kid,
          int(row["third_nodes"]) == tnodes,
          "%s vs %s" % (row["third_nodes"], tnodes))
    check("X7.%s CSV third_cap == resolving third cap" % kid,
          int(row["third_cap"]) == tcap, "%s vs %s" % (row["third_cap"], tcap))
    check("X7.%s CSV third_pair identical" % kid, row["third_pair"] == "identical")
    check("X7.%s res15 == 15M pp result" % kid,
          res15 == gate[kid][0]["result"])
    r15 = [r for r in gate[kid] if r["cap"] == 15000000]
    check("X7.%s capres is a measured gate cap" % kid,
          capres in {r["cap"] for r in gate[kid]})

# ---------- X8 k18cal pins ----------
k_gate = []
for line in raw_lines("raw-k18cal-gate.txt"):
    p = line.split(",")
    if len(p) >= 14 and p[3] == "replay":
        k_gate.append(p)
k_third = []
for line in raw_lines("raw-k18cal-third.txt"):
    p = line.split(",")
    if len(p) >= 18 and p[3] == "third":
        k_third.append(p)
for i, p in enumerate(k_gate):
    check("X8.gate row %d node-exact 2,794,769 result=2" % i,
          p[9] == "2" and p[10] == "2794769", ",".join(p[:12]))
check("X8.gate rowcount == 56", len(k_gate) == 56, str(len(k_gate)))
for i, p in enumerate(k_third):
    check("X8.third row %d 3,206,199/1,825,665/66,792 clean" % i,
          p[8] == "2" and p[9] == "3206199" and p[10] == "1825665"
          and p[14] == "clean" and "ttOverwrites=66792" in p[16],
          ",".join(p[:15]))
check("X8.third rowcount == 28", len(k_third) == 28, str(len(k_third)))
kend = "\n".join(raw_lines("k18cal-end-2100z.log"))
check("X8.k18cal END marker present", "K18CAL_END" in kend, kend[:200])
check("X8.k18cal forbidden quadruples 95670", "95670" in kend)

# ---------- X9 legal probes ----------
for kid in done_kids:
    lp = raw_lines("legal-%s.txt" % kid)
    check("X9.%s legal probe present" % kid, len(lp) >= 1)
    if not lp:
        continue
    p = lp[0].split(",")
    check("X9.%s probe legal == keyset legal" % kid,
          len(p) > 4 and int(p[4]) == keys[kid][1], lp[0])
    check("X9.%s probe lo/hi == key" % kid,
          len(p) > 10 and p[9] == keys[kid][0].split(":")[0]
          and p[10] == keys[kid][0].split(":")[1], lp[0])

# ---------- X10 STOP_AT_WIN semantics ----------
sfw = raw_lines("stop-first-win.txt")
check("X10.1 stop-first-win lists exactly the 2 WIN keys",
      sorted(l.split()[1] for l in sfw if l.startswith("STOP_FIRST_WIN"))
      == sorted(WIN_KEYS), str(sfw))
done_set = set(done_kids)
remaining = [k for k in key_order if k not in done_set]
check("X10.2 done set == 32", len(done_set) == 32, str(len(done_set)))
check("X10.3 remaining == 30", len(remaining) == 30, str(len(remaining)))
audit_end = raw_lines("audit-end-2100z.log")
rem_line = [l for l in audit_end if l.startswith("REMAINING")]
check("X10.4 audit REMAINING line present", len(rem_line) == 1)
if rem_line:
    rem_listed = rem_line[0].split("keys:")[1].split()
    check("X10.5 audit REMAINING == keyset minus done",
          sorted(rem_listed) == sorted(remaining),
          "audit=%s mine=%s" % (sorted(rem_listed), sorted(remaining)))
extra_done = []
for kid in remaining:
    if os.path.exists(os.path.join(RAW, "done-%s.txt" % kid)):
        extra_done.append(kid)
check("X10.6 no done markers for remaining keys", not extra_done,
      str(extra_done))

# ---------- X11 audit-end consistency ----------
pass_lines = [l for l in audit_end if l.startswith("PASS ")]
fail_lines = [l for l in audit_end if l.startswith("FAIL ")]
sum_line = [l for l in audit_end if l.startswith("AUDIT ")]
check("X11.1 audit summary PASS=30 FAIL=2",
      len(sum_line) == 1 and "PASS=30" in sum_line[0] and "FAIL=2" in sum_line[0],
      str(sum_line))
check("X11.2 audit has 30 PASS lines", len(pass_lines) == 30, str(len(pass_lines)))
check("X11.3 audit FAIL lines exactly the WIN keys",
      sorted(l.split()[1].rstrip(":") for l in fail_lines) == sorted(WIN_KEYS),
      str(fail_lines))
for l in fail_lines:
    kid = l.split()[1].rstrip(":")
    check("X11.4 %s FAIL flags are the designed WIN flags" % kid,
          "WIN-gate-row" in l and "WIN-third-row" in l
          and "A30-result-vs-gate(0 vs 1)" in l, l)
for l in pass_lines:
    p = l.split()
    kid = p[1]
    mo = re.match(r"capres=(\d+)", p[2])
    capres = int(mo.group(1))
    res15 = int(re.match(r"res15=(\d+)", p[3]).group(1))
    result = int(re.match(r"result=(-?\d+)", p[4]).group(1))
    nodes = int(re.match(r"nodes=(\d+)", p[5]).group(1))
    rs = [r for r in gate[kid] if r["cap"] == capres]
    check("X11.5 %s audit capres is a measured cap" % kid, bool(rs), l)
    if not rs:
        continue
    last = rs[-1]
    check("X11.6 %s audit result/nodes == last pass at capres" % kid,
          result == last["result"] and nodes == last["nodes"],
          "audit=(%d,%d) raw=(%d,%d)" % (result, nodes, last["result"], last["nodes"]))
    r15 = [r for r in gate[kid] if r["cap"] == 15000000]
    check("X11.7 %s audit res15 == 15M pp result" % kid,
          res15 == (r15[0]["result"] if r15 else None), l)

# ---------- X12 merge reconstruction ----------
merged_gate = []
merged_third = []
for kid in key_order:
    if kid not in done_set:
        continue
    for line in raw_lines("gate-%s.txt" % kid):
        p = line.split(",")
        if len(p) >= 14 and p[3] == "replay":
            merged_gate.append(line)
    for line in raw_lines("third-%s.txt" % kid):
        p = line.split(",")
        if len(p) >= 18 and p[3] == "third":
            merged_third.append(line)
pub_gate = [l for l in raw_lines("raw-gate-passes.txt")
            if l.split(",")[3:4] == ["replay"]]
pub_third = [l for l in raw_lines("raw-third.txt")
             if l.split(",")[3:4] == ["third"]]
check("X12.1 merged gate rows == 160", len(merged_gate) == 160,
      str(len(merged_gate)))
check("X12.2 merged third rows == 82", len(merged_third) == 82,
      str(len(merged_third)))
check("X12.3 published raw-gate-passes == reconstruction (order+content)",
      pub_gate == merged_gate,
      "pub=%d mine=%d first-diff=%s" % (
          len(pub_gate), len(merged_gate),
          next((str((i, a, b)) for i, (a, b) in
                enumerate(zip(pub_gate, merged_gate)) if a != b), "n/a")))
check("X12.4 published raw-third == reconstruction (order+content)",
      pub_third == merged_third,
      "pub=%d mine=%d first-diff=%s" % (
          len(pub_third), len(merged_third),
          next((str((i, a, b)) for i, (a, b) in
                enumerate(zip(pub_third, merged_third)) if a != b), "n/a")))

# ---------- X13 supp60 logs ----------
for kid in WIN_KEYS:
    log = "\n".join(raw_lines("supp60-%s-2100z-r2.log" % kid))
    check("X13.%s supp60 resume marker" % kid,
          ("SUPP60_%s_RESUME" % kid) in log)
    for c in ["c1", "c2", "c3", "c4"]:
        check("X13.%s GATE60 %s done" % (kid, c),
              ("GATE60 %s %s done" % (kid, c)) in log)
    for t in ["A60", "B60"]:
        check("X13.%s THIRD60 %s done" % (kid, t),
              ("THIRD60 %s %s done" % (kid, t)) in log)
    check("X13.%s supp60 end marker" % kid,
          ("SUPP60_%s_RESUME_END" % kid) in log)

# ---------- summary ----------
print("XCHECK 34070 CLOSURE -- independent scratch parser, kit scripts not used")
print("keys=%d csv=%d done=%d remaining=%d" % (
    len(keys), len(csv_rows), len(done_set), len(remaining)))
print("gate rows=%d (expect 160) third rows=%d (expect 82)" % (
    total_gate_rows, total_third_rows))
print("WIN keys=%s (gate nodes %s, third nodes %s)" % (
    WIN_KEYS,
    {k: WIN_GATE_NODES[k] for k in WIN_KEYS},
    {k: WIN_THIRD_NODES[k] for k in WIN_KEYS}))
print("verdict composition: LOSS(2)=%d WIN(1)=%d" % (len(loss_rows), len(win_rows)))
print("PASS=%d FAIL=%d" % (len(PASSES), len(FAILS)))
if FAILS:
    print("FAILED CHECKS:")
    for f in FAILS[:40]:
        print("  " + f)
    sys.exit(1)
print("ALL CHECKS PASSED")
