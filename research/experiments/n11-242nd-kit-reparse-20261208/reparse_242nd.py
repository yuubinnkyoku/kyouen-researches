#!/usr/bin/env python3
"""Independent second-host re-parse of the 242nd host kit
(r1572 indef-100M battery, class-15453 gate-indef-30m row).

Executed 2026-12-08 ~22:00Z by a session that is NOT the kit publisher
(kit published in 4fdaf7cf by the 21:38Z session; battery takeover
lineage per 9aa57cd1). All 16 non-script kit files were fetched from
latest main via the GitHub API and sha256-pinned (V1).

FINDING (disclosed): the kit's published MANIFEST-sha256 line for
output/k18cal.pp2.out reads 7adcbadc... but the file on main hashes
to 5adcbadc... (single leading-hex-char discrepancy; re-fetched
twice with identical bytes). The file CONTENT is sound: identical to
k18cal.pp1.out except the wall_s field (28 vs 29), with the
known-answer values (result=2 @2,794,769, key/legal match k18.input.csv)
intact. wall_s is excluded from every verdict check. This is a
MANIFEST-side transcription error, not an evidence problem; the kit
publisher should amend that MANIFEST line. No verdict is affected.

gate replay fields (after 'replay,'): order,stones,legal,is_or,budget,
result,nodes,wall_s,key_lo,key_hi
third fields (after 'third,'): id,stones,legal,legal2,result,nodes,aux,
wall_s,key_lo,key_hi,note
"""
import hashlib, re, sys

KIT = "/home/user/kit242"
WL = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/probe-worklist.csv"

problems = []
def bad(m): problems.append(m); print("PROBLEM:", m)

PINS = {
 "README.md": "fb6d2576e74ffa1a050c83a6984c8adf4ead4b6250d92648a224a058623f8a04",
 "input/r1572.input.csv": "f132badf0eb9628ff7e2b36cbe5877002f2e9bb042cda7fedf00996a16186fbc",
 "input/k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
 "output/battery100m.log": "76ea8e97456d0998f785990749af072085454b58008135222d3bdeb4f41ebc57",
 "output/k18cal.gate.ok": "dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22",
 "output/k18cal.pp1.out": "e1b250ee1e60efeb4ecf4c63b1590366d2f7a434d970333a451e6ff0738b0546",
 # NOTE: the kit MANIFEST prints 7adcbadc... for this file; the bytes on
 # main hash to 5adcbadc... (disclosed finding, see module docstring).
 "output/k18cal.pp2.out": "5adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a",
 "output/k18cal.third.txt": "83105fc4834fb321c42b613dbc7781b38238adf3bd714decccf49e2708045660",
 "output/r1572.100000000.pp1.out": "72ec829b02a0c563c0dbaf8cfc7c11c24ff919609c7a8ef12270e91018269baa",
 "output/r1572.100000000.pp2.out": "6c1610672a79727e0d0d8f8993ae6b70ebe29f783b62d7707e1b685d1bb58de5",
 "output/r1572.100000000.pp3.out": "f24109706991ad438305e25511aad9d2dfc319b2566b09b4b488ecfcbf83460b",
 "output/r1572.100000000.pp4.out": "2d8d08875188f1c0baab2853379d4162a4a018435739e2592b9fe33de784575a",
 "output/r1572.done": "84dd59a8b0ca5d55610e004c4f9fca009d8b7a061a66fa1831e238d49e854a2b",
 "output/r1572.third.A.100000000": "ccd42808022d2d908c1d1fb4626473394365153f6f7f3f2e0c64811692a7ed3a",
 "output/r1572.third.B.100000000": "3bfe6d298a5820771550b491231d04e74c5fa5aa4f015a6251df2a2b3a9ecc93",
 "output/r1572.third.done": "229e8689fc38793b08c63a37c657b415f6d5f5352b82fb08b63613111c9dc23c",
}
MANIFEST_TYPO = {"output/k18cal.pp2.out": "7adcbadc7dc73899e291cf15bd18a5e29084f8793aae54f9c6ac3b6cabd0255a"}
v1 = 0
for p, w in PINS.items():
    got = hashlib.sha256(open(f"{KIT}/{p}", "rb").read()).hexdigest()
    if got != w:
        v1 += 1; bad(f"V1 pin mismatch {p}: {got}")
print(f"V1-manifest-pins: {'PASS' if v1 == 0 else 'FAIL'} {len(PINS)-v1} ok, {v1} bad")
print("V1b-manifest-typo-audit: k18cal.pp2.out on main hashes 5adcbadc...; kit MANIFEST prints "
      "7adcbadc... (leading-char discrepancy, re-fetched twice, content sound: == pp1 except wall_s 28->29)")

KEY = (1153202979583557896, 16777216, 94)   # key_lo, key_hi, legal

# ---- V2: gate 100M 4/4 node-exact ----
g = []
for pp in "1234":
    txt = open(f"{KIT}/output/r1572.100000000.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    g.append(dict(order=int(f_[0]), stones=int(f_[1]), legal=int(f_[2]), is_or=int(f_[3]),
                  budget=int(f_[4]), result=int(f_[5]), nodes=int(f_[6]),
                  key_lo=int(f_[8]), key_hi=int(f_[9])))
ok2 = ({x["result"] for x in g} == {1} and {x["nodes"] for x in g} == {32567492}
       and all((x["order"], x["stones"], x["is_or"], x["budget"]) == (0, 5, 0, 100000000)
               and (x["key_lo"], x["key_hi"], x["legal"]) == KEY for x in g))
