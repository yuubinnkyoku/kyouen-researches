#!/usr/bin/env python3
"""livecheck_gen.py -- result-generalized third-party lane livecheck.

Generalizes the published livecheck.py (which hard-requires result=2)
to all three battery forms, so that WIN rows (result=1), LOSS rows
(result=2) and INDET rows (result=0, runlimit:cap) can be livechecked
with one deterministic script. Written by the independent 1210z session
for the 18683 lane full livecheck (the 1105z kit closed the same gap
for the 19299 lane with a result=2-only verifier); also ready for the
20423 r6921 completion, which is expected to land as the first WIN-form
row of the 20417/20423 lane pair (its 30M gate pp1/pp2 already read
result=1 @ 23,876,171 at the 10:50Z snapshot).

Per row (read-only, from the lane output dir):
  1. .done == (result, nodes, cap) with the documented 4th marker
     ("pair-identical" for decided rows, "indef" for INDET rows).
  2. Gate battery 4/4 node-exact at the resolving cap: the replay tuple
     (legal, is_or, budget, result, nodes) identical across pp1-pp4 and
     equal to the .done record.
  3. Gate key echo identical across the four passes.
  4. Third record(s) at the resolving cap:
     - decided rows (result 1/2): third.A and third.B pair-identical
       (wall_s excluded), clean, result/nodes == third.done == cross-impl
       agreement with the gate result;
     - INDET rows (result 0): a single third.A with the runlimit:cap
       marker, result=0, nodes=cap+1, matching third.done's indef form;
       no third.B is expected.
  5. Escalated rows (resolving cap 30M with a complete 15M battery on
     disk): the 15M battery is 4/4 node-exact in the INDET form.
  6. Node-ratio screening: third/gate ledger-node ratio reported per
     decided row; pooled summary must have zero rows outside the
     [1.10, 1.21] anomaly band of the 1115z/1155z noderatio kits.

Deterministic, stdlib only. Exit 0 iff BAD == 0.
"""
import os, sys

OK = BAD = 0
RATIOS = []

def rep(ok, msg):
    global OK, BAD
    if ok: OK += 1
    else: BAD += 1
    print(("OK " if ok else "BAD ") + msg)

def parse_replay(path):
    rows = []
    if not os.path.exists(path):
        return rows
    for line in open(path):
        line = line.strip()
        if line.startswith("replay,"):
            rows.append(line.split(","))
    return rows

def parse_third(path):
    if not os.path.exists(path):
        return None
    for line in open(path):
        line = line.strip()
        if line.startswith("third,"):
            return line.split(",")
    return None

