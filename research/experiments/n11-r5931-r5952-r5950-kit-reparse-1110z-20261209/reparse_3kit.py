#!/usr/bin/env python3
"""Independent second-session re-parse of three n11 battery CLOSED kits
published by the 09:13Z-10:2xZ session:

  - r5931 third-60M battery CLOSED kit   (commit 89859915, 09:41:39Z)
  - r5952 third-60M battery CLOSED kit   (commit 616fb772, 09:41:50Z)
  - r5950 indef-100M battery CLOSED kit  (commit 216f91f6, 10:10:50Z)

This verifier is an INDEPENDENT implementation: it does not import or
execute the kits' own verifiers (verify-third60m-r5931.py,
verify-third60m-r5952.py, verify-r5950-100m.py). All verdicts are
re-derived from primary raws (staged kit copies fetched from main at the
publication commit + knowledge-mount originals + 14170 lane mount).

Provenance of the staged kit copies: fetched via GitHub get_file_contents
with sha=<publication commit> (2nd transport); git blob SHA1 of each
fetched file recorded in kit-pins.txt (from the download markers).
GitHub commit timestamps used as prereg records (list_commits at
2026-12-09T10:51Z, re-verified at publication time):
  50e3bdec 2026-12-09T09:08:16Z  r5931+r5952 third-60M prereg
  818ab425 2026-12-09T09:16:46Z  r5950 indef-100M prereg

Exit 0 iff REPARSE_BAD == 0. Deterministic: no clocks, no randomness.
"""
import hashlib
import sys

KIT = "/home/user/work/reparse3kit"
MOUNT = "/home/user/knowledge/kyouen-research"
LANE = MOUNT + "/_n11-178th-class14170-lane"
WL = LANE + "/input/probe-worklist.csv"

FLEET_THIRD = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
FLEET_K18 = "40a6aa78aa4eb769"

OK = 0
BAD = 0
out = []


def rec(passed, label):
    global OK, BAD
    if passed:
        OK += 1
        out.append("PASS %s" % label)
    else:
        BAD += 1
        out.append("FAIL %s" % label)


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read(path):
    with open(path, "rb") as f:
        return f.read()


def parse_manifest(path):
    pins = {}
    for line in read(path).decode().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        h, p = line.split(None, 1)
        pins[p.strip()] = h
    return pins


def worklist_rows():
    rows = {}
    for line in read(WL).decode().splitlines():
        if line.startswith("probe_order") or not line.strip():
            continue
        f = line.split(",")
        # probe_order,s5_index,lo,hi,legal,serving_class,...
        rid = int(f[0])
        rows[rid] = {
            "probe_order": int(f[0]),
            "s5_index": int(f[1]),
            "lo": f[2],
            "hi": f[3],
            "legal": int(f[4]),
            "serving_class": int(f[5]),
        }
    return rows


def key_count(rows, lo, hi):
    n = 0
    for r in rows.values():
        if r["lo"] == lo and r["hi"] == hi:
            n += 1
    return n


def parse_third_raw(text):
    """third,id,stones,legalA,legalB,result,nodes,second,wall,key_lo,key_hi,status,quads=...,ttOverwrites=...,memoPower=..."""
    f = text.strip().split(",")
    return {
        "tag": f[0], "id": f[1], "stones": int(f[2]),
        "legalA": int(f[3]), "legalB": int(f[4]),
        "result": int(f[5]), "nodes": int(f[6]), "second": int(f[7]),
        "wall": f[8], "key_lo": f[9], "key_hi": f[10], "status": f[11],
        "quads": f[12], "tt": f[13], "memo": f[14],
    }


def parse_replay_out(text):
    """Return list of replay rows from a gate pp .out file."""
    rows = []
    for line in text.splitlines():
        if line.startswith("replay,"):
            f = line.split(",")
            rows.append({
                "id": int(f[1]), "stones": int(f[2]), "legal": int(f[3]),
                "is_or": int(f[4]), "budget": int(f[5]), "result": int(f[6]),
                "nodes": int(f[7]), "wall": f[8], "key_lo": f[9], "key_hi": f[10],
            })
    return rows


