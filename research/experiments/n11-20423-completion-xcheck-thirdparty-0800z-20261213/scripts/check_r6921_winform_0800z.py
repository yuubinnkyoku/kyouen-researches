#!/usr/bin/env python3
"""check_r6921_winform_0800z.py -- NEW third-party script (0800z kit, not
byte-identical to any earlier kit script; disclosed as new).

Third-party verification of 20423 r6921, the first WIN-form row of the
20417/20423 lane pair (gate 30M result=1 @ 23,876,171 nodes), after the
07:55Z resume (claim 4fe3af7b) completed the row that was left mid-flight
by the 2026-12-12 10:50Z reset.

Checks (read-only, deterministic, stdlib only; exit 0 iff no BAD):
 1. facts-file key/legal vs every raw's key echo (gate + third).
 2. 15M gate battery 4/4 node-exact INDET form (result=0, nodes=budget),
    identical to the 1155z addendum's in-flight record.
 3. 30M gate battery 4/4 node-exact WIN form (result=1 @ 23,876,171),
    pp1/pp2 = the pre-reset passes recorded by the 1155z addendum,
    pp3/pp4 = the post-resume passes; all four node-exact.
 4. .done marker == "1 23876171 30000000" (gate-resolved WIN form).
 5. third.A at 15M: INDET form (result=0, budget.n=cap+1, runlimit:cap).
 6. third pair at 30M (when landed): A/B pair-identical on fields
    0-7,9- (wallS excluded), reason=clean, result=1, third.done ==
    "1 <budget.n> 30000000 pair-identical". PENDING (not BAD) until then.
 7. Node-ratio data point: third budget.n / gate nodes at 30M (report).

No verdict is consumed. result=1 is an adoption-pending scratch battery
value; WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances.
"""
import os
import sys

L23 = os.environ.get("LANE20423_DIR",
      "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane") + "/output"
L23IN = os.environ.get("LANE20423_INPUT",
      "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane") + "/input"

OK = BAD = 0
def rep(ok, msg):
    global OK, BAD
    if ok: OK += 1
    else: BAD += 1
    print(("OK " if ok else "BAD ") + msg)

def replay_rows(path):
    rows = []
    if not os.path.exists(path):
        return None
    for line in open(path):
        line = line.strip()
        if line.startswith("replay,"):
            rows.append(line.split(","))
    return rows

def third_row(path):
    if not os.path.exists(path):
        return None
    for line in open(path):
        line = line.strip()
        if line.startswith("third,"):
            return line.split(",")
    return None

TAG = "r6921"
ROW = "6921"
EXP_KEY_LO, EXP_KEY_HI, EXP_LEGAL = "1155173306584793088", "131072", "90"

# ---- 1. facts file ----
facts = None
for line in open(os.path.join(L23IN, "rows6898-6955-facts.txt")):
    f = line.strip().split(",")
    if f and f[0] == ROW:
        facts = f
        break
rep(bool(facts) and facts[1] == EXP_KEY_LO + ":" + EXP_KEY_HI and facts[2] == EXP_LEGAL,
    f"{TAG} facts key/legal == {EXP_KEY_LO}:{EXP_KEY_HI} legal={EXP_LEGAL}")

# ---- 2. 15M battery 4/4 INDET form ----
t15, k15 = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = replay_rows(os.path.join(L23, f"{TAG}.15000000.{pp}.out"))
    if not rs or len(rs) != 1:
        rep(False, f"{TAG} 15M {pp}: replay rows missing")
        sys.exit(1)
    t15.append(tuple(rs[0][3:8]))
    k15.append((rs[0][9], rs[0][10]))
same15 = t15[0] == t15[1] == t15[2] == t15[3]
rep(same15 and t15[0][3] == "0" and t15[0][4] == "15000000" and t15[0][0] == EXP_LEGAL,
    f"{TAG} 15M battery 4/4 node-exact INDET form result=0 nodes=15000000 legal={t15[0][0]}")
