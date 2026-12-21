#!/usr/bin/env python3
"""Independent second-host re-parse of the 227th host kit (class 6203,
segment 2221-2275). Re-derives every gate verdict and third-impl pair
verdict from the published raw transcripts only, then compares against
the published results CSV. No lane-local files are used.

Usage: python3 verify_227kit_reparse.py  (in the dir with the fetched files)
"""
import hashlib, sys
from collections import defaultdict

BASE = (sys.argv[1] if len(sys.argv) > 1 else "./")
if not BASE.endswith("/"):
    BASE += "/"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

fails = []
def check(name, cond, detail=""):
    if cond:
        print(f"PASS {name} {detail}")
    else:
        print(f"FAIL {name} {detail}")
        fails.append(name)

# ---- G1: fetched load-bearing files match the published MANIFEST pins ----
PINS = {
    "raw-gate-passes.txt.part1of2": "bd195fcd02e8993c8763ca7f1a13b0e9eaeb012f30e9d904dc445773b7552cd1",
    "raw-gate-passes.txt.part2of2": "18812ef5e4354dc135fb2d2d3e2c7076132c1c78215ea659db2db00df6155dd3",
    "raw-k18cal.txt": "96b6ee9fb531eba1080a449d980d13bb501ecd43a8fba114fb6950afac40f0bd",
    "raw-third.txt": "42f8af3059da10277a5bf4210beca7a06e3adfe85587675092c315018d217b3b",
    "results-gate-6203.csv": "76282b42743ab94d53d2f2dbe19fd2088915417ae4076898475521e6d952aedb",
    "verify-report-6203.txt": "1107f7ae901b767f658b6e22c03f837abca681b05e1461d09e586dfd472c5c97",
    "lane6203.log": "ccab27886c0c57aa3b0e50c9c1fcaeead4616b66d60e936e44de9e9345ae32ef",
    "rows2221-2275-facts.txt": "814b31641074c9526bea414fd729631fb54139895925c0e05c90793b7b62827a",
    "queue.txt": "6720946361a929b9d8f8358011d125413c1affd1a0da5d7867e207f2939ca13d",
}
for name, pin in PINS.items():
    check(f"G1-pin-{name}", sha256(BASE + name) == pin)

# ---- G2: raw gate transcript re-derivation ----
raw = open(BASE + "raw-gate-passes.txt.part1of2").read() + \
      open(BASE + "raw-gate-passes.txt.part2of2").read()
check("G2-parts-concat-size", len(raw.encode()) == 41367 + 41368)

gate = defaultdict(lambda: defaultdict(dict))   # row -> cap -> {pp: (f4..f8 tuple)}
for line in raw.splitlines():
    if ",replay," not in line:
        continue
    # r{row},{cap},pp{n},replay,...
    prefix, rest = line.split(",replay,", 1)
    row, cap, pp = prefix.split(",")
    row = row.lstrip("r")
    f = rest.split(",")
    # f: id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    key4_8 = ",".join(f[2:7])   # legal,is_or,budget,result,nodes
    gate[int(row)][int(cap)][pp] = key4_8

rows = sorted(gate)
check("G2-rows", rows == list(range(2221, 2276)), f"n={len(rows)}")

derived = {}   # row -> (verdict, nodes, cap)
for r in rows:
    caps = gate[r]
    if 15000000 not in caps:
        fails.append(f"G2-row{r}-no15M"); continue
    p15 = caps[15000000]
    if len(p15) != 4:
        fails.append(f"G2-row{r}-p15-{len(p15)}pass"); continue
    vals = set(p15.values())
    if len(vals) == 1:
        v = list(p15.values())[0].split(",")
        res = v[3]
        if res != "0":
            derived[r] = (res, v[4], 15000000)
            continue
    # INDET at 15M (or not node-exact) -> 30M escalation
    if 30000000 not in caps:
        fails.append(f"G2-row{r}-no30M"); continue
    p30 = caps[30000000]
    if len(p30) != 4:
        fails.append(f"G2-row{r}-p30-{len(p30)}pass"); continue
    vals30 = set(p30.values())
    if len(vals30) != 1:
        fails.append(f"G2-row{r}-30M-not-node-exact"); continue
    v = list(p30.values())[0].split(",")
    derived[r] = (v[3], v[4], 30000000)

check("G2-derived-55", len(derived) == 55, f"n={len(derived)}")

# ---- G3: third transcript re-derivation ----
third = defaultdict(lambda: defaultdict(dict))   # row -> cap -> {A: fields, B: fields}
for line in open(BASE + "raw-third.txt"):
    parts = line.rstrip("\n").split(",")
    row, cap, side = int(parts[0].lstrip("r")), int(parts[1]), parts[2]
    rest = parts[3:]
    # rest: third,row,stones,legal,legal,result,nodes,tt,wallS,lo,hi,status,...
    third[row][cap][side] = rest