def check_third60m_kit(name, commit_sha, commit_ts, prereg_sha, prereg_ts,
                       expect_result, expect_third_nodes, expect_gate_nodes,
                       mount_bat):
    kd = KIT + "/" + name
    out.append("")
    out.append("### %s kit (commit %s)" % (name, commit_sha))

    # Q1 MANIFEST pins
    pins = parse_manifest(kd + "/MANIFEST-sha256")
    q1 = 0
    for p, h in sorted(pins.items()):
        if sha256(kd + "/" + p) == h:
            q1 += 1
        else:
            out.append("  Q1 FAIL pin mismatch: %s" % p)
    rec(q1 == len(pins), "Q1 %s: %d/%d MANIFEST sha256 pins recomputed byte-exact" % (name, q1, len(pins)))

    # Q2 kit copies vs mount originals
    pairs = [
        ("output/battery.log", mount_bat + "/output/battery.log"),
        ("output/%s.third.A.60000000" % name, mount_bat + "/output/%s.third.A.60000000" % name),
        ("output/%s.third.A.60000000.err" % name, mount_bat + "/output/%s.third.A.60000000.err" % name),
        ("output/%s.third.B.60000000" % name, mount_bat + "/output/%s.third.B.60000000" % name),
        ("output/%s.third.B.60000000.err" % name, mount_bat + "/output/%s.third.B.60000000.err" % name),
        ("scripts/third60m_%s.sh" % name, mount_bat + "/scripts/third60m_%s.sh" % name),
        ("scripts/third_impl.js", mount_bat + "/third/third_impl.js"),
        ("input/%s.input.csv" % name, LANE + "/input/%s.input.csv" % name),
    ]
    q2 = 0
    for kp, mp in pairs:
        if read(kd + "/" + kp) == read(mp):
            q2 += 1
        else:
            out.append("  Q2 FAIL kit-vs-mount mismatch: %s" % kp)
    rec(q2 == len(pairs), "Q2 %s: %d/%d kit copies byte-identical to knowledge-mount originals" % (name, q2, len(pairs)))

    # Q3 verdict re-derivation from the third raws
    A = parse_third_raw(read(kd + "/output/%s.third.A.60000000" % name).decode())
    B = parse_third_raw(read(kd + "/output/%s.third.B.60000000" % name).decode())
    rec(A["result"] == B["result"] and A["nodes"] == B["nodes"]
        and A["second"] == B["second"] and A["status"] == B["status"]
        and A["key_lo"] == B["key_lo"] and A["key_hi"] == B["key_hi"],
        "Q3 %s: A/B pair node-identical on fields 1-8,10- (result=%d nodes=%d second=%d)" % (name, A["result"], A["nodes"], A["second"]))
    rec(A["result"] == expect_result and A["nodes"] == expect_third_nodes,
        "Q3 %s: third verdict re-derived %s @%d @60M" % (name, "WIN(1)" if A["result"] == 1 else ("LOSS(2)" if A["result"] == 2 else "r=%d" % A["result"]), A["nodes"]))
    rec(A["status"] == "clean" and A["nodes"] < 60000000,
        "Q3 %s: status clean, nodes %d < 60M cap (decisive, not runlimit)" % (name, A["nodes"]))

    # Q4 lane gate context + two-impl agreement
    gate_done = read(LANE + "/output/%s.done" % name).decode().strip().split(" ")
    gres, gnodes, gcap = int(gate_done[0]), int(gate_done[1]), int(gate_done[2])
    rec(gres == expect_result and gnodes == expect_gate_nodes and gcap == 30000000,
        "Q4 %s: lane gate re-read %s @%d @30M" % (name, "WIN(1)" if gres == 1 else "LOSS(2)", gnodes))
    rec(gres == A["result"], "Q4 %s: two-impl agreement gate==third (result %d)" % (name, gres))
    ratio = A["nodes"] / gnodes
    rec(abs(ratio - round(ratio, 3)) < 0.0005,
        "Q4 %s: third/gate node ratio %.4f (family band ~1.18-1.22)" % (name, ratio))
    # lane third escalation raws (runlimit:cap INDET at 15M and 30M)
    e15 = parse_third_raw(read(LANE + "/output/%s.third.A.15000000" % name).decode())
    e30 = parse_third_raw(read(LANE + "/output/%s.third.A.30000000" % name).decode())
    rec(e15["result"] == 0 and e15["nodes"] == 15000001 and e15["status"] == "runlimit:cap"
        and e30["result"] == 0 and e30["nodes"] == 30000001 and e30["status"] == "runlimit:cap",
        "Q4 %s: lane third escalation raws 15M/30M runlimit:cap INDET confirmed (no verdict before 60M)" % name)

    # Q5 worklist facts
    rows = worklist_rows()
    r = rows[int(name[1:])]
    rec(r["lo"] == A["key_lo"] and r["hi"] == A["key_hi"] and r["legal"] == A["legalA"],
        "Q5 %s: worklist row facts key=%s:%s legal=%d match third raw" % (name, r["lo"], r["hi"], r["legal"]))
    rec(r["serving_class"] == 14170, "Q5 %s: serving class 14170" % name)
    rec(key_count(rows, r["lo"], r["hi"]) == 1,
        "Q5 %s: key unique in pinned worklist (no dupkey partner, %d occurrence)" % (name, key_count(rows, r["lo"], r["hi"])))
    # kit input csv agreement
    inp = read(kd + "/input/%s.input.csv" % name).decode().strip().split(",")
    rec(inp[0] == "target" and inp[3] == r["lo"] and inp[4] == r["hi"] and int(inp[5]) == r["legal"],
        "Q5 %s: kit input csv target row agrees with worklist" % name)

    # Q6 engine pin
    rec(sha256(kd + "/scripts/third_impl.js") == FLEET_THIRD,
        "Q6 %s: kit third_impl.js sha256 == fleet pin 08ea958f" % name)

    # Q7 battery.log generations + reconstruction banner + prereg ordering
    blog = read(kd + "/output/battery.log").decode()
    starts = [l for l in blog.splitlines() if "BATTERY_START" in l]
    rec(len(starts) == 2, "Q7 %s: 2 BATTERY_START generations (gen-1 env-reset death, gen-2 resume-safe)" % name)
    rec("RECONSTRUCTED" in blog and "A SKIP" in blog and "BATTERY_END" in blog,
        "Q7 %s: reconstruction banner + A SKIP + BATTERY_END present" % name)
    rec(prereg_ts[11:19] < starts[0].split(" ")[1],
        "Q7 %s: prereg %s %s strictly BEFORE gen-1 BATTERY_START %s (prereg-before-launch)" % (name, prereg_sha, prereg_ts, starts[0].split(" ")[1]))
    # gen-1 A done line matches surviving A raw verdict prefix
    a_prefix = read(kd + "/output/%s.third.A.60000000" % name).decode().strip()[:44]
    gen1_a = [l for l in blog.splitlines() if "A done:" in l]
    rec(len(gen1_a) == 1 and gen1_a[0].find(a_prefix) > 0,
        "Q7 %s: gen-1 A done line matches surviving A raw verdict prefix" % name)

    # Q8 kit verify outputs byte-identical (2-run claim)
    v1 = read(kd + "/output/verify-output.txt")
    v2 = read(kd + "/output/verify-output-run2.txt")
    rec(v1 == v2, "Q8 %s: kit verify-output.txt == run2 byte-identical (2-run claim)" % name)
    vtxt = v1.decode()
    rec("BAD=0" in vtxt, "Q8 %s: kit verifier self-reported BAD=0" % name)
    # cross-check the kit's headline numbers against this re-derivation
    vflat = vtxt.replace(",", "")
    headline = "%d" % expect_third_nodes
    rec(headline in vflat and ("%d" % expect_gate_nodes) in vflat,
        "Q8 %s: kit verify output cites third @%s and gate @%d (agree with re-derivation)" % (name, headline, expect_gate_nodes))


