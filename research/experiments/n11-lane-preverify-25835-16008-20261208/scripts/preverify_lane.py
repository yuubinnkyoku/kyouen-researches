#!/usr/bin/env python3
"""Independent read-only pre-verify of an n11 lane's raws.

From-scratch parser (does NOT use the lane's assemble/consolidate
scripts). Re-derives, for every row that has raw transcripts:

  - gate verdict from the 4 fresh-cold pass transcripts (+30M
    escalation passes when 15M was 4/4 INDET), checking 4/4
    node-exactness on replay fields 4-8 (legal,is_or,budget,
    result,nodes) and agreement with the r*.done marker,
  - third-impl pair verdict from the A/B transcripts at the
    resolving cap, checking node-identical fields 1-8,10-
    (wall_s field 9 excluded) and agreement with r*.third.done,
  - key consistency vs the pinned probe worklist (key_lo:key_hi
    of the worklist row == key fields in every transcript),
  - two-implementation agreement (gate result == third result).

Read-only: never writes inside the lane directory. Writes only a
report to the path given as argv[2] (outside the lane dir).

Usage: preverify_lane.py <lane_dir> <report_path>

Identical to research/experiments/n11-lane-preverify-25835-23966-20261208/scripts/preverify_lane.py
(commit 1228f1f1, 15:25Z session); byte-copied for reuse on the
14165/15453/14168 orphan lanes.
"""
import os, re, sys

lane = sys.argv[1]
out = sys.argv[2]
odir = os.path.join(lane, "output")
queue = [int(x) for x in open(os.path.join(lane, "queue.txt")).read().split()]

# worklist: row -> (key_lo, key_hi)   (columns: row,...,key_lo,key_hi,...)
wl = {}
with open(os.path.join(lane, "input", "probe-worklist.csv")) as f:
    for line in f:
        p = line.rstrip("\n").split(",")
        if not p or not p[0].isdigit():
            continue
        wl[int(p[0])] = (p[2], p[3])

replay_re = re.compile(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+)$")

def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()

def gate_pass(row, cap, pp):
    p = os.path.join(odir, "r%d.%d.pp%d.out" % (row, cap, pp))
    if not os.path.exists(p):
        return None
    txt = read(p)
    if "# replay_done" not in txt:
        return ("TRUNC", None, None)
    m = None
    for line in txt.splitlines():
        mm = replay_re.match(line)
        if mm:
            m = mm
    if m is None:
        return ("NOPARSE", None, None)
    legal, is_or, budget, result, nodes = m.group(3), m.group(4), m.group(5), m.group(6), m.group(7)
    klo, khi = m.group(9), m.group(10)
    return ("OK", (legal, is_or, budget, result, nodes), (klo, khi))

def third_side(row, side, cap):
    p = os.path.join(odir, "r%d.third.%s.%d" % (row, side, cap))
    if not os.path.exists(p):
        return None
    txt = read(p).strip()
    if not txt:
        return ("EMPTY", None, None)
    line = txt.splitlines()[0]
    f = line.split(",")
    if len(f) < 11 or f[0] != "third":
        return ("NOPARSE", None, None)
    return ("OK", f[1:9] + f[9:], None) if False else ("OK", f, None)

def caps_with(prefix):
    res = []
    for fn in os.listdir(odir):
        if fn.startswith(prefix):
            m = re.search(r"\.(\d+)$", fn)
            if m:
                res.append(int(m.group(1)))
    return sorted(set(res))

