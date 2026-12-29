#!/usr/bin/env python3
"""xcheck_10897_terminal.py -- independent third-party xcheck of the published
n11-10897 battery TERMINAL state (STOP_AT_WIN 29/63 = 28 LOSS(2) + 1 WIN(1)
candidate 383911; ck15 TERMINAL commit 0d30d5af, 1050z lane 2026-12-29 12:18Z;
kit research/experiments/n11-10897-battery-1910z-20261228).

Scratch parser: NO kit scripts (merge_raw_10897.sh / build_verdict_10897.py /
audit_10897.py) are imported or executed. Only the published raw artifacts on
main are re-parsed from scratch:
  keys-10897.txt (63 keys), costchild-verdict-10897.csv (29 rows),
  per-key gate/third/legal/done files for the 29 done kids (116 files),
  raw-k18cal-gate.txt (20 rows), raw-k18cal-third.txt (10 rows),
  stop-first-win.txt.

Checks (X1..X12), all fail-closed:
  X1 keyset integrity: 63 keys, unique kids; the 29 done kids are exactly
     the CSV row set and a subset of the keyset; legal and key string agree.
  X2 gate structure: per done kid exactly 4 fresh-cold pp passes @15M
     node-exact; 15M INDET -> b1-b4 @30M node-exact (383885, 383893 only);
     no duplicate (kid,cap,tag); row fields id=0, stones=5, legal==keyset,
     is_or=0, budget==cap, lo/hi==key. Total 124 rows.
  X3 third structure: A/B pair at the gate resolving cap pair-identical on
     every field except wall_s; third INDET at cap -> A30/B30 @30M
     pair-identical clean (383894, 383905 only). Resolving status clean.
     Total 62 rows.
  X4 two-impl concordance: resolving gate result == resolving third result
     on all 29 done keys.
  X5 verdict distribution: exactly 1 WIN(1) key (383911); the other 28 keys
     resolve LOSS(2); zero result=1 rows outside 383911; CSV verdicts are
     28x2 + 1x1 and match the raws.
  X6 CSV-raw consistency: CSV cap == done capres == gate resolving cap;
     verdict/nodes == gate resolving pass; third_verdict/third_nodes/
     third_cap == third resolving rows; third_pair == identical.
  X7 k18cal pins: every raw-k18cal-gate replay row node-exact 2,794,769
     result=2 (20 rows); every raw-k18cal-third row 3,206,199 / ttHits
     1,825,665 / ttOverwrites=66792 / clean (10 rows).
  X8 done markers: 29 present; capres == gate resolving cap; res15 == the
     15M pp result (2 standard, 0 for the 30M gate batteries, 1 for 383911).
  X9 legal probes: 29 present; probe legal count == keyset legal; probe
     lo/hi == key.
  X10 STOP_AT_WIN semantics: stop-first-win.txt names 383911 at 11:26:36Z,
     identical to the 383911 done-marker timestamp; the done set is exactly
     the 29 CSV kids (no extra done markers, no CSV rows for undone keys).
  X11 escalation bookkeeping: exactly 2 gate-battery keys (383885: b1-b4
     @30M LOSS(2) 19,073,438; 383893: b1-b4 @30M LOSS(2) 20,627,407), both
     concordant with their third A/B @30M; exactly 2 third-escalation keys
     (383894: A30/B30 @30M LOSS(2) 16,358,962; 383905: A30/B30 @30M LOSS(2)
     15,291,539), both with A30 result == gate result.
  X12 WIN-candidate integrity: 383911 resolves WIN(1) at 15M in BOTH
     implementations with pair-identical third, status clean, nodes strictly
     under budget (gate 6,310,603 < 15,000,000; third 7,289,056 < 15,000,001)
     i.e. a true resolution, not budget exhaustion; CSV row verdict=1,
     third_verdict=1, third_cap=15000000, third_pair=identical.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
FAILS = []
PASSES = []

WIN_KEY = "383911"
WIN_TS = "11:26:36Z"
GATE_BATTERY_KEYS = ["383885", "383893"]
THIRD_ESC_KEYS = ["383894", "383905"]


def check(name, cond, detail=""):
    if cond:
        PASSES.append(name)
    else:
        FAILS.append(name + (" :: " + detail if detail else ""))


def read_lines(fname):
    with open(os.path.join(HERE, fname)) as f:
        return f.read().splitlines()


def parse_gate(kid):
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
for line in read_lines("keys-10897.txt"):
    line = line.strip()
    if not line:
        continue
    kid, key, legal = line.split()
    keys[kid] = (key, int(legal))
    key_order.append(kid)

csv_rows = {}
with open(os.path.join(HERE, "costchild-verdict-10897.csv")) as f:
    for row in csv.DictReader(f):
        csv_rows[row["row"]] = row

done_kids = sorted(
    (f[5:-4] for f in os.listdir(RAW) if f.startswith("done-") and f.endswith(".txt")),
    key=int)

gate = {kid: parse_gate(kid) for kid in done_kids}
third = {kid: parse_third(kid) for kid in done_kids}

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

stop_win = read_lines(os.path.join("raw", "stop-first-win.txt"))

# ---------- X1 keyset ----------
check("X1.1 keys file has 63 keys", len(keys) == 63, str(len(keys)))
check("X1.2 unique kids", len(keys) == len(key_order))
check("X1.3 done kids are a subset of the keyset", set(done_kids) <= set(keys),
      "done-not-in-keys=%s" % (set(done_kids) - set(keys)))
check("X1.4 CSV covers exactly the done kids", set(csv_rows) == set(done_kids),
      "csv-only=%s done-only=%s" % (set(csv_rows) - set(done_kids), set(done_kids) - set(csv_rows)))
check("X1.5 legal agrees keys vs CSV",
      all(int(csv_rows[k]["legal"]) == keys[k][1] for k in csv_rows))
check("X1.6 key string agrees keys vs CSV",
      all(csv_rows[k]["key"] == keys[k][0] for k in csv_rows))
check("X1.7 CSV rowcount == 29", len(csv_rows) == 29, str(len(csv_rows)))

# ---------- X2 gate structure ----------
GATE_TAGS15 = ["pp1", "pp2", "pp3", "pp4"]
GATE_TAGS30 = ["b1", "b2", "b3", "b4"]


def node_exact(rs):
    return len({(r["result"], r["nodes"]) for r in rs}) == 1


total_gate_rows = 0
gate_resolve = {}
gate_battery_keys = []
for kid in done_kids:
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
check("X2.rowcount per-key gate replay rows == 124", total_gate_rows == 124,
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
for kid in done_kids:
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
check("X3.rowcount per-key third rows == 62", total_third_rows == 62,
      str(total_third_rows))

# ---------- X4 concordance ----------
for kid in done_kids:
    gcap, gres, gnodes = gate_resolve[kid]
    tcap, tres, tnodes = third_resolve[kid]
    check("X4.%s gate result == third result" % kid, gres == tres,
          "gres=%s tres=%s" % (gres, tres))

# ---------- X5 verdict distribution ----------
win_gate = [(kid, r) for kid in done_kids for r in gate[kid] if r["result"] == 1]
win_third = [(kid, r) for kid in done_kids for r in third[kid] if r["result"] == 1]
check("X5.1 WIN gate rows only on %s" % WIN_KEY,
      {kid for kid, _ in win_gate} == {WIN_KEY}, str({kid for kid, _ in win_gate}))
check("X5.2 WIN third rows only on %s" % WIN_KEY,
      {kid for kid, _ in win_third} == {WIN_KEY}, str({kid for kid, _ in win_third}))
loss_keys = [k for k in done_kids if k != WIN_KEY]
check("X5.3 the other 28 keys all resolve LOSS(2)",
      all(gate_resolve[k][1] == 2 and third_resolve[k][1] == 2 for k in loss_keys),
      str([k for k in loss_keys if gate_resolve[k][1] != 2 or third_resolve[k][1] != 2]))
check("X5.4 CSV verdicts are 28x2 + 1x1",
      sorted(int(csv_rows[k]["verdict"]) for k in done_kids) == [1] + [2] * 28)
check("X5.5 CSV third_verdicts are 28x2 + 1x1",
      sorted(int(csv_rows[k]["third_verdict"]) for k in done_kids) == [1] + [2] * 28)

# ---------- X6 CSV-raw consistency ----------
for kid in done_kids:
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
check("X7.gate rowcount == 20", len(k_gate) == 20, str(len(k_gate)))
for i, p in enumerate(k_third):
    check("X7.third row %d 3,206,199/1,825,665/66,792 clean" % i,
          p[8] == "2" and p[9] == "3206199" and p[10] == "1825665"
          and p[14] == "clean" and "ttOverwrites=66792" in p[16], ",".join(p[:15]))
check("X7.third rowcount == 10", len(k_third) == 10, str(len(k_third)))

# ---------- X8 done markers ----------
for kid in done_kids:
    dm = read_lines(os.path.join("raw", "done-%s.txt" % kid))
    check("X8.%s done marker present" % kid, len(dm) == 1)
    if not dm:
        continue
    m = dm[0]
    check("X8.%s done marker prefix" % kid, m.startswith("KEY_DONE %s " % kid))
    gcap, gres, gnodes = gate_resolve[kid]
    capres = None
    res15 = None
    ts = None
    for tok in m.split():
        if tok.startswith("capres="):
            capres = int(tok[7:])
        if tok.startswith("res15="):
            res15 = int(tok[6:])
        if tok.endswith("Z") and ":" in tok:
            ts = tok
    check("X8.%s capres == gate resolving cap" % kid, capres == gcap,
          "capres=%s gcap=%s" % (capres, gcap))
    r15 = [r for r in gate[kid] if r["cap"] == 15000000]
    check("X8.%s res15 == 15M pp result" % kid,
          res15 == (r15[0]["result"] if r15 else None))
    if kid == WIN_KEY:
        check("X8.%s done timestamp == stop-first-win timestamp" % kid,
              ts == WIN_TS, "ts=%s" % ts)

# ---------- X9 legal probes ----------
for kid in done_kids:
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

# ---------- X10 STOP_AT_WIN semantics ----------
check("X10.1 stop-first-win.txt single line", len(stop_win) == 1, str(stop_win))
if stop_win:
    check("X10.2 stop-first-win names %s @ %s" % (WIN_KEY, WIN_TS),
          stop_win[0] == "STOP_FIRST_WIN %s %s" % (WIN_KEY, WIN_TS), stop_win[0])
check("X10.3 done set == 29 kids exactly (no extras)",
      len(done_kids) == 29, str(len(done_kids)))
check("X10.4 no CSV rows for undone keys",
      set(csv_rows) <= set(done_kids) and len(csv_rows) == len(done_kids))

# ---------- X11 escalation bookkeeping ----------
check("X11.1 exactly 2 gate-battery keys (383885, 383893)",
      sorted(gate_battery_keys) == GATE_BATTERY_KEYS, str(sorted(gate_battery_keys)))
for kid in gate_battery_keys:
    gcap, gres, gnodes = gate_resolve[kid]
    check("X11.%s gate battery resolves LOSS(2)" % kid, gres == 2 and gcap == 30000000)
    tcap, tres, tnodes = third_resolve[kid]
    check("X11.%s battery third at 30M concordant" % kid,
          tcap == 30000000 and tres == gres)
check("X11.2 exactly 2 third-escalation keys (383894, 383905)",
      sorted(third_esc_keys) == THIRD_ESC_KEYS, str(sorted(third_esc_keys)))
for kid in third_esc_keys:
    gcap, gres, gnodes = gate_resolve[kid]
    check("X11.%s escalation gate stays at 15M" % kid, gcap == 15000000)
    tcap, tres, tnodes = third_resolve[kid]
    check("X11.%s escalation A30 result == gate result" % kid, tres == gres)

# ---------- X12 WIN-candidate integrity ----------
gcap, gres, gnodes = gate_resolve[WIN_KEY]
tcap, tres, tnodes = third_resolve[WIN_KEY]
check("X12.1 WIN gate resolves @15M result=1", gres == 1 and gcap == 15000000)
check("X12.2 WIN gate nodes strictly under budget (true resolution)",
      gnodes < 15000000, "nodes=%d" % gnodes)
check("X12.3 WIN third resolves @15M result=1 clean",
      tres == 1 and tcap == 15000000)
check("X12.4 WIN third nodes strictly under budget",
      tnodes < 15000001, "nodes=%d" % tnodes)
row = csv_rows[WIN_KEY]
check("X12.5 WIN CSV row verdict=1 third_verdict=1 third_cap=15M identical",
      int(row["verdict"]) == 1 and int(row["third_verdict"]) == 1
      and int(row["third_cap"]) == 15000000 and row["third_pair"] == "identical")
check("X12.6 WIN CSV nodes == raws",
      int(row["nodes"]) == gnodes and int(row["third_nodes"]) == tnodes)

# ---------- summary ----------
print("XCHECK 10897 TERMINAL -- independent scratch parser, kit scripts not used")
print("keys=%d done=%d csv=%d" % (len(keys), len(done_kids), len(csv_rows)))
print("gate rows=%d (expect 124) third rows=%d (expect 62)" % (
    total_gate_rows, total_third_rows))
print("gate-battery=%s third-esc=%s win=%s" % (
    sorted(gate_battery_keys), sorted(third_esc_keys), WIN_KEY))
print("PASS=%d FAIL=%d" % (len(PASSES), len(FAILS)))
if FAILS:
    print("FAILED CHECKS:")
    for f in FAILS[:40]:
        print("  " + f)
    sys.exit(1)
print("ALL CHECKS PASSED")
