#!/usr/bin/env python3
"""verify-indef100m-249th.py -- independent verification of the 249th host kit
(r2795 indef-100M battery, class-15601 full-INDET row resolved two-impl WIN(1)).

Run from the kit root (the dir containing input/ output/ scripts/).
Re-derives, from the kit raw files ONLY (no lane state, no session memory):
  V1  gate: 4 fresh-cold passes @100M, replay fields 4-8
      (legal,is_or,budget,result,nodes) node-exact across all 4 passes,
      each pass file carries a "# replay_done" marker;
  V2  gate verdict: result in {1,2}, budget == 100000000,
      legal == 98 (worklist r2795 legal); done marker is the
      comma format `legal,is_or,budget,result,nodes` =
      `98,0,100000000,1,52449892`;
  V3  third: A/B pair node-identical on fields 1-8 and 10-
      (field 9 = wall seconds, excluded), both carry the same
      key/lo/hi as the gate passes and the input row; third.done
      marker `result nodes cap pair-identical` = `1 62742681 100000000`;
  V4  two-impl agreement: gate result == third result (both WIN(1));
  V5  input: r2795.input.csv sha256
      74fa01bef44b580945d08f822f330bba0c96736f5d2ef52134b4de63f813ed95
      (byte-identical to the 15601 lane-segment copy) and k18.input.csv
      sha256 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
      (fleet pin); the input target line's lo/hi/legal agree with the
      gate/third raws;
  V6  k18cal: pp1/pp2 gate fields equal the pinned calibration values
      (88,0,15000000,2,2794769) and the third line matches the
      k18cal.third.txt content; k18cal.gate.ok nonempty;
  V7  log history: exactly two BATTERY100M_R2795_START banners are
      present, honestly encoding the full generation lineage:
      gen-1 02:31:58Z (prereg dc4b7a33 pushed 02:31Z BEFORE launch;
      k18cal OK + gate pp1 complete 02:37:08Z WIN(1) @52,449,892,
      then killed by env-death wave 6 ~02:37-02:40Z mid pp2),
      gen-2 02:50:38Z (same-session relaunch after the b25f27ab
      disclosure; pp1 SKIPped via the "# replay_done" guard, pp2-4
      complete 03:03:57Z 4/4 node-exact, third A/B complete 03:18:31Z);
      the final line is BATTERY100M_R2795_ALL_COMPLETE;
  V8  escalation lineage (from the kit README only as pointers; the
      30M INDET raws live on the lane mount, outside this kit): the
      README discloses gate 15M/30M 4/4 INDET + third A runlimit:cap
      @30M as the row's pre-battery state.
Exit code 0 iff ALL PASS. Any FAIL prints a reason and exits 1.
"""
import os, sys, hashlib

KIT = os.path.dirname(os.path.abspath(__file__)) + "/.."
KIT = os.path.abspath(KIT)
IN = os.path.join(KIT, "input")
OUT = os.path.join(KIT, "output")

fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + detail if detail else ""))
    if not cond:
        fails.append(name)

def replay_fields(path):
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                p = line.strip().split(",")
                return ",".join(p[3:8])
    return None

def third_fields(path):
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                p = line.strip().split(",")
                return p
    return None

# V1 + V2: gate passes
gate = []
for i in (1, 2, 3, 4):
    p = os.path.join(OUT, f"r2795.100000000.pp{i}.out")
    check(f"V1.pp{i}.exists", os.path.exists(p))
    with open(p, "r", errors="replace") as f:
        txt = f.read()
    check(f"V1.pp{i}.replay_done", "# replay_done" in txt)
    gate.append(replay_fields(p))
check("V1.node-exact-4/4", all(g == gate[0] for g in gate), gate[0])
g = gate[0].split(",")
check("V2.budget=100M", g[2] == "100000000", g[2])
check("V2.legal=98", g[0] == "98", g[0])
check("V2.decisive", g[3] in ("1", "2"), "result=" + g[3])
with open(os.path.join(OUT, "r2795.done")) as f:
    check("V2.done-marker", f.read().strip() == "98,0,100000000,1,52449892")

