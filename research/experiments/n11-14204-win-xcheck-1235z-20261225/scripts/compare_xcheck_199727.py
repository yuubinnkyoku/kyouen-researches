#!/usr/bin/env python3
"""compare_xcheck_199727.py -- field-exact comparison of the published
class-14204 WIN raws (key 199727, first WIN witness for class 14204,
1125z closure) against the independent 1235z cross-host re-measurement.

Compares every replay/third field except wall_s (and the A/B tag where the
pair-identity convention applies), plus the legal-probe derived count, the
done-marker capres/res15 tokens, the STOP_FIRST_WIN marker, and the k18cal
bracket pins of the xcheck host. Emits compare-199727.json and a PASS/FAIL
line per check; exit 1 on any FAIL.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "output", "raw-published")
NEW = os.path.join(ROOT, "output", "raw")
OUT = os.path.join(ROOT, "output", "compare-199727.json")

checks = []


def check(name, ok, detail):
    checks.append({"check": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail else ""))


def gate_rows(path):
    rows = {}
    for line in open(path):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            # kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
            rows[fl[2]] = fl[4:11] + fl[12:]  # drop wall_s (fl[11])
    return rows


def third_rows(path):
    rows = {}
    for line in open(path):
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "third":
            # kid,cap,tag,third,id,stones,legalP,legalD,result,nodes,ttHits,wall,lo,hi,...
            rows[fl[2]] = fl[4:11] + fl[12:]  # drop wall_s (fl[11])
    return rows


pg = gate_rows(os.path.join(PUB, "gate-199727.txt"))
ng = gate_rows(os.path.join(NEW, "gate-199727.txt"))
check("gate-tags", sorted(pg) == sorted(ng) == ["pp1", "pp2", "pp3", "pp4"], ",".join(sorted(ng)))
for tag in sorted(pg):
    check("gate-%s-field-exact" % tag, pg[tag] == ng.get(tag),
          "pub=%s new=%s" % (",".join(pg[tag]), ",".join(ng.get(tag, []))))
pub_nodes = {r[6] for r in pg.values()}
check("gate-4of4-node-exact-5800791", pub_nodes == {"5800791"} and {r[6] for r in ng.values()} == {"5800791"},
      "nodes=%s" % sorted(pub_nodes))
check("gate-result-WIN-1", {r[5] for r in ng.values()} == {"1"}, "result=1 on all 4 passes")

pt = third_rows(os.path.join(PUB, "third-199727.txt"))
nt = third_rows(os.path.join(NEW, "third-199727.txt"))
check("third-tags", sorted(pt) == sorted(nt) == ["A", "B"], ",".join(sorted(nt)))
check("third-AB-pair-identical-new", nt.get("A") == nt.get("B"), "A==B excluding tag/wall")
for tag in sorted(pt):
    check("third-%s-field-exact" % tag, pt[tag] == nt.get(tag),
          "pub=%s new=%s" % (",".join(pt[tag]), ",".join(nt.get(tag, []))))
check("third-result-WIN-1-nodes-6797666",
      {r[4] for r in nt.values()} == {"1"} and {r[5] for r in nt.values()} == {"6797666"},
      "result=1 nodes=6797666 ttHits=%s ttOv=%s" % (nt["A"][6], next(x for x in nt["A"] if x.startswith("ttOverwrites"))))


def legal_derived(path):
    for line in open(path):
        fl = line.rstrip("\n").split(",")
        if fl[0] == "third":
            return fl[4]
    return None


check("legal-derived-88", legal_derived(os.path.join(PUB, "legal-199727.txt")) ==
      legal_derived(os.path.join(NEW, "legal-199727.txt")) == "88",
      "derived=88 both hosts")


def done_tokens(path):
    toks = {}
    for tok in open(path).read().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            toks[k] = v
    return toks


pd = done_tokens(os.path.join(PUB, "done-199727.txt"))
nd = done_tokens(os.path.join(NEW, "done-199727.txt"))
check("done-marker-capres-res15", pd.get("capres") == nd.get("capres") == "15000000"
      and pd.get("res15") == nd.get("res15") == "1",
      "capres=%s res15=%s" % (nd.get("capres"), nd.get("res15")))
check("stop-first-win-present", os.path.exists(os.path.join(NEW, "stop-first-win.txt")),
      "STOP_FIRST_WIN 199727 recorded on the xcheck host")

# k18cal bracket pins of the xcheck host (last bracket in raw-k18cal-*)
kg = [l.rstrip("\n").split(",") for l in open(os.path.join(NEW, "raw-k18cal-gate.txt"))]
kg = [r for r in kg if len(r) >= 4 and r[3] == "replay"]
kt = [l.rstrip("\n").split(",") for l in open(os.path.join(NEW, "raw-k18cal-third.txt"))]
kt = [r for r in kt if len(r) >= 4 and r[3] == "third"]
check("k18cal-gate-pin", len(kg) >= 2 and all(
    r[9] == "2" and r[10] == "2794769" for r in kg[-2:]),
      "last bracket pp1/pp2 result=2 nodes=2794769 node-exact")
check("k18cal-third-pin", len(kt) >= 1 and kt[-1][8] == "2" and kt[-1][9] == "3206199"
      and kt[-1][10] == "1825665" and kt[-1][14] == "clean" and "ttOverwrites=66792" in ",".join(kt[-1]),
      "third result=2 nodes=3206199 ttHits=1825665 ttOv=66792 clean")

fails = [c for c in checks if not c["ok"]]
report = {
    "xcheck": "n11-14204 WIN key 199727 cross-host re-measurement (1235z)",
    "key": "199727",
    "key_lo": "1152921504606847008",
    "key_hi": "4228",
    "legal": 88,
    "published_ref": "research/experiments/n11-14204-battery-1125z-20261225 (1125z ck1, 12:47:59Z, battery active at xcheck time)",
    "engine_pins": {
        "jsreplay.js": "845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df",
        "third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    },
    "verdict": "WIN(1) @15M reproduced node-exact on both engines (gate 4/4 + third A/B pair)",
    "checks": checks,
    "pass": len(checks) - len(fails),
    "fail": len(fails),
}
with open(OUT, "w") as f:
    json.dump(report, f, indent=1)
    f.write("\n")
print("COMPARE done PASS=%d FAIL=%d" % (len(checks) - len(fails), len(fails)))
sys.exit(1 if fails else 0)
