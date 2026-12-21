#!/usr/bin/env python3
"""Independent second-host re-parse of the 239th host kit
(r5931 third-60M battery, class-14170 second gate-decisive-WIN row).

Executed 2026-12-08 ~21:50Z by a session that is NOT the kit publisher
(kit published in 69f265d7, preregistration a8f1fc83 BEFORE launch).
Gate evidence comes read-only from the 178th class-14170 lane
transcripts on the persistent knowledge mount; kit evidence from
latest main via the GitHub API, sha256-pinned (V1).

third line fields (after the 'third,' prefix):
  id,stones,legal,legal2,result,nodes,aux,wall_s,key_lo,key_hi,note
gate replay fields (after the 'replay,' prefix):
  order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
"""
import hashlib, re, sys, glob

KIT = "/home/user/kit239"
LANE = glob.glob("/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane")[0]
WL = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/probe-worklist.csv"

problems = []
def bad(m): problems.append(m); print("PROBLEM:", m)

# ---- V1: kit MANIFEST pins (6 fetched evidence files) ----
PINS = {
 "README.md": "bf00a1d4f86a9cdacac0e93030269dd3d1efee5a82ba08fc8d1d0c924285a246",
 "output/r5931.third.A.60000000": "692ca12bbb8460461e04d1c926fc0b97d037c99464c38f1f5ffa99f9a599ac87",
 "output/r5931.third.A.60000000.err": "e13d1e08df522a0b71dccc5240e0ef4492279070f06447254dc741203a4b93c5",
 "output/r5931.third.B.60000000": "29d90763ddb4b36063d95585449e92458763afa4009b1dbd1e44931c69f08313",
 "output/r5931.third.B.60000000.err": "65a9ac1ce68cca86bee59396ac302d671c61b192bfb537d3a3e7aefd0786b99b",
 "output/third60m.log": "481120aec60f8cb8bdfc6523ac56e463d7eef945805a7d27ca85ca6004f9337a",
}
v1bad = 0
for p, want in PINS.items():
    got = hashlib.sha256(open(f"{KIT}/{p}", "rb").read()).hexdigest()
    if got != want: v1bad += 1; bad(f"V1 pin mismatch {p}")
print(f"V1-manifest-pins: {'PASS' if v1bad == 0 else 'FAIL'} {len(PINS)-v1bad} ok, {v1bad} bad")

# ---- V2: third pin (fleet) ----
third_sha = hashlib.sha256(open(f"{LANE}/third/third_impl.js", "rb").read()).hexdigest()
FLEET = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
print(f"V2-third-pin: {'PASS' if third_sha == FLEET else 'FAIL'}")
if third_sha != FLEET: bad("V2 third_impl.js != fleet pin")

# ---- V3: A/B node-identical ----
def parse_third(path):
    line = open(path).read().strip().split("\n")[0]
    c = line.split(",")[1:]  # id,stones,legal,legal2,result,nodes,aux,wall,key_lo,key_hi,note
    return dict(id=int(c[0]), stones=int(c[1]), legal=int(c[2]), legal2=int(c[3]),
                result=int(c[4]), nodes=int(c[5]), aux=int(c[6]), wall=float(c[7]),
                key_lo=int(c[8]), key_hi=int(c[9]), note=c[10])
a = parse_third(f"{KIT}/output/r5931.third.A.60000000")
b = parse_third(f"{KIT}/output/r5931.third.B.60000000")
same = all(a[k] == b[k] for k in ("id","stones","legal","legal2","result","nodes","aux","key_lo","key_hi","note"))
print(f"V3-ab-node-identical: {'PASS' if same else 'FAIL'} fields=15 wall A={a['wall']} B={b['wall']}")
if not same: bad("V3 A/B differ beyond wall_s")

# ---- V4: third verdict ----
ok4 = (a["result"] == 1 and a["nodes"] == 31921560 and a["note"] == "clean" and a["nodes"] <= 60000000)
print(f"V4-third-verdict: {'PASS' if ok4 else 'FAIL'} result={a['result']} nodes={a['nodes']} clean={a['note']}")
if not ok4: bad("V4 third verdict")

