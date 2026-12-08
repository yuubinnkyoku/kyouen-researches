#!/usr/bin/env python3
"""Independent second-host re-parse of the 244th host kit
(class-15453 segment 1561-1615 battery closeout, 55 rows).

Written from scratch by the 2026-12-08 ~22:4xZ long-term-lane session.
No code shared with the kit's own assemble_lane15453.py (never read).
All verdicts are re-derived from the kit's raw transcripts and
cross-checked against the kit's own consolidated claims, including the
two external resolution batteries (r1572 100M from the 242nd kit,
r1564 60M from the 234th kit) and their cross-kit sha pins.

Local layout (this host):
- KIT = /home/user/kwork244/kit : all 91 kit files fetched from main
  via the GitHub API (89 byte-exact vs MANIFEST; 2 zero-byte .err
  files are unfetchable via the API and are disclosed as empty-sha
  pins, 241st-precedent convention).
- WORKLIST = /home/user/kwork244/probe-worklist.csv : fleet copy of the
  3.6MB probe worklist (sha 202992f5434aeeaa...), cp'd from the
  persistent knowledge mount before parsing.
- /home/user/kwork244/third60m-234th.log : the 234th kit's original
  third60m.log (421B, sha 45105295...), fetched from main earlier in
  this session for the cross-kit superset check.
- The 242nd/234th pin tables embedded below were taken from those
  kits' MANIFEST-sha256 files fetched from main (publisher-amended
  k18cal.pp2.out value 5adcbadc... included).

Exit code 0 iff REPARSE_BAD == 0.
"""
import hashlib
import re
import sys
from collections import defaultdict

KIT = "/home/user/kwork244/kit"
WORKLIST = "/home/user/kwork244/probe-worklist.csv"
ROWS = list(range(1561, 1616))
CAP15, CAP30 = 15000000, 30000000
EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

fails = []
notes = []


def check(name, cond, detail=""):
    if cond:
        print(f"PASS {name} {detail}")
    else:
        print(f"FAIL {name} {detail}")
        fails.append(f"{name}: {detail}")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read(path):
    with open(f"{KIT}/{path}", "r") as f:
        return f.read()


# ---------------------------------------------------------------- V0 pins
manifest = {}
for line in read("MANIFEST-sha256").splitlines():
    if line.strip():
        sha, rel = line.split(None, 1)
        manifest[rel.strip()] = sha
pin_ok = 0
pin_bad = []
missing_empty = []
for rel, sha in manifest.items():
    try:
        if sha256_file(f"{KIT}/{rel}") == sha:
            pin_ok += 1
        else:
            pin_bad.append(rel)
    except OSError:
        # 0-byte files are unfetchable via patch restore; they are
        # disclosed as empty-sha pins (241st-precedent convention).
        if sha == EMPTY_SHA:
            missing_empty.append(rel)
        else:
            pin_bad.append(rel + " (missing, non-empty pin)")
check("V0.manifest-pins",
      len(manifest) == 91 and not pin_bad
      and sorted(missing_empty) == [
          "output/r1572-100m-battery/k18cal.pp1.err",
          "output/r1572-100m-battery/k18cal.pp2.err"],
      f"{pin_ok}/91 byte-exact + {len(missing_empty)} disclosed "
      f"0-byte empty-sha pins" + (f" bad={pin_bad}" if pin_bad else ""))

# ---------------------------------------------------------- V1 queue/facts
queue = [int(x) for x in read("queue.txt").split()]
check("V1.queue", queue == ROWS, f"{len(queue)} rows 1561..1615 ordered")

facts = {}
for line in read("input/rows1561-1615-facts.txt").splitlines():
    if line.strip():
        row, key, legal = line.split(",")
        facts[int(row)] = (key, int(legal))
check("V1.facts", sorted(facts) == ROWS, f"{len(facts)} rows")

