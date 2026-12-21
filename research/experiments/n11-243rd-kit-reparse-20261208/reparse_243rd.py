#!/usr/bin/env python3
"""Independent second-host re-parse of the 243rd host kit
(class-34912 segment 1342-1395 battery closeout).

Written from scratch by the 2026-12-08 ~22:1xZ long-term-lane session.
No code shared with the kit's own assemble_lane34912.py (never read).
All verdicts are re-derived from the kit's raw transcripts and
cross-checked against the kit's own consolidated claims.

Exit code 0 iff REPARSE_BAD == 0.
"""
import hashlib
import re
import sys
from collections import defaultdict

KIT = "/home/user/kwork243/kit"
WORKLIST = ("/home/user/knowledge/kyouen-research/_n11-216th-class5746-lane/"
            "input/probe-worklist.csv")
ROWS = list(range(1342, 1396))
CAP15, CAP30 = 15000000, 30000000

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
for rel, sha in manifest.items():
    try:
        if sha256_file(f"{KIT}/{rel}") == sha:
            pin_ok += 1
        else:
            pin_bad.append(rel)
    except OSError:
        pin_bad.append(rel + " (missing)")
check("V0.manifest-pins", len(manifest) == 70 and not pin_bad,
      f"{pin_ok}/{len(manifest)} byte-exact" + (f" bad={pin_bad}" if pin_bad else ""))

# ---------------------------------------------------------- V1 queue/facts
queue = [int(x) for x in read("queue.txt").split()]
check("V1.queue", queue == ROWS, f"{len(queue)} rows 1342..1395 ordered")

facts = {}
for line in read("input/rows1342-1395-facts.txt").splitlines():
    if line.strip():
        row, key, legal = line.split(",")
        facts[int(row)] = (key, int(legal))
check("V1.facts", sorted(facts) == ROWS, f"{len(facts)} rows")

# per-row input csv vs facts
inp_bad = []
for r in ROWS:
    f = read(f"input/r{r}.input.csv").strip()
    parts = f.split(",")
    # target,0,5,lo,hi,legal,0,0,0,0,0
    lo, hi, legal = parts[3], parts[4], int(parts[5])
    if facts[r][0] != f"{lo}:{hi}" or facts[r][1] != legal:
        inp_bad.append(r)
    if parts[0] != "target" or parts[1] != "0" or parts[2] != "5":
        inp_bad.append(f"r{r}-prefix")
check("V1.facts-vs-input", not inp_bad, f"54/54 field-exact" +
      (f" bad={inp_bad}" if inp_bad else ""))

k18 = read("input/k18.input.csv").strip()
check("V1.k18-input-pin",
      sha256_file(f"{KIT}/input/k18.input.csv") ==
      "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629"
      and k18 == "target,0,5,1152921504606848033,268435456,88,0,0,0,0,0",
      "fleet pin 40a6aa78...")

# ------------------------------------------------- V2 gate re-derivation
gate_txt = (read("output/raw-gate-passes.txt.part1of2") +
            read("output/raw-gate-passes.txt.part2of2"))
gate_lines = gate_txt.splitlines()
check("V2.split-linecounts",
      len(read("output/raw-gate-passes.txt.part1of2").splitlines()) == 440
      and len(read("output/raw-gate-passes.txt.part2of2").splitlines()) == 440,
      "440+440=880 line-aligned")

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

gate = {}   # row -> (cap, result, nodes)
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
        if t30[0] == 0:
            gate_bad.append((r, "30M still INDET"))
            continue
        gate[r] = (CAP30, t30[0], t30[1])
    else:
        if p30:
            gate_bad.append((r, "unexpected 30M passes"))
            continue
        gate[r] = (CAP15, t[0], t[1])
    # key/legal consistency vs facts
    if f"{p15[0][2]['key_lo']}:{p15[0][2]['key_hi']}" != facts[r][0] \
            or p15[0][2]["legal"] != facts[r][1]:
        gate_bad.append((r, "gate key/legal vs facts"))
    if p15[0][2]["budget"] != CAP15:
        gate_bad.append((r, "budget != cap"))

check("V2.gate-4pass-node-exact", not gate_bad and not extra_pass_rows,
      f"{len(gate)}/54 rows derived" +
      (f" bad={gate_bad + extra_pass_rows[:5]}" if (gate_bad or extra_pass_rows) else ""))
