#!/usr/bin/env python3
"""reparse_219kit.py -- INDEPENDENT re-parse verification of the published
219th host kit (class-23960 segment battery, rows 2056-2110, the
two-session-race kit whose final state is the parallel session's
README/MANIFEST/byte-midpoint parts) from the published kit blobs only.

Deliberately written with a different structure from the published
assemble_lane23960.py (single pass over the concatenated raw transcript,
dict-based accumulation) so that agreement is evidence, not a tautology.

Mirror provenance: every mirror file is either (a) byte-identical to the
published blob (git blob-sha1 match against the repo listing, checked
2026-12-08 ~03:0xZ: input 57/57, scripts 4/4, queue.txt, lane log,
raw-k18cal, raw-third, results CSV, verify report), or (b) the published
README.md/MANIFEST-sha256 fetched from main, or (c) the two
raw-gate-passes parts reconstructed as head -c 39501 / tail -c 39502 of
the lane-local raw (sha256-verified equal to the published pins
e3aec45a... / 4969b830...). Check A re-verifies every pin regardless.

Checks:
  A. MANIFEST-sha256 pins: every mirror file hashes to its published pin.
  B. raw-gate-passes parts: concatenation byte-equals the lane-local raw
     (and the boundary cuts the r2083 line -- recorded, not a failure);
     every pp block well-formed; per row 4/4 passes node-exact on
     (stones,legal,is_or,budget,result,nodes); 15M INDET -> 30M
     escalation re-derived.
  C. raw-third.txt: per row A/B node-identical on fields 0-7,9-
     (wallS excluded); resolving cap re-derived.
  D. raw-k18cal.txt: gate 88,0,15000000,2,2794769 x2 passes; third prefix
     third,k18cal,5,88,88,2,3206199,1825665.
  E. facts-vs-transcripts: key/legal agreement per row.
  F. two-impl verdict agreement gate vs third.
  G. re-derived results vs published results-gate-23960.csv field-by-field.
  H. tally re-derivation vs published verify-report-23960.txt.
  I. cross-segment duplicate group r2099 = r968 vs the class-23482 lane
     raws (local). r2086 = r2047 is a forward cross-check pending the
     in-flight 22637 lane (not checkable yet); r2065 = r6 and
     r2107 = r73 are first measurements (no anchor).
Exit 0 iff all checks pass; any FAIL prints with a F: prefix.
"""
import hashlib, os, sys

W = "/home/user/knowledge/kyouen-research/_n11-219kit-reparse-20261208"
KIT = os.path.join(W, "published-kit")
LANE = "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane"
L23482 = "/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane"
ROWS = list(range(2056, 2111))

fails = []
def F(msg):
    fails.append(msg)
    print("FAIL: " + msg)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

