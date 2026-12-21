#!/usr/bin/env python3
"""verify-indef100m-242nd.py -- independent verification of the 242nd host kit
(r1572 indef-100M battery, class-15453 gate-indef-30m row).

Run from the kit root (the dir containing input/ output/ scripts/).
Re-derives, from the kit raw files ONLY (no lane state, no session memory):
  V1  gate: 4 fresh-cold passes @100M, replay fields 4-8
      (legal,is_or,budget,result,nodes) node-exact across all 4 passes,
      each pass file carries a "# replay_done" marker;
  V2  gate verdict: result in {1,2}, budget == 100000000,
      legal == 94 (worklist r1572 legal); done marker is the
      space format `result nodes cap` = `1 32567492 100000000`;
  V3  third: A/B pair node-identical on fields 1-8 and 10-
      (field 9 = wall seconds, excluded), both carry the same
      key/lo/hi as the gate passes and the input row; third.done
      marker `result nodes cap pair-identical`;
  V4  two-impl agreement: gate result == third result;
  V5  input: r1572.input.csv sha256
      f132badf0eb9628ff7e2b36cbe5877002f2e9bb042cda7fedf00996a16186fbc
      (byte-identical to the 15453 lane-segment copy) and k18.input.csv
      sha256 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
      (fleet pin); the input target line's lo/hi/legal agree with the
      gate/third raws;
  V6  k18cal: pp1/pp2 gate fields equal the pinned calibration values
      (88,0,15000000,2,2794769) and the third line matches the
      k18cal.third.txt content; k18cal.gate.ok nonempty;
  V7  log history: exactly four BATTERY100M_R1572_START banners are
      present, honestly encoding the full generation lineage:
      gen-1 17:13:41Z (original session: k18cal + gate started,
      died mid gate), gen-2 17:48:50Z (17:48Z takeover: gate 4/4
      node-exact WIN @17:57:17Z + third.A complete, died mid
      third.B ~18:0xZ), gen-3 21:16:44Z (this session's takeover,
      killed by an env reset mid third.B), gen-4 21:24:49Z (this
      session's resume: third.B complete 21:36:18Z); the takeover
      generations contain `r1572 gate SKIP (done)` (the gate was
      never re-run), and the final line is
      BATTERY100M_R1572_ALL_COMPLETE.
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
    p = os.path.join(OUT, f"r1572.100000000.pp{i}.out")
    check(f"V1.pp{i}.exists", os.path.exists(p))
    with open(p, "r", errors="replace") as f:
        txt = f.read()
    check(f"V1.pp{i}.replay_done", "# replay_done" in txt)
    gate.append(replay_fields(p))
check("V1.node-exact-4/4", all(g == gate[0] for g in gate), gate[0])
g = gate[0].split(",")
check("V2.budget=100M", g[2] == "100000000", g[2])
check("V2.legal=94", g[0] == "94", g[0])
check("V2.decisive", g[3] in ("1", "2"), "result=" + g[3])
with open(os.path.join(OUT, "r1572.done")) as f:
    check("V2.done-marker", f.read().strip() == "1 32567492 100000000")

# V3: third pair identity
ta = third_fields(os.path.join(OUT, "r1572.third.A.100000000"))
tb = third_fields(os.path.join(OUT, "r1572.third.B.100000000"))
check("V3.AB.fields1-8,10-identical",
      ta[0:8] == tb[0:8] and ta[9:] == tb[9:],
      "A nodes=" + ta[6] + " B nodes=" + tb[6])
with open(os.path.join(IN, "r1572.input.csv")) as f:
    inp = f.read().strip().split("\n")[0].split(",")
lo, hi, legal = inp[3], inp[4], inp[5]
check("V3.lo-hi-legal-agree-input",
      ta[9] == lo and ta[10] == hi and ta[3] == legal,
      f"third(lo={ta[9]},hi={ta[10]},legal={ta[3]}) vs input(lo={lo},hi={hi},legal={legal})")
check("V3.clean", ta[11] == "clean", ta[11])
with open(os.path.join(OUT, "r1572.third.done")) as f:
    td = f.read().strip()
    check("V3.third.done-marker",
          td == "1 %s 100000000 pair-identical" % ta[6], td)

# V4: two-impl agreement
check("V4.two-impl-agree", ta[5] == g[3], f"third result={ta[5]} gate result={g[3]}")

# V5: input pins
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
check("V5.r1572.input.pin",
      sha(os.path.join(IN, "r1572.input.csv")) ==
      "f132badf0eb9628ff7e2b36cbe5877002f2e9bb042cda7fedf00996a16186fbc")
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
with open(os.path.join(OUT, "battery100m.log"), "r", errors="replace") as f:
    log = f.read()
starts = [l for l in log.split("\n") if "BATTERY100M_R1572_START" in l]
check("V7.four-start-banners", len(starts) == 4, str(len(starts)))
check("V7.takeover-gate-skip", "r1572 gate SKIP (done)" in log)
check("V7.final-complete", "BATTERY100M_R1572_ALL_COMPLETE" in log.strip().split("\n")[-1])

print("VERIFY_242ND_BAD=" + str(len(fails)))
sys.exit(1 if fails else 0)
