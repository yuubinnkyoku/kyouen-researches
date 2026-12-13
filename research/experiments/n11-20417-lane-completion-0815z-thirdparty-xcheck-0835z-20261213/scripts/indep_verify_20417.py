#!/usr/bin/env python3
"""indep_verify_20417.py -- third-party independent re-derivation of the class-20417
lane completion (kit n11-20417-lane-completion-0815z-20261213, commit 3451e4d4).

Written by a fresh session from the kit README + raw file formats ONLY.
No code sharing with the published assemble_lane20417.py / consolidate_lane20417.py.

Axes:
  A. per-row gate battery: 4 passes node-exact (legal,is_or,budget,result,nodes),
     escalation logic, .done marker consistency, key/lo/hi agreement with pinned facts.
  B. third-impl pair: A/B node-identical excluding wallS (field index 8),
     legal declared==derived==facts, stones=5, two-impl verdict agreement,
     .third.done consistency.
  C. published results CSV field-by-field (58 rows x 6 derived fields).
  D. k18cal pins (gate x2 + third prefix).
  E. OB pins vs partner lane raws (r6849==r842, r6884==r912, r6876==r6838).
  F. gather fidelity: kit gather vs live lane output (byte compare per embedded file).
  G. census: win/loss/indef.
"""
import os, sys, hashlib

LANE = "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane"
OUT = os.path.join(LANE, "output")
FACTS = os.path.join(LANE, "input", "rows6840-6897-facts.txt")
KIT = "/home/user/kwork/xcheck20417/kit"
ROWS = list(range(6840, 6898))
CAPS = ["15000000", "30000000"]

problems = []
def bad(msg):
    problems.append(msg)

def read_lines(path):
    with open(path, "r", errors="replace") as f:
        return f.read().splitlines()

def gate_replay(row, cap, p):
    path = os.path.join(OUT, "r%d.%s.pp%d.out" % (row, cap, p))
    if not os.path.exists(path):
        return None
    for ln in read_lines(path):
        if ln.startswith("replay,"):
            t = ln.split(",")
            # t: replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            return {"stones": t[2], "legal": t[3], "is_or": t[4], "budget": t[5],
                    "result": t[6], "nodes": t[7], "lo": t[9], "hi": t[10]}
    return None

def third_line(row, which, cap):
    path = os.path.join(OUT, "r%d.third.%s.%s" % (row, which, cap))
    if not os.path.exists(path):
        return None
    for ln in read_lines(path):
        if ln.startswith("third,"):
            return ln
    return None

def third_keyfields(ln):
    t = ln.split(",")
    # third,row,stones,legal_dec,legal_der,res,nodes,leaf,wallS,lo,hi,status,...
    return {"row": t[1], "stones": t[2], "legal_dec": t[3], "legal_der": t[4],
            "result": t[5], "nodes": t[6], "lo": t[9], "hi": t[10]}, t

# ---- facts ----
facts = {}
for ln in read_lines(FACTS):
    row, key, legal = ln.split(",")
    lo, hi = key.split(":")
    facts[int(row)] = (lo, hi, int(legal))
assert len(facts) == 58 and sorted(facts) == ROWS, "facts rows mismatch"

# ---- published CSV ----
csv = {}
with open(os.path.join(KIT, "output/results-gate-20417.csv")) as f:
    hdr = f.readline()
    for ln in f:
        t = ln.strip().split(",")
        csv[int(t[0])] = {"key": t[1], "legal": int(t[2]), "cap": t[3], "verdict": t[4],
                          "nodes": t[5], "tverdict": t[6], "tnodes": t[7], "tcap": t[8], "tpair": t[9]}
assert len(csv) == 58

