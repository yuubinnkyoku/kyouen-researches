#!/usr/bin/env python3
"""extract_11426_from_gather.py -- assemble results-gate-11426.csv from the
published byte-exact lane gather blob (n11-11426-final-census-0030z-20261212,
input/lane-output-gather-11426.txt, sha256 pin 8bcee315...).

No new measurements. Pure extraction + consistency audits of the raw lane
outputs (4x exact replay per row at the original 15M budget, .done markers
carrying the FINAL escalated result, third-impl A/B pair files at 15M,
third.done markers carrying the FINAL third result, lane log cross-read).

Raw format (verified against the blob):
  rN.15000000.ppK.out : "replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi"
      -- the ORIGINAL 15M run; escalated rows show result=0, nodes=budget here.
  rN.done             : "result nodes budget"  (FINAL, after 15M->30M escalation)
  rN.third.A/B.15000000 : "third,id,stones,legal,legal,result,nodes,aux,wall_s,key_lo,key_hi,status,..."
      -- third-impl at 15M; escalated rows show result=0 nodes=cap+1 runlimit:cap.
  rN.third.done       : "result nodes cap pair-flag"  (FINAL third; flag is
      'pair-identical' or 'indef' when the third stayed INDET at final cap)
  lane11426.log       : START lines (key, legal), 15M lines, escalation lines,
      30M lines, third lines.

Verdict semantics: 1 = WIN, 2 = LOSS, 0 = INDET at cap (cap-dependent).
result values are per-row df-pn engine results, NOT board verdicts.
Verdicts are NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. 11x11 empty board: UNKNOWN.

Audits (all must pass; any failure exits nonzero):
  A1 gather blob sha256 == published pin 8bcee315...
  A2 gather structure: 760 '==> name len' blocks, byte-exact tiling
  A3 rows == 7781..7839 (59, the class-11426 tile); every row has
     pp1..pp4 all present, mutually node-exact, single key/legal/budget
  A4 .done == final result: non-escalated rows must match the pp replays;
     escalated rows must match the log's 30M node-exact line
  A5 third.A == third.B (result+nodes) at 15M for every row
  A6 third.done == final third: non-escalated rows must match A/B files;
     escalated rows must match the log's third line; 'indef' rows keep
     third_verdict=0 at cap
  A7 lane log cross-read: 59 STARTs with matching key/legal, 59 final
     result lines, 59 final third lines, escalation set consistent
  A8 class tile: 160th class-health says class 11426 = rows 7781..7839
     (59 rows) -- the extraction covers it gaplessly
  A9 key overlap vs the refreshed public ledger (0520z kit): any key
     already measured must have the SAME decisive verdict
  A10 dup-partner predictions (pinned pre-launch inside the gather):
     backward-dup rows must reproduce the pin's gate/third values exactly;
     cross-pair rows must match the pinned key and, when the partner is in
     the refreshed ledger, reproduce it node-exactly (verdict, cap, gate
     nodes, third nodes)
"""
import hashlib
import os
import re
import sys

GATHER = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/in2/lane-output-gather-11426.txt"
CLASS_HEALTH = sys.argv[2] if len(sys.argv) > 2 else "/home/user/work/in/research__experiments__n11-verdict-consolidation-ledger-one-hundred-sixtieth-host__class-health.csv"
LEDGER = sys.argv[3] if len(sys.argv) > 3 else "/home/user/work/out-run1/ledger-measured-rows.csv"
OUT = sys.argv[4] if len(sys.argv) > 4 else "/home/user/work/out-11426/results-gate-11426.csv"
PIN = "8bcee31558d56fcbd1a437635ef9e9f89f171d1c6fe90b96ab77e9c88446b08a"

fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(detail) if detail else ""))
    if not ok:
        fails.append(name)