# ---- V5: gate 30M 4/4 node-exact from lane raws ----
g30 = []
for pp in "1234":
    txt = open(f"{LANE}/output/r5931.30000000.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    g30.append(dict(order=int(f_[0]), stones=int(f_[1]), legal=int(f_[2]), is_or=int(f_[3]),
                     budget=int(f_[4]), result=int(f_[5]), nodes=int(f_[6]), wall=float(f_[7]),
                     key_lo=int(f_[8]), key_hi=int(f_[9])))
res = {g["result"] for g in g30}; nod = {g["nodes"] for g in g30}
ok5 = res == {1} and nod == {26656768} and all(
    (g["order"], g["stones"], g["is_or"], g["budget"]) == (0, 5, 0, 30000000) and
    (g["key_lo"], g["key_hi"], g["legal"]) == (1152921504606851104, 68719476738, 104) for g in g30)
print(f"V5-gate-4of4-node-exact: {'PASS' if ok5 else 'FAIL'} result=1 @26,656,768 @30M orders={[g['order'] for g in g30]}")
if not ok5: bad("V5 gate 30M")

# ---- V5b: 15M escalation (all 4 runlimit) ----
g15 = []
for pp in "1234":
    txt = open(f"{LANE}/output/r5931.15000000.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    g15.append((int(f_[5]), int(f_[6])))
ok5b = all(r == 0 and n == 15000000 for r, n in g15)
print(f"V5b-15M-escalation: {'PASS' if ok5b else 'FAIL'} 4/4 INDET at cap")
if not ok5b: bad("V5b 15M not all runlimit")

# ---- V5c: done markers ----
d1 = open(f"{LANE}/output/r5931.done").read().strip()
d2 = open(f"{LANE}/output/r5931.third.done").read().strip()
ok5c = d1 == "1 26656768 30000000" and d2 == "0 30000001 30000000 indef"
print(f"V5c-done-markers: {'PASS' if ok5c else 'FAIL'} gate='{d1}' third='{d2}'")
if not ok5c: bad("V5c done markers")

# ---- V5d: lane third @30M runlimit (budget insufficiency, not conflict) ----
t30 = open(f"{LANE}/output/r5931.third.A.30000000").read().strip()
ok5d = "runlimit:cap" in t30 and ",0,30000001," in t30
print(f"V5d-lane-third-30m: {'PASS' if ok5d else 'FAIL'} runlimit at cap (indef; resolved by kit 60M)")
if not ok5d: bad("V5d lane third 30M")

# ---- V6: key/legal vs worklist + lane input ----
wl = None
with open(WL) as f:
    for line in f:
        c = line.rstrip("\n").split(",")
        if c[0] == "5931": wl = (int(c[2]), int(c[3]), int(c[4]), int(c[5])); break
inp = open(f"{LANE}/input/r5931.input.csv").read().strip().split(",")
inp_key = (int(inp[3]), int(inp[4]), int(inp[5]))
ok6 = wl == (1152921504606851104, 68719476738, 104, 14170) and inp_key == (1152921504606851104, 68719476738, 104) \
      and (a["key_lo"], a["key_hi"], a["legal"]) == (1152921504606851104, 68719476738, 104)
print(f"V6-key-legal: {'PASS' if ok6 else 'FAIL'} key=1152921504606851104:68719476738 legal=104 class=14170")
if not ok6: bad("V6 key/legal/worklist")

# ---- V7: two-impl agreement ----
ok7 = g30[0]["result"] == a["result"] == 1
print(f"V7-two-impl-agree: {'PASS' if ok7 else 'FAIL'} gate WIN(1) @26,656,768 @30M + third WIN(1) @31,921,560 @60M")
if not ok7: bad("V7 two-impl")

# ---- V8: kit log consistency ----
log = open(f"{KIT}/output/third60m.log").read()
ok8 = ("THIRD60M_START" in log and "r5931 A done" in log and "r5931 B done" in log
       and "PAIR_VERDICT identical" in log and "THIRD60M_END" in log
       and "1,31921560" in log)
print(f"V8-kit-log: {'PASS' if ok8 else 'FAIL'} START/A/B/PAIR/END banners + node values")
if not ok8: bad("V8 kit log")

print(f"\nREPARSE_BAD={len(problems)} ({'239th kit second-host re-parse ALL PASS' if not problems else 'FAILURES'})")
print("r5931 = WIN(1) two-impl (adoption-pending scratch, verdict NOT consumed)")
print("Standard 11x11 empty board: UNKNOWN")
sys.exit(1 if problems else 0)
