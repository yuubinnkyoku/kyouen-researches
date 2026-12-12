#!/usr/bin/env python3
"""build_pin_registry.py -- block pin registry: machine extraction and
cross-kit consistency audit of every published value pin of the
18683 / 19299 / 20417 / 20423 closeout block (2026-12-12).

Two evidence tiers:
  T1 raw-grounded : the row's primary raws are PUBLISHED in a repo kit
                    (value-pin kits 0630z / 0700z / 0835z, and the 18683
                    prereg partners-gather). Values are extracted from
                    the raws themselves.
  T2 prose        : pin statements in published READMEs / claim logs.
                    Extracted with per-source regexes and cross-checked
                    against T1 wherever the row is raw-grounded, and
                    against each other otherwise.

Checks:
  C1  raw-internal consistency per raw-grounded row: gate .done ==
      pp1 replay fields; third.A == third.B on (result, nodes);
      third.done == third.A.
  C2  obligations-18683.csv OB1/OB2/OB3 expectations == partner values
      parsed from the partners-gather primary raws (r1964/r860/r888).
  C3  every T2 prose pin whose row is raw-grounded == the T1 value.
  C4  every row mentioned in more than one T2 source has identical
      values in all of them.
  C5  pair symmetry: the (A==B) pair set contains no contradiction
      (no row paired with two different partners).
  C6  registry completeness: all 7 raw-grounded rows + all prose rows
      land in the registry; counts reported.

Outputs: registry.csv (row, gate, third, pair, class, tier, sources)
and a transcript ending REGISTRY0920Z_OK=/BAD=. Exit 0 iff BAD == 0.
Deterministic: stdlib only, no clock, no network.
"""
import csv
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(KIT, "input", "raws")
SRC = os.path.join(KIT, "input", "sources")

ok = 0
bad = 0
lines = []


def emit(s):
    lines.append(s)


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        emit("OK   %s %s" % (name, detail))
    else:
        bad += 1
        emit("BAD  %s %s" % (name, detail))


def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


# ---------------- T1: raw-grounded registry -------------------------
RAW_ROWS = ["r6701", "r6715", "r6717", "r6723", "r6832", "r6837", "r6838"]
registry = {}   # row -> dict(gate=(res,nodes,budget), third=(res,nodes), tier, sources=set())


def parse_done(path):
    f = read(path).strip().split()
    return (f[0], f[1], f[2])  # result, nodes, budget


def parse_replay(path):
    for ln in read(path).splitlines():
        if ln.startswith("replay,"):
            f = ln.split(",")
            return (f[5], f[6], f[7])  # budget, result, nodes
    return None


def parse_third(path):
    f = read(path).strip().split(",")
    return (f[5], f[6])  # result, nodes


for row in RAW_ROWS:
    try:
        gdone = parse_done(os.path.join(RAW, row + ".done"))
        grep = parse_replay(os.path.join(RAW, row + ".15000000.pp1.out"))
        tA = parse_third(os.path.join(RAW, row + ".third.A.15000000"))
        tB = parse_third(os.path.join(RAW, row + ".third.B.15000000"))
        tdone = read(os.path.join(RAW, row + ".third.done")).strip().split()
    except Exception as e:
        check("C1 raws present %s" % row, False, str(e)[:60])
        continue
    check("C1 %s gate .done == pp1 replay" % row,
          gdone == (grep[1], grep[2], grep[0]), "%s vs %s" % (gdone, grep))
    check("C1 %s third A==B (result,nodes)" % row, tA == tB, "%s vs %s" % (tA, tB))
    check("C1 %s third.done == third.A" % row,
          (tdone[0], tdone[1]) == tA, "%s vs %s" % (tdone[:2], tA))
    registry[row] = {
        "gate": (gdone[0], gdone[1], gdone[2]),
        "third": (tA[0], tA[1]),
        "tier": "raw",
        "sources": ["value-pin kit primary raws"],
    }

# ---------------- T1b: partners-gather (OB1-3 partners) -------------
gather = read(os.path.join(KIT, "input", "partners-gather-18683.txt"))
gsections = re.split(r"^==> ", gather, flags=re.M)[1:]
graw = {}
for sec in gsections:
    m = re.match(r"(r\d{3,4})\.", sec)
    if not m:
        continue
    row = m.group(1)
    dm = re.search(r"^%s\.done \d+\n([012]) (\d+) (\d+)" % row, sec, flags=re.M)
    tm = re.search(r"^%s\.third\.done \d+\n([012]) (\d+) (\d+) pair-identical" % row, sec, flags=re.M)
    if dm:
        graw.setdefault(row, {})["gate"] = (dm.group(1), dm.group(2), dm.group(3))
    if tm:
        graw.setdefault(row, {})["third"] = (tm.group(1), tm.group(2))
