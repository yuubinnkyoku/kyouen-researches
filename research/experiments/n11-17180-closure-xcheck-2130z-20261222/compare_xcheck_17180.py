#!/usr/bin/env python3
"""compare_xcheck_17180.py -- cross-host xcheck of the published n11-17180
battery closure (1650z stake, 2200z resume closure, STOP_AT_WIN terminal
4/61 WIN child 494939) against this host's fresh-cold reproduction (2130z).

Published raws (input side): output/raw-pub/  (fetched from the published kit
research/experiments/n11-17180-battery-1650z-20261222, git blob SHAs
fetch-verified). Fresh raws (output side): output/raw/  (this host, node
v22.23.5, k18cal START/END brackets both pin-matched).

Comparison convention (29828/3984 xcheck): every replay field is compared
byte-exact except wall_s (the one environment-sensitive field, per the 1450z
lesson). Checks are individual and counted; the script fails closed.

Verdicts are NOT consumed: the WIN row stays adoption-pending scratch;
adjudication is the chain owner's alone. 11x11 empty board: UNKNOWN.
"""
import hashlib
import re
import sys

KIDS = ["563582", "564289", "564991", "494939", "562780"]
KEYS = {
    "563582": ("1153062379534159873", "0", 96),
    "564289": ("1153062379550932993", "0", 94),
    "564991": ("1153062448253632513", "0", 90),
    "494939": ("1153343854510866433", "0", 84),
    "562780": ("1153062379534155779", "0", 99),
}
ENGINE_PINS = {
    "scripts/jsreplay.js": "845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df",
    "scripts/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "input/k18.csv": "ece228430fce678e0e33cfd90fc827026ac6b64cb9b3ea85a506b76b5c8c8cac",
}
K18_GATE_PIN = ("2", "2794769")   # result, nodes
K18_THIRD_PIN = ("3206199", "1825665", "66792", "95670", "22")  # nodes, ttHits, ttOv, quads, memoPower

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def gate_rows(path):
    rows = []
    for line in open(path):
        p = line.rstrip("\n").split(",")
        if len(p) >= 14 and p[3] == "replay":
            rows.append(p)
    return rows


def third_rows(path):
    rows = []
    for line in open(path):
        p = line.rstrip("\n").split(",")
        if len(p) >= 18 and p[3] == "third":
            rows.append(p)
    return rows


def gate_key(p):
    # everything except wall_s (index 11)
    return ",".join(p[:11] + p[12:])


def third_key(p):
    # everything except wall (index 11)
    return ",".join(p[:11] + p[12:])


def third_pair_key(p):
    # pair identity: everything except the A/B tag (index 2) and wall (index 11)
    return ",".join(p[:2] + p[3:11] + p[12:])