third_derived = {}
for r in rows:
    caps = third.get(r, {})
    resolved = None
    for cap in sorted(caps):
        sides = caps[cap]
        if "A" not in sides or "B" not in sides:
            # gate-only rows: A present, B absent (third INDET at 30M)
            continue
        a, b = sides["A"], sides["B"]
        # node-identical on fields 1-8,10- (wallS at index 8 excluded)
        if a[0:8] == b[0:8] and a[9:] == b[9:]:
            res = a[5]
            if res in ("1", "2"):
                resolved = (res, a[6], cap)
                break
    third_derived[r] = resolved

# ---- G4: compare against the published results CSV ----
csv = {}
header = None
for i, line in enumerate(open(BASE + "results-gate-6203.csv")):
    if i == 0:
        header = line.strip(); continue
    f = line.strip().split(",")
    csv[int(f[0])] = f  # row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair

check("G4-csv-55", len(csv) == 55, f"n={len(csv)}")
mismatch = []
for r in rows:
    if r not in csv:
        mismatch.append(f"r{r}-missing-csv"); continue
    c = csv[r]
    cap, verdict, nodes = int(c[3]), c[4], c[5]
    d = derived.get(r)
    if d is None:
        mismatch.append(f"r{r}-no-derived"); continue
    if (d[0], int(d[1]), d[2]) != (verdict, int(nodes), cap):
        mismatch.append(f"r{r}-gate csv={verdict}@{nodes}@{cap} raw={d}")
    tv, tn, tc = c[6], c[7], c[8]
    td = third_derived.get(r)
    if td is None:
        if tv not in ("", "None", "INDET") and tv != "":
            mismatch.append(f"r{r}-third csv={tv} raw=None")
    else:
        if (td[0], int(td[1]), td[2]) != (tv, int(tn), int(tc)):
            mismatch.append(f"r{r}-third csv={tv}@{tn}@{tc} raw={td}")
check("G4-csv-vs-raw", not mismatch, "; ".join(mismatch[:6]))

# ---- G5: headline counts ----
wins = sorted(r for r in derived if derived[r][0] == "1")
losses = sorted(r for r in derived if derived[r][0] == "2")
check("G5-win4", wins == [2241, 2249, 2267, 2268], f"wins={wins}")
check("G5-loss51", len(losses) == 51, f"n={len(losses)}")

# ---- G6: two-implementation agreement ----
agree = 0
two_impl = 0
for r in rows:
    d, td = derived.get(r), third_derived.get(r)
    if d and td:
        two_impl += 1
        if d[0] == td[0]:
            agree += 1
        else:
            fails.append(f"G6-r{r}-impl-disagree")
check("G6-two-impl-52-52", two_impl == 52 and agree == 52, f"n={two_impl} agree={agree}")

# ---- G7: k18cal ----
k18 = open(BASE + "raw-k18cal.txt").read()
k18_gate = [l for l in k18.splitlines() if ",replay," in l]
k18_fields = set(",".join(l.split(",replay,")[1].split(",")[2:7]) for l in k18_gate)
check("G7-k18-gate", k18_fields == {"88,0,15000000,2,2794769"}, str(k18_fields))
k18_third = [l for l in k18.splitlines() if ",third,third,k18cal," in l]
check("G7-k18-third", len(k18_third) == 1 and
      ",third,k18cal,5,88,88,2,3206199,1825665," in k18_third[0],
      k18_third[0][:50] if k18_third else "none")

# ---- G8: queue/facts consistency ----
queue = [int(l) for l in open(BASE + "queue.txt").read().split() if l.strip()]
check("G8-queue", queue == rows, f"n={len(queue)}")
facts = {}
for line in open(BASE + "rows2221-2275-facts.txt"):
    f = line.strip().split(",")
    if len(f) >= 3:
        facts[int(f[0])] = (f[1], f[2])
check("G8-facts-55", len(facts) == 55 and all(r in facts for r in rows))

# ---- G9: log DONE marker + verdict-row consistency with log lines ----
log = open(BASE + "lane6203.log").read()
check("G9-log-DONE", "LANE6203_DONE" in log)
log_win = sorted(int(m) for m in
    __import__("re").findall(r"r(\d+) 15M 4/4 node-exact result=1", log)) + \
    sorted(int(m) for m in
    __import__("re").findall(r"r(\d+) 30M 4/4 node-exact result=1", log))
check("G9-log-wins", sorted(set(log_win)) == [2241, 2249, 2267, 2268], str(sorted(set(log_win))))

print()
if fails:
    print(f"RESULT: {len(fails)} FAILURES: {fails[:10]}")
    sys.exit(1)
print("RESULT: ALL PASS - 227th kit raw-level verdicts independently confirmed (55/55 gate, third pairs, k18cal, counts 4 WIN / 51 LOSS, two-impl 52/52)")