rows = []
bad = []
indef_rows = []
for row in queue:
    entry = {"row": row, "key": wl.get(row, ("?", "?"))}
    # ---- gate ----
    gdone = os.path.join(odir, "r%d.done" % row)
    if not os.path.exists(gdone):
        entry["gate"] = "PENDING"
        rows.append(entry)
        continue
    gd = read(gdone).split()
    # gd: result nodes budget [indef]
    gate_indef = len(gd) >= 4 and gd[3] == "indef"
    caps = sorted(set(int(m.group(1)) for fn in os.listdir(odir)
                      for m in [re.match(r"r%d\.(\d+)\.pp1\.out$" % row, fn)] if m))
    caps = [c for c in caps if os.path.exists(os.path.join(odir, "r%d.%d.pp1.out" % (row, c)))]
    verdict = None
    gate_node_exact = True
    key_ok = True
    for cap in caps:
        passes = [gate_pass(row, cap, pp) for pp in (1, 2, 3, 4)]
        if any(p is None for p in passes):
            bad.append("r%d cap %d: missing pass transcript" % (row, cap))
            gate_node_exact = False
            continue
        fields = [p[1] for p in passes]
        for p, pp in zip(passes, (1, 2, 3, 4)):
            if p[0] != "OK":
                bad.append("r%d cap %d pp%d: %s" % (row, cap, pp, p[0]))
                gate_node_exact = False
            if p[2] is not None and entry["key"] != ("?", "?") and p[2] != entry["key"]:
                bad.append("r%d cap %d pp%d: key mismatch %s vs worklist %s" % (row, cap, pp, p[2], entry["key"]))
                key_ok = False
        uniq = set(fields)
        if len(uniq) != 1:
            bad.append("r%d cap %d: passes not node-exact: %s" % (row, cap, uniq))
            gate_node_exact = False
        fl = fields[0]
        if fl is None:
            continue
        legal, is_or, budget, result, nodes = fl
        if int(budget) != cap:
            bad.append("r%d cap %d: transcript budget %s" % (row, cap, budget))
        verdict = (result, nodes, cap)
    if verdict is None:
        bad.append("r%d: no gate verdict derivable" % row)
        entry["gate"] = "BAD"
        rows.append(entry)
        continue
    result, nodes, cap = verdict
    # cross-check .done marker
    if gate_indef:
        if result != "0":
            bad.append("r%d: done=indef but transcript result=%s" % (row, result))
        entry["gate"] = "INDEF@%d" % cap
        indef_rows.append(row)
    else:
        if gd[0] != result or gd[1] != nodes or int(gd[2]) != cap:
            bad.append("r%d: done %s vs transcript %s %s %s" % (row, gd[:3], result, nodes, cap))
        entry["gate"] = "%s@%d" % ("WIN" if result == "1" else "LOSS", cap)
    # ---- third ----
    tdone = os.path.join(odir, "r%d.third.done" % row)
    if not os.path.exists(tdone):
        entry["third"] = "PENDING"
        rows.append(entry)
        continue
    td = read(tdone).split()
    tcaps = caps_with("r%d.third.A." % row)
    if not tcaps:
        bad.append("r%d: third.done but no A transcript" % row)
        entry["third"] = "BAD"
        rows.append(entry)
        continue
    tcap = tcaps[-1]
    a = third_side(row, "A", tcap)
    if a is None or a[0] != "OK":
        bad.append("r%d: third A missing or bad (%s)" % (row, a and a[0]))
        entry["third"] = "BAD"
        rows.append(entry)
        continue
    fa = a[1]
    tresult, tnodes = fa[5], fa[6]
    if tresult == "0" and len(td) >= 4 and td[3] == "indef":
        # protocol: third A INDET at 30M -> third.done "indef", B not run (by design)
        if td[0] == "0" and int(td[2]) == tcap and td[1] == tnodes:
            entry["third"] = "INDEF@%d" % tcap
            entry["third_a_only_ok"] = True
        else:
            bad.append("r%d: third indef marker mismatch %s vs A %s %s %s" % (row, td, tresult, tnodes, tcap))
            entry["third"] = "BAD"
        rows.append(entry)
        continue
    b = third_side(row, "B", tcap)
    if b is None or b[0] != "OK":
        bad.append("r%d: third B missing or bad (%s) with A result=%s" % (row, b and b[0], tresult))
        entry["third"] = "BAD"
        rows.append(entry)
        continue
    fb = b[1]
    # fields 1-8,10- identical (field 9 = wall_s excluded; 0-based: idx 8 excluded)
    for i in range(len(fa)):
        if i == 8:
            continue
        if i < len(fb) and fa[i] != fb[i]:
            bad.append("r%d: third A/B differ at field %d: %s vs %s" % (row, i + 1, fa[i], fb[i]))
    tk = (fa[9], fa[10]) if len(fa) > 10 else ("?", "?")
    if tk != entry["key"]:
        bad.append("r%d: third key %s vs worklist %s" % (row, tk, entry["key"]))
        key_ok = False
    if td[0] != tresult or td[1] != tnodes or int(td[2]) != tcap:
        bad.append("r%d: third.done %s vs transcript %s %s %s" % (row, td[:3], tresult, tnodes, tcap))
    if td[3] != "pair-identical" and td[3] != "indef":
        bad.append("r%d: third.done tag %s" % (row, td[3]))
    entry["third"] = ("INDEF@%d" % tcap) if tresult == "0" else ("WIN@%d" % tcap if tresult == "1" else "LOSS@%d" % tcap)
    # two-impl agreement
    if not gate_indef and result != "0" and tresult != "0" and result != tresult:
        bad.append("r%d: TWO-IMPL CONFLICT gate=%s third=%s" % (row, result, tresult))
    entry["key_ok"] = key_ok
    entry["gate_node_exact"] = gate_node_exact
    rows.append(entry)

