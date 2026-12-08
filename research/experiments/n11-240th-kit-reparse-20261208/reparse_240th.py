#!/usr/bin/env python3
"""Independent second-host re-parse of the 240th host kit
(r1019 indef-100M battery, class-25835 gate-indef-30m row).

Executed 2026-12-08 ~21:55Z by a session that is NOT the kit publisher
(kit published in a847c45c, preregistration 8163fa85 BEFORE launch).
All 16 evidence files were fetched from latest main via the GitHub API
and sha256-pinned (V1). The in-lane 30M gate-indef record for r1019 is
cross-checked against the 241st kit's pinned raws (V8).

gate replay fields (after 'replay,'): order,stones,legal,is_or,budget,
result,nodes,wall_s,key_lo,key_hi
third fields (after 'third,'): id,stones,legal,legal2,result,nodes,aux,
wall_s,key_lo,key_hi,note
"""
import hashlib, re, sys

KIT = "/home/user/kit240"
KIT241 = "/tmp/kit241"
WL = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/probe-worklist.csv"

problems = []
def bad(m): problems.append(m); print("PROBLEM:", m)

PINS = {
 "README.md": "38d82ae8e8e3d0e48357525360db58dbe3dee4a116bf5a59a1d6b85c2bd49424",
 "input/r1019.input.csv": "ec06cd56832d6e5b98066d69e5dbf66e1e7e14f6fadd6d640eeb4e1c38f7bc79",
 "input/k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
 "output/battery100m.log": "1ec945aefe235c998901882e75a73cc4ef260bbc2e3b97f6cab419a8f94862ff",
 "output/k18cal.gate.ok": "dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22",
 "output/k18cal.pp1.out": "2b35cc1e265730b1ee42fbde85188fe748e430fcbf188ffab34c838f1aa1d3c2",
 "output/k18cal.pp2.out": "490d15a0e40c958cfc121a698e823451dcb5c8cad11cf3a2e82751c25df32353",
 "output/k18cal.third.txt": "411b398e18f31062087a97c32caee933bcd1e71e11265c6664ce391c31333fcf",
 "output/r1019.100000000.pp1.out": "c5b141eed3ffbffbfafb458d52f5a39c4a9df4616cf1a3a775f75e9f37a9055a",
 "output/r1019.100000000.pp2.out": "7a2594ae63c18806a8abb9ad1a30eb8c2e8ef2d105c832f9c8e97e52f21f28d6",
 "output/r1019.100000000.pp3.out": "94146377207c2dcde00f2783d9e3cc1c2843373e0675bbb4373cb57db1f527d6",
 "output/r1019.100000000.pp4.out": "2a1aaf01ebd34729acd8df5a5a8ab6aa0eae0a2033cd20a82f903c3cecaf7b04",
 "output/r1019.done": "3de1af89cc8c70cb62db39a78ac1ec3f4bfea63ded3728fb04333b644c818162",
 "output/r1019.third.A.100000000": "32f68a83e01c781d0f77855e3c9a2b063366d6d8f2a0b56ca996125f4dd2a17f",
 "output/r1019.third.B.100000000": "6ed9a3e043ec67eb94732f76467081f3d218d37758574ca5c1bf2e2f6375ca62",
 "output/r1019.third.done": "02808351c4b2e2ca21cc2f7b09424125bd8a4011f9048dab789c5c39205a0ed6",
}
v1 = 0
for p, w in PINS.items():
    if hashlib.sha256(open(f"{KIT}/{p}", "rb").read()).hexdigest() != w:
        v1 += 1; bad(f"V1 pin mismatch {p}")
print(f"V1-manifest-pins: {'PASS' if v1 == 0 else 'FAIL'} {len(PINS)-v1} ok, {v1} bad")

KEY = (1152921504607928320, 34359740416, 90)   # key_lo, key_hi, legal

# ---- V2: gate 100M 4/4 node-exact ----
g = []
for pp in "1234":
    txt = open(f"{KIT}/output/r1019.100000000.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    g.append(dict(order=int(f_[0]), stones=int(f_[1]), legal=int(f_[2]), is_or=int(f_[3]),
                  budget=int(f_[4]), result=int(f_[5]), nodes=int(f_[6]),
                  key_lo=int(f_[8]), key_hi=int(f_[9])))
ok2 = ({x["result"] for x in g} == {1} and {x["nodes"] for x in g} == {32535891}
       and all((x["order"], x["stones"], x["is_or"], x["budget"]) == (0, 5, 0, 100000000)
               and (x["key_lo"], x["key_hi"], x["legal"]) == KEY for x in g))
print(f"V2-gate-100M-4of4-node-exact: {'PASS' if ok2 else 'FAIL'} result=1 @32,535,891 orders={[x['order'] for x in g]}")
if not ok2: bad("V2 gate 100M")

# ---- V3: third A/B node-identical ----
def parse_third(path):
    c = open(path).read().strip().split("\n")[0].split(",")[1:]
    return dict(stones=int(c[1]), legal=int(c[2]), legal2=int(c[3]), result=int(c[4]),
                nodes=int(c[5]), aux=int(c[6]), wall=float(c[7]),
                key_lo=int(c[8]), key_hi=int(c[9]), note=c[10])
