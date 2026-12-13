#!/usr/bin/env python3
"""dup_group_34197_rawlevel_closure.py -- raw-level in-repo closure of the
complete class-34197 cross-class duplicate-key group, all four pairs:

  r3013 == r659  (class 16513, 1050z lane completion kit)      [fwd anchor]
  r3014 == r696  (class 16513, 1050z lane completion kit)      [fwd anchor]
  r3054 == r1174 (class 34263, 173rd-host segment kit)         [0220z pending]
  r3058 == r1175 (class 34263, 173rd-host segment kit)         [0220z pending]

This is the raw-level upgrade and completion of the 1630z closure kit
(commit 12ee2774), which closed r668==r1136 / r703==r1137 both-sided and
r659==r3013 / r696==r3014 at record level. Two things changed:

1. The 34197-side per-row lane raws are pinned by the in-repo closeout
   kit's hashes-manifest.txt (458 sha256 pins), so the 34197 side is
   now raw-grounded, not just record-grounded (closeout S3/S4/S5 +
   reparse Q3/Q4/Q8 records remain as cross-checks).
2. The 0220z dupkey-scan's two "pending dupkey obligations"
   (r3054 = r1174 LOSS(2) expected, r3058 = r1175 LOSS(2) expected)
   are discharged: both sides measured, node-exact agreement.

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import re
import sys

IN = "/home/user/inrepo1630/research/experiments"
LANE34197 = "/home/user/knowledge/kyouen-research/_n11-217th-class34197-lane/output"
LANE34263 = "/home/user/knowledge/kyouen-research/_n11-162nd-class34263-lane/output"

OK = 0
BAD = 0


def check(name, cond, detail=""):
    global OK, BAD
    if cond:
        OK += 1
        print("ok: " + name + ((" -- " + detail) if detail else ""))
    else:
        BAD += 1
        print("BAD: " + name + ((" -- " + detail) if detail else ""))


def blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def lines(path):
    return open(path, "r").read().splitlines()


# ---------------------------------------------------------------- S0 pins
print("== S0 transport pins ==")
# in-repo files (GitHub API transport), git blob SHA-1 vs directory listings
PINS_BLOB = {
    "raw-gate-passes-34263.txt": "6dcd6eabeb3019d7120b65a19373d84e2a35e5d4",
    "raw-third-34263.txt": "a7ac33ba2a30c94e3913fe93e27f897790b96569",
    "results-gate-34263.csv": "3b38cfd90d6ee04c094a3a78188b3aa637c5f92c",
    "r1174.input.csv": "561d815d26b2b544627a93e6d322fd738efffa9e",
    "r1175.input.csv": "0751fe19d98b3ee9b09bee1b64a1c5b0dc419745",
    "rows1128-1180-facts.txt": "dfd615169a86e9c272d66ed792d95b80a53fc474",
    "preverify-output.txt": "859122e8f179ee84451de3dbe4cd9bea811d8f27",
    "snapshot.txt": "4abe636ac1d54a13cc1809d005ac23de70971568",
    "hashes-manifest.txt": "a6942474aacbef0c4af4a66333d45b5e5e6646df",
    "raw-gate-passes-16513.txt": "c18cc3c274479dd1d89671bd4ed653147af4638b",
    "raw-third-16513.txt": "e0ecab2b073190cb6b5db4500b0e5b6129946c24",
    "results-gate-16513.csv": "c3eaba305c1e5ba33127036dd290f74beb1377c2",
    "rows651-703-facts.txt": "2838e2936da2306da034b5b2283c41c4465e46da",
    "third-pins-131st-premeasure.csv": "8d329c374ca134f0fcfe1900d2aa34014c8d4ea2",
    "reparse-output.txt": "7bf78a775d28e022055d10af6b395f00ab076af2",
    "dupkey-scan-0220z.txt": "18d944f5bbbb4082eb35ff9c4562021854124c8f",
}
for name, want in sorted(PINS_BLOB.items()):
    got = blob_sha1(IN + "/" + name)
    check("S0 in-repo blob " + name, got == want, "got " + got[:12])

# 34197 lane raws on the knowledge mount, sha256 vs the closeout kit's
# in-repo hashes-manifest (458 pins)
man = {}
for ln in lines(IN + "/hashes-manifest.txt"):
    f = ln.split("  ")
    if len(f) == 2:
        man[f[1]] = f[0]
check("S0 hashes-manifest has 458 entries", len(man) == 458, "entries=" + str(len(man)))

ROWS_34197 = [3013, 3014, 3054, 3058]
mount_files = []
for row in ROWS_34197:
    for suffix in (".done", ".third.done", ".third.A.15000000", ".third.B.15000000"):
        mount_files.append("r%d%s" % (row, suffix))
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        mount_files.append("r%d.15000000.%s.out" % (row, pp))
for name in mount_files:
    want = man.get(name)
    got = sha256_file(LANE34197 + "/" + name)
    check("S0 mount raw sha256 pin " + name, want is not None and got == want,
          "got " + got[:12] + (" want " + want[:12]) if want else " NOT IN MANIFEST")

# ---------------------------------------------------------------- parsers
def parse_replay_out(path):
    """lane per-pass .out: 'replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi'"""
    for ln in lines(path):
        if ln.startswith("replay,"):
            f = ln.split(",")
            return {"id": int(f[1]), "stones": int(f[2]), "legal": int(f[3]),
                    "is_or": int(f[4]), "budget": int(f[5]), "result": int(f[6]),
                    "nodes": int(f[7]), "wall_s": int(f[8]),
                    "key_lo": f[9], "key_hi": f[10]}
    return None


def parse_third_raw(path):
    """lane third raw: 'third,row,stones,legal,legal2,verdict,nodes,ttHits,wallS,key_lo,key_hi,clean,quads=,ttOverwrites=,memoPower='"""
    for ln in lines(path):
        if ln.startswith("third,"):
            f = ln.split(",")
            return {"row": int(f[1]), "stones": int(f[2]), "legal": int(f[3]),
                    "legal2": int(f[4]), "verdict": int(f[5]), "nodes": int(f[6]),
                    "ttHits": int(f[7]), "wall_s": f[8], "key_lo": f[9],
                    "key_hi": f[10], "clean": f[11],
                    "quads": int(f[12].split("=")[1]),
                    "ttOverwrites": int(f[13].split("=")[1]),
                    "memoPower": int(f[14].split("=")[1])}
    return None


def parse_done(path):
    f = lines(path)[0].split()
    return {"verdict": int(f[0]), "nodes": int(f[1]), "cap": int(f[2])}


def parse_third_done(path):
    f = lines(path)[0].split()
    return {"verdict": int(f[0]), "nodes": int(f[1]), "cap": int(f[2]),
            "pair": f[3] if len(f) > 3 else None}


def parse_gate_passes(path):
    out = {}
    pat = re.compile(r"^r(\d+),(\d+),(pp\d),replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$")
    for ln in lines(path):
        m = pat.match(ln)
        if not m:
            continue
        row, cap, pp = int(m.group(1)), int(m.group(2)), m.group(3)
        out.setdefault(row, {}).setdefault(cap, {})[pp] = {
            "id": int(m.group(4)), "stones": int(m.group(5)),
            "legal": int(m.group(6)), "is_or": int(m.group(7)),
            "budget": int(m.group(8)), "result": int(m.group(9)),
            "nodes": int(m.group(10)), "wall_s": int(m.group(11)),
            "key_lo": m.group(12), "key_hi": m.group(13)}
    return out


def parse_third(path):
    out = {}
    pat = re.compile(
        r"^r(\d+),(\d+),([AB]),third,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)$")
    for ln in lines(path):
        m = pat.match(ln)
        if not m:
            continue
        row, cap, side = int(m.group(1)), int(m.group(2)), m.group(3)
        out.setdefault(row, {}).setdefault(cap, {})[side] = {
            "id": int(m.group(4)), "stones": int(m.group(5)),
            "legal": int(m.group(6)), "legal2": int(m.group(7)),
            "verdict": int(m.group(8)), "nodes": int(m.group(9)),
            "ttHits": int(m.group(10)), "wall_s": m.group(11),
            "key_lo": m.group(12), "key_hi": m.group(13),
            "clean": m.group(14), "quads": int(m.group(15)),
            "ttOverwrites": int(m.group(16)), "memoPower": int(m.group(17))}
    return out


def parse_results_csv(path):
    def toint(s):
        return None if s == "None" else int(s)
    out = {}
    for ln in lines(path)[1:]:
        f = ln.split(",")
        if len(f) != 10:
            continue
        out[int(f[0])] = {"key": f[1], "legal": toint(f[2]), "cap": toint(f[3]),
                          "verdict": toint(f[4]), "nodes": toint(f[5]),
                          "third_verdict": toint(f[6]), "third_nodes": toint(f[7]),
                          "third_cap": toint(f[8]), "third_pair": f[9]}
    return out


def parse_facts(path):
    out = {}
    for ln in lines(path):
        f = ln.split(",")
        if len(f) == 3 and f[0].isdigit():
            out[int(f[0])] = {"key": f[1], "legal": int(f[2])}
    return out


def parse_premeasure_csv(path):
    out = {}
    for ln in lines(path)[1:]:
        f = ln.split(",")
        if len(f) != 9:
            continue
        out[int(f[0])] = {"key": f[1], "legal": int(f[2]), "cap": int(f[3]),
                          "verdict": int(f[4]), "nodes": int(f[5]),
                          "ttHits": int(f[6]), "ttOverwrites": int(f[7]),
                          "pair": f[8]}
    return out


def parse_input_csv(path):
    for ln in lines(path):
        f = ln.split(",")
        if f and f[0] == "target":
            return {"key_lo": f[3], "key_hi": f[4], "legal": int(f[5])}
    return None


pv_txt = open(IN + "/preverify-output.txt").read()
rp_txt = open(IN + "/reparse-output.txt").read()
dk_txt = open(IN + "/dupkey-scan-0220z.txt").read()
g16513 = parse_gate_passes(IN + "/raw-gate-passes-16513.txt")
t16513 = parse_third(IN + "/raw-third-16513.txt")
c16513 = parse_results_csv(IN + "/results-gate-16513.csv")
f16513 = parse_facts(IN + "/rows651-703-facts.txt")
pre131 = parse_premeasure_csv(IN + "/third-pins-131st-premeasure.csv")
g34263 = parse_gate_passes(IN + "/raw-gate-passes-34263.txt")
t34263 = parse_third(IN + "/raw-third-34263.txt")
c34263 = parse_results_csv(IN + "/results-gate-34263.csv")
f34263 = parse_facts(IN + "/rows1128-1180-facts.txt")
in1174 = parse_input_csv(IN + "/r1174.input.csv")
in1175 = parse_input_csv(IN + "/r1175.input.csv")

# ============================================== S1 34197 side, raw level
print("== S1 34197 side (217th lane raws, sha-pinned): r3013, r3014, r3054, r3058 ==")
EXP_34197 = {
    3013: dict(verdict=1, gate=6674221, third=7828962,
               key="1153202980657299457:67108864", legal=82),
    3014: dict(verdict=1, gate=10959714, third=13066851,
               key="1152921505680588801:67109120", legal=86),
    3054: dict(verdict=2, gate=2853238, third=3244254,
               key="1152921505680592897:67108864", legal=84),
    3058: dict(verdict=2, gate=2875877, third=3298421,
               key="1152921504623625216:73014444032", legal=82),
}
side34197 = {}
for row, exp in sorted(EXP_34197.items()):
    tag = "S1 r%d" % row
    # gate: 4 passes node-exact
    passes = {}
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        p = parse_replay_out(LANE34197 + "/r%d.15000000.%s.out" % (row, pp))
        check(tag + " gate " + pp + " replay line present", p is not None)
        if p:
            passes[pp] = p
    vals = {(p["id"], p["stones"], p["legal"], p["is_or"], p["budget"],
             p["result"], p["nodes"], p["key_lo"], p["key_hi"]) for p in passes.values()}
    check(tag + " gate 4/4 node-exact (wall excluded)", len(passes) == 4 and len(vals) == 1,
          "passes=%d distinct=%d" % (len(passes), len(vals)))
    if vals:
        v = vals.pop()
        check(tag + " gate verdict/nodes", v[5] == exp["verdict"] and v[6] == exp["gate"],
              "result=%d nodes=%d" % (v[5], v[6]))
        check(tag + " gate key", v[7] + ":" + v[8] == exp["key"])
        check(tag + " gate legal", v[2] == exp["legal"], str(v[2]))
        check(tag + " gate cap 15M", v[4] == 15000000)
    d = parse_done(LANE34197 + "/r%d.done" % row)
    check(tag + " .done == gate values",
          d["verdict"] == exp["verdict"] and d["nodes"] == exp["gate"]
          and d["cap"] == 15000000,
          "%d %d %d" % (d["verdict"], d["nodes"], d["cap"]))
    # third A/B
    ta = parse_third_raw(LANE34197 + "/r%d.third.A.15000000" % row)
    tb = parse_third_raw(LANE34197 + "/r%d.third.B.15000000" % row)
    check(tag + " third A/B lines present", ta is not None and tb is not None)
    fa = (ta["row"], ta["stones"], ta["legal"], ta["legal2"], ta["verdict"], ta["nodes"],
          ta["ttHits"], ta["key_lo"], ta["key_hi"], ta["clean"], ta["quads"],
          ta["ttOverwrites"], ta["memoPower"])
    fb = (tb["row"], tb["stones"], tb["legal"], tb["legal2"], tb["verdict"], tb["nodes"],
          tb["ttHits"], tb["key_lo"], tb["key_hi"], tb["clean"], tb["quads"],
          tb["ttOverwrites"], tb["memoPower"])
    check(tag + " third A/B node-identical (wall_s excluded)", fa == fb)
    check(tag + " third verdict/nodes",
          ta["verdict"] == exp["verdict"] and ta["nodes"] == exp["third"],
          "v=%d nodes=%d" % (ta["verdict"], ta["nodes"]))
    check(tag + " third key", ta["key_lo"] + ":" + ta["key_hi"] == exp["key"])
    check(tag + " third clean", ta["clean"] == "clean", ta["clean"])
    td = parse_third_done(LANE34197 + "/r%d.third.done" % row)
    check(tag + " .third.done == third values + pair-identical",
          td["verdict"] == exp["verdict"] and td["nodes"] == exp["third"]
          and td["cap"] == 15000000 and td["pair"] == "pair-identical")
    side34197[row] = {"gate_pass": (vals.pop() if vals else None), "third": ta}
    # record cross-checks (closeout + reparse)
    m = re.search(r"S3 ok: r%d gate (\d+) @ (\d+) @ 15000000" % row, pv_txt)
    check(tag + " closeout S3 agrees", m is not None
          and int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["gate"])
    m = re.search(r"S4 ok: r%d third (\d+) @ (\d+) @ 15000000" % row, pv_txt)
    check(tag + " closeout S4 agrees", m is not None
          and int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["third"])
    m = re.search(r"Q3 ok: r%d gate (\d+) @ (\d+) @ 15000000" % row, rp_txt)
    check(tag + " reparse Q3 agrees", m is not None
          and int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["gate"])
    m = re.search(r"Q4 ok: r%d third (\d+) @ (\d+) @ 15000000" % row, rp_txt)
    check(tag + " reparse Q4 agrees", m is not None
          and int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["third"])

# ============================================== S2 partner sides
print("== S2 partner sides: r659/r696 (16513 kit), r1174/r1175 (34263 kit) ==")


def kit_side_check(tag, g, t, c, f, pre, row, exp):
    csv = c.get(row)
    check(tag + " CSV present", csv is not None)
    if not csv:
        return None
    check(tag + " CSV key", csv["key"] == exp["key"], csv["key"])
    check(tag + " CSV legal", csv["legal"] == exp["legal"])
    check(tag + " CSV gate verdict/nodes",
          csv["verdict"] == exp["verdict"] and csv["nodes"] == exp["gate"])
    check(tag + " CSV third verdict/nodes",
          csv["third_verdict"] == exp["verdict"] and csv["third_nodes"] == exp["third"])
    check(tag + " CSV caps 15M/15M", csv["cap"] == 15000000 and csv["third_cap"] == 15000000)
    check(tag + " CSV third_pair identical", csv["third_pair"] == "identical")
    fac = f.get(row)
    check(tag + " facts key/legal", fac is not None and fac["key"] == exp["key"]
          and fac["legal"] == exp["legal"])
    d = g.get(row, {}).get(15000000, {})
    check(tag + " gate 4 passes present", sorted(d.keys()) == ["pp1", "pp2", "pp3", "pp4"])
    vals = {(p["id"], p["stones"], p["legal"], p["is_or"], p["budget"],
             p["result"], p["nodes"], p["key_lo"], p["key_hi"]) for p in d.values()}
    check(tag + " gate 4/4 node-exact", len(vals) == 1, "distinct=" + str(len(vals)))
    if vals:
        v = vals.pop()
        check(tag + " gate verdict/nodes", v[5] == exp["verdict"] and v[6] == exp["gate"])
        check(tag + " gate key", v[7] + ":" + v[8] == exp["key"])
    td = t.get(row, {}).get(15000000, {})
    check(tag + " third A/B present", sorted(td.keys()) == ["A", "B"])
    a = td.get("A")
    if a:
        b = td["B"]
        fa = (a["verdict"], a["nodes"], a["ttHits"], a["key_lo"], a["key_hi"],
              a["clean"], a["quads"], a["ttOverwrites"], a["memoPower"])
        fb = (b["verdict"], b["nodes"], b["ttHits"], b["key_lo"], b["key_hi"],
              b["clean"], b["quads"], b["ttOverwrites"], b["memoPower"])
        check(tag + " third A/B node-identical", fa == fb)
        check(tag + " third verdict/nodes",
              a["verdict"] == exp["verdict"] and a["nodes"] == exp["third"])
    if pre is not None and row in pre:
        p = pre[row]
        check(tag + " 131st premeasure third agrees",
              p["verdict"] == exp["verdict"] and p["nodes"] == exp["third"])
    return a


EXP_16513 = {
    659: EXP_34197[3013],
    696: EXP_34197[3014],
}
for row, exp in sorted(EXP_16513.items()):
    kit_side_check("S2 r%d (16513 kit)" % row, g16513, t16513, c16513, f16513,
                   pre131, row, exp)

EXP_34263 = {
    1174: EXP_34197[3054],
    1175: EXP_34197[3058],
}
side34263 = {}
for row, exp in sorted(EXP_34263.items()):
    a = kit_side_check("S2 r%d (34263 kit)" % row, g34263, t34263, c34263, f34263,
                       None, row, exp)
    inp = in1174 if row == 1174 else in1175
    check("S2 r%d input csv key/legal" % row,
          inp is not None and inp["key_lo"] + ":" + inp["key_hi"] == exp["key"]
          and inp["legal"] == exp["legal"])
    side34263[row] = a

# 162nd lane mount raws cross-check (r1174/r1175 per-row files vs kit values)
print("== S2b 162nd lane mount raws cross-check (r1174, r1175) ==")
for row, exp in sorted(EXP_34263.items()):
    tag = "S2b r%d" % row
    passes = {}
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        p = parse_replay_out(LANE34263 + "/r%d.15000000.%s.out" % (row, pp))
        check(tag + " gate " + pp + " replay line present", p is not None)
        if p:
            passes[pp] = p
    vals = {(p["id"], p["stones"], p["legal"], p["is_or"], p["budget"],
             p["result"], p["nodes"], p["key_lo"], p["key_hi"]) for p in passes.values()}
    check(tag + " gate 4/4 node-exact", len(passes) == 4 and len(vals) == 1)
    if vals:
        v = vals.pop()
        check(tag + " gate verdict/nodes == kit", v[5] == exp["verdict"] and v[6] == exp["gate"])
        check(tag + " gate key == kit", v[7] + ":" + v[8] == exp["key"])
    ta = parse_third_raw(LANE34263 + "/r%d.third.A.15000000" % row)
    check(tag + " third A present", ta is not None)
    if ta:
        check(tag + " third verdict/nodes == kit",
              ta["verdict"] == exp["verdict"] and ta["nodes"] == exp["third"])
        check(tag + " third ttOverwrites == kit",
              side34263[row] is not None and ta["ttOverwrites"] == side34263[row]["ttOverwrites"],
              "lane=%d kit=%d" % (ta["ttOverwrites"], side34263[row]["ttOverwrites"] if side34263[row] else -1))

# ============================================== S3 pair closures, raw level
print("== S3 dup-pair closures (raw level both sides) ==")
PAIRS = [
    (3013, 659, "16513", "fwd anchor (1630z kit: record-level -> raw-level)"),
    (3014, 696, "16513", "fwd anchor (1630z kit: record-level -> raw-level)"),
    (3054, 1174, "34263", "0220z pending obligation discharged"),
    (3058, 1175, "34263", "0220z pending obligation discharged"),
]
for a, b, cls, kind in PAIRS:
    tag = "S3 r%d==r%d (%s, %s)" % (a, b, cls, kind)
    ea = EXP_34197[a]
    sa = side34197[a]
    ta = sa["third"]
    if cls == "16513":
        tb = t16513[b][15000000]["A"]
        cb = c16513[b]
    else:
        tb = t34263[b][15000000]["A"]
        cb = c34263[b]
    check(tag + " key equality", ea["key"] == cb["key"], ea["key"])
    check(tag + " legal equality", ea["legal"] == cb["legal"])
    check(tag + " gate verdict equality", ea["verdict"] == cb["verdict"])
    check(tag + " gate nodes equality", ea["gate"] == cb["nodes"],
          "%d vs %d" % (ea["gate"], cb["nodes"]))
    check(tag + " third verdict equality", ea["verdict"] == cb["third_verdict"])
    check(tag + " third nodes equality", ea["third"] == cb["third_nodes"],
          "%d vs %d" % (ea["third"], cb["third_nodes"]))
    check(tag + " third ttOverwrites equality (same 15M cap)",
          ta["ttOverwrites"] == tb["ttOverwrites"],
          "%d vs %d" % (ta["ttOverwrites"], tb["ttOverwrites"]))
    check(tag + " third ttHits equality", ta["ttHits"] == tb["ttHits"],
          "%d vs %d" % (ta["ttHits"], tb["ttHits"]))
    check(tag + " third quads equality", ta["quads"] == tb["quads"])

# ============================================== S4 records + expectations
print("== S4 record cross-checks and 0220z expectation discharge ==")
for a, b in [(3013, 659), (3014, 696), (3054, 1174), (3058, 1175)]:
    m = re.search(r"Q8 ok: r%d == r(\d+) by worklist key \('(\d+)', '(\d+)'\)" % a, rp_txt)
    check("S4 reparse Q8 r%d==r%d key line" % (a, b), m is not None
          and int(m.group(1)) == b and m.group(2) + ":" + m.group(3) == EXP_34197[a]["key"])
check("S4 dupkey-scan lists r3054 = r1174 LOSS(2) expected",
      re.search(r"r3054 = r1174 LOSS\(2\) expected", dk_txt) is not None)
check("S4 dupkey-scan lists r3058 = r1175 LOSS(2) expected",
      re.search(r"r3058 = r1175 LOSS\(2\) expected", dk_txt) is not None)
check("S4 r3054==r1174 measured LOSS(2) node-exact (obligation discharged)",
      EXP_34197[3054]["verdict"] == 2 and c34263[1174]["verdict"] == 2)
check("S4 r3058==r1175 measured LOSS(2) node-exact (obligation discharged)",
      EXP_34197[3058]["verdict"] == 2 and c34263[1175]["verdict"] == 2)
m = re.search(r"Q8 ok: r3058 == r1175 cross-lane node-exact: gate LOSS\(2\) @([\d,]+) @15M 4/4 \+ third LOSS\(2\) @([\d,]+) A/B clean", rp_txt)
check("S4 reparse Q8 r3058 cross-lane line agrees with this closure",
      m is not None and int(m.group(1).replace(",", "")) == 2875877
      and int(m.group(2).replace(",", "")) == 3298421)

print()
print("CLOSURE_OK=%d CLOSURE_BAD=%d" % (OK, BAD))
if BAD:
    sys.exit(1)