unknown_gate_rows = sorted(set(passes) - set(ROWS))
check("V2.gate-unknown-rows", not unknown_gate_rows, f"extra={unknown_gate_rows}")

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
    # runlimit lines allowed only at a cap strictly below the resolving
    # cap (pre-escalation attempt), side A, result=0, nodes=cap+1
    for e in runlimit:
        if not (e["cap"] < max(ea["cap"], gate[r][0]) and e["result"] == 0
                and e["nodes"] == e["cap"] + 1 and e["side"] == "A"):
            third_bad.append((r, f"unexpected runlimit {e}"))
    # cap rule: third pair at the gate resolving cap, unless the third
    # attempt at the gate cap hit the run limit (documented cap-asymmetry
    # pair, verdict-only across caps per the ledger-v2 pair rule)
    if ea["cap"] != gate[r][0]:
        if not any(e["cap"] == gate[r][0] and e["marker"].startswith("runlimit")
                   for e in runlimit):
            third_bad.append((r, f"third cap {ea['cap']} != gate cap "
                                f"{gate[r][0]} without runlimit at gate cap"))

check("V3.third-pairs", not third_bad,
      f"{len(third_res)}/54 A/B node-identical @resolving cap" +
      (f" bad={third_bad[:5]}" if third_bad else ""))
unknown_third_rows = sorted(set(third) - set(ROWS))
check("V3.third-unknown-rows", not unknown_third_rows, f"extra={unknown_third_rows}")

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
with open(f"{KIT}/output/results-gate-34912.csv") as f:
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
    key, legal, cap, verdict, nodes, tv, tn, tcap, pair = p[1], int(p[2]), int(p[3]), \
        int(p[4]), int(p[5]), int(p[6]), int(p[7]), int(p[8]), p[9]
    if key != facts[r][0] or legal != facts[r][1]:
        csv_bad.append((r, "key/legal"))
    if (cap, verdict, nodes) != gate[r]:
        csv_bad.append((r, f"gate {cap},{verdict},{nodes} != {gate[r]}"))
    if (tcap, tv, tn) != third_res[r]:
        csv_bad.append((r, f"third {tcap},{tv},{tn} != {third_res[r]}"))
    if pair != "identical":
        csv_bad.append((r, f"pair={pair}"))
check("V5.csv-vs-rederived", not csv_bad and len(csv_rows) == 54,
      f"54/54 rows 0 mismatches" + (f" bad={csv_bad[:5]}" if csv_bad else ""))

# -------------------------------------------------- V6 verdict aggregate
wins = sorted(r for r in ROWS if gate[r][1] == 1)
losses = sorted(r for r in ROWS if gate[r][1] == 2)
indef = sorted(r for r in ROWS if gate[r][1] == 0)
check("V6.aggregate", len(wins) == 54 and not losses and not indef,
      f"WIN={len(wins)} LOSS={len(losses)} INDET={len(indef)} "
      f"(all-54-WIN observation re-derived)")
esc30 = sorted(r for r in ROWS if gate[r][0] == CAP30)
check("V6.escalations", esc30 == [1369],
      f"gate-30M rows={esc30}")
third30 = sorted(r for r in ROWS if third_res[r][0] == CAP30)
check("V6.third-30M", third30 == [1360, 1369],
      f"third-30M rows={third30} (r1360 cap-asymmetry pair)")
check("V6.r1369-nodes", gate.get(1369, (0, 0, 0)) == (CAP30, 1, 15167819)
      and third_res.get(1369) == (CAP30, 1, 18185333),
      "gate 1 @15,167,819 + third 1 @18,185,333")
check("V6.r1360-nodes", gate.get(1360) == (CAP15, 1, 12761693)
      and third_res.get(1360) == (CAP30, 1, 15208491),
      "gate 1 @12,761,693 + third 1 @15,208,491 @30M")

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
seg_keys = {wl[r][0] for r in ROWS}
check("V7.worklist-vs-facts",
      all(wl[r][0] == facts[r][0] and wl[r][1] == facts[r][1]
          and wl[r][2] == 34912 for r in ROWS),
      "54/54 key+legal+serving_class match")
cross = sorted({r for r in ROWS if wl[r][0] in
                {wl[q][0] for q in range(1, 1342)}})
check("V7.dupkey-cross-backward", not cross, f"vs rows 1..1341: {cross}")
fwd = defaultdict(list)
for q, v in wl.items():
    if q >= 1396 and v[0] in seg_keys:
        fwd[v[0]].append(q)