# ---- load gather
raw = open(GATHER, "rb").read()
check("A1 gather sha256 pin", hashlib.sha256(raw).hexdigest() == PIN)
data = raw.decode("utf-8")
pat = re.compile(r"^==> (\S+) (\d+)\n", re.M)
entries = [(m.group(1), int(m.group(2)), m.start(), m.end()) for m in pat.finditer(data)]
ok = len(entries) == 760
tiling = entries and entries[0][2] == 0
for i in range(len(entries)):
    if i + 1 < len(entries) and entries[i][3] + entries[i][1] != entries[i + 1][2]:
        tiling = False
tiling = tiling and entries and entries[-1][3] + entries[-1][1] == len(data)
check("A2 760 blocks byte-exact tiling", ok and tiling, "blocks=%d" % len(entries))
files = {e[0]: data[e[3]:e[3] + e[1]] for e in entries}

# ---- row set
rows = sorted(set(int(m.group(1)) for m in (re.match(r"r(\d+)\.", n) for n in files) if m))
check("A3a row set == 7781..7839", rows == list(range(7781, 7840)), "n=%d" % len(rows))

# ---- lane log parse (needed for A4/A6/A7)
log = files["lane11426.log"]
log_start = {}    # row -> (key, legal)
log_15m = {}      # row -> (result, nodes) at 15M (INDET for escalated)
log_esc = set()   # rows escalated
log_30m = {}      # row -> (result, nodes) final
log_third = {}    # row -> (result, nodes, cap, flag)
for line in log.splitlines():
    m = re.match(r"\S+ START r(\d+) key=(\S+) legal=(\d+)$", line)
    if m:
        log_start[int(m.group(1))] = (m.group(2), m.group(3))
        continue
    m = re.match(r"\S+ r(\d+) (\d+)M 4/4 INDET -> (\d+)M escalation$", line)
    if m:
        log_esc.add(int(m.group(1)))
        continue
    m = re.match(r"\S+ r(\d+) (\d+)M 4/4 node-exact result=(\d+) nodes=(\d+)$", line)
    if m:
        r, bm = int(m.group(1)), int(m.group(2))
        if bm == 15:
            log_15m[r] = (m.group(3), m.group(4))
        else:
            log_30m[r] = (m.group(3), m.group(4))
        continue
    m = re.match(r"\S+ r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)$", line)
    if m:
        log_third[int(m.group(1))] = (m.group(3), m.group(4), m.group(2), "pair-identical")
        continue
    m = re.match(r"\S+ r(\d+) third INDET at (\d+)M$", line)
    if m:
        log_third[int(m.group(1))] = ("0", "", m.group(2) + "00000", "indef")
        continue
check("A7a log: 59 starts / 59 finals / 59 thirds / esc set",
      len(log_start) == 59 and len(log_30m) + len(log_15m) == 59 and len(log_third) == 59
      and log_esc == set(r for r in rows if r not in log_15m or log_15m[r][0] == "0") | set(),
      "starts=%d res15=%d res30=%d third=%d esc=%s" % (len(log_start), len(log_15m), len(log_30m), len(log_third), sorted(log_esc)))