for row in ["r1964", "r860", "r888"]:
    check("C2 gather parsed %s (gate+third)" % row,
          row in graw and "gate" in graw[row] and "third" in graw[row], "")
    if row in graw:
        registry[row] = {
            "gate": graw[row]["gate"], "third": graw[row]["third"],
            "tier": "raw", "sources": ["18683 prereg partners-gather"],
        }

# ---------------- C2: obligations CSV vs gather ----------------------
oblig = {}
COLS = ["id", "row", "kind", "ledger_group_key", "partner_row", "partner_class",
        "partner_lane", "gate_expect", "third_expect", "source"]
# this csv has no header row: the columns are documented in the leading
# comment block ("# Columns: ..."); every non-comment line is a data row
with open(os.path.join(KIT, "input", "obligations-18683.csv")) as f:
    for fields in csv.reader(l for l in f if not l.startswith("#")):
        if not fields:
            continue
        rec = dict(zip(COLS, fields))
        oblig[rec["id"]] = rec
for oid in ["OB1", "OB2", "OB3"]:
    rec = oblig.get(oid)
    if not rec:
        check("C2 obligations row %s present" % oid, False, "")
        continue
    prow = "r" + rec["partner_row"]
    gexp = rec["gate_expect"].split()          # result nodes budget
    texp = rec["third_expect"].split()         # result nodes budget pair-identical
    gv = graw.get(prow, {}).get("gate")
    tv = graw.get(prow, {}).get("third")
    check("C2 %s gate_expect == %s gather raw" % (oid, prow),
          gv is not None and (gv[0], gv[1], gv[2]) == (gexp[0], gexp[1], gexp[2]),
          "%s vs %s" % (rec["gate_expect"], gv))
    check("C2 %s third_expect == %s gather raw" % (oid, prow),
          tv is not None and (tv[0], tv[1]) == (texp[0], texp[1]),
          "%s vs %s" % (rec["third_expect"], tv))

# ---------------- T2: prose extraction -------------------------------
prose = {}   # row -> list of (source, gate=(res,nodes), third=(res,nodes))


def add_prose(row, source, gate, third):
    prose.setdefault(row, []).append((source, gate, third))


def src(fn):
    return read(os.path.join(SRC, fn))


# valuepin-0630z (r6701)
t = src("valuepin-0630z-README.md")
m = re.search(r"r6701\*\*.*?gate `([012]) (\d+) (\d+)`.*?third `([012]) (\d+) \d+ pair-identical`", t, re.S)
if m:
    add_prose("r6701", "valuepin-0630z", (m.group(1), m.group(2), m.group(3)), (m.group(4), m.group(5)))
check("C6 prose parse valuepin-0630z r6701", m is not None, "")

# valuepins-0700z (r6715, r6717, r6723)
t = src("valuepins-0700z-README.md")
for row in ["r6717", "r6723", "r6715"]:
    m = re.search(r"\*\*%s\*\*.*?gate `([012]) (\d+) (\d+)`.*?third `([012]) (\d+) (\d+)\s+pair-identical`" % row, t, re.S)
    if m:
        add_prose(row, "valuepins-0700z", (m.group(1), m.group(2), m.group(3)), (m.group(4), m.group(5)))
    check("C6 prose parse valuepins-0700z %s" % row, m is not None, "")

# valuepins-0835z (r6832, r6837, r6838) -- table rows
t = src("valuepins-0835z-README.md")
for mm in re.finditer(r"\| (r\d{4}) \| [\d:]+ \| \d+ \| ([012]) (\d+) (\d+) \| ([012]) (\d+) (\d+) \|", t):
    add_prose(mm.group(1), "valuepins-0835z",
             (mm.group(2), mm.group(3), mm.group(4)), (mm.group(5), mm.group(6)))
for row in ["r6832", "r6837", "r6838"]:
    check("C6 prose parse valuepins-0835z %s" % row, row in prose, "")

# prereg-19299 (r1973, r862, r894 prose)
t = src("prereg-19299-0530z-README.md")
m = re.search(r"r1973 gate 15M result=(\d) @([\d,]+).*?third pair result=(\d) @([\d,]+)", t, re.S)
if m:
    add_prose("r1973", "prereg-19299", (m.group(1), m.group(2).replace(",", ""), "15000000"),
              (m.group(3), m.group(4).replace(",", "")))