# ---- A+B+C per-row ----
census = {"1": 0, "2": 0, "0": 0}
csv_mismatch = 0
for row in ROWS:
    lo, hi, legal = facts[row]
    # gate battery
    gres, gnodes, gcap = None, None, None
    for cap in CAPS:
        passes = [gate_replay(row, cap, p) for p in (1, 2, 3, 4)]
        if any(x is None for x in passes):
            if gres is None and cap == "15000000":
                bad("r%d: gate 15M passes incomplete" % row)
            break
        sigs = set((x["legal"], x["is_or"], x["budget"], x["result"], x["nodes"]) for x in passes)
        if len(sigs) != 1:
            bad("r%d: gate %s NOT node-exact: %s" % (row, cap, sigs))
            break
        g = passes[0]
        if g["stones"] != "5":
            bad("r%d: gate stones=%s != 5" % (row, g["stones"]))
        if g["lo"] != lo or g["hi"] != hi:
            bad("r%d: gate key %s:%s != facts %s:%s" % (row, g["lo"], g["hi"], lo, hi))
        if int(g["legal"]) != legal:
            bad("r%d: gate legal %s != facts %d" % (row, g["legal"], legal))
        if g["result"] != "0":
            gres, gnodes, gcap = g["result"], g["nodes"], cap
            break
        # INDET at this cap -> escalate; at 30M -> indef
        if cap == "30000000":
            gres, gnodes, gcap = "0", g["nodes"], cap
    if gres is None:
        bad("r%d: no decisive gate result" % row)
        continue
    # .done marker
    dpath = os.path.join(OUT, "r%d.done" % row)
    if not os.path.exists(dpath):
        bad("r%d: .done missing" % row)
    else:
        dt = read_lines(dpath)[0].split()
        # format: result nodes cap [indef]
        if not (dt[0] == gres and dt[1] == gnodes and dt[2] == gcap):
            bad("r%d: .done %s != derived %s %s %s" % (row, dt, gres, gnodes, gcap))
        if (dt[0] == "0") != (len(dt) >= 4 and dt[3] == "indef"):
            bad("r%d: .done indef flag inconsistent: %s" % (row, dt))
    # third pair
    tres, tnodes, tcap = None, None, None
    for cap in CAPS:
        a = third_line(row, "A", cap)
        if a is None:
            continue
        af, at = third_keyfields(a)
        if af["result"] in ("1", "2"):
            b = third_line(row, "B", cap)
            if b is None:
                bad("r%d: third B missing at cap %s" % (row, cap))
                break
            bf, bt = third_keyfields(b)
            # node-identical excluding wallS (index 8)
            if at[:8] + at[9:] != bt[:8] + bt[9:]:
                bad("r%d: third pair mismatch at cap %s" % (row, cap))
            if af["stones"] != "5" or bf["stones"] != "5":
                bad("r%d: third stones != 5" % row)
            if af["legal_dec"] != str(legal) or af["legal_der"] != str(legal):
                bad("r%d: third legal %s/%s != %d" % (row, af["legal_dec"], af["legal_der"], legal))
            if af["lo"] != lo or af["hi"] != hi:
                bad("r%d: third key mismatch" % row)
            tres, tnodes, tcap = af["result"], af["nodes"], cap
            break
        if cap == "30000000":
            tres, tnodes, tcap = "0", af["nodes"], cap
    if tres is None:
        bad("r%d: no third measurement" % row)
        continue
    # third.done marker
    tpath = os.path.join(OUT, "r%d.third.done" % row)
    if not os.path.exists(tpath):
        bad("r%d: .third.done missing" % row)
    else:
        tt = read_lines(tpath)[0].split()
        if not (tt[0] == tres and tt[1] == tnodes and tt[2] == tcap):
            bad("r%d: .third.done %s != derived %s %s %s" % (row, tt, tres, tnodes, tcap))
    # two-impl agree
    if gres in ("1", "2") and tres in ("1", "2") and gres != tres:
        bad("r%d: two-impl DISAGREE gate=%s third=%s" % (row, gres, tres))
    census[tres] = census.get(tres, 0) + 1
    # CSV field-by-field
    c = csv[row]
    if c["key"] != lo + ":" + hi or c["legal"] != legal or c["cap"] != gcap \
       or c["verdict"] != gres or c["nodes"] != gnodes \
       or c["tverdict"] != tres or c["tnodes"] != tnodes or c["tcap"] != tcap \
       or c["tpair"] != "identical":
        bad("r%d: CSV mismatch: published %s vs derived %s" % (row, c,
            (lo + ":" + hi, legal, gcap, gres, gnodes, tres, tnodes, tcap)))
        csv_mismatch += 1

# ---- D. k18cal ----
for p in (1, 2):
    g = gate_replay(0, "15000000", p) if False else None
