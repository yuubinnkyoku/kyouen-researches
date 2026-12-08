#!/usr/bin/env python3
"""reparse_218kit.py -- INDEPENDENT re-parse verification of the published
218th host kit (class-14338 segment battery, rows 1891-1945) from the
published kit blobs only, plus blob-vs-lane-local identity via sha256.

Deliberately written with a different structure from the published
assemble_lane14338.py (single pass over the concatenated raw transcript,
dict-based accumulation) so that agreement is evidence, not a tautology.

Checks:
  A. MANIFEST-sha256 pins: every fetched published file hashes to its pin;
     every lane-local input/script hashes to the pin of its published
     counterpart (blob-vs-lane-local identity).
  B. raw-gate-passes.txt: parts concatenate; every pp block well-formed;
     per row 4/4 passes node-exact on (legal,is_or,budget,result,nodes);
     15M INDET -> 30M escalation re-derived.
  C. raw-third.txt: per row A/B node-identical on fields 0-7,9-
     (wallS at index 8 excluded); resolving cap re-derived.
  D. raw-k18cal.txt: gate 88,0,15000000,2,2794769 x2 passes; third prefix
     third,k18cal,5,88,88,2,3206199,1825665.
  E. facts-vs-transcripts: key/legal agreement per row.
  F. two-impl verdict agreement gate vs third.
  G. my results CSV vs published results-gate-14338.csv field-by-field.
  H. tally re-derivation vs published verify-report-14338.txt.
  I. cross-segment duplicate groups vs partner lane raws (local):
     r1893=r1732 (class-6040 lane), r1895=r1717 (class-5535 lane).
Exit 0 iff all checks pass; any FAIL prints with a F: prefix.
"""
import hashlib, os, sys

KIT = "/home/user/knowledge/kyouen-research/_n11-218kit-reparse-20261208/published-kit"
LANE = "/home/user/knowledge/kyouen-research/_n11-205th-class14338-lane"
L6040 = "/home/user/knowledge/kyouen-research/_n11-173rd-class6040-lane"
L5535 = "/home/user/knowledge/kyouen-research/_n11-172nd-class5535-lane"
ROWS = list(range(1891, 1946))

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

# published files we fetched (name mapping: / -> __)
fetched = {}
for fn in os.listdir(KIT):
    if "__" in fn:
        fetched[fn.replace("__", "/")] = os.path.join(KIT, fn)
    else:
        fetched[fn] = os.path.join(KIT, fn)

checked_pub, checked_local = 0, 0
for p, h in sorted(pins.items()):
    if p == "MANIFEST-sha256":
        continue
    if p in fetched:
        if sha256(fetched[p]) != h:
            F(f"pin mismatch published {p}")
        checked_pub += 1
    else:
        # lane-local counterpart: input/rNNNN.input.csv etc.
        lp = os.path.join(LANE, p)
        if os.path.exists(lp):
            if sha256(lp) != h:
                F(f"pin mismatch lane-local {p}")
            checked_local += 1
        else:
            F(f"pin target neither fetched nor lane-local: {p}")
print(f"A: published-pin checks={checked_pub} lane-local-pin checks={checked_local} pins={len(pins)}")

# ---------- B. gate transcript ----------
raw = open(os.path.join(KIT, "output__raw-gate-passes.txt.part1of2"), "rb").read() + \
      open(os.path.join(KIT, "output__raw-gate-passes.txt.part2of2"), "rb").read()
text = raw.decode("utf-8", errors="replace")
gate = {}   # row -> {cap: {pp: fields}}
k18gate = {}
cur = None
nblocks = 0
for line in text.splitlines():
    parts = line.split(",")
    if line.startswith("#") or not line:
        continue
    if len(parts) >= 14 and parts[3] == "replay":
        nblocks += 1
        # row,cap,pp,replay,id,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
        who, cap, pp = parts[0], parts[1], parts[2]
        fields = ",".join(parts[5:10] + [parts[10]])  # stones,legal,is_or,budget,result,nodes
        key = parts[12] + ":" + parts[13]
        legal = parts[6]
        tgt = k18gate if who == "k18cal" else gate.setdefault(int(who[1:]), {})
        tgt.setdefault(cap, {})[pp] = (fields, key, legal)
print(f"B: replay blocks parsed={nblocks}")

