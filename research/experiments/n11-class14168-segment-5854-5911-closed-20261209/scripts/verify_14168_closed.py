#!/usr/bin/env python3
"""From-scratch verifier for the class-14168 segment closure
(probe worklist rows 5854-5911, 58 rows). Reads only primary
on-disk raws (lane output dir, pinned inputs, and the local mounts of
the dup-partner lanes); does not reuse the lane driver's logic.
One PASS/FAIL line per check. Executed by the 2026-12-09 ~05:5xZ
long-term-lane session (bash recovered); 2 runs byte-identical."""
import hashlib, os, sys

LANE = "/home/user/knowledge/kyouen-research/_n11-177th-class14168-lane"
OUT = LANE + "/output"
FACTS = LANE + "/input/rows5854-5911-facts.txt"
WL = LANE + "/input/probe-worklist.csv"
L143 = "/home/user/knowledge/kyouen-research/_n11-143rd-gate-lane/asm"
L14161 = "/home/user/knowledge/kyouen-research/_n11-220th-class14161-lane/output"
ROWS = list(range(5854, 5912))

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond: ok += 1
    else: bad += 1

def replay_line(p):
    for l in open(p, errors="replace"):
        if l.startswith("replay,"):
            return l.strip().split(",")
    return None

def replay_fields(p):
    r = replay_line(p)
    return r[3:8] if r else None

def third_line(p):
    for l in open(p, errors="replace"):
        if l.startswith("third,"):
            return l.strip().split(",")
    return None

# C1: k18cal gate 2 passes node-exact, pinned values; third pinned prefix
c1 = replay_fields(OUT + "/k18cal.pp1.out"); c2 = replay_fields(OUT + "/k18cal.pp2.out")
check("C1-k18cal-gate", c1 == c2 == ["88","0","15000000","2","2794769"], ",".join(c1 or []))
t = open(OUT + "/k18cal.third.txt").read().strip()
check("C2-k18cal-third", t.startswith("third,k18cal,5,88,88,2,3206199,1825665"), t[:40])

# C3: 58/58 rows closed (gate .done + .third.done)
closed = all(os.path.exists(f"{OUT}/r{r}.done") and os.path.exists(f"{OUT}/r{r}.third.done") for r in ROWS)
check("C3-58of58-closed", closed, "gate .done + .third.done present for all 58 rows")

# facts: row -> (key_lo, key_hi, legal)
facts = {}
for l in open(FACTS):
    f = l.strip().split(",")
    if len(f) == 3:
        lo, hi = f[1].split(":")
        facts[int(f[0])] = (lo, hi, f[2])

tally = {1: 0, 2: 0}
agree_bad = []
gate_bad = []
key_bad = []
third_bad = []
for r in ROWS:
    if not (os.path.exists(f"{OUT}/r{r}.done") and os.path.exists(f"{OUT}/r{r}.third.done")):
        continue  # C3 reports completeness; per-row checks cover closed rows
    d = open(f"{OUT}/r{r}.done").read().split()
    td = open(f"{OUT}/r{r}.third.done").read().split()
    # C4: two-impl agreement + pair-identical marker
    if not (d[0] == td[0] and td[-1] == "pair-identical"): agree_bad.append(r)
    tally[int(d[0])] += 1
    res, nodes, cap = d[0], d[1], d[2]
    # C5: gate 4/4 node-exact at resolving cap, key/legal vs facts
    gl = [replay_line(f"{OUT}/r{r}.{cap}.pp{i}.out") for i in (1,2,3,4)]
    gf = [g[3:8] if g else None for g in gl]
    exp = [facts[r][2], "0", cap, res, nodes]
    if not all(g == exp for g in gf): gate_bad.append(r)
    if gl[0] is None or gl[0][9:11] != [facts[r][0], facts[r][1]]: key_bad.append(r)
    # C6: third A/B node-identical (wall excluded) + values vs third.done + clean
    tcap = td[2]
    ta = third_line(f"{OUT}/r{r}.third.A.{tcap}")
    tb = third_line(f"{OUT}/r{r}.third.B.{tcap}")
    if (ta is None or tb is None or ta[0:8] + ta[9:] != tb[0:8] + tb[9:]
            or ta[5] != td[0] or ta[6] != td[1] or ta[11] != "clean"
            or ta[9:11] != [facts[r][0], facts[r][1]]):
        third_bad.append(r)
