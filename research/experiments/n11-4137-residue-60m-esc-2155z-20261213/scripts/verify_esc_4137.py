#!/usr/bin/env python3
"""verify_esc_4137.py <kit-dir> -- from-scratch verification of the class-4137
residue 60M side-escalation kit (rows r2292 / r2301 / r2302 / r2312).

Checks (all read-only, derived from the kit's own published files):
  S0  pinned assets: scripts/esc_one.sh sha256 == the 1002z watcher-kit pin;
      per-row input CSV sha256 == the lane-mount pins.
  S1  input CSV parse: lo/hi/legal == the lane facts constants.
  S2  lane-side gate batteries: 4/4 node-exact at every published cap
      (replay fields 4-8), .done marker consistency, lane third INDET
      ladder consistency (15M -> 30M runlimit forms).
  S3  esc-side gate battery (r2301, r2302): 60M 4/4 node-exact,
      .esc.gate marker consistency.
  S4  esc-side third pairs: A/B node-identical on fields 1-8,10- at every
      rung (wallS field 9 excluded); ladder consistency (INDET -> next cap).
  S5  two-impl agreement: final third result == gate result; .esc.done
      marker == "res nodes cap esc (gate g/gnodes)".
  S6  esc.log: R{row}ESC_DONE "agrees with gate" present, no CONFLICT,
      no esc-not-node-exact, ESC_START key/legal == facts.
  S7  key/legal cross-checks: every replay and third line carries the
      facts key (lo:0) and legal; stones=5.
  S8  node ratio (third/gate) recorded per row (observation only).

Exit 0 iff BAD == 0. Deterministic; run twice for byte-identical logs.
"""
import hashlib
import sys

BAD = 0
OK = 0


def chk(cond, label):
    global BAD, OK
    if cond:
        OK += 1
        print("PASS " + label)
    else:
        BAD += 1
        print("BAD  " + label)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read(path):
    with open(path) as f:
        return f.read()


def replay_sig(path):
    """replay line fields 4-8 (legal,is_or,budget,result,nodes) + key fields."""
    for line in read(path).splitlines():
        if line.startswith("replay,"):
            p = line.split(",")
            return p[3:8], p[9:11]
    return None, None


def third_fields(path):
    for line in read(path).splitlines():
        if line.startswith("third,"):
            return line.split(",")
    return None