k = []
for p in (1, 2):
    path = os.path.join(OUT, "k18cal.pp%d.out" % p)
    got = None
    for ln in read_lines(path):
        if ln.startswith("replay,"):
            t = ln.split(",")
            got = ",".join(t[3:8])
    k.append(got)
if k[0] != "88,0,15000000,2,2794769" or k[0] != k[1]:
    bad("k18cal gate pins mismatch: %s" % k)
t3 = read_lines(os.path.join(OUT, "k18cal.third.txt"))[0]
if not t3.startswith("third,k18cal,5,88,88,2,3206199,1825665"):
    bad("k18cal third prefix mismatch: %s" % t3[:60])

# ---- E. OB pins vs partner raws ----
def pin_check(row_a, lane_b, row_b, label):
    # gate 15M 4 passes + third pair, node-exact cross-lane
    ga = [gate_replay(row_a, "15000000", p) for p in (1, 2, 3, 4)]
    gb = []
    for p in (1, 2, 3, 4):
        path = os.path.join(lane_b, "output", "r%d.15000000.pp%d.out" % (row_b, p))
        got = None
        if os.path.exists(path):
            for ln in read_lines(path):
                if ln.startswith("replay,"):
                    t = ln.split(",")
                    got = {"legal": t[3], "is_or": t[4], "budget": t[5], "result": t[6], "nodes": t[7]}
        gb.append(got)
    if any(x is None for x in ga + gb):
        bad("%s: raws missing" % label)
        return
    sa = set((x["legal"], x["is_or"], x["budget"], x["result"], x["nodes"]) for x in ga)
    sb = set((x["legal"], x["is_or"], x["budget"], x["result"], x["nodes"]) for x in gb)
    if not (len(sa) == 1 and sa == sb):
        bad("%s: gate cross-lane mismatch %s vs %s" % (label, sa, sb))
        return
    ta = third_line(row_a, "A", "15000000")
    tb_ln = None
    path = os.path.join(lane_b, "output", "r%d.third.A.15000000" % row_b)
    if os.path.exists(path):
        for ln in read_lines(path):
            if ln.startswith("third,"):
                tb_ln = ln
    if ta is None or tb_ln is None:
        bad("%s: third raws missing" % label)
        return
    if ta.split(",")[5:7] != tb_ln.split(",")[5:7]:
        bad("%s: third verdict/nodes mismatch %s vs %s" % (label, ta.split(",")[5:7], tb_ln.split(",")[5:7]))

KR = "/home/user/knowledge/kyouen-research"
pin_check(6849, KR + "/_n11-153rd-class16901-lane", 842, "OB r6849==r842")
pin_check(6884, KR + "/_n11-153rd-class19749-lane", 912, "OB r6884==r912")
pin_check(6876, KR + "/_n11-181st-class19299-lane", 6838, "MUTUAL r6876==r6838")

# ---- F. gather fidelity ----
gather_path = os.path.join(KIT, "input/lane-output-gather-20417.txt")
with open(gather_path, "rb") as f:
    gdata = f.read().decode("utf-8", errors="replace")
sections = {}
cur = None
for ln in gdata.split("\n"):
    if ln.startswith("==> "):
        rest = ln[4:]
        name = rest.rsplit(" ", 1)[0]
        cur = name
        sections[cur] = []
    elif cur is not None:
        sections[cur].append(ln)
gfail = 0
for name, lines in sections.items():
    live = os.path.join(OUT, name)
    if not os.path.exists(live):
        bad("gather: live file missing %s" % name)
        gfail += 1
        continue
    with open(live, "rb") as f:
        live_txt = f.read().decode("utf-8", errors="replace")
    emb = "\n".join(lines)
    if emb.endswith("\n"):
        emb = emb[:-1]
    if live_txt != emb and live_txt.rstrip("\n") != emb.rstrip("\n"):
        bad("gather: content mismatch %s" % name)
        gfail += 1

# ---- G. verdict ----
print("indep_verify_20417: rows=58 census win=%d loss=%d indef=%d" % (census.get("1", 0), census.get("2", 0), census.get("0", 0)))
print("gather files=%d gfail=%d csv_mismatch=%d" % (len(sections), gfail, csv_mismatch))
print("problems=%d" % len(problems))
for p in problems[:20]:
    print("PROBLEM: " + p)
print("INDEP20417_%s" % ("OK" if not problems else "BAD"))
sys.exit(0 if not problems else 1)