inp_bad = []
for r in ROWS:
    f = read(f"input/r{r}.input.csv").strip()
    parts = f.split(",")
    lo, hi, legal = parts[3], parts[4], int(parts[5])
    if facts[r][0] != f"{lo}:{hi}" or facts[r][1] != legal:
        inp_bad.append(r)
    if parts[0] != "target" or parts[1] != "0" or parts[2] != "5":
        inp_bad.append(f"r{r}-prefix")
check("V1.facts-vs-input", not inp_bad, f"55/55 field-exact" +
      (f" bad={inp_bad}" if inp_bad else ""))

k18 = read("input/k18.input.csv").strip()
check("V1.k18-input-pin",
      sha256_file(f"{KIT}/input/k18.input.csv") ==
      "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629"
      and k18 == "target,0,5,1152921504606848033,268435456,88,0,0,0,0,0",
      "fleet pin 40a6aa78...")

# ------------------------------------------------- V2 gate re-derivation
parts123 = [read(f"output/raw-gate-passes.txt.part{i}of3") for i in (1, 2, 3)]
check("V2.split-linecounts",
      all(len(p.splitlines()) == 352 for p in parts123),
      "352+352+352=1056 line-aligned")
gate_lines = "".join(parts123).splitlines()

passes = defaultdict(list)   # row -> list of (cap, pp, fields)
for ln in gate_lines:
    m = re.match(r"^r(\d+),(\d+),(pp\d),replay,(.*)$", ln)
    if not m:
        continue
    row, cap, pp, rest = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
    f = rest.split(",")
    # id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    passes[row].append((cap, pp, {
        "id": int(f[0]), "stones": int(f[1]), "legal": int(f[2]),
        "is_or": int(f[3]), "budget": int(f[4]), "result": int(f[5]),
        "nodes": int(f[6]), "key_lo": f[8], "key_hi": f[9]}))

gate = {}   # row -> (cap, result, nodes); result 0 = INDET
gate_bad = []
extra_pass_rows = []
for r in ROWS:
    ps = passes.get(r, [])
    p15 = [p for p in ps if p[0] == CAP15]
    p30 = [p for p in ps if p[0] == CAP30]
    if len(p15) != 4 or len(ps) not in (4, 8):
        extra_pass_rows.append((r, len(ps)))
        continue
    tup15 = {(p["result"], p["nodes"], p["legal"], p["budget"],
              p["key_lo"], p["key_hi"]) for _, _, p in p15}
    if len(tup15) != 1:
        gate_bad.append((r, "15M passes not node-exact"))
        continue
    t = tup15.pop()
    if t[0] == 0:
        # INDET at 15M -> must have a 30M battery
        if len(p30) != 4:
            gate_bad.append((r, "missing 30M battery"))
            continue
        tup30 = {(p["result"], p["nodes"], p["legal"], p["budget"],
                  p["key_lo"], p["key_hi"]) for _, _, p in p30}
        if len(tup30) != 1:
            gate_bad.append((r, "30M passes not node-exact"))
            continue
        t30 = tup30.pop()
        gate[r] = (CAP30, t30[0], t30[1])   # result may stay 0 (r1572)
    else:
        if p30:
            gate_bad.append((r, "unexpected 30M passes"))
            continue
        gate[r] = (CAP15, t[0], t[1])
    if f"{p15[0][2]['key_lo']}:{p15[0][2]['key_hi']}" != facts[r][0] \
            or p15[0][2]["legal"] != facts[r][1]:
        gate_bad.append((r, "gate key/legal vs facts"))
    if p15[0][2]["budget"] != CAP15:
        gate_bad.append((r, "budget != cap"))

check("V2.gate-4pass-node-exact", not gate_bad and not extra_pass_rows
      and len(gate) == 55,
      f"55/55 rows derived" +
      (f" bad={gate_bad + extra_pass_rows[:5]}" if (gate_bad or extra_pass_rows) else ""))
unknown_gate_rows = sorted(set(passes) - set(ROWS))
check("V2.gate-unknown-rows", not unknown_gate_rows, f"extra={unknown_gate_rows}")

