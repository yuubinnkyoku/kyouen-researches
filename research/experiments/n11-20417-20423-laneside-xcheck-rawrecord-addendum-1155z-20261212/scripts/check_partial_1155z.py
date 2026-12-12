#!/usr/bin/env python3
"""check_partial_1155z.py -- NEW addendum script (1155z kit, not byte-identical
to any earlier kit script; disclosed as new).

Covers the two rows that sit exactly on the 10:50Z snapshot boundary of this
session's knowledge mount and therefore cannot go through livecheck.py:
- livecheck.py would crash on r6890 (third.A/B present, third.done marker not
  yet written -> td[1] IndexError), so r6890 is checked here as
  MEASURED-PENDING-MARKER (gate 4/4 + third pair-identical verified; the
  marker is disclosed as absent, which is NOT a BAD).
- r6921 (20423) is mid-flight in its 15M->30M escalation: 15M battery 4/4
  INDET form + 30M pp1/pp2 node-exact pair recorded; pp3/pp4/third pending.
  Recorded as IN-FLIGHT, not BAD. No verdict is consumed; result=1 at the
  gate is an adoption-pending scratch battery value pending the third pair.

Deterministic, stdlib only. Exit 0 iff no BAD."""
import os
import sys

L17 = os.environ.get("LANE20417_DIR",
      "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane") + "/output"
L23 = os.environ.get("LANE20423_DIR",
      "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane") + "/output"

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

# ---- r6890 (20417): gate complete + third pair measured, marker pending ----
tag = "r6890"
done = open(os.path.join(L17, tag + ".done")).read().split()
rep(done == ["2", "3558141", "15000000"],
    f"{tag} gate .done == 2 3558141 15000000 (result=2)")
tuples, keys = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = replay_rows(os.path.join(L17, f"{tag}.15000000.{pp}.out"))
    if not rs or len(rs) != 1:
        rep(False, f"{tag} {pp}: replay rows={rs if rs is None else len(rs)}")
        sys.exit(1)
    tuples.append(tuple(rs[0][3:8]))
    keys.append((rs[0][9], rs[0][10]))
same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
rep(same and tuples[0][3] == "2" and tuples[0][4] == "3558141",
    f"{tag} gate 4/4 node-exact @cap=15000000 result=2 nodes=3558141 legal={tuples[0][0]}")
rep(keys[0] == keys[1] == keys[2] == keys[3],
    f"{tag} gate key echo identical ({keys[0][0]}/{keys[0][1]})")
ta = third_row(os.path.join(L17, f"{tag}.third.A.15000000"))
tb = third_row(os.path.join(L17, f"{tag}.third.B.15000000"))
rep(bool(ta) and bool(tb) and ta[0:8] == tb[0:8] and ta[9:] == tb[9:]
    and ta[11] == "clean" and tb[11] == "clean" and ta[5] == "2" and ta[6] == "4033719",
    f"{tag} third A/B pair-identical clean result=2 nodes=4033719 @cap=15000000")
td = os.path.join(L17, tag + ".third.done")
rep(not os.path.exists(td),
    f"{tag} third.done marker ABSENT at snapshot boundary (disclosed; row complete-pending-marker, not BAD)")

# ---- r6921 (20423): 15M INDET -> 30M escalation, in flight ----
tag = "r6921"
t15, k15 = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = replay_rows(os.path.join(L23, f"{tag}.15000000.{pp}.out"))
    if not rs or len(rs) != 1:
        rep(False, f"{tag} 15M {pp}: replay rows missing")
        break
    t15.append(tuple(rs[0][3:8]))
    k15.append((rs[0][9], rs[0][10]))
else:
    same = t15[0] == t15[1] == t15[2] == t15[3]
    rep(same and t15[0][3] == "0" and t15[0][4] == "15000000",
        f"{tag} 15M battery 4/4 node-exact INDET form result=0 nodes=15000000 legal={t15[0][0]}")
    rep(k15[0] == k15[1] == k15[2] == k15[3],
        f"{tag} 15M key echo identical ({k15[0][0]}/{k15[0][1]})")
t30 = []
for pp in ("pp1", "pp2"):
    rs = replay_rows(os.path.join(L23, f"{tag}.30000000.{pp}.out"))
    if not rs or len(rs) != 1:
        rep(False, f"{tag} 30M {pp}: replay rows missing")
        break
    t30.append(tuple(rs[0][3:8]))
else:
    rep(t30[0] == t30[1] and t30[0][3] == "1" and t30[0][4] == "23876171",
        f"{tag} 30M pp1/pp2 node-exact pair result=1 nodes=23876171 (WIN-form gate value, third pair pending)")
rep(not os.path.exists(os.path.join(L23, tag + ".30000000.pp3.out"))
    and not os.path.exists(os.path.join(L23, tag + ".done")),
    f"{tag} 30M pp3/pp4 + .done absent (in flight at snapshot boundary, disclosed)")

print(f"PARTIALCHECK1155Z_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
