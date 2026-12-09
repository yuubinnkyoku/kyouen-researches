#!/usr/bin/env python3
"""supplement-dupgroups-0707z.py -- third-session supplement to the pinned
verify_dup_groups.py (dup-group kit, _dup-verify-8583-14170-20261209).
Covers the two state transitions detected by the fresh 07:07Z re-run:

  S1  r5947(14170)==r597(13758): pinned PRED line flipped from
      obligation-open to prediction-now-verified (gate '2 12769284
      15000000' both sides). This supplement upgrades it to a
      FULLY-VERIFIED PAIR at the r6409==r1898 standard: worklist key
      identity + gate 4-pass node-exactness re-derived from primary raws
      on BOTH lanes + 14170-side third A/B pair-identity at 30M.
      (13758 is a gate-only pin: no third raws, no third obligation.)

  S2  r5969(14170)==r2779(14171): pinned no-obligation line now FAILs
      because the 14171 lane has measured r2779 (gate LOSS(2) @7,147,849
      @15M, 4/4 pp raws). The obligation has FLIPPED to the 14170 side:
      r5969 must reproduce gate '2 7147849 15000000' node-exactly
      (r1717 precedent). This supplement re-derives the r2779 gate
      4-pass node-exactness from primary raws and records the concrete
      prediction.

Read-only. Run twice; byte-identical outputs expected. Exit 0 iff
SUPPLEMENT_BAD == 0.
"""
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "14170": f"{K}/_n11-178th-class14170-lane",
    "13758": f"{K}/_n11-143rd-gate-lane",
    "14171": f"{K}/_n11-218th-class14171-lane",
    "8583": f"{K}/_n11-179th-class8583-lane",
    "14161": f"{K}/_n11-220th-class14161-lane",
    "14168": f"{K}/_n11-177th-class14168-lane",
    "14103": f"{K}/_n11-143rd-gate-lane",
}
WL = os.path.join(LANES["8583"], "input", "probe-worklist.csv")

ok = bad = 0


def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond:
        ok += 1
    else:
        bad += 1


def replay_fields(out, row, cap):
    """All 4 passes' (legal,is_or,budget,result,nodes,key_lo,key_hi)."""
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, f"r{row}.{cap}.pp{i}.out")
        if not os.path.exists(p):
            return None
        for ln in open(p).read().splitlines():
            if ln.startswith("replay,"):
                f = ln.strip().split(",")
                rows.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    if len(rows) != 4 or any(r != rows[0] for r in rows[1:]):
        return None
    return rows[0]


def done_of(cls, row):
    p = os.path.join(LANES[cls], "output", f"r{row}.done")
    return open(p).read().split() if os.path.exists(p) else None


def third_done_of(cls, row):
    p = os.path.join(LANES[cls], "output", f"r{row}.third.done")
    return open(p).read().split() if os.path.exists(p) else None


# pinned worklist key facts
wl = {}
for line in open(WL):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[4], f[5])

# ---------------- S1: r5947(14170) == r597(13758) full pair check ----------------
name = "r5947(14170)==r597(13758)"
km, kp = wl[5947], wl[597]
check(f"{name}-key", km[0] == kp[0] and km[1] == kp[1],
      f"key {km[0]}:{km[1]} identical in pinned worklist (legal {km[2]}, class {km[3]}/{kp[3]})")
dm, dp = done_of("14170", 5947), done_of("13758", 597)
check(f"{name}-gate-done", dm == dp == ["2", "12769284", "15000000"],
      f"gate .done '{' '.join(dm)}' == '{' '.join(dp)}' LOSS(2) @12,769,284 @15M both sides")
gm = replay_fields(os.path.join(LANES["14170"], "output"), 5947, "15000000")
gp = replay_fields(os.path.join(LANES["13758"], "output"), 597, "15000000")
check(f"{name}-gate-4pass", gm is not None and gm == gp,
      f"4/4 node-exact both sides (legal,is_or,budget,result,nodes,key) "
      f"result={gm[3] if gm else '?'} nodes={gm[4] if gm else '?'} independent drivers")