ESC_EXPECTED = [1564, 1571, 1572, 1585, 1590, 1593, 1594, 1596, 1597, 1604, 1606]
esc30 = sorted(r for r in ROWS if gate[r][0] == CAP30)
check("V2.escalations", esc30 == ESC_EXPECTED,
      f"11 gate-30M rows={esc30}")
check("V2.r1572-gate-indef-30m",
      gate[1572] == (CAP30, 0, 30000000),
      "r1572 30M 4/4 INDET nodes=30,000,000 (budget hit) -> external 100M")
check("V2.r1564-gate-win-30m",
      gate[1564] == (CAP30, 1, 26023001),
      "r1564 30M 4/4 WIN(1) @26,023,001")

# ------------------------------------------------- V3 third re-derivation
third = defaultdict(list)   # row -> list of dicts
for ln in read("output/raw-third.txt").splitlines():
    m = re.match(r"^r(\d+),(\d+),([AB]),third,(.*)$", ln)
    if not m:
        continue
    row, cap, side, rest = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
    f = rest.split(",")
    # id,stones,legal1,legal2,result,nodes,second,wall_s,key_lo,key_hi,marker,...
    third[row].append({
        "cap": cap, "side": side, "id": int(f[0]), "stones": int(f[1]),
        "legal1": int(f[2]), "legal2": int(f[3]), "result": int(f[4]),
        "nodes": int(f[5]), "second": int(f[6]), "key_lo": f[8],
        "key_hi": f[9], "marker": f[10]})

third_res = {}
third_bad = []
for r in ROWS:
    entries = third.get(r, [])
    clean = [e for e in entries if e["marker"] == "clean"]
    runlimit = [e for e in entries if e["marker"].startswith("runlimit")]
    a = [e for e in clean if e["side"] == "A"]
    b = [e for e in clean if e["side"] == "B"]
    if r in (1564, 1572):
        # no in-lane clean pair: gate-INDET (r1572) or third runlimit at
        # the resolving cap (r1564); expect exactly 2 A-side runlimit
        # lines (15M then 30M), no B, no clean
        if len(entries) != 2 or len(runlimit) != 2 or clean \
                or any(e["side"] != "A" for e in entries):
            third_bad.append((r, f"expected 2 A-runlimit lines, got {len(entries)}"))
            continue
        caps_ok = sorted(e["cap"] for e in entries) == [CAP15, CAP30] \
            and all(e["result"] == 0 and e["nodes"] == e["cap"] + 1
                   for e in entries)
        if not caps_ok:
            third_bad.append((r, "runlimit caps/results malformed"))
        continue
    if len(a) != 1 or len(b) != 1:
        third_bad.append((r, f"A={len(a)} B={len(b)}"))
        continue
    ea, eb = a[0], b[0]
    if (ea["cap"], ea["result"], ea["nodes"], ea["second"]) != \
            (eb["cap"], eb["result"], eb["nodes"], eb["second"]):
        third_bad.append((r, "A/B not node-identical"))
        continue
    if ea["result"] != gate[r][1]:
        third_bad.append((r, f"third result {ea['result']} != gate {gate[r][1]}"))
        continue
    if f"{ea['key_lo']}:{ea['key_hi']}" != facts[r][0] or ea["legal1"] != facts[r][1]:
        third_bad.append((r, "third key/legal vs facts"))
        continue
    third_res[r] = (ea["cap"], ea["result"], ea["nodes"])
    # runlimit lines allowed only as side-A pre-attempts at a cap at or
    # below the resolving cap, result=0, nodes=cap+1
    for e in runlimit:
        if not (e["cap"] <= max(ea["cap"], gate[r][0]) and e["result"] == 0
                and e["nodes"] == e["cap"] + 1 and e["side"] == "A"):
            third_bad.append((r, f"unexpected runlimit {e}"))
    # cap rule: third pair at the gate resolving cap; a pair at a higher
    # cap is legal only if the third A attempt at the gate cap hit the
    # run limit (third-side cap escalation, e.g. r1610)
    if ea["cap"] != gate[r][0]:
        if not any(e["cap"] == gate[r][0] and e["marker"].startswith("runlimit")
                  for e in runlimit):
            third_bad.append((r, f"third cap {ea['cap']} != gate cap "
                                f"{gate[r][0]} without runlimit at gate cap"))