# k18cal transcript is a separate file: parse it into k18gate/k18third
k18third = None
for line in open(os.path.join(KIT, "output__raw-k18cal.txt")):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    p = line.split(",")
    if len(p) >= 14 and p[3] == "replay":
        # k18cal,cap,pp,replay,id,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
        k18gate.setdefault(p[1], {})[p[2]] = (",".join(p[5:10] + [p[10]]), p[12] + ":" + p[13], p[6])
    elif len(p) >= 12 and p[3] == "third":
        # k18cal,cap,third,third,k18cal,stones,legal,legal2,result,nodes,x,wall,key_lo,key_hi,...
        body = p[3:]
        k18third = (p[1], ",".join(body[0:8] + body[9:]))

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

# k18cal gate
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
    if not line.startswith("third,"):
        continue
    p = line.split(",")
    who, cap, side = p[1], p[2] if False else None, None
    # actual format: third,<id>,<stones>,<legal>,<legal2>,<result>,<nodes>,<x>,<wallS>,<key_lo>,<key_hi>,...
    # but the kit raw-third lines are prefixed: r1891,15000000,A,third,...
    # handle both: kit lines start with rNNN,cap,side
    pass
# re-parse with the kit prefix format
for line in open(os.path.join(KIT, "output__raw-third.txt")):
    line = line.strip()
    if not line:
        continue
    p = line.split(",")
    if p[3] != "third":
        continue
    who, cap, side = p[0], p[1], p[2]
    body = p[3:]
    cmpkey = ",".join(body[0:8] + body[9:])  # wallS (index 8 of body) excluded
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
        # INDET at cap -> next cap
print(f"C: rows with third verdict={len(third_res)}; pairs identical unless F above")

# k18cal third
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
for line in open(os.path.join(KIT, "input__rows1891-1945-facts.txt")):
    row, key, legal = line.strip().split(",")
    facts[int(row)] = (key, int(legal))
if sorted(facts) != ROWS:
    F("facts rows != 1891..1945")
for row in ROWS:
    if row in gate:
        # key from transcript fields 11:13 -> key_lo:key_hi
        caps = gate[row]
        anyf = list(caps["15000000"].values())[0]
        tkey = anyf[1]
        if tkey != facts[row][0]:
            F(f"r{row}: key transcript {tkey} != facts {facts[row][0]}")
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
with open(os.path.join(KIT, "output__results-gate-14338.csv")) as f:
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
rep = open(os.path.join(KIT, "output__verify-report-14338.txt")).read()
for token in (f"win={len(win_rows)}", f"loss={len(loss_rows)}",
              f"indef={len(indef_rows)}", f"two_impl_measured=55 agree=55",
              "BAD=0", f"win_rows={win_rows}".replace(" ", "")):
    if token.replace(" ", "") not in rep.replace(" ", ""):
        F(f"verify-report token missing: {token}")
print("H: verify-report tokens checked")

# ---------- I. duplicate groups vs partner lanes ----------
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
                # replay,id,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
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
                # third,id,stones,legal,legal2,result,nodes,x,wall,key_lo,key_hi,clean,...
                return ",".join(q[2:8] + q[9:11]), q[9] + ":" + q[10]
    return None

for a, b, lane in ((1893, 1732, L6040), (1895, 1717, L5535)):
    cap = gate_res[a][0]
    ours_fields, ours_key = list(gate[a][str(cap)].values())[0][0], list(gate[a][str(cap)].values())[0][1]
    got = lane_gate_row(lane, b)
    if got is None:
        F(f"dup r{a}=r{b}: partner raw not found/not-exact in {lane}")
        continue
    theirs_fields, theirs_key = got
    if ours_fields != theirs_fields:
        F(f"dup r{a}=r{b}: gate fields differ ours={ours_fields} theirs={theirs_fields}")
    elif ours_key != theirs_key:
        F(f"dup r{a}=r{b}: key differ {ours_key} vs {theirs_key}")
    else:
        print(f"I: dup r{a}=r{b} gate node-exact ({ours_fields.split(',')[5]} nodes, verdict {ours_fields.split(',')[4]}, cap {cap}, key {ours_key})")
    ot = list(third[a].values())[0][1] if a in third else None
    tt = lane_third_row(lane, b)
    if ot and tt:
        # ot: third,id,stones,legal,legal2,result,nodes,x,key_lo,key_hi,... (id at 1)
        ours_t = ot.split(",")
        theirs_t = tt[0].split(",")
        if ours_t[2:8] == theirs_t[0:6] and ours_t[8:10] == theirs_t[6:8]:
            print(f"I: dup r{a}=r{b} third node-exact (nodes {ours_t[6]}, verdict {ours_t[5]})")
        else:
            F(f"dup r{a}=r{b}: third mismatch ours={ours_t[2:10]} theirs={theirs_t}")

print(f"\nTOTAL FAILS: {len(fails)}")
sys.exit(0 if not fails else 1)