# ---------- A. MANIFEST pins ----------
pins = {}
with open(os.path.join(KIT, "MANIFEST-sha256")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        h, p = line.split(None, 1)
        pins[p] = h

fetched = {}
for fn in os.listdir(KIT):
    fetched[fn.replace("__", "/")] = os.path.join(KIT, fn)

checked_pub = 0
for p, h in sorted(pins.items()):
    if p == "MANIFEST-sha256":
        continue
    if p not in fetched:
        F(f"pin target not in mirror: {p}")
        continue
    if sha256(fetched[p]) != h:
        F(f"pin mismatch published {p}")
    checked_pub += 1
print(f"A: published-pin checks={checked_pub} pins={len(pins)}")

# ---------- B. gate transcript ----------
raw = open(os.path.join(KIT, "output__raw-gate-passes.txt.part1of2"), "rb").read() + \
      open(os.path.join(KIT, "output__raw-gate-passes.txt.part2of2"), "rb").read()
lane_raw = open(os.path.join(LANE, "output", "raw-gate-passes.txt"), "rb").read()
if raw != lane_raw:
    F("B: parts concatenation != lane-local raw")
else:
    print(f"B: parts concatenate byte-exact to lane-local raw ({len(raw)}B)")
# boundary fact: the byte-midpoint split cuts the r2083 line
p1tail = open(os.path.join(KIT, "output__raw-gate-passes.txt.part1of2"), "rb").read()[-12:]
p2head = open(os.path.join(KIT, "output__raw-gate-passes.txt.part2of2"), "rb").read()[:12]
print(f"B: boundary part1 tail={p1tail!r} part2 head={p2head!r} (line cut at the split, concatenation mandatory)")

text = raw.decode("utf-8", errors="replace")
gate = {}
nblocks = 0
for line in text.splitlines():
    parts = line.split(",")
    if line.startswith("#") or not line:
        continue
    if len(parts) >= 14 and parts[3] == "replay":
        nblocks += 1
        who, cap, pp = parts[0], parts[1], parts[2]
        fields = ",".join(parts[5:10] + [parts[10]])
        key = parts[12] + ":" + parts[13]
        tgt = gate.setdefault(int(who[1:]), {})
        tgt.setdefault(cap, {})[pp] = (fields, key)
print(f"B: replay blocks parsed={nblocks}")

gate_res = {}
for row in ROWS:
    if row not in gate:
        F(f"r{row}: no gate transcript")
        continue
    caps = gate[row]
    if "15000000" not in caps or len(caps["15000000"]) < 4:
        F(f"r{row}: 15M passes incomplete ({sorted(caps)})")
        continue
    f15 = [caps["15000000"].get(f"pp{i}") for i in range(1, 5)]
    if len(set(x[0] for x in f15)) != 1:
        F(f"r{row}: 15M not node-exact")
        continue
    verdict = f15[0][0].split(",")[4]
    if verdict != "0":
        gate_res[row] = (15000000, int(verdict), int(f15[0][0].split(",")[5]))
    else:
        if "30000000" not in caps or len(caps["30000000"]) < 4:
            F(f"r{row}: 15M INDET but 30M incomplete")
            continue
        f30 = [caps["30000000"].get(f"pp{i}") for i in range(1, 5)]
        if len(set(x[0] for x in f30)) != 1:
            F(f"r{row}: 30M not node-exact")
            continue
        v30 = f30[0][0].split(",")[4]
        gate_res[row] = (30000000, int(v30) if v30 != "0" else 0,
                         int(f30[0][0].split(",")[5]))
esc = [r for r, v in gate_res.items() if v[0] == 30000000]
print(f"B: rows with gate verdict={len(gate_res)}; 30M escalations={esc} {[(r, gate_res[r]) for r in esc]}")

# ---------- D (gate half). k18cal ----------
k18gate = {}
k18third = None
for line in open(os.path.join(KIT, "output__raw-k18cal.txt")):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    p = line.split(",")
    if len(p) >= 14 and p[3] == "replay":
        k18gate.setdefault(p[1], {})[p[2]] = (",".join(p[5:10] + [p[10]]), p[12] + ":" + p[13])
    elif len(p) >= 12 and p[3] == "third":
        body = p[3:]
        k18third = (p[1], ",".join(body[0:8] + body[9:]))
if len(k18gate.get("15000000", {})) != 2:
    F(f"k18cal: expected 2 gate passes, got {sorted(k18gate)}")
else:
    vals = set(v[0] for v in k18gate["15000000"].values())
    exp = "5,88,0,15000000,2,2794769"
    if vals != {exp}:
        F(f"k18cal gate mismatch: {vals} vs expected {exp}")
    else:
        print("D: k18cal gate 2/2 exact (88,0,15000000,2,2794769)")

# ---------- C. third transcript ----------
third = {}
for line in open(os.path.join(KIT, "output__raw-third.txt")):
    line = line.strip()
    if not line:
        continue
    p = line.split(",")
    if len(p) < 12 or p[3] != "third":
        continue
    who, cap, side = p[0], p[1], p[2]
    body = p[3:]
    cmpkey = ",".join(body[0:8] + body[9:])  # wallS (body index 8) excluded
    if who == "k18cal":
        k18third = (cap, cmpkey)
    else:
        third.setdefault(int(who[1:]), {})[side] = (cap, cmpkey, body)

third_res = {}
for row in ROWS:
    if row not in third or "A" not in third[row]:
        F(f"r{row}: no third A record")
        continue
    sides = third[row]
    for cap in ("15000000", "30000000"):
        A = sides.get("A")
        if A is None or A[0] != cap:
            continue
        B = sides.get("B")
        if B is None or B[0] != cap:
            F(f"r{row}: third B missing at {cap}")
            continue
        if A[1] != B[1]:
            F(f"r{row}: third pair mismatch at {cap}")
            continue
        verdict = A[2][5]
        if verdict in ("1", "2"):
            third_res[row] = (int(cap), int(verdict), int(A[2][6]))
            break
print(f"C: rows with third verdict={len(third_res)}; pairs identical unless F above")

if k18third is None:
    F("k18cal: no third record")
else:
    exp_prefix = "third,k18cal,5,88,88,2,3206199,1825665"
    if not k18third[1].startswith(exp_prefix):
        F(f"k18cal third prefix mismatch: {k18third[1][:60]}")
    else:
        print("D: k18cal third prefix exact")

# ---------- E. facts ----------
facts = {}
for line in open(os.path.join(KIT, "input__rows2056-2110-facts.txt")):
    row, key, legal = line.strip().split(",")
    facts[int(row)] = (key, int(legal))
if sorted(facts) != ROWS:
    F("facts rows != 2056..2110")
for row in ROWS:
    if row in gate:
        anyf = list(gate[row]["15000000"].values())[0]
        if anyf[1] != facts[row][0]:
            F(f"r{row}: key transcript {anyf[1]} != facts {facts[row][0]}")
        tlegal = int(anyf[0].split(",")[1])
        if tlegal != facts[row][1]:
            F(f"r{row}: legal transcript {tlegal} != facts {facts[row][1]}")
    if row in third:
        A = third[row]["A"]
        dlegal, rlegal = int(A[2][3]), int(A[2][4])
        if dlegal != facts[row][1] or rlegal != facts[row][1]:
            F(f"r{row}: third legal {dlegal}/{rlegal} != facts {facts[row][1]}")
print("E: facts-vs-transcript key/legal checked (unless F above)")

# ---------- F. two-impl ----------
agree = 0
for row in ROWS:
    g = gate_res.get(row)
    t = third_res.get(row)
    if g and t and g[1] in (1, 2) and t[1] in (1, 2):
        if g[1] != t[1]:
            F(f"r{row}: two-impl DISAGREE gate={g[1]} third={t[1]}")
        else:
            agree += 1
print(f"F: two-impl agreement={agree}/55")

# ---------- G. published CSV cross-check ----------
mine = {}
for row in ROWS:
    g = gate_res.get(row)
    t = third_res.get(row)
    mine[row] = (facts[row][0], facts[row][1],
                 g[0] if g else None, g[1] if g else None, g[2] if g else None,
                 t[1] if t else None, t[2] if t else None, t[0] if t else None,
                 "identical" if t else None)
pub = {}
with open(os.path.join(KIT, "output__results-gate-23960.csv")) as f:
    next(f)
    for line in f:
        p = line.strip().split(",")
        pub[int(p[0])] = (p[1], int(p[2]), int(p[3]), int(p[4]), int(p[5]),
                          int(p[6]) if p[6] else None, int(p[7]) if p[7] else None,
                          int(p[8]) if p[8] else None, p[9])
csv_match = 0
for row in ROWS:
    m, q = mine[row], pub.get(row)
    if q is None:
        F(f"r{row}: missing from published CSV")
        continue
    if m != q:
        F(f"r{row}: CSV mismatch mine={m} pub={q}")
    else:
        csv_match += 1
print(f"G: results CSV field-exact rows={csv_match}/55")

# ---------- H. tally ----------
win_rows = sorted(r for r in ROWS if gate_res.get(r, (0, 0, 0))[1] == 1)
loss_rows = sorted(r for r in ROWS if gate_res.get(r, (0, 0, 0))[1] == 2)
indef_rows = sorted(r for r in ROWS if gate_res.get(r, (0, 0, 0))[1] == 0)
print(f"H: tally win={len(win_rows)} {win_rows}")
print(f"H: tally loss={len(loss_rows)} indef={len(indef_rows)} {indef_rows}")
rep = open(os.path.join(KIT, "output__verify-report-23960.txt")).read()
for token in ("rows_total=55 measured=55 pending=0",
              f"win={len(win_rows)} loss={len(loss_rows)}",
              f"indef={len(indef_rows)}",
              f"win_rows={win_rows}",
              "two_impl_measured=55 agree=55",
              "BAD=0"):
    if token.replace(" ", "") not in rep.replace(" ", ""):
        F(f"verify-report token missing: {token}")
print("H: verify-report tokens checked")

# ---------- I. duplicate group r2099 = r968 vs class-23482 lane ----------
def lane_gate_row(lane, row):
    out = os.path.join(lane, "output")
    vals = set()
    key = None
    for i in (1, 2, 3, 4):
        p = os.path.join(out, f"r{row}.15000000.pp{i}.out")
        if not os.path.exists(p):
            p = os.path.join(out, f"r{row}.30000000.pp{i}.out")
        if not os.path.exists(p):
            return None
        for line in open(p, errors="replace"):
            if line.startswith("replay,"):
                q = line.strip().split(",")
                vals.add(",".join(q[2:8]))  # stones..nodes, wall excluded
                key = q[9] + ":" + q[10]
                break
    if len(vals) != 1:
        return None
    return vals.pop(), key

def lane_third_row(lane, row):
    out = os.path.join(lane, "output")
    for cap in ("15000000", "30000000"):
        pA = os.path.join(out, f"r{row}.third.A.{cap}")
        if not os.path.exists(pA):
            continue
        for line in open(pA, errors="replace"):
            if line.startswith("third,"):
                q = line.strip().split(",")
                return ",".join(q[2:8] + q[9:11]), q[9] + ":" + q[10]
    return None

a, b = 2099, 968
cap = gate_res[a][0]
ours_fields = list(gate[a][str(cap)].values())[0][0]
got = lane_gate_row(L23482, b)
if got is None:
    F(f"dup r{a}=r{b}: partner raw not found/not-exact in class-23482 lane")
else:
    theirs_fields, theirs_key = got
    if ours_fields != theirs_fields:
        F(f"dup r{a}=r{b}: gate fields differ ours={ours_fields} theirs={theirs_fields}")
    else:
        print(f"I: dup r{a}=r{b} gate node-exact vs class-23482 lane raws "
              f"(verdict {ours_fields.split(',')[4]}, nodes {ours_fields.split(',')[5]}, cap {cap})")
ot = list(third[a].values())[0][1] if a in third else None
tt = lane_third_row(L23482, b)
if ot and tt:
    ours_t = ot.split(",")
    theirs_t = tt[0].split(",")
    if ours_t[2:8] == theirs_t[0:6] and ours_t[8:10] == theirs_t[6:8]:
        print(f"I: dup r{a}=r{b} third node-exact (verdict {ours_t[5]}, nodes {ours_t[6]})")
    else:
        F(f"dup r{a}=r{b}: third mismatch ours={ours_t[2:10]} theirs={theirs_t}")
elif ot or tt:
    F(f"dup r{a}=r{b}: third one-sided ours={'yes' if ot else 'no'} theirs={'yes' if tt else 'no'}")

# r2086 = r2047: forward cross-check pending the in-flight 22637 lane (not checkable)
# r2065 = r6, r2107 = r73: first measurements, no anchor (nothing to check)
print("I: r2086=r2047 forward cross-check PENDING (22637 lane in flight); "
      "r2065=r6 and r2107=r73 first measurements (no anchor)")

print(f"\nTOTAL FAILS: {len(fails)}")
sys.exit(0 if not fails else 1)