check("V3.third-pairs", not third_bad,
      f"{len(third_res)}/53 A/B node-identical @resolving cap "
      f"(r1564/r1572 external)" +
      (f" bad={third_bad[:5]}" if third_bad else ""))
unknown_third_rows = sorted(set(third) - set(ROWS))
check("V3.third-unknown-rows", not unknown_third_rows, f"extra={unknown_third_rows}")
nlines = sum(len(v) for v in third.values())
check("V3.third-line-structure", nlines == 120,
      f"{nlines} third lines = 43x2 @15M + 9x3 gate-esc + r1610x3 "
      f"third-esc + r1564x2 + r1572x2")
check("V3.r1610-third-side-escalation",
      gate[1610] == (CAP15, 1, 13348106)
      and third_res[1610] == (CAP30, 1, 15829793),
      "r1610 gate 1 @13,348,106 @15M; third A runlimit @15M -> "
      "pair 1 @15,829,793 @30M")

# --------------------------------------------------------- V4 k18cal
k = read("output/raw-k18cal.txt").splitlines()
kgate = [l for l in k if re.match(r"^k18cal,15000000,pp[12],replay,", l)]
kthird = [l for l in k if ",third,third,k18cal," in l]
kg_ok = all(l.split(",replay,")[1].startswith(
    "0,5,88,0,15000000,2,2794769,") for l in kgate)
kt = kthird[0].split(",") if kthird else []
kt_ok = (len(kt) > 9 and kt[8] == "2" and kt[9] == "3206199"
         and kt[10] == "1825665")
check("V4.k18cal", len(kgate) == 2 and kg_ok and kt_ok,
      "gate 88,0,15000000,2,2794769 x2 + third 2 @3,206,199 (second 1,825,665)")

# ------------------------------------------- V5 results CSV cross-check
csv_rows = {}
with open(f"{KIT}/output/results-gate-15453.csv") as f:
    hdr = f.readline().strip().split(",")
    for line in f:
        p = line.strip().split(",")
        if p and p[0]:
            csv_rows[int(p[0])] = p
check("V5.csv-header", hdr == ["row", "key", "legal", "cap", "verdict", "nodes",
                               "third_verdict", "third_nodes", "third_cap",
                               "third_pair"], str(hdr))
csv_bad = []
for r in ROWS:
    p = csv_rows.get(r)
    if p is None:
        csv_bad.append((r, "missing"))
        continue
    key, legal, cap, verdict, nodes = p[1], int(p[2]), int(p[3]), \
        int(p[4]), int(p[5])
    tv, tn, tcap, pair = p[6], p[7], p[8], p[9]
    if key != facts[r][0] or legal != facts[r][1]:
        csv_bad.append((r, "key/legal"))
    if (cap, verdict, nodes) != gate[r]:
        csv_bad.append((r, f"gate {cap},{verdict},{nodes} != {gate[r]}"))
    if r in third_res:
        if (int(tcap), int(tv), int(tn)) != third_res[r]:
            csv_bad.append((r, f"third {tcap},{tv},{tn} != {third_res[r]}"))
        if pair != "identical":
            csv_bad.append((r, f"pair={pair}"))
    else:
        if (tv, tn, tcap, pair) != ("None", "None", "None", "None"):
            csv_bad.append((r, f"expected None third fields, got {tv},{tn},{tcap},{pair}"))
check("V5.csv-vs-rederived", not csv_bad and len(csv_rows) == 55,
      f"55/55 rows 0 mismatches (53 pairs + r1564/r1572 None)" +
      (f" bad={csv_bad[:5]}" if csv_bad else ""))