fwd_rows = sorted(x for v in fwd.values() for x in v)
check("V7.dupkey-forward", set(fwd.keys()) == {wl[1345][0], wl[1347][0]}
      and fwd_rows == [7110, 7249],
      f"forward partners={fwd_rows} (r1345=r7110 class-7212, "
      f"r1347=r7249 class-12184)")
# forward prediction node pins from the README
check("V7.forward-node-pins",
      gate[1345] == (CAP15, 1, 9755835) and third_res[1345] == (CAP15, 1, 11758615)
      and gate[1347] == (CAP15, 1, 8879574) and third_res[1347] == (CAP15, 1, 10491093),
      "r1345 1@9,755,835/@11,758,615; r1347 1@8,879,574/@10,491,093")

# ------------------------------------------------------ V8 lane log
log = read("output/lane34912.log").splitlines()
gens = [l for l in log if "LANE34912_START" in l]
skips = [l for l in log if "SKIP" in l]
done = [l for l in log if "LANE34912_DONE" in l]
gate_done = defaultdict(int)
third_done = defaultdict(int)
for l in log:
    m = re.match(r"^\S* ?\S* r(\d+) 15M 4/4 node-exact result=(\d+) nodes=(\d+)$", l) \
        or re.match(r"^\d+:\d+:\d+ r(\d+) 15M 4/4 node-exact result=(\d+) nodes=(\d+)$", l)
    if m:
        gate_done[int(m.group(1))] += 1
    m = re.match(r"^\d+:\d+:\d+ r(\d+) 30M 4/4 node-exact result=(\d+) nodes=(\d+)$", l)
    if m:
        gate_done[int(m.group(1))] += 1
    m = re.match(r"^\d+:\d+:\d+ r(\d+) third pair node-identical cap=(\d+) "
                 r"result=(\d+) nodes=(\d+)$", l)
    if m:
        third_done[int(m.group(1))] += 1
log_bad = []
for r in ROWS:
    if gate_done[r] != 1:
        log_bad.append((r, f"gate completions={gate_done[r]}"))
    if third_done[r] != 1:
        log_bad.append((r, f"third completions={third_done[r]}"))
check("V8.log-row-completions", not log_bad,
      "every row exactly 1 gate + 1 third completion" +
      (f" bad={log_bad[:5]}" if log_bad else ""))
check("V8.log-generations", len(gens) == 17,
      f"{len(gens)} LANE34912_START lines (README says 16 -> ERRATUM, "
      f"see report)")
check("V8.log-skip", len(skips) == 464, f"{len(skips)} SKIP lines")
check("V8.log-done", len(done) == 1 and "22:00:57" in done[0],
      done[0] if done else "missing")
kcal_line = [l for l in log if "k18cal OK" in l]
check("V8.log-k18cal", len(kcal_line) == 1
      and "gate[88,0,15000000,2,2794769]" in kcal_line[0]
      and "third-pair-prefix-ok" in kcal_line[0], kcal_line[0][:80])
# log START rows must be within queue
start_rows = {int(m.group(1)) for l in log
              for m in [re.match(r"^\d+:\d+:\d+ START r(\d+) ", l)] if m}
check("V8.log-start-rows", start_rows <= set(ROWS),
      f"{len(start_rows)} distinct rows started, all in queue")

# ------------------------------------- V9 verify-report consistency
vr = read("output/verify-report-34912.txt")
vr_bad = []
if "rows_total=54 measured=54 pending=0" not in vr:
    vr_bad.append("totals")
if "win=54 loss=0 indef=0" not in vr:
    vr_bad.append("aggregate")
if "two_impl_measured=54 agree=54" not in vr:
    vr_bad.append("two_impl")
if "BAD=0" not in vr:
    vr_bad.append("BAD")
vr_win_rows = re.search(r"win_rows=\[([0-9, ]+)\]", vr)
if not vr_win_rows or [int(x) for x in vr_win_rows.group(1).split(",")] != wins:
    vr_bad.append("win_rows list")
check("V9.verify-report", not vr_bad, f"consistent" + (f" bad={vr_bad}" if vr_bad else ""))

# --------------------------------------------------------------- summary
print()
print(f"REPARSE_BAD={len(fails)}")
if notes:
    for n in notes:
        print(f"NOTE {n}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 34912) UNKNOWN; verdicts NOT consumed; rows adoption-pending "
      "scratch; WIN/LOSS adjudication chain-owner only.")
sys.exit(1 if fails else 0)