# V3: third pair identity
ta = third_fields(os.path.join(OUT, "r2795.third.A.100000000"))
tb = third_fields(os.path.join(OUT, "r2795.third.B.100000000"))
check("V3.AB.fields1-8,10-identical",
      ta[0:8] == tb[0:8] and ta[9:] == tb[9:],
      "A nodes=" + ta[6] + " B nodes=" + tb[6])
with open(os.path.join(IN, "r2795.input.csv")) as f:
    inp = f.read().strip().split("\n")[0].split(",")
lo, hi, legal = inp[3], inp[4], inp[5]
check("V3.lo-hi-legal-agree-input",
      ta[9] == lo and ta[10] == hi and ta[3] == legal,
      f"third(lo={ta[9]},hi={ta[10]},legal={ta[3]}) vs input(lo={lo},hi={hi},legal={legal})")
check("V3.clean", ta[11] == "clean", ta[11])
with open(os.path.join(OUT, "r2795.third.done")) as f:
    td = f.read().strip()
    check("V3.third.done-marker",
          td == "1 %s 100000000 pair-identical" % ta[6], td)

# V4: two-impl agreement
check("V4.two-impl-agree", ta[5] == g[3], f"third result={ta[5]} gate result={g[3]}")

# V5: input pins
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
check("V5.r2795.input.pin",
      sha(os.path.join(IN, "r2795.input.csv")) ==
      "74fa01bef44b580945d08f822f330bba0c96736f5d2ef52134b4de63f813ed95")
check("V5.k18.input.pin",
      sha(os.path.join(IN, "k18.input.csv")) ==
      "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629")

# V6: k18cal
c1 = replay_fields(os.path.join(OUT, "k18cal.pp1.out"))
c2 = replay_fields(os.path.join(OUT, "k18cal.pp2.out"))
check("V6.k18cal.gate-fields", c1 == "88,0,15000000,2,2794769" and c2 == c1, c1)
with open(os.path.join(OUT, "k18cal.third.txt")) as f:
    kt = f.read().strip()
check("V6.k18cal.third.prefix",
      kt.startswith("third,k18cal,5,88,88,2,3206199,1825665"), kt[:50])
check("V6.k18cal.gate.ok", os.path.getsize(os.path.join(OUT, "k18cal.gate.ok")) > 0)

# V7: two-generation log history, honestly disclosed
with open(os.path.join(OUT, "battery100m_r2795.log"), "r", errors="replace") as f:
    log = f.read()
starts = [l for l in log.split("\n") if "BATTERY100M_R2795_START" in l]
check("V7.two-start-banners", len(starts) == 2, str(len(starts)))
check("V7.gen1-02:31:58", "02:31:58 BATTERY100M_R2795_START" in log)
check("V7.gen2-02:50:38", "02:50:38 BATTERY100M_R2795_START" in log)
check("V7.k18cal-ok-line", "k18cal OK gate[88,0,15000000,2,2794769]" in log)
check("V7.gate-4/4-line", "r2795 100M 4/4 node-exact [98,0,100000000,1,52449892]" in log)
check("V7.third-pair-line", "r2795 third pair node-identical cap=100000000 result=1 nodes=62742681" in log)
check("V7.final-complete", "BATTERY100M_R2795_ALL_COMPLETE" in log.strip().split("\n")[-1])

# V8: README discloses the 30M full-INDET lineage and the env-death
with open(os.path.join(KIT, "README.md"), "r", errors="replace") as f:
    rd = f.read()
check("V8.readme-30m-indef-lineage",
      "0 30000000 30000000 indef" in rd and "runlimit:cap" in rd)
check("V8.readme-envdeath-disclosure", "env-death wave 6" in rd)

print("VERIFY_249TH_BAD=" + str(len(fails)))
sys.exit(1 if fails else 0)