a = parse_third(f"{KIT}/output/r1019.third.A.100000000")
b = parse_third(f"{KIT}/output/r1019.third.B.100000000")
same = all(a[k] == b[k] for k in a if k != "wall")
ok3 = same and a["result"] == 1 and a["nodes"] == 39178595 and a["note"] == "clean" and a["nodes"] <= 100000000
print(f"V3-third-pair: {'PASS' if ok3 else 'FAIL'} node-identical result=1 nodes=39,178,595 clean (wall A={a['wall']} B={b['wall']})")
if not ok3: bad("V3 third pair")

# ---- V4: done markers ----
d1 = open(f"{KIT}/output/r1019.done").read().strip()
d2 = open(f"{KIT}/output/r1019.third.done").read().strip()
ok4 = d1 == "90,0,100000000,1,32535891" and d2 == "1 39178595 100000000 pair-identical"
print(f"V4-done-markers: {'PASS' if ok4 else 'FAIL'} gate='{d1}' third='{d2}'")
if not ok4: bad("V4 done markers")

# ---- V5: k18cal chain ----
kg = []
for pp in "1234"[:2]:
    txt = open(f"{KIT}/output/k18cal.pp{pp}.out").read()
    m = re.search(r"^replay,(.*)$", txt, re.M)
    f_ = m.group(1).split(",")
    kg.append((int(f_[5]), int(f_[6])))
kt = open(f"{KIT}/output/k18cal.third.txt").read().strip().split("\n")[0].split(",")[1:]
ok5 = kg == [(2, 2794769), (2, 2794769)] and (int(kt[4]), int(kt[5])) == (2, 3206199)
k18in = open(f"{KIT}/input/k18.input.csv").read().strip().split(",")
ok5 = ok5 and (int(k18in[3]), int(k18in[4]), int(k18in[5])) == (1152921504606848033, 268435456, 88)
print(f"V5-k18cal: {'PASS' if ok5 else 'FAIL'} gate 2x result=2 @2,794,769, third result=2 @3,206,199, input csv match")
if not ok5: bad("V5 k18cal")

# ---- V6: key/legal vs input csv + worklist row 1019 ----
inp = open(f"{KIT}/input/r1019.input.csv").read().strip().split(",")
wl = None
with open(WL) as f:
    for line in f:
        c = line.rstrip("\n").split(",")
        if c[0] == "1019": wl = (int(c[2]), int(c[3]), int(c[4]), int(c[5])); break
ok6 = ((int(inp[3]), int(inp[4]), int(inp[5])) == KEY
       and wl == (KEY[0], KEY[1], KEY[2], 25835)
       and (a["key_lo"], a["key_hi"], a["legal"]) == KEY)
print(f"V6-key-legal: {'PASS' if ok6 else 'FAIL'} key=1152921504607928320:34359740416 legal=90 class=25835")
if not ok6: bad("V6 key/legal/worklist")

# ---- V7: two-impl agreement + kit log ----
log = open(f"{KIT}/output/battery100m.log").read()
ok7 = (g[0]["result"] == a["result"] == 1
       and "BATTERY100M_START" in log and "r1019 100M 4/4 node-exact [90,0,100000000,1,32535891]" in log
       and "r1019 third pair node-identical cap=100000000 result=1 nodes=39178595" in log
       and "BATTERY100M_ALL_COMPLETE" in log
       and "bin=36542394eb3f7ab0" in log and "third=08ea958ff59c3234" in log)
print(f"V7-two-impl+log: {'PASS' if ok7 else 'FAIL'} gate WIN(1) @32,535,891 @100M + third WIN(1) @39,178,595 @100M, banners + fleet pins present")
if not ok7: bad("V7 two-impl/log")

# ---- V8: consistency with 241st kit in-lane gate-indef-30m record ----
# r1019 in the 25835 lane: 15M and 30M gate 4/4 runlimit, third A runlimit @30M (A-only).
gate30 = []
for part in ["part1of3", "part2of3", "part3of3"]:
    for line in open(f"{KIT241}/output/raw-gate-passes.txt.{part}"):
        c = line.rstrip("\n").split(",")
        if len(c) > 4 and c[3] == "replay" and c[0] == "r1019" and c[1] == "30000000":
            gate30.append((int(c[9]), int(c[10])))
third30 = [l for l in open(f"{KIT241}/output/raw-third.txt") if l.startswith("r1019,30000000,A")]
ok8 = (len(gate30) == 4 and all(r == 0 and n == 30000000 for r, n in gate30)
       and len(third30) == 1 and ",0,30000001," in third30[0] and "runlimit" in third30[0])
print(f"V8-lane-30m-record-consistency: {'PASS' if ok8 else 'FAIL'} 241st kit raws show r1019 gate 4/4 runlimit @30M + third A runlimit (budget insufficiency; resolved here at 100M)")
if not ok8: bad("V8 lane 30M record")

print(f"\nREPARSE_BAD={len(problems)} ({'240th kit second-host re-parse ALL PASS' if not problems else 'FAILURES'})")
print("r1019 = WIN(1) two-impl @100M (adoption-pending scratch, verdict NOT consumed)")
print("Standard 11x11 empty board: UNKNOWN")
sys.exit(1 if problems else 0)