recs = {}
for r in rows:
    # pp replays (original 15M run)
    pp = []
    for k in range(1, 5):
        for line in files.get("r%d.15000000.pp%d.out" % (r, k), "").splitlines():
            if line.startswith("replay,"):
                pp.append(line.split(","))
    results = set(p[6] for p in pp)
    nodess = set(p[7] for p in pp)
    keys = set(p[9] + ":" + p[10] for p in pp)
    legals = set(p[3] for p in pp)
    budgets = set(p[5] for p in pp)
    check("A3b r%d pp 4/4 node-exact single key/legal/budget" % r,
          len(pp) == 4 and len(results) == 1 and len(nodess) == 1 and len(keys) == 1
          and len(legals) == 1 and len(budgets) == 1)
    # .done = FINAL
    d = files.get("r%d.done" % r, "").strip().split()
    check("A4a r%d .done shape" % r, len(d) == 3, d)
    fin_result, fin_nodes, fin_budget = d[0], d[1], int(d[2])
    escalated = fin_budget != 15000000
    check("A4b r%d escalation set consistent" % r, escalated == (r in log_esc))
    if escalated:
        check("A4c r%d .done == log 30M line" % r,
              (fin_result, fin_nodes) == log_30m.get(r), (fin_result, fin_nodes, log_30m.get(r)))
        check("A4d r%d pp shows 15M INDET" % r,
              results == {"0"} and nodess == {"15000000"}, (results, nodess))
    else:
        check("A4e r%d .done == pp replay" % r,
              fin_result == results.pop() and fin_nodes == nodess.pop() and fin_budget == int(budgets.pop()))
    # third A/B at 15M: decisive rows have BOTH (must agree); escalated rows
    # have only A (15M INDET, runlimit:cap) -- the final third at the
    # escalated cap is a pair run recorded in third.done + log only.
    tA = files.get("r%d.third.A.15000000" % r, "").strip().split(",")
    tB = files.get("r%d.third.B.15000000" % r, "").strip().split(",")
    hasB = ("r%d.third.B.15000000" % r) in files
    if r in log_esc:
        check("A5a r%d escalated: only third.A, 15M INDET runlimit" % r,
              len(tA) > 11 and tA[5] == "0" and tA[6] == "15000001" and tA[11] == "runlimit:cap"
              and not hasB,
              (tA[:12], hasB))
    else:
        check("A5b r%d third A==B at 15M" % r, len(tA) > 8 and len(tB) > 8 and tA[5] == tB[5] and tA[6] == tB[6])
    # third.done = FINAL third
    td = files.get("r%d.third.done" % r, "").strip().split()
    check("A6a r%d third.done shape" % r, len(td) == 4, td)
    t_result, t_nodes, t_cap, t_flag = td[0], td[1], td[2], td[3]
    if not escalated:
        check("A6b r%d third.done == A/B files" % r,
              t_result == tA[5] and t_nodes == tA[6] and t_flag == "pair-identical",
              (td, tA[5:7]))
    else:
        lt = log_third.get(r)
        if t_flag == "indef":
            check("A6c r%d indef == log third INDET" % r,
                  t_result == "0" and lt is not None and lt[3] == "indef", (td, lt))
        else:
            check("A6d r%d third.done == log third line" % r,
                  lt is not None and (t_result, t_nodes) == (lt[0], lt[1]) and t_flag == "pair-identical",
                  (td, lt))
    # log START agreement
    check("A7b r%d log START key/legal" % r,
          log_start.get(r) == (list(keys)[0] if keys else None, list(legals)[0] if legals else None)
          or (log_start.get(r) and log_start[r][0] == list(keys)[0] and log_start[r][1] == list(legals)[0]),
          (log_start.get(r), keys, legals))
    recs[r] = dict(key=(list(keys)[0] if keys else ""),
                   legal=(list(legals)[0] if legals else ""),
                   cap=str(fin_budget), result=fin_result, nodes=fin_nodes,
                   third_verdict=t_result, third_nodes=t_nodes, third_cap=t_cap,
                   third_pair=t_flag, escalated=escalated)

# ---- A8 class tile
hdr = open(CLASS_HEALTH).readline().strip().split(",")
ci, rt = hdr.index("class_id"), hdr.index("rows_total")
pmin, pmax = hdr.index("probe_min"), hdr.index("probe_max")
for line in open(CLASS_HEALTH):
    p = line.strip().split(",")
    if p and p[ci] == "11426":
        check("A8 class tile 7781..7839 x59", int(p[pmin]) == 7781 and int(p[pmax]) == 7839 and int(p[rt]) == 59, p)
        break

# ---- A9 key overlap vs refreshed ledger (ledger key = lo:hi)
led = {}
for i, line in enumerate(open(LEDGER)):
    if i == 0:
        continue
    p = line.rstrip("\n").split(",")
    led[p[1] + ":" + p[2]] = (p[0], p[5], p[7], p[8], p[10])  # order, verdict, decisive_cap, decisive_nodes, third_nodes
