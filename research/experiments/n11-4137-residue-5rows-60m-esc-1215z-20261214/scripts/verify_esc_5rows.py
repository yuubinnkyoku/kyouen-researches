#!/usr/bin/env python3
"""verify_esc_5rows.py <kit-dir> -- from-scratch verification of the
class-4137 residue 5-row 60M side-escalation kit
(rows r2319 / r2321 / r2324 / r2325 / r2331, kit
n11-4137-residue-5rows-60m-esc-1215z-20261214).

Checks (all read-only, derived from the kit's own published files):
  S0  pinned assets: scripts/esc_one.sh sha256 == the documented variant pin
      (sed-patched W=/BIN= variant of the 1002z watcher script, patch in the
      README); per-row input CSV sha256 == the documented pins.
  S1  input CSV parse: target,lo,hi,legal == the lane facts constants.
  S2  lane-side gate batteries: 4/4 node-exact at 15M and 30M
      (replay fields 4-8), key fields == facts, .done marker consistency
      (r2319/r2321/r2324/r2325 INDEF at 30M, r2331 resolved 2 @26,347,125).
  S2b lane-side third INDET ladder: third A INDET runlimit at 15M and 30M,
      .third.done INDET markers.
  S3  esc-side gate battery (r2319/r2321/r2324/r2325): 60M 4/4 node-exact,
      .esc.gate marker consistency.
  S4  esc-side third pairs: A/B node-identical on fields 0-7,9- (wallS
      field 8 excluded) at 60M; result/nodes/reason == the published values.
  S5  two-impl agreement: final third result == gate result; .esc.done
      marker == "res nodes cap esc (gate g/gnodes)" (r2331 gate from lane).
  S6  esc.log: last R{row}ESC_START carries the facts key/legal; after the
      last START: R{row}ESC_DONE "agrees with gate" present, no CONFLICT,
      no empty-output, no NOT_NODE_EXACT (pre-restart failure lines from
      the disclosed 11:15 noexec launches and the 12:09 wiped-BIN incident
      precede the last START and are quarantined/disclosed in the README).
  S7  key/legal cross-checks on every replay and third line.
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
        2319: {"lo": "3459327463775010816", "hi": "16", "legal": "101",
               "inpin": "299a53a0f6bc6c1296c56ea5c7de6f2498ea13f458dca391a459d6fb11db72a7"},
        2321: {"lo": "3459327463775010816", "hi": "34359738368", "legal": "97",
               "inpin": "3a7de9209da061419e516065303b76cd1a314914587383bdf9fb94c52d6413c1"},
        2324: {"lo": "3459327463775010816", "hi": "8", "legal": "102",
               "inpin": "c3adc937b6e3197672422b98bf5f33563706901e1a7eb40871c1179aa8227809"},
        2325: {"lo": "3459327463775010816", "hi": "16384", "legal": "102",
               "inpin": "97af5e792ab3bcada455d6800d7cac4326f73b390c56e004514fa90b0b371727"},
        2331: {"lo": "3459327463775010816", "hi": "8192", "legal": "103",
               "inpin": "808cc09152d0dc4768d7df0da92ecb1296e20451ea0fe981866e66bbec2c1d9c"},
    }

    print("== S0 pinned assets ==")
    chk(sha256(kit + "/scripts/esc_one.sh") ==
        "d50bd9dd33479bdcd01485874a8ea32f880bf67262626bf0fd490c4449041ae7",
        "esc_one.sh sha256 == documented variant pin d50bd9dd...")
    for r, d in rows.items():
        chk(sha256("%s/r%d/input/r%d.input.csv" % (kit, r, r)) == d["inpin"],
            "r%d input.csv sha256 == documented pin" % r)

    print("== S1 input CSV parse ==")
    for r, d in rows.items():
        t = read("%s/r%d/input/r%d.input.csv" % (kit, r, r)).strip().split(",")
        chk(t[0] == "target" and t[2] == "5" and t[3] == d["lo"] and t[4] == d["hi"]
            and t[5] == d["legal"],
            "r%d input.csv target,stones=5,lo,hi=%s,legal=%s" % (r, d["hi"], d["legal"]))

    print("== S2 lane-side gate batteries (15M, 30M) ==")
    lane_expect = {
        2319: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2321: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2324: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2325: {15000000: ("0", "15000000"), 30000000: ("0", "30000000")},
        2331: {15000000: ("0", "15000000"), 30000000: ("2", "26347125")},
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
            chk(keys == {(rows[r]["lo"], rows[r]["hi"])},
                "r%d lane %dM gate keys == facts" % (r, cap))
        dn = read("%s/r%d/lane/r%d.done" % (kit, r, r)).split()
        top = lane_expect[r][30000000]
        chk(dn[0] == top[0] and dn[1] == top[1] and dn[2] == "30000000",
            "r%d lane .done == '%s %s 30000000'%s" % (r, top[0], top[1],
            " indef" if top[0] == "0" else ""))

    print("== S2b lane-side third INDET ladder ==")
    for r in rows:
        for cap, nodes in ((15000000, "15000001"), (30000000, "30000001")):
            tf = third_fields("%s/r%d/lane/r%d.third.A.%d" % (kit, r, r, cap))
            chk(tf is not None and tf[5] == "0" and tf[6] == nodes
                and tf[11] == "runlimit:cap",
                "r%d lane third A@%d INDET runlimit nodes=%s" % (r, cap, nodes))
            chk(tf[9] == rows[r]["lo"] and tf[10] == rows[r]["hi"]
                and tf[3] == rows[r]["legal"],
                "r%d lane third A@%d key/legal == facts" % (r, cap))
        td = read("%s/r%d/lane/r%d.third.done" % (kit, r, r)).split()
        chk(td[0] == "0" and td[1] == "30000001" and td[2] == "30000000"
            and td[3] == "indef",
            "r%d lane third.done INDET at 30M" % r)

    print("== S3 esc-side gate battery (60M) ==")
    esc_gate = {2319: ("2", "32300440"), 2321: ("1", "30290031"),
                2324: ("2", "40075253"), 2325: ("2", "32636727")}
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
        chk(keys == {(rows[r]["lo"], rows[r]["hi"])}, "r%d esc 60M gate keys == facts" % r)
        g = read("%s/r%d/esc/r%d.esc.gate" % (kit, r, r)).split()
        chk(g[0] == res and g[1] == nodes and g[2] == "60000000" and g[3] == "esc",
            "r%d .esc.gate == '%s %s 60000000 esc'" % (r, res, nodes))

    print("== S4 esc-side third pairs (60M) ==")
    esc_third = {
        2319: (60000000, "2", "38412286", "clean"),
        2321: (60000000, "1", "36529729", "clean"),
        2324: (60000000, "2", "47428870", "clean"),
        2325: (60000000, "2", "38927061", "clean"),
        2331: (60000000, "2", "31465090", "clean"),
    }
    for r, (cap, res, nodes, tag) in esc_third.items():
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
            and ta[9] == rows[r]["lo"] and ta[10] == rows[r]["hi"],
            "r%d esc third@%d stones/key/legal == facts" % (r, cap))

    print("== S5 two-impl agreement + esc.done ==")
    gate = {
        2319: ("2", "32300440"), 2321: ("1", "30290031"),
        2324: ("2", "40075253"), 2325: ("2", "32636727"),
        2331: ("2", "26347125"),  # lane 30M 4/4 (thirdonly row)
    }
    for r in rows:
        cap, res, nodes, _ = esc_third[r]
        gres, gnodes = gate[r]
        chk(res == gres, "r%d two-impl agreement gate=%s third=%s" % (r, gres, res))
        dn = read("%s/r%d/esc/r%d.esc.done" % (kit, r, r)).strip()
        exp = "%s %s %s esc (gate %s/%s)" % (res, nodes, cap, gres, gnodes)
        chk(dn == exp, "r%d .esc.done == '%s'" % (r, exp))

    print("== S6 esc.log consistency (after the last START) ==")
    for r in rows:
        log = read("%s/r%d/esc/esc.log" % (kit, r))
        starts = [i for i in range(len(log)) if log.startswith("R%dESC_START" % r, i)]
        chk(len(starts) > 0, "r%d esc.log has a START line" % r)
        tail = log[starts[-1]:]
        chk(("key=%s:%s" % (rows[r]["lo"], rows[r]["hi"])) in tail
            and ("legal=%s" % rows[r]["legal"]) in tail,
            "r%d last START key/legal == facts" % r)
        cap, res, nodes, _ = esc_third[r]
        chk(("R%dESC_DONE result=%s agrees with gate %s" % (r, res, gate[r][0])) in tail,
            "r%d esc.log DONE agrees-with-gate line after last START" % r)
        chk("CONFLICT" not in tail and "empty output" not in tail
            and "NOT_NODE_EXACT" not in tail,
            "r%d tail free of CONFLICT/empty-output/not-node-exact" % r)

    print("== S8 node ratio (third/gate, observation) ==")
    for r in rows:
        gres, gnodes = gate[r]
        ratio = int(esc_third[r][2]) / int(gnodes)
        print("OBS  r%d third/gate node ratio %.4f (third %s / gate %s)"
              % (r, ratio, esc_third[r][2], gnodes))

    print("ESC5ROWS_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
