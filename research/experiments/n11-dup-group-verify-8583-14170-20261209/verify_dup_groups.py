#!/usr/bin/env python3
"""Machine verification of cross-lane duplicate-key groups involving
the 14170 and 8583 lanes (session owner per reclaim claim e4795f65).

Duplicate pairs and their provenance (lane READMEs, prep-time dup
scans; string-compared keys on the pinned worklist 202992f5...):
- 8583: r6378 = r1694 (class 5535), r6379 = r1780 (class 6040),
  r6409 = r1898 (class 14338, partner measured, 8583 side pending).
- 14170: r5929 = r1278 (class 12857, 193rd-kit WIN pin),
  r5947 = r597 (class 13758, 143rd gate lane, gate-only pin),
  r5954 = r649 (class 14103, 143rd gate lane, gate-only WIN pin),
  r5960 = r5794 (class 14161, partner measured),
  r5967 = r5910 (class 14168, partner measured),
  r5969 = r2779 (class 14171, partner NOT measured - no obligation).

For every pair where BOTH sides are measured, this script re-derives
the full gate 4-pass node-exactness and third A/B pair identity from
primary raws on both lane mounts and requires node-exact agreement
across the two independent lane drivers (different sessions, same
pinned engines). Read-only. Run twice; byte-identical outputs.
"""
import hashlib, os, sys

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def lines_of(p):
    return open(p).read().splitlines()

def gate_row(out, row, cap):
    """(legal,is_or,budget,result,nodes,key_lo,key_hi) averaged over the
    4 passes; returns None if any pass missing or fields disagree."""
    rows = []
    for i in (1, 2, 3, 4):
        p = f"{out}/r{row}.{cap}.pp{i}.out"
        if not os.path.exists(p):
            return None
        for l in lines_of(p):
            if l.startswith("replay,"):
                f = l.strip().split(",")
                rows.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    if len(rows) != 4 or any(r != rows[0] for r in rows[1:]):
        return None
    return rows[0]

def third_row(out, row, cap):
    p = f"{out}/r{row}.third.A.{cap}"
    if not os.path.exists(p):
        return None
    f = lines_of(p)[0].split(",")
    return (f[3], f[5], f[6], f[7], f[9], f[10], f[11])

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond: ok += 1
    else: bad += 1

K = "/home/user/knowledge/kyouen-research"
LANES = {"8583": f"{K}/_n11-179th-class8583-lane", "14170": f"{K}/_n11-178th-class14170-lane",
         "5535": f"{K}/_n11-172nd-class5535-lane", "6040": f"{K}/_n11-173rd-class6040-lane",
         "14338": f"{K}/_n11-205th-class14338-lane", "12857": f"{K}/_n11-164th-class12857-lane",
         "14161": f"{K}/_n11-220th-class14161-lane", "14168": f"{K}/_n11-177th-class14168-lane",
         "13758": f"{K}/_n11-143rd-gate-lane", "14103": f"{K}/_n11-143rd-gate-lane",
         "14171": f"{K}/_n11-218th-class14171-lane"}

def done_of(cls, row):
    p = f"{LANES[cls]}/output/r{row}.done"
    return open(p).read().split() if os.path.exists(p) else None

def third_done_of(cls, row):
    p = f"{LANES[cls]}/output/r{row}.third.done"
    return open(p).read().split() if os.path.exists(p) else None

# Worklist key identity for each pair
wl = {}
for line in open(f"{LANES['8583']}/input/probe-worklist.csv"):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[4], f[5])

PAIRS = [("8583", 6378, "5535", 1694), ("8583", 6379, "6040", 1780),
         ("14170", 5929, "12857", 1278), ("14170", 5960, "14161", 5794),
         ("14170", 5967, "14168", 5910)]

for my_cls, my_row, par_cls, par_row in PAIRS:
    name = f"r{my_row}({my_cls})==r{par_row}({par_cls})"
    kw_mine, kw_par = wl[my_row], wl[par_row]
    check(f"{name}-key", kw_mine[0] == kw_par[0] and kw_mine[1] == kw_par[1],
          f"key {kw_mine[0]}:{kw_mine[1]} identical in pinned worklist")
    dm, dp = done_of(my_cls, my_row), done_of(par_cls, par_row)
    if dm is None and dp is not None:
        tp = third_done_of(par_cls, par_row)
        check(f"{name}-obligation-open", True,
              f"partner measured gate '{' '.join(dp)}'"
              + (f" third '{' '.join(tp)}'" if tp else " (gate-only pin)")
              + "; my side unmeasured - node-exact reproduction obligation open")
        continue
    if dm is None and dp is None:
        check(f"{name}-no-obligation", True, "both sides unmeasured")
        continue
    if dp is None:
        check(f"{name}-partner-missing", False, "my side measured but partner .done missing")
        continue
    check(f"{name}-gate-done", dm == dp, f"gate .done '{' '.join(dm)}' == '{' '.join(dp)}' (node-exact, independent drivers)")
    gm = gate_row(LANES[my_cls] + "/output", my_row, dm[2])
    gp = gate_row(LANES[par_cls] + "/output", par_row, dp[2])
    check(f"{name}-gate-4pass", gm is not None and gm == gp,
          f"4/4 node-exact both sides result={gm[3] if gm else '?'} nodes={gm[4] if gm else '?'} cap={dm[2]}")
    tm, tp = third_done_of(my_cls, my_row), third_done_of(par_cls, par_row)
    if tm is None or tp is None:
        check(f"{name}-third", False, "third.done missing on a side")
        continue
    check(f"{name}-third-done", tm == tp, f"third .done '{' '.join(tm)}' == '{' '.join(tp)}'")
    am = third_row(LANES[my_cls] + "/output", my_row, tm[2])
    ap = third_row(LANES[par_cls] + "/output", par_row, tp[2])
    check(f"{name}-third-raws", am is not None and am == ap,
          f"A-side raw fields identical (legal,result,nodes,second,key_lo,key_hi,status) third nodes={am[2] if am else '?'}")

# Forward obligations (partner measured, my side pending): state the
# node-exact predictions the lane must reproduce.
PRED = [("8583", 6409, "14338", 1898), ("14170", 5947, "13758", 597), ("14170", 5954, "14103", 649)]
for my_cls, my_row, par_cls, par_row in PRED:
    name = f"r{my_row}({my_cls})==r{par_row}({par_cls})"
    kw_mine, kw_par = wl[my_row], wl[par_row]
    check(f"{name}-key", kw_mine[0] == kw_par[0] and kw_mine[1] == kw_par[1],
          f"key {kw_mine[0]}:{kw_mine[1]} identical in pinned worklist")
    dp = done_of(par_cls, par_row)
    dm = done_of(my_cls, my_row)
    if dm is not None:
        check(f"{name}-prediction-now-verified", dm == dp,
              f"both sides measured: '{' '.join(dm)}' vs '{' '.join(dp)}'")
    else:
        tp = third_done_of(par_cls, par_row)
        check(f"{name}-obligation-open", dp is not None,
              f"partner gate .done '{' '.join(dp) if dp else 'missing'}'"
              + (f" third '{' '.join(tp)}'" if tp else " (gate-only pin)")
              + " - node-exact reproduction obligation open for this lane")
# r5969 == r2779: partner unmeasured, no obligation either way
check("r5969(14170)==r2779(14171)-no-obligation",
      done_of("14170", 5969) is None and done_of("14171", 2779) is None,
      "both sides unmeasured; whichever measures first creates the obligation (r1717 precedent)")

print(f"SUMMARY ok={ok} bad={bad}")
sys.exit(1 if bad else 0)