# -------------------------------------------------- V6 verdict aggregate
wins = sorted(r for r in ROWS if gate[r][1] == 1)
losses = sorted(r for r in ROWS if gate[r][1] == 2)
indef = sorted(r for r in ROWS if gate[r][1] == 0)
check("V6.aggregate-inlane", len(wins) == 18 and len(losses) == 36
      and indef == [1572],
      f"in-lane WIN={len(wins)} LOSS={len(losses)} INDET={len(indef)}")
third30 = sorted(r for r in third_res if third_res[r][0] == CAP30)
check("V6.third-30M", third30 == [1571, 1585, 1590, 1593, 1594, 1596,
                                  1597, 1604, 1606, 1610],
      f"third-30M rows={third30} (9 gate-esc + r1610 third-esc)")

# ----------------------------------------------------- V7 dupkey checks
keys = {r: facts[r][0] for r in ROWS}
intra = len(keys) - len(set(keys.values()))
check("V7.dupkey-intra", intra == 0, f"{intra} intra-segment dups")

wl = {}
with open(WORKLIST) as f:
    next(f)
    for line in f:
        p = line.rstrip("\n").split(",")
        if len(p) >= 6 and p[0]:
            wl[int(p[0])] = (p[2] + ":" + p[3], int(p[4]), int(p[5]))
check("V7.worklist-pin",
      sha256_file(WORKLIST) ==
      "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
      "202992f5434aeeaa... (fleet copy)")
check("V7.worklist-vs-facts",
      all(wl[r][0] == facts[r][0] and wl[r][1] == facts[r][1]
          and wl[r][2] == 15453 for r in ROWS),
      "55/55 key+legal+serving_class match (all class 15453)")
cross = sorted({r for r in ROWS if wl[r][0] in
                {wl[q][0] for q in range(1, 1561)}})
check("V7.dupkey-cross-backward", not cross, f"vs rows 1..1560: {cross}")
seg_keys = {wl[r][0] for r in ROWS}
fwd = defaultdict(list)
for q, v in wl.items():
    if q >= 1616 and v[0] in seg_keys:
        fwd[v[0]].append(q)
fwd_pairs = sorted((r, q, wl[q][2]) for r in ROWS for q in fwd.get(wl[r][0], []))
expected_fwd = [(1568, 9147, 34767), (1578, 22674, 34812), (1584, 17006, 34138),
                (1591, 19965, 30026), (1592, 35229, 15402), (1600, 48688, 15446),
                (1608, 22801, 34849), (1611, 22737, 34848), (1613, 9030, 34306),
                (1614, 20217, 30541), (1615, 15030, 16609)]
check("V7.dupkey-forward", fwd_pairs == expected_fwd,
      f"11 forward groups: {fwd_pairs}")
# forward prediction node pins (obligations for the partners' future
# measurers): gate + third (cap,result,nodes) of each first-measured row
fwd_pins = {r: (gate[r], third_res.get(r)) for r, _, _ in expected_fwd}
pins_ok = all(v[0][1] != 0 and v[1] is not None for v in fwd_pins.values())
check("V7.forward-node-pins", pins_ok,
      "; ".join(f"r{r} gate {v[0][1]}@{v[0][2]:,} third "
                f"{v[1][1]}@{v[1][2]:,}" for r, v in sorted(fwd_pins.items())))

