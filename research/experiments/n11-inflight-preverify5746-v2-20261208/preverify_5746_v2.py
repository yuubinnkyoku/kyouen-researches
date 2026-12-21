#!/usr/bin/env python3
"""Independent inflight preverify v2 of the 216th class-5746 lane,
executed 2026-12-08 ~22:05Z, right after the 5746 reclaim (claim
0088d719) and relaunch, to pin the pre-reclaim state produced by
the dead driver generation (died ~18:01Z with its hosting env).

Extends the 17:21Z inflight preverify (1e745dba, 16 rows) to the
full 20 gate-done rows (r5390..r5409) + the r5410 mid-30M state.
From-scratch parser; does NOT use any lane script logic. All
verdicts stay adoption-pending scratch; nothing is consumed.

Cross-checks:
  P1  per-row gate 4/4 node-exact at the resolving cap vs .done
  P2  escalation legitimacy: 30M-resolved rows show 15M 4/4 INDET
  P3  third A/B node-identical (wall excluded) vs .third.done
  P4  two-impl agreement: gate result == third result
  P5  key/legal: facts == worklist == input csv == pp key fields
      == third lo/hi fields
  P6  dupkey anchors r5390=r140 / r5391=r178 node-exact vs the
      17:21Z published values (1e745dba)
  P7  post-snapshot stability: rows 5390..5404 values identical
      to the 17:21Z published report (raws unchanged by the death)
  P8  r5410 partial state: 15M 4/4 INDET + 30M pp1-2 node-exact
      pair; pp3-4 pending (disclosed, no claim)
  P9  k18cal chain intact (gate.ok present, pins below)
"""
import hashlib, re, sys, os

LANE = "/home/user/knowledge/kyouen-research/_n11-216th-class5746-lane"
OUT = LANE + "/output"
WL = LANE + "/input/probe-worklist.csv"
FACTS = LANE + "/input/rows5390-5447-facts.txt"

# fleet pins (re-verified this session, see claim 0088d719)
PIN_BIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
PIN_TJS = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
PIN_WL = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

problems = []
def bad(m):
    problems.append(m)
    print("PROBLEM:", m)

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---- P0: pins ----
if sha(LANE + "/bin/host_bin") != PIN_BIN: bad("P0 host_bin pin")
if sha(LANE + "/third/third_impl.js") != PIN_TJS: bad("P0 third_impl pin")
if sha(WL) != PIN_WL: bad("P0 worklist pin")
print("P0-pins: bin/third/worklist 3/3 fleet match")

# ---- inputs ----
facts = {}
for line in open(FACTS):
    c = line.strip().split(",")
    if len(c) == 3:
        lo, hi = c[1].split(":")
        facts[int(c[0])] = (int(lo), int(hi), int(c[2]))
wl = {}
for line in open(WL):
    c = line.rstrip("\n").split(",")
    if c[0].isdigit():
        wl[int(c[0])] = (int(c[2]), int(c[3]), int(c[4]), int(c[5]))

# 17:21Z published report values (1e745dba): row -> (res, cap, gate_nodes, third_nodes)
PUB1721 = {
    5390: (2, 15000000, 2237400, 2535639),
    5391: (1, 15000000, 8120312, 9415663),
    5392: (2, 15000000, 4140782, 4813444),
    5393: (2, 15000000, 9415599, 11113386),
    5394: (2, 15000000, 5011491, 5835481),
    5395: (2, 15000000, 8239749, 9735348),
    5396: (2, 15000000, 7150563, 8502978),
    5397: (2, 30000000, 20536013, 24683343),
    5398: (2, 15000000, 5525415, 6479668),
    5399: (2, 15000000, 12316034, 14773186),
    5400: (2, 15000000, 5127337, 6038136),
    5401: (2, 15000000, 5414199, 6359102),
    5402: (1, 30000000, 20736291, 24669604),
    5403: (2, 15000000, 8606353, 10048773),
    5404: (2, 15000000, 6186233, 7232904),
    # 5405 was INDET@15M in-flight at 17:21Z (no third), resolved later
}

