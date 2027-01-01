#!/usr/bin/env python3
"""xcheck_943172_verify.py - machine verification of the 943172 xcheck remeasure.

Verifies output/xcheck-gate.txt (x1-x4) and output/xcheck-third.txt (X/Y)
against the published ck5 canonical values (commit 42102977), then runs
negative tests (each mutated field must be caught). Stdlib only, fail-closed:
exit 0 only if all positive checks pass AND all negative tests are caught.

NOT an adjudication: WIN/LOSS adjudication of 943172 is the chain owner's
exclusive right; verdicts are not consumed. 11x11 empty board UNKNOWN.
"""
import sys

GATE_CANON = {  # ck5 gate-943172.txt pp1-pp4 replay rows
    "result": "1", "nodes": "5158881", "legal": "86",
    "budget": "15000000", "stones": "5",
    "key_lo": "1152925903727362048", "key_hi": "67108864",
}
THIRD_CANON = {  # ck5 third-943172.txt A/B rows
    "result": "1", "nodes": "5975324", "ttHits": "3220477",
    "legalA": "86", "legalB": "86", "stones": "5",
    "key_lo": "1152925903727362048", "key_hi": "67108864",
    "ttOverwrites": "1800697", "status": "clean",
}
GATE_TAGS = ["x1", "x2", "x3", "x4"]
THIRD_TAGS = ["X", "Y"]


def parse_gate(path):
    rows = {}
    for line in open(path):
        f = line.rstrip("\n").split(",")
        if len(f) >= 12 and f[3] == "replay":
            rows[f[2]] = f
    return rows


def parse_third(path):
    rows = {}
    for line in open(path):
        f = line.rstrip("\n").split(",")
        if len(f) >= 14 and f[3] == "third":
            rows[f[2]] = f
    return rows


def check_gate_row(row, canon):
    # gate row: id,cap,tag,replay,order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
    return (row[5] == canon["stones"] and row[6] == canon["legal"]
            and row[8] == canon["budget"] and row[9] == canon["result"]
            and row[10] == canon["nodes"]
            and row[12] == canon["key_lo"] and row[13] == canon["key_hi"])


def check_third_row(row, canon):
    # third row: id,cap,tag,third,id,stones,legalA,legalB,result,nodes,ttHits,wall,key_lo,key_hi,status,quads...,ttOv...,memo...
    return (row[5] == canon["stones"] and row[6] == canon["legalA"]
            and row[7] == canon["legalB"] and row[8] == canon["result"]
            and row[9] == canon["nodes"] and row[10] == canon["ttHits"]
            and row[12] == canon["key_lo"] and row[13] == canon["key_hi"]
            and row[14] == canon["status"]
            and ("ttOverwrites=" + canon["ttOverwrites"]) in line_join(row))


def line_join(row):
    return ",".join(row)


def main():
    import os
    fails = []
    base = sys.argv[1] if len(sys.argv) > 1 else ("output" if os.path.exists("output/xcheck-gate.txt") else ".")
    g = parse_gate(os.path.join(base, "xcheck-gate.txt"))
    t = parse_third(os.path.join(base, "xcheck-third.txt"))
    checks = 0

    if sorted(g) != sorted(GATE_TAGS):
        fails.append("gate tags %s != %s" % (sorted(g), GATE_TAGS))
    if sorted(t) != sorted(THIRD_TAGS):
        fails.append("third tags %s != %s" % (sorted(t), THIRD_TAGS))

    for tag in GATE_TAGS:
        if tag in g:
            checks += 1
            if not check_gate_row(g[tag], GATE_CANON):
                fails.append("gate %s mismatch vs ck5 canon: %s" % (tag, line_join(g[tag])))
    for tag in THIRD_TAGS:
        if tag in t:
            checks += 1
            if not check_third_row(t[tag], THIRD_CANON):
                fails.append("third %s mismatch vs ck5 canon: %s" % (tag, line_join(t[tag])))

    # pair-identity of the two third rows excluding tag and wall_s
    if len(t) == 2:
        a, b = t["X"], t["Y"]
        pa = [x for i, x in enumerate(a) if i not in (2, 11)]
        pb = [x for i, x in enumerate(b) if i not in (2, 11)]
        checks += 1
        if pa != pb:
            fails.append("third X/Y not pair-identical excluding tag/wall")

    # negative tests: each mutation must be caught by the same checker
    neg = 0
    for field, idx, bad in [("result", 9, "2"), ("nodes", 10, "5158882"),
                              ("legal", 6, "87"), ("budget", 8, "15000001")]:
        row = list(g["x1"])
        row[idx] = bad
        if check_gate_row(row, GATE_CANON):
            fails.append("NEGTEST UNCAUGHT gate %s" % field)
        neg += 1
    for field, idx, bad in [("result", 8, "2"), ("nodes", 9, "5975325"),
                             ('ttHits", 10, "3220478"), ("status", 14, "dirty")]:
        row = list(t["X"])
        row[idx] = bad
        if check_third_row(row, THIRD_CANON):
            fails.append("NEGTEST UNCAUGHT third %s" % field)
        neg += 1

    print("gate rows checked: %d, third rows checked: %d (+pair-identity)" % (len(g), len(t)))
    print("positive checks: %d, negative tests: %d" % (checks, neg))
    if fails:
        print("FAIL %d:" % len(fails))
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS: 6/6 rows node-exact IDENTICAL to published ck5, all negative tests caught")
    sys.exit(0)


if __name__ == "__main__":
    main()