# ------------------------------------------------------ V8 lane log
log = read("output/lane15453.log").splitlines()
gens = [l for l in log if "LANE15453_START" in l]
skips = [l for l in log if "SKIP" in l]
done = [l for l in log if "LANE15453_DONE" in l]
gate_done = defaultdict(int)
third_done = defaultdict(int)
third_indet = defaultdict(int)
esc_lines = defaultdict(int)
for l in log:
    m = re.match(r"^\d+:\d+:\d+ r(\d+) 15M 4/4 node-exact result=(\d+) nodes=(\d+)$", l)
    if m:
        gate_done[int(m.group(1))] += 1
        continue
    m = re.match(r"^\d+:\d+:\d+ r(\d+) 30M 4/4 node-exact result=(\d+) nodes=(\d+)$", l)
    if m:
        gate_done[int(m.group(1))] += 1
        continue
    if re.match(r"^\d+:\d+:\d+ r(\d+) 30M 4/4 node-exact INDET \(gate-indef-30m\)$", l):
        gate_done[1572] += 1
        continue
    m = re.match(r"^\d+:\d+:\d+ r(\d+) third pair node-identical cap=(\d+) "
                 r"result=(\d+) nodes=(\d+)$", l)
    if m:
        third_done[int(m.group(1))] += 1
        continue
    m = re.match(r"^\d+:\d+:\d+ r(\d+) third INDET at 30M$", l)
    if m:
        third_indet[int(m.group(1))] += 1
        continue
    m = re.match(r"^\d+:\d+:\d+ r(\d+) 15M 4/4 INDET -> 30M escalation$", l)
    if m:
        esc_lines[int(m.group(1))] += 1
log_bad = []
for r in ROWS:
    if gate_done[r] != 1:
        log_bad.append((r, f"gate completions={gate_done[r]}"))
    if r in third_res and third_done[r] != 1:
        log_bad.append((r, f"third completions={third_done[r]}"))
    if r in (1564, 1572) and third_indet[r] != 1:
        log_bad.append((r, f"third-INDET lines={third_indet[r]}"))
check("V8.log-row-completions", not log_bad,
      "every row exactly 1 gate completion; 53 third completions; "
      "r1564/r1572 one 'third INDET at 30M' each" +
      (f" bad={log_bad[:5]}" if log_bad else ""))
check("V8.log-generations", len(gens) == 19,
      f"{len(gens)} LANE15453_START lines (README says 19)")
if gens:
    check("V8.log-first-gen", "07:38:55" in gens[0], gens[0][:60])
check("V8.log-skip", len(skips) == 668, f"{len(skips)} SKIP lines")
check("V8.log-done", len(done) == 1 and "22:11:40" in done[0],
      done[0] if done else "missing")
# r1604: interrupted twice, re-run fresh-cold, final 4 passes node-exact
check("V8.log-r1604-interruption",
      esc_lines[1604] == 3 and gate_done[1604] == 1
      and gate[1604] == (CAP30, 2, 25294641),
      "3 escalation lines (17:29:03, 18:12:05, 18:16:07), 1 final "
      "completion 2 @25,294,641 node-exact across restarts")
kcal_line = [l for l in log if "k18cal OK" in l]
check("V8.log-k18cal", len(kcal_line) == 1
      and "gate[88,0,15000000,2,2794769]" in kcal_line[0]
      and "third-pair-prefix-ok" in kcal_line[0], kcal_line[0][:80])
start_rows = {int(m.group(1)) for l in log
              for m in [re.match(r"^\d+:\d+:\d+ START r(\d+) ", l)] if m}
check("V8.log-start-rows", start_rows <= set(ROWS),
      f"{len(start_rows)} distinct rows started, all in queue")

# ------------------------------------- V9 verify-report consistency
vr = read("output/verify-report-15453.txt")
vr_bad = []
if "rows_total=55 measured=55 pending=0" not in vr:
    vr_bad.append("totals")
if "win=18 loss=36 indef=1" not in vr:
    vr_bad.append("aggregate")
if "two_impl_measured=53 agree=53" not in vr:
    vr_bad.append("two_impl")
if "BAD=0" not in vr:
    vr_bad.append("BAD")
vr_win_rows = re.search(r"win_rows=\[([0-9, ]+)\]", vr)
if not vr_win_rows or [int(x) for x in vr_win_rows.group(1).split(",")] != wins:
    vr_bad.append("win_rows list")
vr_indef = re.search(r"indef_rows=\[([0-9, ]+)\]", vr)
if not vr_indef or [int(x) for x in vr_indef.group(1).split(",")] != indef:
    vr_bad.append("indef_rows list")
check("V9.verify-report", not vr_bad, "consistent" + (f" bad={vr_bad}" if vr_bad else ""))