check("C4-two-impl-agreement-58", not agree_bad, "bad=%s" % agree_bad)
check("C5-gate-4of4-node-exact-58", not gate_bad, "bad=%s" % gate_bad[:5])
check("C5b-gate-key-legal-vs-facts-58", not key_bad, "bad=%s" % key_bad[:5])
check("C6-third-AB-node-identical-58", not third_bad, "bad=%s" % third_bad[:5])
check("C7-tally", tally[1] + tally[2] == len(ROWS), "closed=%d WIN=%d LOSS=%d" % (tally[1] + tally[2], tally[1], tally[2]))

# C8: dup pin obligations discharged (fresh measurement == published anchors)
d5871 = open(f"{OUT}/r5871.done").read().split(); t5871 = open(f"{OUT}/r5871.third.done").read().split()
check("C8a-r5871-win-pin", d5871[0] == "1" and d5871[1] == "7055066" and t5871[0] == "1" and t5871[1] == "8238527",
      "gate WIN(1) @7,055,066 + third WIN(1) @8,238,527 == 193rd-kit r1275 pin")
a593 = None; a646 = None
for l in open(L143 + "/results-gate-13758.csv"):
    if l.startswith("593,"): a593 = l.strip().split(",")
for l in open(L143 + "/results-gate-14103.csv"):
    if l.startswith("646,"): a646 = l.strip().split(",")
d5889 = open(f"{OUT}/r5889.done").read().split()
d5896 = open(f"{OUT}/r5896.done").read().split()
check("C8b-r5889-gate-pin", a593 is not None and d5889[0] == a593[4] and d5889[1] == a593[5],
      "gate %s %s == 143rd r593 anchor %s %s" % (d5889[0], d5889[1], a593[4] if a593 else "?", a593[5] if a593 else "?"))
check("C8c-r5896-gate-pin", a646 is not None and d5896[0] == a646[4] and d5896[1] == a646[5],
      "gate %s %s == 143rd r646 anchor %s %s" % (d5896[0], d5896[1], a646[4] if a646 else "?", a646[5] if a646 else "?"))

# C9: cross-lane dup r5902 == r5786 (14161 lane, both sides fresh two-impl)
# Protocol-excluded fields: gate replay wall_s (field 8); third row id
# (field 1) and wall (field 8).
g5902 = [replay_line(f"{OUT}/r5902.15000000.pp{i}.out") for i in (1,2,3,4)]
g5786 = [replay_line(f"{L14161}/r5786.15000000.pp{i}.out") for i in (1,2,3,4)]
ta = third_line(f"{OUT}/r5902.third.A.15000000"); tb = third_line(f"{L14161}/r5786.third.A.15000000")
strip_wall = lambda g: g[0:8] + g[9:] if g else None
check("C9-r5902-eq-r5786",
      all(strip_wall(a) == strip_wall(b) for a, b in zip(g5902, g5786))
      and ta is not None and tb is not None
      and ta[0:1] + ta[2:8] + ta[9:] == tb[0:1] + tb[2:8] + tb[9:],
      "gate 4/4 replay lines equal (wall_s excluded) + third A node-identical (row id, wall excluded) across lanes (LOSS(2) @8,010,719 / @9,523,143)")

# C10: serving_class uniform 14168 in pinned worklist
classes = set()
for l in open(WL):
    f = l.strip().split(",")
    if f[0].isdigit() and 5854 <= int(f[0]) <= 5911: classes.add(f[5])
check("C10-serving-class", classes == {"14168"}, str(classes))

# C11: pins
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
check("C11-pins", sha(LANE + "/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(LANE + "/third/third_impl.js").startswith("08ea958ff59c3234")
      and sha(WL).startswith("202992f5434aeeaa")
      and sha(LANE + "/input/k18.input.csv").startswith("40a6aa78aa4eb769"))

print("SUMMARY ok=%d bad=%d" % (ok, bad))
sys.exit(1 if bad else 0)