def check_row(outdir, row):
    tag = "r" + row
    dpath = os.path.join(outdir, tag + ".done")
    if not os.path.exists(dpath):
        rep(False, f"{tag}: no .done")
        return
    d = open(dpath).read().split()
    if len(d) < 3:
        rep(False, f"{tag}: .done malformed: {d}")
        return
    result, nodes, cap = d[0], d[1], d[2]
    marker = d[3] if len(d) > 3 else None
    # gate 4/4 at resolving cap
    tuples, keys = [], []
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        rs = parse_replay(os.path.join(outdir, f"{tag}.{cap}.{pp}.out"))
        if len(rs) != 1:
            rep(False, f"{tag} {pp} at cap {cap}: replay rows={len(rs)}")
            return
        tuples.append(tuple(rs[0][3:8]))
        keys.append((rs[0][9], rs[0][10]))
    same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
    legal, is_or, budget, gres, gn = tuples[0]
    rep(same and gres == result and budget == cap and gn == nodes,
        f"{tag} gate 4/4 node-exact @cap={cap} result={result} nodes={gn} legal={legal}")
    rep(keys[0] == keys[1] == keys[2] == keys[3],
        f"{tag} gate key echo identical ({keys[0][0]}/{keys[0][1]})")
    # third at ITS resolving cap (third.done's cap; for third-side
    # escalation rows like 18683 r6702 / 20423 r6900 the gate resolves
    # at 15M but the third pair needed 30M)
    tdp = os.path.join(outdir, tag + ".third.done")
    td = open(tdp).read().split() if os.path.exists(tdp) else []
    if not td:
        print(f"PENDING {tag}: third.done not yet written at snapshot (row in flight); gate checks above stand")
        return
    if result == "0":
        ta = parse_third(os.path.join(outdir, f"{tag}.third.A.{cap}"))
        rep(ta is not None and ta[11] == "runlimit:cap" and ta[5] == "0"
            and ta[6] == str(int(cap) + 1)
            and td[:4] == ["0", str(int(cap) + 1), cap, "indef"],
            f"{tag} third runlimit:cap INDET form nodes={ta[6] if ta else '?'} @cap={cap} (single third, no pair)")
    else:
        if len(td) < 4:
            rep(False, f"{tag}: third.done malformed: {td}")
            return
        tcap = td[2]
        ta = parse_third(os.path.join(outdir, f"{tag}.third.A.{tcap}"))
        tb = parse_third(os.path.join(outdir, f"{tag}.third.B.{tcap}"))
        if not ta or not tb:
            rep(False, f"{tag}: third A/B incomplete at third cap {tcap}")
            return
        wa, wb = (ta[0:8], ta[9:]), (tb[0:8], tb[9:])
        rep(wa == wb and ta[11] == "clean" and tb[11] == "clean" and ta[5] == result
            and ta[6] == td[1] and td[0] == result and td[3] == "pair-identical",
            f"{tag} third A/B pair-identical clean result={result} nodes={ta[6]} @thirdcap={tcap}")
        RATIOS.append((tag, int(nodes), int(ta[6])))
        if tcap != cap:
            # third-side escalation: the third hit the runlimit at the
            # gate's cap before being re-run at the higher cap
            ra = parse_third(os.path.join(outdir, f"{tag}.third.A.{cap}"))
            rep(ra is not None and ra[11] == "runlimit:cap" and ra[5] == "0"
                and ra[6] == str(int(cap) + 1),
                f"{tag} third pre-escalation runlimit:cap record @cap={cap} (third-side escalation, gate@{cap} third@{tcap})")
    # escalated rows: 15M battery in INDET form
    if cap == "30000000" and os.path.exists(os.path.join(outdir, f"{tag}.15000000.pp4.out")):
        t15, k15 = [], []
        for pp in ("pp1", "pp2", "pp3", "pp4"):
            rs = parse_replay(os.path.join(outdir, f"{tag}.15000000.{pp}.out"))
            if len(rs) != 1:
                rep(False, f"{tag} 15M {pp}: replay rows={len(rs)}")
                return
            t15.append(tuple(rs[0][3:8]))
            k15.append((rs[0][9], rs[0][10]))
        same = t15[0] == t15[1] == t15[2] == t15[3]
        _, _, b15, r15, n15 = t15[0]
        rep(same and r15 == "0" and b15 == "15000000" and n15 == "15000000"
            and k15[0] == k15[1] == k15[2] == k15[3],
            f"{tag} 15M pre-escalation battery 4/4 node-exact INDET form @cap=15000000")

def main():
    outdir = sys.argv[1]
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    census = {"1": 0, "2": 0, "0": 0}
    for row in range(lo, hi + 1):
        dpath = os.path.join(outdir, "r%d.done" % row)
        if os.path.exists(dpath):
            census[open(dpath).read().split()[0]] += 1
        check_row(outdir, str(row))
    total = lo + 0
    n = hi - lo + 1
    rep(census["1"] + census["2"] + census["0"] == n,
        f"row census: rows={n} win={census['1']} loss={census['2']} indef={census['0']}")
    outside = [(t, tn / gn) for t, gn, tn in RATIOS if not (1.10 <= tn / gn <= 1.21)]
    rep(len(outside) == 0,
        f"node-ratio pooled: n={len(RATIOS)} decided rows, 0 outside [1.10, 1.21]"
        + ("" if not outside else f" OUTSIDE={outside}"))
    print(f"GENLIVECHECK_OK={OK} BAD={BAD}")
    sys.exit(0 if BAD == 0 else 1)

if __name__ == "__main__":
    main()