# ------------------------- V10 external batteries (cross-kit verification)
# r1572 100M battery (verbatim 242nd-kit raws, 4fdaf7cf)
B1572 = "output/r1572-100m-battery"
pins_242nd = {
    "k18cal.gate.ok": "dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22",
    "k18cal.pp1.out": "e1b250ee1e60efeb4ecf4c63b1590366d2f7a434d970333a451e6ff0738b0546",
    "k18cal.pp2.out": "5adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a",
    "k18cal.third.txt": "83105fc4834fb321c42b613dbc7781b38238adf3bd714decccf49e2708045660",
    "r1572.100000000.pp1.out": "72ec829b02a0c563c0dbaf8cfc7c11c24ff919609c7a8ef12270e91018269baa",
    "r1572.100000000.pp2.out": "6c1610672a79727e0d0d8f8993ae6b70ebe29f783b62d7707e1b685d1bb58de5",
    "r1572.100000000.pp3.out": "f24109706991ad438305e25511aad9d2dfc319b2566b09b4b488ecfcbf83460b",
    "r1572.100000000.pp4.out": "2d8d08875188f1c0baab2853379d4162a4a018435739e2592b9fe33de784575a",
    "r1572.done": "84dd59a8b0ca5d55610e004c4f9fca009d8b7a061a66fa1831e238d49e854a2b",
    "r1572.third.A.100000000": "ccd42808022d2d908c1d1fb4626473394365153f6f7f3f2e0c64811692a7ed3a",
    "r1572.third.B.100000000": "3bfe6d298a5820771550b491231d04e74c5fa5aa4f015a6251df2a2b3a9ecc93",
    "r1572.third.done": "229e8689fc38793b08c63a37c657b415f6d5f5352b82fb08b63613111c9dc23c",
}
kit_bad = []
for fn, sha in pins_242nd.items():
    if sha256_file(f"{KIT}/{B1572}/{fn}") != sha:
        kit_bad.append(fn)
check("V10.r1572-crosskit-pins", not kit_bad,
      f"12/12 content files byte-identical to the 242nd kit MANIFEST "
      f"pins (k18cal.pp2.out = 5adcbadc..., the publisher-amended "
      f"value)" + (f" bad={kit_bad}" if kit_bad else ""))

# re-derive r1572's 100M verdict from the raw pp files
pp_res = set()
for i in (1, 2, 3, 4):
    txt = read(f"{B1572}/r1572.100000000.pp{i}.out")
    m = re.search(r"^replay,0,5,94,0,100000000,(1?),(\d+),", txt, re.M)
    if not m or int(m.group(2)) != 32567492:
        pp_res.add(f"pp{i}-malformed")
    else:
        pp_res.add(m.group(1))
done1572 = read(f"{B1572}/r1572.done").strip()
check("V10.r1572-gate-100m",
      pp_res == {"1"} and done1572 == "1 32567492 100000000",
      "gate 4/4 node-exact WIN(1) @32,567,492 @100M")
ta = read(f"{B1572}/r1572.third.A.100000000").strip().split(",")
tb = read(f"{B1572}/r1572.third.B.100000000").strip().split(",")
third_done1572 = read(f"{B1572}/r1572.third.done").strip()
t_ok = (ta[5] == tb[5] == "1" and ta[6] == tb[6] == "38920541"
        and ta[11] == tb[11] == "clean"
        and third_done1572 == "1 38920541 100000000 pair-identical")
check("V10.r1572-third-100m", t_ok,
      "third A/B node-identical WIN(1) @38,920,541 @100M")
# k18cal chain inside the battery
kg1 = read(f"{B1572}/k18cal.pp1.out")
kg2 = read(f"{B1572}/k18cal.pp2.out")
kt1 = read(f"{B1572}/k18cal.third.txt").strip()
check("V10.r1572-k18cal-chain",
      "replay,0,5,88,0,15000000,2,2794769," in kg1
      and "replay,0,5,88,0,15000000,2,2794769," in kg2
      and kt1.startswith("third,k18cal,5,88,88,2,3206199,1825665,")
      and read(f"{B1572}/k18cal.gate.ok").strip() == "ok",
      "battery k18cal gate x2 + third prefix consistent with the fleet pin")