done_rows = [r for r in rows if r["gate"] not in ("PENDING",) ]
wins = [r["row"] for r in rows if r["gate"].startswith("WIN")]
losses = [r["row"] for r in rows if r["gate"].startswith("LOSS")]
indefs = [r["row"] for r in rows if r["gate"].startswith("INDEF")]
pending = [r["row"] for r in rows if r["gate"] == "PENDING"]
third_pending = [r["row"] for r in rows if r.get("third") == "PENDING"]
two_impl = [r["row"] for r in rows if r.get("third") and r["gate"] not in ("PENDING",) and "INDEF" not in r["gate"] and "INDEF" not in r.get("third", "") and r.get("third") not in (None, "BAD")]

rep = []
rep.append("# lane independent read-only pre-verify (%s)" % os.path.basename(lane))
rep.append("")
rep.append("From-scratch parser; lane assemble/consolidate scripts NOT used.")
rep.append("Lane dir: %s" % lane)
rep.append("Queue rows: %d (%d..%d)" % (len(queue), queue[0], queue[-1]))
rep.append("")
rep.append("## Gate verdicts re-derived from raw pass transcripts")
rep.append("- rows with gate .done: %d" % len(done_rows))
rep.append("- WIN: %d %s" % (len(wins), wins))
rep.append("- LOSS: %d %s" % (len(losses), losses))
rep.append("- INDEF (gate-indef-30m): %d %s" % (len(indefs), indefs))
rep.append("- PENDING (no .done yet): %d %s" % (len(pending), pending))
rep.append("")
rep.append("## Third-impl pairs")
rep.append("- rows with third .done: %d" % (len(done_rows) - len(third_pending)))
rep.append("- third still pending: %d %s" % (len(third_pending), third_pending))
rep.append("")
rep.append("## Checks")
rep.append("- BAD entries: %d" % len(bad))
for b in bad:
    rep.append("  - %s" % b)
rep.append("")
rep.append("Per-row table (gate | third | key_ok | node_exact):")
for r in rows:
    rep.append("  r%d: %s | %s | key_ok=%s | node_exact=%s" % (
        r["row"], r["gate"], r.get("third", "-"), r.get("key_ok", "-"), r.get("gate_node_exact", "-")))
rep.append("")
rep.append("Verdicts NOT consumed; all rows adoption-pending scratch;")
rep.append("11x11 empty board UNKNOWN. Read-only: lane dir untouched.")

with open(out, "w") as f:
    f.write("\n".join(rep) + "\n")
print("rows=%d bad=%d wins=%d losses=%d indef=%d pending=%d" % (
    len(queue), len(bad), len(wins), len(losses), len(indefs), len(pending)))