rep(k15[0] == k15[1] == k15[2] == k15[3] and k15[0] == (EXP_KEY_LO, EXP_KEY_HI),
    f"{TAG} 15M key echo identical == facts ({k15[0][0]}/{k15[0][1]})")

# ---- 3. 30M battery 4/4 WIN form ----
t30, k30 = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = replay_rows(os.path.join(L23, f"{TAG}.30000000.{pp}.out"))
    if not rs or len(rs) != 1:
        rep(False, f"{TAG} 30M {pp}: replay rows missing")
        sys.exit(1)
    t30.append(tuple(rs[0][3:8]))
    k30.append((rs[0][9], rs[0][10]))
same30 = t30[0] == t30[1] == t30[2] == t30[3]
rep(same30 and t30[0][2] == "30000000" and t30[0][3] == "1" and t30[0][4] == "23876171"
    and t30[0][0] == EXP_LEGAL,
    f"{TAG} 30M battery 4/4 node-exact WIN form result=1 nodes=23876171 legal={t30[0][0]}")
rep(k30[0] == k30[1] == k30[2] == k30[3] and k30[0] == (EXP_KEY_LO, EXP_KEY_HI),
    f"{TAG} 30M key echo identical == facts ({k30[0][0]}/{k30[0][1]})")
rep(t30[0][0:2] == t15[0][0:2],
    f"{TAG} 30M legal/is_or fields identical to 15M battery ({t30[0][0]}/{t30[0][1]})")

# ---- 4. .done marker ----
d = open(os.path.join(L23, TAG + ".done")).read().split()
rep(d == ["1", "23876171", "30000000"],
    f"{TAG} gate .done == 1 23876171 30000000 (WIN form at 30M)")

# ---- 5. third.A at 15M: INDET form ----
ta15 = third_row(os.path.join(L23, f"{TAG}.third.A.15000000"))
rep(bool(ta15) and ta15[1] == ROW and ta15[5] == "0" and ta15[6] == "15000001"
    and ta15[11] == "runlimit:cap" and ta15[3] == EXP_LEGAL and ta15[4] == EXP_LEGAL
    and ta15[9] == EXP_KEY_LO and ta15[10] == EXP_KEY_HI,
    f"{TAG} third.A@15M INDET form (result=0 budget.n=15000001 runlimit:cap, key/legal echo ok)")

# ---- 6. third pair at 30M ----
ta30 = third_row(os.path.join(L23, f"{TAG}.third.A.30000000"))
tb30 = third_row(os.path.join(L23, f"{TAG}.third.B.30000000"))
tdone = os.path.join(L23, TAG + ".third.done")
if not ta30:
    print(f"PENDING {TAG}: third.A@30M not landed yet (lane in flight)")
elif not tb30:
    rep(ta30[1] == ROW and ta30[9] == EXP_KEY_LO and ta30[10] == EXP_KEY_HI,
        f"{TAG} third.A@30M landed, key echo ok (B pending)")
    print(f"PENDING {TAG}: third.B@30M not landed yet (lane in flight)")
else:
    wa, wb = ta30[0:8], tb30[0:8]
    ra, rb = ta30[9:], tb30[9:]
    td = open(tdone).read().split() if os.path.exists(tdone) else []
    rep(wa == wb and ra == rb and ta30[11] == "clean" and tb30[11] == "clean"
        and ta30[5] == "1" and ta30[3] == EXP_LEGAL and ta30[4] == EXP_LEGAL
        and ta30[9] == EXP_KEY_LO and ta30[10] == EXP_KEY_HI,
        f"{TAG} third A/B@30M pair-identical clean result=1 budget.n={ta30[6]}")
    rep(td == ["1", ta30[6], "30000000", "pair-identical"],
        f"{TAG} third.done == 1 {ta30[6]} 30000000 pair-identical")
    ratio = int(ta30[6]) / 23876171
    print(f"INFO {TAG} node-ratio third/gate@30M = {ta30[6]}/{'23876171'} = {ratio:.4f}")

print(f"R6921WINCHECK_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