overlap = agree = 0
for r in rows:
    k = recs[r]["key"]
    if k in led:
        overlap += 1
        if led[k][1] == recs[r]["result"]:
            agree += 1
        else:
            check("A9 key %s conflict" % k, False, "ledger=%s new=%s" % (led[k][1], recs[r]["result"]))
check("A9 key overlap agreement", overlap == agree, "overlap=%d agree=%d" % (overlap, agree))

# ---- A10 dup-partner predictions (pinned pre-launch inside the gather):
# backward-dup rows must reproduce the pin's gate/third values exactly, and
# when the partner row is present in the refreshed ledger, the reproduction
# must be node-exact (verdict, cap, gate nodes, third nodes).
pin = files["dup-partner-predictions-11426.txt"]
pin_back = {}   # row -> (result, nodes, cap, third_result, third_nodes, third_cap)
pin_cross = {}  # row -> (partner_row, partner_class, key)
for line in pin.splitlines():
    m = re.match(r"r(\d+): gate (\d+) (\d+) (\d+) \+ third (\d+) (\d+) (\d+) pair-identical", line)
    if m:
        pin_back[int(m.group(1))] = tuple(m.group(i) for i in range(2, 8))
        continue
    m = re.match(r"r(\d+) = r(\d+) \(class (\d+)\), key (\S+)", line)
    if m:
        pin_cross[int(m.group(1))] = (int(m.group(2)), m.group(3), m.group(4))
check("A10a pin parse: 4 backward + 2 cross", len(pin_back) == 4 and len(pin_cross) == 2,
      (sorted(pin_back), sorted(pin_cross)))
for r, (res, nodes, cap, tres, tnodes, tcap) in sorted(pin_back.items()):
    x = recs[r]
    check("A10b r%d backward-dup reproduces pin exactly" % r,
          x["result"] == res and x["nodes"] == nodes and x["cap"] == cap
          and x["third_verdict"] == tres and x["third_nodes"] == tnodes and x["third_cap"] == tcap,
          (x, (res, nodes, cap, tres, tnodes, tcap)))
for r, (pr, cls, key) in sorted(pin_cross.items()):
    x = recs[r]
    check("A10c r%d cross-pair key matches pin" % r, x["key"] == key, (x["key"], key))
    if x["key"] in led:
        order, verdict, lcap, lnodes, ltnodes = led[x["key"]]
        check("A10d r%d node-exact vs ledger partner r%s (class %s)" % (r, order, cls),
              verdict == x["result"] and lcap == x["cap"] and lnodes == x["nodes"] and ltnodes == x["third_nodes"],
              (verdict, lcap, lnodes, ltnodes, x["result"], x["cap"], x["nodes"], x["third_nodes"]))
    else:
        print("NOTE r%d partner not in ledger (disclosed)" % r)

# ---- emit CSV
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
    for r in rows:
        x = recs[r]
        f.write("%d,%s,%s,%s,%s,%s,%s,%s,%s,%s\n" % (
            r, x["key"], x["legal"], x["cap"], x["result"], x["nodes"],
            x["third_verdict"], x["third_nodes"], x["third_cap"], x["third_pair"]))
print("WROTE", OUT)
wins = [r for r in rows if recs[r]["result"] == "1"]
losses = sum(1 for r in rows if recs[r]["result"] == "2")
indet = sum(1 for r in rows if recs[r]["result"] == "0")
two = sum(1 for r in rows if recs[r]["third_verdict"] == recs[r]["result"])
esc = sorted(r for r in rows if recs[r]["escalated"])
print("SUMMARY rows=%d WIN=%s LOSS=%d INDET=%d two_impl_agree=%d escalated=%s" % (
    len(rows), wins, losses, indet, two, esc))
sys.exit(1 if fails else 0)