# r1564 60M battery (234th-kit raws, 50e457ef)
B1564 = "output/r1564-60m-battery"
pins_234th = {
    "r1564.third.A.60000000": "5ec5e7a848d015755ca2dc2512adba014f769c1449e8eec411984f43faa651c7",
    "r1564.third.A.60000000.err": "40fade2de145eed2bbf5e1edb180b5405f23075cbc4bc8e563d3d4f508ac0c86",
    "r1564.third.B.60000000": "ac804c1c0fb1bcec83da62db72d68cb4622cd12c5bc96a4931fef0e8fe360720",
    "r1564.third.B.60000000.err": "4f40006e64fe5b3f0550d519aab4a03d257e402639c7cc32b220c4f871f33d4f",
}
kit234_bad = []
for fn, sha in pins_234th.items():
    if sha256_file(f"{KIT}/{B1564}/{fn}") != sha:
        kit234_bad.append(fn)
check("V10.r1564-crosskit-pins", not kit234_bad,
      "A/B/err 4/4 files byte-identical to the 234rd kit MANIFEST pins"
      + (f" bad={kit234_bad}" if kit234_bad else ""))
ma = read(f"{B1564}/r1564.third.A.60000000").strip().split(",")
mb = read(f"{B1564}/r1564.third.B.60000000").strip().split(",")
check("V10.r1564-third-60m",
      ma[5] == mb[5] == "1" and ma[6] == mb[6] == "31268647"
      and ma[7] == mb[7] == "16296455" and ma[11] == mb[11] == "clean",
      "third A/B node-identical WIN(1) @31,268,647 (second 16,296,455) @60M")
# third60m.log: prefix-exact superset of the 234th original
log60 = open(f"{KIT}/{B1564}/third60m.log", "rb").read()
orig60 = open("/home/user/kwork244/third60m-234th.log", "rb").read()
sup_ok = (len(log60) == 612 and len(orig60) == 421
          and log60[:421] == orig60
          and hashlib.sha256(orig60).hexdigest() ==
          "45105295688accc42baf70badd66a8136c26a9e4a38a02b1083e75781df1f455")
appended = log60[421:].decode()
app_ok = ("THIRD60M_R1564_START" in appended
          and appended.count("SKIP (done)") == 2
          and "22:17:20" in appended and "22:17:21" in appended)
check("V10.third60m-superset", sup_ok and app_ok,
      "first 421B = 234th original (sha 45105295...); +191B = the "
      "22:17:20Z prereg-relaunch SKIP block (4 lines). README's "
      "'verbatim raw copies' is imprecise for this one file -> "
      "disclosed as a strict superset, Erratum item")
notes.append("ERRATUM (minor): README 'Verbatim raw copies in "
            "output/r1564-60m-battery/' - third60m.log is a superset "
            "(234th original + disclosed 22:17:20Z SKIP block), not a "
            "verbatim copy. All other 4 files verbatim. Kit MANIFEST "
            "pins the superset correctly.")

# aggregate with external resolutions
agg_wins = sorted(set(wins) | {1572})
unresolved = [r for r in indef if r != 1572]
check("V10.aggregate-with-external",
      len(agg_wins) == 19 and len(losses) == 36 and not unresolved,
      "19 WIN / 36 LOSS / 0 unresolved across all 55 rows "
      "(r1572 WIN via 242nd 100M battery, r1564 WIN already "
      "gate-decisive + 234th 60M third)")

# --------------------------------------------------------------- summary
print()
print(f"REPARSE_BAD={len(fails)}")
for n in notes:
    print(f"NOTE {n}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 15453) UNKNOWN; verdicts NOT consumed; rows adoption-pending "
      "scratch; WIN/LOSS adjudication chain-owner only. Class 15453 is a "
      "row-secured-class CANDIDATE pending the next coverage census.")
sys.exit(1 if fails else 0)