def gate_pp(row, cap, i):
    p = f"{OUT}/r{row}.{cap}.pp{i}.out"
    txt = open(p).read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f = m.group(1).split(",")
    return dict(order=int(f[0]), stones=int(f[1]), legal=int(f[2]), is_or=int(f[3]),
                budget=int(f[4]), result=int(f[5]), nodes=int(f[6]),
                key_lo=int(f[8]), key_hi=int(f[9]))

def third_line(path):
    c = open(path).read().strip().split("\n")[0].split(",")[1:]
    return dict(row=c[0], stones=int(c[1]), legal_in=int(c[2]), legal_der=int(c[3]),
                result=int(c[4]), nodes=int(c[5]), ttHits=int(c[6]), wall=float(c[7]),
                lo=int(c[8]), hi=int(c[9]), reason=c[10])

wins, losses, indef = [], [], []
report_lines = []
for row in range(5390, 5448):
    dp = f"{OUT}/r{row}.done"
    tp = f"{OUT}/r{row}.third.done"
    if not os.path.exists(dp):
        continue
    d = open(dp).read().split()
    res, gnodes, cap = int(d[0]), int(d[1]), int(d[2])
    key = facts[row]
    if row not in wl or (wl[row][0], wl[row][1], wl[row][2]) != (key[0], key[1], key[2]):
        bad(f"P5 row {row} facts/worklist key mismatch")
    inp = open(f"{LANE}/input/r{row}.input.csv").read().strip().split(",")
    if (int(inp[3]), int(inp[4]), int(inp[5])) != (key[0], key[1], key[2]):
        bad(f"P5 row {row} input csv key mismatch")

    # P1 gate 4/4 node-exact at resolving cap
    passes = [gate_pp(row, cap, i) for i in (1, 2, 3, 4)]
    ref = passes[0]
    if not all(p["result"] == ref["result"] and p["nodes"] == ref["nodes"] for p in passes):
        bad(f"P1 row {row} gate not node-exact at {cap}")
    if ref["result"] != res or ref["nodes"] != gnodes:
        bad(f"P1 row {row} gate vs .done mismatch")
    if any((p["budget"], p["stones"], p["is_or"], p["order"]) != (cap, 5, 0, 0) for p in passes):
        bad(f"P1 row {row} gate field anomaly")
    if any((p["key_lo"], p["key_hi"], p["legal"]) != (key[0], key[1], key[2]) for p in passes):
        bad(f"P5 row {row} pp key fields mismatch")

    # P2 escalation legitimacy for 30M-resolved rows
    if cap == 30000000 and res != 0:
        p15 = [gate_pp(row, 15000000, i) for i in (1, 2, 3, 4)]
        if not all(p["result"] == 0 for p in p15):
            bad(f"P2 row {row} 30M-resolved but 15M not 4/4 INDET")

    # P3 third pair
    t = open(tp).read().split()
    tres, tnodes, tcap = int(t[0]), int(t[1]), int(t[2])
    A = third_line(f"{OUT}/r{row}.third.A.{tcap}")
    if res == 0:
        if tres != 0 or A["result"] != 0:
            bad(f"P3 row {row} indef third anomaly")
        if A["nodes"] != tnodes:
            bad(f"P3 row {row} indef third nodes mismatch")
        indef.append(row)
        report_lines.append(f"   r{row}: INDEF@{cap} gate_nodes={gnodes} | third res0@{tnodes}@{tcap}")
    else:
        B = third_line(f"{OUT}/r{row}.third.B.{tcap}")
        fields = ["row", "stones", "legal_in", "legal_der", "result", "nodes", "ttHits", "lo", "hi", "reason"]
        if any(A[f] != B[f] for f in fields):
            bad(f"P3 row {row} third A/B not node-identical")
        if A["result"] != tres or A["nodes"] != tnodes:
            bad(f"P3 row {row} third vs .third.done mismatch")
        if A["result"] != res:
            bad(f"P4 row {row} two-impl disagreement gate={res} third={tres}")
        if (A["lo"], A["hi"], A["legal_in"]) != (key[0], key[1], key[2]):
            bad(f"P5 row {row} third key fields mismatch")
        if A["reason"] != "clean":
            bad(f"P3 row {row} third reason {A['reason']}")
        (wins if res == 1 else losses).append(row)
        report_lines.append(f"   r{row}: {'WIN' if res==1 else 'LOSS'}@{cap} gate_nodes={gnodes} | third res{tres}@{tnodes}@{tcap}")

    # P6/P7 dupkey anchors + 17:21Z stability
    if row in PUB1721:
        pr, pcap, pgn, ptn = PUB1721[row]
        if (res, cap, gnodes) != (pr, pcap, pgn) or tnodes != ptn:
            bad(f"P7 row {row} drifted from 17:21Z published values")