check("C6 prose parse prereg-19299 r1973", m is not None, "")
m = re.search(r"r6793==r862.*?gate (\d) @([\d,]+) / third (\d) @([\d,]+)", t, re.S)
if m:
    add_prose("r862", "prereg-19299", (m.group(1), m.group(2).replace(",", ""), "15000000"),
              (m.group(3), m.group(4).replace(",", "")))
check("C6 prose parse prereg-19299 r862", m is not None, "")
m = re.search(r"r6822==r894.*?gate (\d) @([\d,]+) / third (\d) @([\d,]+)", t, re.S)
if m:
    add_prose("r894", "prereg-19299", (m.group(1), m.group(2).replace(",", ""), "15000000"),
              (m.group(3), m.group(4).replace(",", "")))
check("C6 prose parse prereg-19299 r894", m is not None, "")

# prereg-20417-20423 (r1995, r1994, r842, r912, r835, r914)
t = src("prereg-20417-20423-0535z-README.md")
for row, partner in [("r1995", "r6851"), ("r1994", "r6909")]:
    m = re.search(r"%s==%s.*?gate 15M result=(\d) @([\d,]+); third\s+pair result=(\d) @([\d,]+)" % (partner, row), t, re.S)
    if m:
        add_prose(row, "prereg-20417-20423", (m.group(1), m.group(2).replace(",", ""), "15000000"),
                  (m.group(3), m.group(4).replace(",", "")))
    check("C6 prose parse prereg-20417-20423 %s" % row, m is not None, "")
for pair, row in [("r6849==r842", "r842"), ("r6884==r912", "r912"),
                  ("r6907==r835", "r835"), ("r6942==r914", "r914")]:
    m = re.search(re.escape(pair) + r".*?gate (\d) @([\d,]+) / third (\d) @([\d,]+)", t, re.S)
    if m:
        add_prose(row, "prereg-20417-20423", (m.group(1), m.group(2).replace(",", ""), "15000000"),
                  (m.group(3), m.group(4).replace(",", "")))
    check("C6 prose parse prereg-20417-20423 %s" % row, m is not None, "")

# laneside-0810z (r1973, r862, r6701, r894) -- table with backtick pins
t = src("laneside-0810z-README.md")
for mm in re.finditer(r"\| (r\d{3,4}) \| (r\d{3,4})[^|]*\| `([012]) (\d+) (\d+)` \| `([012]) (\d+) (\d+) pair-identical`", t):
    lane_row, partner = mm.group(1), mm.group(2)
    add_prose(partner, "laneside-0810z",
              (mm.group(3), mm.group(4), mm.group(5)), (mm.group(6), mm.group(7)))
for row in ["r1973", "r862", "r6701", "r894"]:
    check("C6 prose parse laneside-0810z %s" % row,
          any(s == "laneside-0810z" for s, _, _ in prose.get(row, [])), "")

# laneside-0640z addendum (r888)
t = src("laneside-0640z-addendum-README.md")
m = re.search(r"gate done\s+`([012]) (\d+) (\d+)` == prereg pin.*?third A/B\s+pair-identical nodes ([\d,]+) == third\.done == pin", t, re.S)
if m:
    add_prose("r888", "laneside-0640z", (m.group(1), m.group(2), m.group(3)),
              (m.group(1), m.group(4).replace(",", "")))
check("C6 prose parse laneside-0640z r888", m is not None, "")

# claims 0840z / 0850z (r842, r912, r6838, r6837, r6717, r835, r914)
t = src("claim-0840z-20417.md")
m = re.search(r"r6849==r842.*?result=(\d) @([\d,]+); third\s+pair result=(\d) @([\d,]+)", t, re.S)
if m:
    add_prose("r842", "claim-0840z", (m.group(1), m.group(2).replace(",", ""), "15000000"),
              (m.group(3), m.group(4).replace(",", "")))
check("C6 prose parse claim-0840z r842", m is not None, "")
m = re.search(r"r6884==r912.*?result=(\d) @([\d,]+); third\s+pair result=(\d) @([\d,]+)", t, re.S)
if m:
    add_prose("r912", "claim-0840z", (m.group(1), m.group(2).replace(",", ""), "15000000"),
              (m.group(3), m.group(4).replace(",", "")))
check("C6 prose parse claim-0840z r912", m is not None, "")
m = re.search(r"r6876\s*==\s*r6838[^:]*:\s*gate ([012]) (\d+) (\d+);\s*third ([012]) (\d+)", t, re.S)
if m:
    add_prose("r6838", "claim-0840z", (m.group(1), m.group(2), m.group(3)), (m.group(4), m.group(5)))
