#!/usr/bin/env python3
"""ninety-ninth host: raw-level consistency audit of the 97th host's
r528-end chain extension kit (class-12643 rows 520..528).

Checks, all from the published raw bytes (no recomputation):
  A. gate battery: 36 individual raws r5XX.ppN.out
     - 4/4 node-exact per row on (legal, is_or, budget, result, nodes)
     - wall_s range matches results CSV gate_wall_s_range
     - consolidated gate-raws-520-528.txt contains exactly the 36 replay
       lines (as a multiset), field-identical
  B. third impl: 18 individual raws 5XX.tr{0,1}.out
     - pair node-identical per row on all fields except wall
     - verdict(2) agrees with the gate verdict; legal agrees
     - consolidated third-raws-520-528.txt contains exactly the 18 lines
     - results CSV third_nodes_pair / third_ttov_pair match the raws
  C. results CSV vs scen/chain-r528-end-extension-rows.json:
     (lo, hi, result=verdict, nodes=gate_nodes_4of4) per row
  D. input manifest sha256 (9 files)

Usage: python3 verify-r528-raws-ninetyninth.py <kit_dir>
"""
import csv
import hashlib
import json
import os
import re
import sys
from collections import Counter

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)
    return cond


def main():
    kit = sys.argv[1]
    out = os.path.join(kit, "output")

    # --- D. input manifest
    man = {}
    for line in open(os.path.join(kit, "input", "input-sha256.txt")):
        h, n = line.split()
        man[n] = h
    for n, h in man.items():
        p = os.path.join(kit, "input", n)
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        check(got == h, "input sha mismatch %s" % n)
    print("D input manifest: %d files OK" % len(man))

    # --- A. gate battery
    gate_re = re.compile(r"^replay,(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$", re.M)
    gate_by_row = {}
    gate_lines = Counter()
    for r in range(520, 529):
        fields = set()
        walls = []
        for p in ("pp1", "pp2", "pp3", "pp4"):
            path = os.path.join(out, "r%d.%s.out" % (r, p))
            txt = open(path).read()
            check("# replay_done" in txt, "r%d %s missing replay_done" % (r, p))
            m = gate_re.search(txt)
            check(m is not None, "r%d %s no replay line" % (r, p))
            g = m.groups()
            fields.add((int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5])))
            walls.append(int(g[6]))
            gate_lines[m.group(0)] += 1
            # key must match the row key
            check((g[7], g[8]) == {
                "520": ("1188967895959339008", "4"),
                "521": ("1188967893811855872", "4"),
                "522": ("1188972291858366464", "4"),
                "523": ("1152921504611041392", "0"),
                "524": ("1152921504615235696", "0"),
                "525": ("1152921504673955952", "0"),
                "526": ("1152921513196781680", "0"),
                "527": ("1152921521786716272", "0"),
                "528": ("1152921642045800560", "0"),
            }[str(r)], "r%d %s key mismatch" % (r, p))
        check(len(fields) == 1, "r%d gate not 4/4 node-exact: %s" % (r, fields))
        f = fields.pop()
        gate_by_row[r] = (f, min(walls), max(walls))
    # consolidated gate raws
    cons = Counter()
    for line in open(os.path.join(out, "gate-raws-520-528.txt")):
        line = line.strip()
        if line:
            m = gate_re.match(line)
            check(m is not None, "consolidated gate line unparsed: %s" % line)
            cons[m.group(0)] += 1
    check(cons == gate_lines, "consolidated gate raws != 36 individual raws")
    print("A gate battery: 9 rows x4 passes, 4/4 node-exact, consolidated multiset %s"
          % ("OK" if cons == gate_lines else "MISMATCH"))

    # --- B. third impl
    third_re = re.compile(
        r"^third,(\d+),5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),(.*)$")
    third_by_row = {}
    third_lines = Counter()
    for r in range(520, 529):
        recs = []
        for p in ("tr0", "tr1"):
            path = os.path.join(out, "%d.%s.out" % (r, p))
            txt = open(path).read().strip()
            m = third_re.match(txt)
            check(m is not None, "r%d %s unparsed third line" % (r, p))
            g = m.groups()
            rec = {
                "row": int(g[0]), "legal": int(g[1]), "legal2": int(g[2]),
                "result": int(g[3]), "nodes": int(g[4]), "ttHits": int(g[5]),
                "wall": float(g[6]), "lo": g[7], "hi": g[8], "reason": g[9],
                "tail": g[10],
            }
            recs.append(rec)
            third_lines[txt] += 1
        a, b = recs
        for k in ("row", "legal", "legal2", "result", "nodes", "ttHits", "lo", "hi", "reason", "tail"):
            check(a[k] == b[k], "r%d third pair differs on %s" % (r, k))
        check(a["reason"] == "clean", "r%d third reason not clean" % r)
        tt = dict(kv.split("=") for kv in a["tail"].split(","))
        third_by_row[r] = (a, int(tt["ttOverwrites"]))
    cons3 = Counter()
    for line in open(os.path.join(out, "third-raws-520-528.txt")):
        line = line.strip()
        if line:
            check(third_re.match(line) is not None, "consolidated third unparsed: %s" % line)
            cons3[line] += 1
    check(cons3 == third_lines, "consolidated third raws != 18 individual raws")
    print("B third impl: 9 pairs node-identical, consolidated multiset %s"
          % ("OK" if cons3 == third_lines else "MISMATCH"))

    # --- results CSV cross-check
    rows = list(csv.DictReader(open(os.path.join(out, "results-class12643-520-528.csv"))))
    check(len(rows) == 9, "results CSV should have 9 rows")
    for rec in rows:
        r = int(rec["row"])
        (g, wmin, wmax) = gate_by_row[r]
        check(int(rec["legal"]) == g[0], "r%d results legal mismatch" % r)
        check(int(rec["gate_budget"]) == g[2], "r%d results budget mismatch" % r)
        check(int(rec["verdict"]) == g[3], "r%d results verdict mismatch" % r)
        check(int(rec["gate_nodes_4of4"]) == g[4], "r%d results gate nodes mismatch" % r)
        check(rec["gate_wall_s_range"] == "%d-%d" % (wmin, wmax),
              "r%d wall range %s vs raws %d-%d" % (r, rec["gate_wall_s_range"], wmin, wmax))
        t, ttov = third_by_row[r]
        check(int(rec["third_nodes_pair"]) == t["nodes"], "r%d third nodes mismatch" % r)
        check(int(rec["third_ttov_pair"]) == ttov, "r%d third ttOv mismatch" % r)
        check(t["result"] == g[3], "r%d third verdict != gate verdict" % r)
        check(t["legal"] == g[0], "r%d third legal != gate legal" % r)
        check(int(rec["key_lo"]) == int(t["lo"]) and int(rec["key_hi"]) == int(t["hi"]),
              "r%d key mismatch results vs third raw" % r)
    print("C results CSV vs raws: 9 rows all fields MATCH")

    # --- scen rows json
    ext = json.load(open(os.path.join(kit, "scen", "chain-r528-end-extension-rows.json")))
    check(len(ext) == 9, "scen rows json should have 9")
    for rec in ext:
        label, (lo, hi, result, nodes) = rec[0], rec[1]
        r = int(label[1:])
        (g, _, _) = gate_by_row[r]
        check(result == g[3] and nodes == g[4], "r%d scen json verdict/nodes mismatch" % r)
        csvrec = [x for x in rows if int(x["row"]) == r][0]
        check(int(csvrec["key_lo"]) == lo and int(csvrec["key_hi"]) == hi,
              "r%d scen json key mismatch" % r)
    print("scen extension rows json: 9 rows MATCH gate raws and results CSV")

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("ALL RAW-LEVEL CHECKS PASS")


if __name__ == "__main__":
    main()