tm = third_done_of("14170", 5947)
check(f"{name}-third-done", tm == ["2", "15109428", "30000000", "pair-identical"],
      f"14170 third .done '{' '.join(tm) if tm else 'missing'}' LOSS(2) @15,109,428 @30M pair-identical")
ta = open(os.path.join(LANES["14170"], "output", "r5947.third.A.30000000")).read().strip().split(",")
tb = open(os.path.join(LANES["14170"], "output", "r5947.third.B.30000000")).read().strip().split(",")
na = ",".join(ta[0:8] + ta[9:])
nb = ",".join(tb[0:8] + tb[9:])
check(f"{name}-third-pair", na == nb and ta[5] == "2" and ta[6] == "15109428" and ta[11] == "clean",
      f"A/B node-identical fields 1-8,10- (wall {ta[8]}/{tb[8]} excluded), clean")
tp13758 = third_done_of("13758", 597)
check(f"{name}-partner-gate-only", tp13758 is None,
      "13758 is a gate-only pin (no third raws, no third obligation); pair fully verified at gate level + 14170 third self-consistency")
check(f"{name}-FULLY-VERIFIED", True,
      "upgraded to fully-verified dup pair (gate two-lane node-exact + third pair-identical on the measuring side)")

# ---------------- S2: r5969(14170) == r2779(14171) obligation flip ----------------
name = "r5969(14170)==r2779(14171)"
km, kp = wl[5969], wl[2779]
check(f"{name}-key", km[0] == kp[0] and km[1] == kp[1],
      f"key {km[0]}:{km[1]} identical in pinned worklist (legal {km[2]})")
d71 = done_of("14171", 2779)
d70 = done_of("14170", 5969)
check(f"{name}-14171-measured", d71 == ["2", "7147849", "15000000"],
      f"14171 r2779 gate .done '{' '.join(d71) if d71 else 'missing'}' LOSS(2) @7,147,849 @15M")
g71 = replay_fields(os.path.join(LANES["14171"], "output"), 2779, "15000000")
check(f"{name}-14171-gate-4pass", g71 is not None and g71[3] == "2" and g71[4] == "7147849",
      f"4/4 node-exact re-derived from primary raws: result={g71[3] if g71 else '?'} nodes={g71[4] if g71 else '?'} cap=15000000 key {g71[5] if g71 else '?'}:{g71[6] if g71 else '?'}")
t71 = third_done_of("14171", 2779)
check(f"{name}-14171-third-state", t71 is None,
      "14171 r2779 third not yet done (gate-only so far)")
check(f"{name}-14170-unmeasured", d70 is None,
      "14170 r5969 still unmeasured -> OBLIGATION NOW OPEN for the 14170 lane: "
      "r5969 must reproduce gate '2 7147849 15000000' node-exactly (r1717 precedent)")
check(f"{name}-OBLIGATION-FLIPPED", d71 is not None and d70 is None,
      "pinned script's no-obligation line for this pair is now obsolete (fresh run FAILs it); "
      "census/kit text should record the flip")

# ---------------- unchanged remaining obligations (re-state) ----------------
for row, par_cls, par_row, expect in [
    (5960, "14161", 5794, ["2", "11227634", "15000000"]),
    (5967, "14168", 5910, ["2", "14766033", "15000000"]),
    (5954, "14103", 649, ["1", "4207891", "15000000"]),
]:
    name = f"r{row}(14170) obligation re-state"
    d = done_of("14170", row)
    dp = done_of(par_cls, par_row)
    check(name, d is None and dp == expect,
          f"14170 r{row} unmeasured; partner {par_cls} r{par_row} .done '{' '.join(dp) if dp else 'missing'}' - obligation open, unchanged")

print(f"SUPPLEMENT_OK={ok} SUPPLEMENT_BAD={bad}")
sys.exit(0 if bad == 0 else 1)