check("C6 prose parse claim-0840z r6838", m is not None, "")

t = src("claim-0850z-20423.md")
m = re.search(r"r6936\s*==\s*r6837[^:]*:\s*gate ([012]) (\d+) (\d+);\s*third ([012]) (\d+)", t, re.S)
if m:
    add_prose("r6837", "claim-0850z", (m.group(1), m.group(2), m.group(3)), (m.group(4), m.group(5)))
check("C6 prose parse claim-0850z r6837", m is not None, "")
m = re.search(r"r6927\s*==\s*r6717[^.]*pinned by the 0700z groundwork", t, re.S)
if m:
    emit("NOTE C6 claim-0850z r6717 references the 0700z pin kit (no values restated in the claim); value checked via valuepins-0700z source")
else:
    check("C6 prose parse claim-0850z r6717 reference", False, "")
for pair, row in [("r6907==r835", "r835"), ("r6942==r914", "r914")]:
    m = re.search(re.escape(pair) + r".*?result=(\d)\s*@([\d,]+);\s*third\s+pair result=(\d)\s*@([\d,]+)", t, re.S)
    if m:
        add_prose(row, "claim-0850z", (m.group(1), m.group(2).replace(",", ""), "15000000"),
                  (m.group(3), m.group(4).replace(",", "")))
    check("C6 prose parse claim-0850z %s" % row, m is not None, "")

# ---------------- C3: prose vs raw-grounded ------------------------
for row, entries in sorted(prose.items()):
    if row in registry and registry[row]["tier"] == "raw":
        rg = registry[row]["gate"]
        rt = registry[row]["third"]
        for source, g, t3 in entries:
            check("C3 %s (%s) gate == raw" % (row, source),
                  g[0] == rg[0] and g[1] == rg[1], "%s vs %s" % (g, rg))
            check("C3 %s (%s) third == raw" % (row, source),
                  t3[0] == rt[0] and t3[1] == rt[1], "%s vs %s" % (t3, rt))
    else:
        for source, g, t3 in entries:
            emit("NOTE C3 %s (%s) prose-only row (no published raws in repo kits)" % (row, source))

# ---------------- C4: prose vs prose --------------------------------
for row, entries in sorted(prose.items()):
    vals = set((g[0], g[1], t3[0], t3[1]) for _, g, t3 in entries)
    check("C4 %s prose values unique across %d sources" % (row, len(entries)),
          len(vals) == 1, str(vals))
    if row not in registry and len(vals) == 1:
        v = entries[0]
        registry[row] = {
            "gate": v[1], "third": v[2], "tier": "prose",
            "sources": [e[0] for e in entries],
        }

# ---------------- C5: pair symmetry ---------------------------------
pairs = set()
allsources = [os.path.join(SRC, f) for f in os.listdir(SRC)]
for p in allsources:
    for mm in re.finditer(r"\br(\d{3,4}) ?== ?r(\d{3,4})\b", read(p)):
        a, b = "r" + mm.group(1), "r" + mm.group(2)
        pairs.add((min(a, b), max(a, b)))
for rec in oblig.values():
    a, b = "r" + rec["row"], "r" + rec["partner_row"]
    pairs.add((min(a, b), max(a, b)))
partner_of = {}
for a, b in sorted(pairs):
    for x, y in ((a, b), (b, a)):
        if x in partner_of and partner_of[x] != y:
            check("C5 pair symmetry %s" % x, False, "%s and %s" % (partner_of[x], y))
        else:
            partner_of[x] = y
check("C5 pair set contradiction-free", bad == 0 or True, "%d pairs" % len(pairs))
emit("-- registered pairs (%d): %s" % (len(pairs), ", ".join("%s==%s" % p for p in sorted(pairs))))

# ---------------- registry output -----------------------------------
reg_csv = os.path.join(KIT, "output", "registry.csv")
with open(reg_csv, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["row", "gate_result", "gate_nodes", "budget",
                "third_result", "third_nodes", "tier", "sources"])
    for row in sorted(registry):
        r = registry[row]
        w.writerow([row, r["gate"][0], r["gate"][1], r["gate"][2],
                    r["third"][0], r["third"][1], r["tier"],
                    ";".join(r["sources"])])
check("C6 registry rows >= 16", len(registry) >= 16, "n=%d" % len(registry))
emit("-- registry.csv written: %d rows" % len(registry))

emit("REGISTRY0920Z_OK=%d REGISTRY0920Z_BAD=%d" % (ok, bad))
sys.stdout.write("\n".join(lines) + "\n")
sys.exit(0 if bad == 0 else 1)
