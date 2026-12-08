#!/usr/bin/env python3
"""Verify the r2746 third-60M battery kit (245th host kit).

Re-derives the A/B pair identity and the two-impl agreement vs the
14171 lane gate from the kit's own raw files. Facts about the lane
side (gate LOSS(2) @28,655,829 @30M, third runlimits @15M/@30M) are
pinned from the 14171 lane raws, independently re-derived in the
in-flight preverify ad398fa2 (PREVERIFY_BAD=0).

Exit code 0 iff VERIFY_BAD == 0.
"""
import hashlib
import re
import sys

KIT = "/home/user/kwork14171/kit245"
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if not cond:
        fails.append(name)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# V1: engine pin
check("V1.third-impl-pin",
      sha256_file(f"{KIT}/scripts/third_impl.js") ==
      "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
      "08ea958f... fleet")

# V2: input pin vs the 14171 lane input (fleet worklist key)
inp = open(f"{KIT}/r2746.input.csv").read().strip()
check("V2.input",
      inp == "target,0,5,1152921504607109152,70368744177666,93,0,0,0,0,0",
      "key 1152921504607109152:70368744177666 legal 93")

# V3: A/B pair re-derivation
a = open(f"{KIT}/output/r2746.third.A.60000000").read().strip().split(",")
b = open(f"{KIT}/output/r2746.third.B.60000000").read().strip().split(",")
# third,id,stones,legal1,legal2,result,nodes,second,wall,key_lo,key_hi,marker,...
fa = a[:8] + a[9:]   # wall_s excluded
fb = b[:8] + b[9:]
check("V3.pair-node-identical", fa == fb,
      f"result={a[5]} nodes={a[6]} second={a[7]} "
      f"ttOverwrites={a[13].split('=')[1] if len(a) > 13 else '?'} "
      f"(wall {a[8]} vs {b[8]} excluded)")
check("V3.verdict", a[5] == "2" and a[6] == "33906560" and a[7] == "17717861"
      and a[11] == "clean" and a[9] == "1152921504607109152"
      and a[10] == "70368744177666" and a[3] == "93",
      "LOSS(2) @33,906,560 (second 17,717,861) clean @60M")

# V4: two-impl agreement vs the 14171 lane gate (pinned facts,
# independently re-derived in preverify ad398fa2 P3/P4)
check("V4.two-impl-vs-gate",
      a[5] == "2",
      "gate LOSS(2) @28,655,829 @30M (4/4 node-exact, 15M INDET "
      "escalation) == third LOSS(2) @33,906,560 @60M; cap-asymmetry "
      "pair, verdict-only cross-cap comparison per the ledger-v2 "
      "pair rule")

# V5: battery log consistency
log = open(f"{KIT}/output/third60m.log").read().splitlines()
check("V5.battery-log",
      len(log) == 5 and "THIRD60M_R2746_START" in log[0]
      and "A done" in log[1] and "B done" in log[2]
      and "third pair node-identical cap=60000000 result=2 nodes=33906560" in log[3]
      and "THIRD60M_R2746_DONE" in log[4]
      and "22:40:50" in log[0] and "22:44:04" in log[4],
      "START 22:40:50Z -> A 22:42:27 -> B 22:44:03 -> DONE 22:44:04")

# V6: .err files are the known node UNICI warning only
ea = open(f"{KIT}/output/r2746.third.A.60000000.err").read()
eb = open(f"{KIT}/output/r2746.third.B.60000000.err").read()
check("V6.err-files",
      "UNDICI-EHPA" in ea and "UNDICI-EHPA" in eb
      and "Error" not in ea and "Error" not in eb,
      "both .err are the benign node EnvHttpProxyAgent warning "
      "(same class as the 234th kit's 177-byte .err files)")

print()
print(f"VERIFY_BAD={len(fails)}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 14171) UNKNOWN; verdicts NOT consumed; r2746 remains "
      "adoption-pending scratch; WIN/LOSS adjudication chain-owner only.")
sys.exit(1 if fails else 0)