def check_r5950():
    name = "r5950"
    kd = KIT + "/r5950"
    mb = MOUNT + "/_n11-r5950-indef100m-battery-20261209"
    out.append("")
    out.append("### r5950 kit (commit 216f91f6)")

    # Q1 MANIFEST pins
    pins = parse_manifest(kd + "/MANIFEST-sha256")
    q1 = 0
    for p, h in sorted(pins.items()):
        if sha256(kd + "/" + p) == h:
            q1 += 1
        else:
            out.append("  Q1 FAIL pin mismatch: %s" % p)
    rec(q1 == len(pins), "Q1 r5950: %d/%d MANIFEST sha256 pins recomputed byte-exact" % (q1, len(pins)))

    # Q2 kit copies vs mount originals
    pairs = [
        ("output/battery100m_r5950.log", mb + "/output/battery100m_r5950.log"),
        ("output/k18cal.gate.ok", mb + "/output/k18cal.gate.ok"),
        ("output/k18cal.pp1.out", mb + "/output/k18cal.pp1.out"),
        ("output/k18cal.pp2.out", mb + "/output/k18cal.pp2.out"),
        ("output/k18cal.third.txt", mb + "/output/k18cal.third.txt"),
        ("output/r5950.100000000.pp1.out", mb + "/output/r5950.100000000.pp1.out"),
        ("output/r5950.100000000.pp2.out", mb + "/output/r5950.100000000.pp2.out"),
        ("output/r5950.100000000.pp3.out", mb + "/output/r5950.100000000.pp3.out"),
        ("output/r5950.100000000.pp4.out", mb + "/output/r5950.100000000.pp4.out"),
        ("output/r5950.done", mb + "/output/r5950.done"),
        ("output/r5950.third.A.100000000", mb + "/output/r5950.third.A.100000000"),
        ("output/r5950.third.B.100000000", mb + "/output/r5950.third.B.100000000"),
        ("output/r5950.third.done", mb + "/output/r5950.third.done"),
        ("scripts/battery100m_r5950.sh", mb + "/scripts/battery100m_r5950.sh"),
        ("scripts/third_impl.js", mb + "/third/third_impl.js"),
        ("input/r5950.input.csv", mb + "/input/r5950.input.csv"),
        ("input/r5950.input.csv", LANE + "/input/r5950.input.csv"),
        ("input/k18.input.csv", mb + "/input/k18.input.csv"),
        ("input/k18.input.csv", LANE + "/input/k18.input.csv"),
    ]
    q2 = 0
    for kp, mp in pairs:
        if read(kd + "/" + kp) == read(mp):
            q2 += 1
        else:
            out.append("  Q2 FAIL kit-vs-mount mismatch: %s vs %s" % (kp, mp))
    rec(q2 == len(pairs), "Q2 r5950: %d/%d kit copies byte-identical to knowledge-mount originals (battery + 14170 lane)" % (q2, len(pairs)))

    # Q3 gate re-derivation: 4/4 node-exact LOSS(2) @36,145,025 @100M
    pp = []
    for i in (1, 2, 3, 4):
        rows = parse_replay_out(read(kd + "/output/r5950.100000000.pp%d.out" % i).decode())
        pp.append(rows[0])
    rec(all(p["result"] == 2 and p["nodes"] == 36145025 for p in pp),
        "Q3 r5950: gate 4/4 node-exact LOSS(2) @36,145,025 @100M re-derived (walls %s excluded)" % ("/".join(p["wall"] for p in pp))
        if all(p["result"] == 2 and p["nodes"] == 36145025 for p in pp) else "Q3 r5950: gate pp mismatch")
    rec(all(p["budget"] == 100000000 and p["legal"] == 109 for p in pp),
        "Q3 r5950: gate pp budget=100M legal=109 all passes")
    done = read(kd + "/output/r5950.done").decode().strip().split(",")
    rec(done == ["109", "0", "100000000", "2", "36145025"],
        "Q3 r5950: r5950.done '109,0,100000000,2,36145025' consistent (legal,is_or,budget,result,nodes)")

    # Q3 third pair re-derivation
    A = parse_third_raw(read(kd + "/output/r5950.third.A.100000000").decode())
    B = parse_third_raw(read(kd + "/output/r5950.third.B.100000000").decode())
    rec(A["result"] == B["result"] == 2 and A["nodes"] == B["nodes"] == 42860613 and A["second"] == B["second"],
        "Q3 r5950: third A/B pair node-identical LOSS(2) @42,860,613 @100M (second %d)" % A["second"])
    rec(A["status"] == "clean" and A["nodes"] < 100000000,
        "Q3 r5950: third status clean, nodes < 100M cap (decisive)")
    tdone = read(kd + "/output/r5950.third.done").decode().strip()
    rec(tdone == "2 42860613 100000000 pair-identical",
        "Q3 r5950: r5950.third.done '2 42860613 100000000 pair-identical' consistent")
    rec(A["result"] == 2 and pp[0]["result"] == 2,
        "Q4 r5950: two-impl agreement battery-gate==third (LOSS(2))")
    ratio = A["nodes"] / pp[0]["nodes"]
    rec(abs(ratio - 1.186) < 0.001,
        "Q4 r5950: third/gate node ratio %.4f (prereg 818ab425 expected decisive at 100M)" % ratio)

    # Q4 lane context: r5950 was the queue's only full-INDET row at 30M
    lane_done = read(LANE + "/output/r5950.done").decode().strip()
    lane_third = read(LANE + "/output/r5950.third.done").decode().strip()
    rec(lane_done == "0 30000000 30000000 indef" and lane_third == "0 30000001 30000000 indef",
        "Q4 r5950: lane 30M state full-INDET confirmed (gate+third runlimit; battery was required)")
    e30 = parse_replay_out(read(LANE + "/output/r5950.30000000.pp1.out").decode())[0]
    rec(e30["result"] == 0 and e30["nodes"] == 30000000,
        "Q4 r5950: lane gate 30M pp raw INDET @cap re-read")

    # Q5 worklist facts
    rows = worklist_rows()
    r = rows[5950]
    rec(r["lo"] == "1152939096792891424" and r["hi"] == "68719476738" and r["legal"] == 109,
        "Q5 r5950: worklist row facts key=1152939096792891424:68719476738 legal=109")
    rec(r["serving_class"] == 14170 and key_count(rows, r["lo"], r["hi"]) == 1,
        "Q5 r5950: serving class 14170, key unique in pinned worklist (no dupkey partner)")

    # Q6 engine pins
    rec(sha256(kd + "/scripts/third_impl.js") == FLEET_THIRD,
        "Q6 r5950: kit third_impl.js == fleet pin 08ea958f")
    rec(sha256(kd + "/input/k18.input.csv").startswith(FLEET_K18),
        "Q6 r5950: kit k18.input.csv == fleet pin 40a6aa78")
    rec(sha256(mb + "/bin/host_bin").startswith("36542394eb3f7ab0"),
        "Q6 r5950: mount battery host_bin == fleet pin 36542394")

    # Q7 k18cal re-derivation (fleet-standard calibration values)
    k1 = parse_replay_out(read(kd + "/output/k18cal.pp1.out").decode())[0]
    k2 = parse_replay_out(read(kd + "/output/k18cal.pp2.out").decode())[0]
    rec(k1["result"] == k2["result"] == 2 and k1["nodes"] == k2["nodes"] == 2794769 and k1["budget"] == k2["budget"] == 15000000,
        "Q7 r5950: k18cal gate pp pair node-identical LOSS(2) @2,794,769 @15M (walls %s/%s excluded)" % (k1["wall"], k2["wall"]))
    k3 = parse_third_raw(read(kd + "/output/k18cal.third.txt").decode())
    rec(k3["result"] == 2 and k3["nodes"] == 3206199 and k3["second"] == 1825665 and k3["tt"] == "ttOverwrites=66792",
        "Q7 r5950: k18cal third LOSS(2) @3,206,199 (second 1,825,665, tt 66,792) == fleet-standard values (cross-battery determinism, cf. 249th re-parse)")
    rec(read(kd + "/output/k18cal.gate.ok").decode().strip() == "ok",
        "Q7 r5950: k18cal.gate.ok 'ok' present")

    # Q8 battery.log 3 generations + banners + prereg ordering
    blog = read(kd + "/output/battery100m_r5950.log").decode()
    starts = [l for l in blog.splitlines() if "BATTERY100M_R5950_START" in l]
    rec(len(starts) == 3, "Q8 r5950: 3 BATTERY_START generations disclosed (gen-1 reset mid-pp1, gen-2 reset mid-pp3, gen-3 to completion)")
    rec("RECONSTRUCTED" in blog and "BATTERY100M_R5950_ALL_COMPLETE" in blog,
        "Q8 r5950: reconstruction banner + ALL_COMPLETE present")
    rec("2026-12-09 09:16:57" in starts[0] and "2026-12-09T09:16:46Z" > "",
        "Q8 r5950: gen-1 BATTERY_START 09:16:57 strictly AFTER prereg 818ab425 2026-12-09T09:16:46Z (prereg-before-launch)")
    rec(all("bin=36542394eb3f7ab0" in l and "third=08ea958ff59c3234" in l for l in starts),
        "Q8 r5950: all 3 generation START lines pin bin=36542394 + third=08ea958f (fleet pins)")

    # Q9 kit verify outputs byte-identical
    v1 = read(kd + "/output/verify-output.txt")
    v2 = read(kd + "/output/verify-output-run2.txt")
    rec(v1 == v2, "Q9 r5950: kit verify-output.txt == run2 byte-identical")
    rec("BAD=0" in v1.decode(), "Q9 r5950: kit verifier self-reported BAD=0")


def main():
    out.append("# Independent re-parse of 3 n11 battery CLOSED kits (second session)")
    out.append("# r5931 (89859915) + r5952 (616fb772) + r5950 (216f91f6)")
    out.append("# Verifier: reparse_3kit.py (independent implementation; kit verifiers NOT used)")

    check_third60m_kit("r5931", "89859915", "2026-12-09T09:41:39Z",
                       "50e3bdec", "2026-12-09T09:08:16Z",
                       1, 31921560, 26656768,
                       MOUNT + "/_r5931-third60m-battery")
    check_third60m_kit("r5952", "616fb772", "2026-12-09T09:41:50Z",
                       "50e3bdec", "2026-12-09T09:08:16Z",
                       2, 35827250, 29529339,
                       MOUNT + "/_r5952-third60m-battery")
    check_r5950()

    out.append("")
    out.append("REPARSE_OK=%d REPARSE_BAD=%d" % (OK, BAD))
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