# P6 anchors (verdict + node-exact vs 1e745dba)
if 5390 not in losses: bad("P6 r5390 anchor=r140 expected LOSS")
if 5391 not in wins: bad("P6 r5391 anchor=r178 expected WIN")

# P8 r5410 partial state (pre-reclaim snapshot = dead generation, died ~18:01Z;
# the relaunched driver from 21:56Z is concurrently writing pp3+ -- those are
# new-generation outputs OUTSIDE this snapshot, disclosed, and used only as a
# bonus cross-generation determinism check when complete)
p15 = [gate_pp(5410, 15000000, i) for i in (1, 2, 3, 4)]
if not all(p["result"] == 0 and p["nodes"] == p15[0]["nodes"] for p in p15):
    bad("P8 r5410 15M not 4/4 INDET node-exact")
t30a = gate_pp(5410, 30000000, 1)
t30b = gate_pp(5410, 30000000, 2)
if (t30a["result"], t30a["nodes"]) != (t30b["result"], t30b["nodes"]):
    bad("P8 r5410 30M pp1/pp2 not node-identical")
xgen = []
for i in (3, 4):
    p = f"{OUT}/r5410.30000000.pp{i}.out"
    if os.path.exists(p) and "# replay_done" in open(p).read():
        try:
            g = gate_pp(5410, 30000000, i)
            xgen.append((g["result"], g["nodes"]))
        except Exception:
            pass  # mid-write new-generation file; disclosed below
print(f"P8-r5410-partial (pre-reclaim snapshot): 15M 4/4 INDET node-exact @{p15[0]['nodes']}; "
      f"30M pp1-2 (dead gen) node-identical result={t30a['result']} nodes={t30a['nodes']}")
if xgen:
    ok = all(x == (t30a["result"], t30a["nodes"]) for x in xgen)
    print(f"P8b-cross-generation-determinism: new-gen pp3/pp4 complete={xgen} vs dead-gen "
          f"{(t30a['result'], t30a['nodes'])}: {'MATCH' if ok else 'MISMATCH'}")
    if not ok:
        bad("P8b cross-generation mismatch on r5410")
else:
    print("P8b: pp3/pp4 absent-or-in-flight at snapshot time (new generation, disclosed; not asserted)")

# P9 k18cal
if not os.path.exists(f"{OUT}/k18cal.gate.ok"):
    bad("P9 k18cal.gate.ok missing")
c1 = gate_pp_row = None
for pp in ("1", "2"):
    txt = open(f"{OUT}/k18cal.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f = m.group(1).split(",")
    if (int(f[5]), int(f[6])) != (2, 2794769):
        bad(f"P9 k18cal.pp{pp} known-answer mismatch")
kt = third_line(f"{OUT}/k18cal.third.txt")
if (kt["result"], kt["nodes"]) != (2, 3206199):
    bad("P9 k18cal.third known-answer mismatch")
print("P9-k18cal: gate 2x result=2 @2,794,769, third result=2 @3,206,199 (fleet pins intact)")

print()
print(f"== lane 5746 preverify v2 (post-reclaim snapshot): WIN {len(wins)} {wins}")
print(f"   LOSS {len(losses)} {losses}")
print(f"   INDEF {len(indef)} {indef}")
print(f"   done rows total: {len(wins)+len(losses)+len(indef)} (r5390..r5409) + r5410 partial")
for l in report_lines:
    print(l)
print(f"\nTOTAL BAD rows: {len(problems)}")
print("Standard 11x11 empty board: UNKNOWN (verdicts NOT consumed, adoption-pending scratch)")
sys.exit(1 if problems else 0)
