#!/usr/bin/env python3
"""Assemble the 5 residual-children measurements into a verdict CSV + audits.

Reads output/raw/ (written by scripts/measure_residual5.sh), checks the n11
lane protocol invariants, and writes:
  output/residual-children-verdicts-1300z.csv  (results-gate schema, 10 cols)
  output/audit-log.txt                         (PASS/FAIL audit lines)
  output/summary.json                          (machine summary)

Deliberate naming note: this CSV uses the results-gate SCHEMA but is NOT
named results-gate-*.csv. Its `row` values are s5_index values, not probe
worklist rows: the 5 children are the coverage-gap children that were never
part of any worklist (n11-19root-ifadopted-frontier-refresh-1230z addendum-2).
Feeding it to public_ledger_refresh.py would (correctly) raise RANGE
conflicts; ledger integration needs an annex decision by the chain owner.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

# keyid -> (class, serves_first, serves_third, lo, hi) -- from
# n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/residual-children-nearfree.csv
KEYS = {
    93823: (11779, 16, 69, 1297036830121656320, 131073),
    645317: (19299, 37, 30, 1153062242096250880, 67633152),
    671129: (20417, 37, 80, 1155173373140013056, 131072),
    550446: (23482, 26, 40, 1153203048571469824, 16),
    744767: (23482, 26, 40, 1152921573611536384, 16),
}
K18 = (1152921504606848033, 268435456)
K18_GATE_PIN = ("88", "0", "15000000", "2", "2794769")
K18_THIRD_PIN = ("k18cal", "5", "88", "88", "2", "3206199", "1825665")

audit = []


def check(name, ok, detail=""):
    audit.append(("PASS" if ok else "FAIL") + " " + name + (" " + detail if detail else ""))
    return ok


def parse_gate(path):
    """-> list of (prefix_fields, replay_fields) for `replay,...` lines."""
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",replay," not in line:
                continue
            pre, rep = line.split(",replay,", 1)
            out.append((pre.split(","), rep.split(",")))
    return out


def parse_third(path):
    """-> list of (prefix_fields, third_fields) for `third,...` lines."""
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",third," not in line:
                continue
            pre, rest = line.split(",third,", 1)
            # the k18cal bracket prefix uses tag "third", which collides with
            # the output's own leading "third,"; strip one leading token then.
            if rest.startswith("third,"):
                rest = rest[len("third,"):]
            # rest = row,stones,legalIn,legalDerived,result,expansion,ttHits,wallS,lo,hi,reason,quads=..,ttOverwrites=..,memoPower=..
            out.append((pre.split(","), rest.split(",")))
    return out


def main():
    fails = 0

    # ---------------- A0: k18cal brackets ----------------
    gate18 = parse_gate(os.path.join(RAW, "raw-k18cal-gate.txt"))
    third18 = parse_third(os.path.join(RAW, "raw-k18cal-third.txt"))
    ok = len(gate18) == 4
    for pre, rep in gate18:
        # rep: id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
        ok = ok and (rep[2], rep[3], rep[4], rep[5], rep[6]) == K18_GATE_PIN
        ok = ok and rep[8] == str(K18[0]) and rep[9] == str(K18[1])
    fails += not check("A0 k18cal gate bracket 4 passes node-exact vs pin", ok,
                       f"n={len(gate18)}")
    ok = len(third18) == 2
    for pre, tf in third18:
        # tf: row,stones,legalIn,legalDerived,result,expansion,ttHits,wallS,lo,hi,reason,quads,ttOverwrites,memoPower
        ok = ok and tuple(tf[0:7]) == K18_THIRD_PIN
        ok = ok and tf[8] == str(K18[0]) and tf[9] == str(K18[1])
        ok = ok and tf[11] == "quads=95670" and tf[12] == "ttOverwrites=66792"
    fails += not check("A0 k18cal third bracket 2 runs node-exact vs pin (incl ttOverwrites)", ok,
                       f"n={len(third18)}")

    # ---------------- gate passes ----------------
    gates = parse_gate(os.path.join(RAW, "raw-gate-passes.txt"))
    by_key = {}
    for pre, rep in gates:
        kid = int(pre[0])
        cap = int(pre[1])
        pp = pre[2]
        by_key.setdefault(kid, {}).setdefault(cap, {})[pp] = rep
    rows = []
    for kid, (cls, sf, st_, lo, hi) in KEYS.items():
        g15 = by_key.get(kid, {}).get(15000000, {})
        ok = sorted(g15.keys()) == ["pp1", "pp2", "pp3", "pp4"]
        fails += not check(f"A1 {kid} gate 4 fresh-cold passes @15M present", ok,
                          f"n={len(g15)}")
        # node-exactness on (legal,is_or,budget,result,nodes) + key fields
        sigs = {(rep[2], rep[3], rep[4], rep[5], rep[6], rep[8], rep[9]) for rep in g15.values()}
        ok = len(sigs) == 1
        fails += not check(f"A2 {kid} gate 15M node-exact across passes (legal,is_or,budget,result,nodes,key)", ok,
                           f"distinct={len(sigs)}")
        rep0 = list(g15.values())[0] if g15 else None
        if rep0 is None:
            continue
        ok = rep0[1] == "5" and rep0[8] == str(lo) and rep0[9] == str(hi)
        fails += not check(f"A3 {kid} gate key/stones match residual-children CSV", ok)
        verdict = int(rep0[5])
        nodes = int(rep0[6])
        cap, capverdict, capnodes = 15000000, verdict, nodes
        if verdict == 0:
            g30 = by_key.get(kid, {}).get(30000000, {})
            ok = sorted(g30.keys()) == ["b1", "b2", "b3", "b4"]
            fails += not check(f"A1b {kid} 30M battery 4 passes present", ok, f"n={len(g30)}")
            sigs30 = {(rep[2], rep[3], rep[4], rep[5], rep[6], rep[8], rep[9]) for rep in g30.values()}
            ok = len(sigs30) == 1
            fails += not check(f"A2b {kid} gate 30M node-exact across passes", ok,
                              f"distinct={len(sigs30)}")
            if g30:
                rep30 = list(g30.values())[0]
                cap, capverdict, capnodes = 30000000, int(rep30[5]), int(rep30[6])
        rows.append((kid, cls, sf, st_, lo, hi, int(rep0[2]), cap, capverdict, capnodes))

    # ---------------- third A/B ----------------
    thirds = parse_third(os.path.join(RAW, "raw-third.txt"))
    tby = {}
    for pre, tf in thirds:
        kid = int(pre[0])
        cap = int(pre[1])
        tag = pre[2]
        tby.setdefault(kid, {}).setdefault(cap, {})[tag] = tf
    out_rows = []
    for (kid, cls, sf, st_, lo, hi, legal, cap, verdict, nodes) in rows:
        t = tby.get(kid, {}).get(cap, {})
        ok = sorted(t.keys()) == ["A", "B"]
        fails += not check(f"A4 {kid} third A/B pair present at resolving cap {cap}", ok,
                          f"tags={sorted(t.keys())}")
        if not t:
            continue
        ta, tb = t["A"], t["B"]
        # node-identity on fields 1-8,10- (wallS field index 7 here = 9th col) --
        # third row: row,stones,legalIn,legalDerived,result,expansion,ttHits,wallS,lo,hi,reason,...
        # exclude wallS (index 7)
        sig_a = [x for i, x in enumerate(ta) if i != 7]
        sig_b = [x for i, x in enumerate(tb) if i != 7]
        ok = sig_a == sig_b
        fails += not check(f"A5 {kid} third A/B node-identical (wallS excluded)", ok)
        tv = int(ta[4])
        tn = int(ta[5])
        ok = ta[0] == str(kid) and ta[3] == str(legal) and ta[8] == str(lo) and ta[9] == str(hi)
        fails += not check(f"A6 {kid} third key/legal match gate", ok)
        ok = (tv == verdict)
        fails += not check(f"A7 {kid} gate vs third verdict agreement at cap {cap}", ok,
                           f"gate={verdict} third={tv}")
        ok = (verdict != 0) or (ta[10] == "runlimit:cap")
        fails += not check(f"A8 {kid} third reason consistent ({ta[10]})", ok)
        out_rows.append((kid, f"{lo}:{hi}", legal, cap, verdict, nodes, tv, tn, cap,
                         "identical" if sig_a == sig_b else "MISMATCH"))

    # ---------------- write outputs ----------------
    csv_path = os.path.join(ROOT, "output", "residual-children-verdicts-1300z.csv")
    with open(csv_path, "w", newline="\n") as f:
        f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
        for r in sorted(out_rows):
            f.write(",".join(str(x) for x in r) + "\n")

    summary = {
        "kit": "n11-residual-children-5key-measurement-1300z-20261218",
        "rows": [
            {"s5_index": kid, "class": cls, "serves_first": sf, "serves_third": st_,
             "key": f"{lo}:{hi}", "legal": legal, "cap": cap, "verdict": verdict,
             "nodes": nodes, "third_verdict": tv, "third_nodes": tn,
             "third_pair": pair}
            for (kid, cls, sf, st_, lo, hi, legal, cap, verdict, nodes, tv, tn, cap2, pair)
            in [(r[0], KEYS[r[0]][0], KEYS[r[0]][1], KEYS[r[0]][2], int(r[1].split(":")[0]),
                int(r[1].split(":")[1]), r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9])
                for r in out_rows]
        ],
        "verdict_counts": {},
        "audit_fail_count": fails,
    }
    for r in out_rows:
        summary["verdict_counts"][str(r[4])] = summary["verdict_counts"].get(str(r[4]), 0) + 1
    with open(os.path.join(ROOT, "output", "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")

    with open(os.path.join(ROOT, "output", "audit-log.txt"), "w") as f:
        f.write("\n".join(audit) + "\n")
        f.write(f"TOTAL {'PASS' if fails == 0 else 'FAIL'} fails={fails}\n")

    print("\n".join(audit))
    print(f"TOTAL {'PASS' if fails == 0 else 'FAIL'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