def main():
    # 0. engine/input pins (3 checks)
    for rel, pin in ENGINE_PINS.items():
        check("pin " + rel, sha256(rel) == pin, sha256(rel))

    # 1. per-key checks (11 x 5 = 55 checks)
    for kid in KIDS:
        lo, hi, legal_exp = KEYS[kid]
        pub_g = gate_rows("output/raw-pub/gate-%s.txt" % kid)
        fr_g = gate_rows("output/raw/gate-%s.txt" % kid)
        pub_t = third_rows("output/raw-pub/third-%s.txt" % kid)
        fr_t = third_rows("output/raw/third-%s.txt" % kid)

        # legal derived (fresh probe) == expected from keys file
        m = re.search(r"^third,[^,]*,[^,]*,[^,]*,([^,]*),",
                      open("output/raw/legal-%s.txt" % kid).read(), re.M)
        check("%s legal-derived" % kid, m and m.group(1) == str(legal_exp),
              m.group(1) if m else "none")
        # legal published == fresh
        mp = re.search(r"^third,[^,]*,[^,]*,[^,]*,([^,]*),",
                       open("output/raw-pub/legal-%s.txt" % kid).read(), re.M)
        check("%s legal-pub-match" % kid, m and mp and m.group(1) == mp.group(1),
              "%s vs %s" % (m.group(1) if m else "?", mp.group(1) if mp else "?"))

        # gate row count 4 fresh
        check("%s gate-4-rows" % kid, len(fr_g) == 4, str(len(fr_g)))
        # gate per-pass row match (pp1..pp4)
        pub_by_tag = {p[2]: p for p in pub_g}
        fr_by_tag = {p[2]: p for p in fr_g}
        for tag in ["pp1", "pp2", "pp3", "pp4"]:
            ok = tag in pub_by_tag and tag in fr_by_tag and \
                gate_key(pub_by_tag[tag]) == gate_key(fr_by_tag[tag])
            check("%s gate-%s-row" % (kid, tag), ok,
                  gate_key(fr_by_tag.get(tag, []))[:80])
        # gate 4/4 uniform on (result, nodes)
        uniform = len({(p[9], p[10]) for p in fr_g}) == 1
        check("%s gate-uniform" % kid, uniform,
              str({(p[9], p[10]) for p in fr_g}))
        # third A row match, B row match
        pub_t_by = {p[2]: p for p in pub_t}
        fr_t_by = {p[2]: p for p in fr_t}
        for tag in ["A", "B"]:
            ok = tag in pub_t_by and tag in fr_t_by and \
                third_key(pub_t_by[tag]) == third_key(fr_t_by[tag])
            check("%s third-%s-row" % (kid, tag), ok,
                  third_key(fr_t_by.get(tag, []))[:80])
        # third A/B pair-identical (fresh)
        ok = "A" in fr_t_by and "B" in fr_t_by and \
            third_pair_key(fr_t_by["A"]) == third_pair_key(fr_t_by["B"])
        check("%s third-pair-identical" % kid, ok, "")
        # done marker capres/res15 match published
        def done_fields(path):
            t = open(path).read()
            m2 = re.search(r"capres=(\d+) res15=(\d+)", t)
            return (m2.group(1), m2.group(2)) if m2 else None
        check("%s done-marker" % kid,
              done_fields("output/raw-pub/done-%s.txt" % kid) ==
              done_fields("output/raw/done-%s.txt" % kid),
              str(done_fields("output/raw/done-%s.txt" % kid)))

    # 2. stop-first-win equivalence (1 check): the only gate result=1 among
    # the measured keys is 494939 (fresh run used STOP_AT_WIN=0 to continue
    # to the post-stop key, so the marker itself is host-side; the stop
    # condition input is compared instead).
    win_kids = [kid for kid in KIDS
                if any(p[9] == "1" for p in gate_rows("output/raw/gate-%s.txt" % kid))]
    check("stop-first-win-equivalence", win_kids == ["494939"], str(win_kids))
    pub_stop = open("output/raw-pub/stop-first-win.txt").read()
    check("stop-first-win-pub-row", "STOP_FIRST_WIN 494939 " in pub_stop, pub_stop.strip())

    # 3. k18cal brackets (6 checks)
    kg = [p for p in gate_rows("output/raw/raw-k18cal-gate.txt")]
    kt = [p for p in third_rows("output/raw/raw-k18cal-third.txt")]
    check("k18cal gate rows == 4 (START pp1/pp2 + END pp1/pp2)", len(kg) == 4, str(len(kg)))
    for p in kg:
        check("k18cal gate %s pin" % p[2], (p[9], p[10]) == K18_GATE_PIN,
              "%s,%s" % (p[9], p[10]))
    check("k18cal third rows == 2 (START + END)", len(kt) == 2, str(len(kt)))
    for p in kt:
        ok = (p[9], p[10], p[16].split("=")[1], p[15].split("=")[1],
              p[17].split("=")[1]) == K18_THIRD_PIN and p[14] == "clean"
        check("k18cal third %s pin" % p[2], ok,
              "nodes=%s ttHits=%s ttOv=%s quads=%s" % (p[9], p[10], p[16], p[15]))

    # 4. verdict CSV equivalence (6 checks: header + 5 rows)
    pub_csv = open("output/costchild-verdict-17180.csv").read().splitlines()
    # derive fresh rows from raws
    fr_rows = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
    for kid in KIDS:
        g = gate_rows("output/raw/gate-%s.txt" % kid)
        t = third_rows("output/raw/third-%s.txt" % kid)
        res = {p[9] for p in g}
        tres = {p[8] for p in t}
        assert len(res) == 1 and len(tres) == 1
        cap = g[0][8]
        nodes = g[0][10]
        tnodes = t[0][9]
        pair = "identical" if third_pair_key(t[0]) == third_pair_key(t[1]) else "DIFFER"
        fr_rows.append(",".join([kid, KEYS[kid][0] + ":" + KEYS[kid][1],
                                  str(KEYS[kid][2]), cap, res.pop(), nodes,
                                  tres.pop(), tnodes, cap, pair]))
    check("verdict-csv header", pub_csv[0] == fr_rows[0], pub_csv[0])
    for i, kid in enumerate(KIDS):
        # published CSV row order is measurement order; compare as sets by kid
        pub_row = [r for r in pub_csv[1:] if r.startswith(kid + ",")]
        fr_row = [r for r in fr_rows[1:] if r.startswith(kid + ",")]
        check("verdict-csv row %s" % kid,
              len(pub_row) == 1 and len(fr_row) == 1 and pub_row[0] == fr_row[0],
              "pub=%s fresh=%s" % (pub_row[0] if pub_row else "?",
                                   fr_row[0] if fr_row else "?"))
    check("verdict-csv row count", len(pub_csv) == 6 and len(fr_rows) == 6,
          "pub=%d fresh=%d" % (len(pub_csv), len(fr_rows)))

    # 5. no legal mismatch (1 check)
    import os
    check("no-legal-mismatch-log",
          not os.path.exists("output/raw/legal-mismatch.log"), "")

    npass = sum(1 for _, ok, _ in results if ok)
    nfail = len(results) - npass
    for name, ok, detail in results:
        print("%s %s%s" % ("PASS" if ok else "FAIL", name,
                           (" | " + detail) if (detail and not ok) else ""))
    print("TOTAL %d checks, %d PASS, %d FAIL" % (len(results), npass, nfail))
    if nfail == 0 and npass > 0:
        print("COMPARE_XCHECK_17180: PASS")
        return 0
    print("COMPARE_XCHECK_17180: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