def main():
    kit = sys.argv[1]
    rows = {
        2292: {"lo": "1729945206863826944", "legal": "95",
               "inpin": "f7b690c5e67b98fe3b1c51faa3aac6edc793e65b6c97ac35608ce0e13391a330"},
        2301: {"lo": "1729949604910206976", "legal": "102",
               "inpin": "19737aaef996235527cfd1bd8f069e560a83de82fd533d894340a55366721172"},
        2302: {"lo": "1729947405886951424", "legal": "102",
               "inpin": "f6f0c4f35e3714230400d99a41c1779e66d8d7ada702529f75dc389cf17e4469"},
        2312: {"lo": "3531385057812938752", "legal": "91",
               "inpin": "d11db2c6e56c14c0f0a3be2cce15eb345df6ae04df554eacd0c000a38b211781"},
    }

    print("== S0 pinned assets ==")
    chk(sha256(kit + "/scripts/esc_one.sh") ==
        "1ddda5f96bcf696f750fd02539ef500e8000981476bdea3659a5446fbe8c1f39",
        "esc_one.sh sha256 == 1002z watcher-kit pin 1ddda5f9...")
    for r, d in rows.items():
        chk(sha256("%s/r%d/input/r%d.input.csv" % (kit, r, r)) == d["inpin"],
            "r%d input.csv sha256 == lane-mount pin" % r)

    print("== S1 input CSV parse ==")
    for r, d in rows.items():
        p = ("%s/r%d/input/r%d.input.csv" % (kit, r, r)).encode()
        t = read("%s/r%d/input/r%d.input.csv" % (kit, r, r)).strip().split(",")
        chk(t[0] == "target" and t[3] == d["lo"] and t[4] == "0"
            and t[5] == d["legal"],
            "r%d input.csv target,lo=%s,hi=0,legal=%s" % (r, d["lo"], d["legal"]))

    print("== S2 lane-side gate batteries ==")
    lane_expect = {
        2292: {15000000: ("0", "15000000"), 30000000: ("1", "26006514")},
        2301: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2302: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2312: {15000000: ("1", "13734851")},
    }
    for r, caps in lane_expect.items():
        for cap, (res, nodes) in caps.items():
            sigs, keys = [], set()
            for i in (1, 2, 3, 4):
                sig, key = replay_sig("%s/r%d/lane/r%d.%d.pp%d.out" % (kit, r, r, cap, i))
                chk(sig is not None, "r%d lane %dM pp%d replay line present" % (r, cap, i))
                sigs.append(sig)
                keys.add(tuple(key))
            chk(len(set(map(tuple, sigs))) == 1,
                "r%d lane %dM gate 4/4 node-exact %s" % (r, cap, ",".join(sigs[0])))
            chk(sigs[0][0] == rows[r]["legal"] and sigs[0][2] == str(cap)
                and sigs[0][3] == res and sigs[0][4] == nodes,
                "r%d lane %dM signature legal/budget/result/nodes" % (r, cap))
            chk(keys == {(rows[r]["lo"], "0")},
                "r%d lane %dM gate keys == facts" % (r, cap))
        # .done marker
        dn = read("%s/r%d/lane/r%d.done" % (kit, r, r)).split()
        top = lane_expect[r][max(lane_expect[r])]
        chk(dn[0] == top[0] and dn[1] == top[1] and dn[2] == str(max(lane_expect[r])),
            "r%d lane .done == '%s %s %d'%s" % (r, top[0], top[1], max(lane_expect[r]),
            " indef" if top[0] == "0" else ""))

    print("== S2b lane-side third INDET ladder ==")
    lane_third = {
        2292: [(15000000, "15000001"), (30000000, "30000001")],
        2301: [(15000000, "15000001"), (30000000, "30000001")],
        2302: [(15000000, "15000001"), (30000000, "30000001")],
        2312: [(15000000, "15000001")],
    }
    for r, lad in lane_third.items():
        for cap, nodes in lad:
            tf = third_fields("%s/r%d/lane/r%d.third.A.%d" % (kit, r, r, cap))
            chk(tf is not None and tf[5] == "0" and tf[6] == nodes
                and tf[11] == "runlimit:cap",
                "r%d lane third A@%d INDET runlimit nodes=%s" % (r, cap, nodes))
            chk(tf[9] == rows[r]["lo"] and tf[10] == "0" and tf[3] == rows[r]["legal"],
                "r%d lane third A@%d key/legal == facts" % (r, cap))
        if r != 2312:
            td = read("%s/r%d/lane/r%d.third.done" % (kit, r, r)).split()
            chk(td[0] == "0" and td[1] == lad[-1][1] and td[2] == str(lad[-1][0])
                and td[3] == "indef",
                "r%d lane third.done INDET at %d" % (r, lad[-1][0]))
        else:
            import os
            chk(not os.path.exists("%s/r2312/lane/r2312.third.done" % kit),
                "r2312 lane .third.done absent (partial row, as frozen)")

    print("== S3 esc-side gate battery (60M) ==")
    esc_gate = {2301: ("2", "51649725"), 2302: ("2", "40008003")}
    for r, (res, nodes) in esc_gate.items():
        sigs, keys = [], set()
        for i in (1, 2, 3, 4):
            sig, key = replay_sig("%s/r%d/esc/r%d.60000000.pp%d.out" % (kit, r, r, i))
            chk(sig is not None, "r%d esc 60M pp%d replay line present" % (r, i))
            sigs.append(sig)
            keys.add(tuple(key))
        chk(len(set(map(tuple, sigs))) == 1,
            "r%d esc 60M gate 4/4 node-exact %s" % (r, ",".join(sigs[0])))
        chk(sigs[0][0] == rows[r]["legal"] and sigs[0][2] == "60000000"
            and sigs[0][3] == res and sigs[0][4] == nodes,
            "r%d esc 60M signature legal/budget/result/nodes" % r)
        chk(keys == {(rows[r]["lo"], "0")}, "r%d esc 60M gate keys == facts" % r)
        g = read("%s/r%d/esc/r%d.esc.gate" % (kit, r, r)).split()
        chk(g[0] == res and g[1] == nodes and g[2] == "60000000" and g[3] == "esc",
            "r%d .esc.gate == '%s %s 60000000 esc'" % (r, res, nodes))

    print("== S4 esc-side third pairs ==")
    esc_third = {
        2292: [(60000000, "1", "30758630", "clean")],
        2301: [(60000000, "0", "60000001", "runlimit:cap"),
               (90000000, "2", "62108435", "clean")],
        2302: [(60000000, "2", "48402489", "clean")],
        2312: [(60000000, "1", "16337165", "clean")],
    }
    final_third = {}
    for r, lad in esc_third.items():
        for cap, res, nodes, tag in lad:
            ta = third_fields("%s/r%d/esc/r%d.third.A.%d" % (kit, r, r, cap))
            tb = third_fields("%s/r%d/esc/r%d.third.B.%d" % (kit, r, r, cap))
            chk(ta is not None and tb is not None,
                "r%d esc third A/B@%d lines present" % (r, cap))
            ia = ",".join(ta[0:8]) + "," + ",".join(ta[9:])
            ib = ",".join(tb[0:8]) + "," + ",".join(tb[9:])
            chk(ia == ib, "r%d esc third@%d pair node-identical (wallS excluded)" % (r, cap))
            chk(ta[5] == res and ta[6] == nodes and ta[11] == tag,
                "r%d esc third@%d result=%s nodes=%s %s" % (r, cap, res, nodes, tag))
            chk(ta[2] == "5" and ta[3] == rows[r]["legal"] and ta[4] == rows[r]["legal"]
                and ta[9] == rows[r]["lo"] and ta[10] == "0",
                "r%d esc third@%d stones/key/legal == facts" % (r, cap))
        final_third[r] = lad[-1]

    print("== S5 two-impl agreement + esc.done ==")
    gate = {
        2292: ("1", "26006514"), 2301: ("2", "51649725"),
        2302: ("2", "40008003"), 2312: ("1", "13734851"),
    }
    for r in rows:
        fcap, fres, fnodes, _ = final_third[r]
        gres, gnodes = gate[r]
        chk(fres == gres, "r%d two-impl agreement gate=%s third=%s" % (r, gres, fres))
        dn = read("%s/r%d/esc/r%d.esc.done" % (kit, r, r)).strip()
        exp = "%s %s %s esc (gate %s/%s)" % (fres, fnodes, fcap, gres, gnodes)
        chk(dn == exp, "r%d .esc.done == '%s'" % (r, exp))

    print("== S6 esc.log consistency ==")
    for r in rows:
        log = read("%s/r%d/esc/esc.log" % (kit, r))
        chk(("R%dESC_START" % r) in log and ("key=%s:0" % rows[r]["lo"]) in log
            and ("legal=%s" % rows[r]["legal"]) in log,
            "r%d esc.log START key/legal == facts" % r)
        chk(("R%dESC_DONE result=%s agrees with gate %s" % (r, final_third[r][1], gate[r][0])) in log,
            "r%d esc.log DONE agrees-with-gate line" % r)
        chk("CONFLICT" not in log and "esc-not-node-exact" not in log
            and "FACTS_READ_FAIL" not in log and "PAIR_MISMATCH" not in log,
            "r%d esc.log free of CONFLICT/not-node-exact/pair-mismatch" % r)

    print("== S8 node ratio (third/gate, observation) ==")
    for r in rows:
        gres, gnodes = gate[r]
        ratio = int(final_third[r][2]) / int(gnodes)
        print("OBS  r%d third/gate node ratio %.4f (third %s / gate %s)"
              % (r, ratio, final_third[r][2], gnodes))

    print("ESC4137_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