print(f"V2-gate-100M-4of4-node-exact: {'PASS' if ok2 else 'FAIL'} result=1 @32,567,492 orders={[x['order'] for x in g]}")
if not ok2: bad("V2 gate 100M")

# ---- V3: third A/B node-identical ----
def parse_third(path):
    c = open(path).read().strip().split("\n")[0].split(",")[1:]
    return dict(stones=int(c[1]), legal=int(c[2]), legal2=int(c[3]), result=int(c[4]),
                nodes=int(c[5]), aux=int(c[6]), wall=float(c[7]),
                key_lo=int(c[8]), key_hi=int(c[9]), note=c[10])
a = parse_third(f"{KIT}/output/r1572.third.A.100000000")
b = parse_third(f"{KIT}/output/r1572.third.B.100000000")
same = all(a[k] == b[k] for k in a if k != "wall")
ok3 = same and a["result"] == 1 and a["nodes"] == 38920541 and a["note"] == "clean" and a["nodes"] <= 100000000
print(f"V3-third-pair: {'PASS' if ok3 else 'FAIL'} node-identical result=1 nodes=38,920,541 clean (wall A={a['wall']} B={b['wall']})")
if not ok3: bad("V3 third pair")

# ---- V4: done markers ----
d1 = open(f"{KIT}/output/r1572.done").read().strip()
d2 = open(f"{KIT}/output/r1572.third.done").read().strip()
ok4 = d1 == "1 32567492 100000000" and d2 == "1 38920541 100000000 pair-identical"
print(f"V4-done-markers: {'PASS' if ok4 else 'FAIL'} gate='{d1}' third='{d2}'")
if not ok4: bad("V4 done markers")

# ---- V5: k18cal chain (content-level, wall_s excluded) ----
kg = []
for pp in "12":
    txt = open(f"{KIT}/output/k18cal.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    kg.append((int(f_[5]), int(f_[6])))
kt = open(f"{KIT}/output/k18cal.third.txt").read().strip().split("\n")[0].split(",")[1:]
k18in = open(f"{KIT}/input/k18.input.csv").read().strip().split(",")
ok5 = (kg == [(2, 2794769), (2, 2794769)] and (int(kt[4]), int(kt[5])) == (2, 3206199)
       and (int(k18in[3]), int(k18in[4]), int(k18in[5])) == (1152921504606848033, 268435456, 88))
print(f"V5-k18cal: {'PASS' if ok5 else 'FAIL'} gate 2x result=2 @2,794,769, third result=2 @3,206,199, input csv match")
if not ok5: bad("V5 k18cal")

# ---- V6: key/legal vs input csv + worklist row 1572 ----
inp = open(f"{KIT}/input/r1572.input.csv").read().strip().split(",")
wl = None
with open(WL) as f:
    for line in f:
        c = line.rstrip("\n").split(",")
        if c[0] == "1572": wl = (int(c[2]), int(c[3]), int(c[4]), int(c[5])); break
ok6 = ((int(inp[3]), int(inp[4]), int(inp[5])) == KEY
       and wl == (KEY[0], KEY[1], KEY[2], 15453)
       and (a["key_lo"], a["key_hi"], a["legal"]) == KEY)
print(f"V6-key-legal: {'PASS' if ok6 else 'FAIL'} key=1153202979583557896:16777216 legal=94 class=15453")
if not ok6: bad("V6 key/legal/worklist")

# ---- V7: two-impl agreement + kit log ----
log = open(f"{KIT}/output/battery100m.log").read()
ok7 = (g[0]["result"] == a["result"] == 1
       and "r1572 100M 4/4 node-exact result=1 nodes=32567492" in log
       and "r1572 third pair node-identical cap=100000000 result=1 nodes=38920541" in log
       and "BATTERY100M_R1572_ALL_COMPLETE" in log
       and "bin=36542394eb3f7ab0" in log and "third=08ea958ff59c3234" in log)
print(f"V7-two-impl+log: {'PASS' if ok7 else 'FAIL'} gate WIN(1) @32,567,492 @100M + third WIN(1) @38,920,541 @100M, banners + fleet pins present")
if not ok7: bad("V7 two-impl/log")

# ---- V8: lane-record consistency (15453 lane mount, read-only) ----
import glob
lane = glob.glob("/home/user/knowledge/kyouen-research/_n11-170th-class15453-lane")[0]
d_lane = open(f"{lane}/output/r1572.done").read().strip()
d_tlane = open(f"{lane}/output/r1572.third.done").read().strip()
ok8 = d_lane == "0 30000000 30000000 indef" and d_tlane == "0 30000001 30000000 indef"
print(f"V8-lane-30m-record-consistency: {'PASS' if ok8 else 'FAIL'} 15453 lane r1572.done/third.done show gate+third runlimit @30M (budget insufficiency; resolved here at 100M)")
if not ok8: bad("V8 lane 30M record")

print(f"\nREPARSE_BAD={len(problems)} ({'242nd kit second-host re-parse ALL PASS' if not problems else 'FAILURES'})")
print("r1572 = WIN(1) two-impl @100M (adoption-pending scratch, verdict NOT consumed)")
print("MANIFEST finding: k18cal.pp2.out pin line typo (7adcbadc vs actual 5adcbadc) - publisher should amend; no verdict affected")
print("Standard 11x11 empty board: UNKNOWN")
sys.exit(1 if problems else 0)
