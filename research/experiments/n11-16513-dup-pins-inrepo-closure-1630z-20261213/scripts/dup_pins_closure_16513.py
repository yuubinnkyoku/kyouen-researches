#!/usr/bin/env python3
"""dup_pins_closure_16513.py -- in-repo closure of the class-16513 lane
completion kit's four cross-class dup pins, from published repo materials
only (no lane container, no re-run of any engine).

Pins closed (both sides grounded in repo):
  r668 == r1136 (class 34263, 173rd-host segment kit)   [205th SHV pin]
  r703 == r1137 (class 34263, 173rd-host segment kit)   [205th SHV pin]
  r659 == r3013 (class 34197, closeout + reparse kits)  [fwd anchor]
  r696 == r3014 (class 34197, closeout + reparse kits)  [fwd anchor]

Also machine-determines the 16513-kit erratum group:
  E1  README p3 "5,638,072" typo (true gate 5,638,052)
  E2  README p3 r659 fwd anchor "7,828,962/9,842,426" (true gate/third
      6,674,221/7,828,962; 9,842,426 matches no r659 record)
  E3  pincheck_16513.py docstring "6,674,215" (PINS constant 6674221)
  F3  MANIFEST-sha256 README.md entry stale (931fb745.. vs actual
      60afb758..); all other locally-checkable entries match

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import re
import sys

ROOT = "/home/user/inrepo1535/research/experiments"
K16513 = ROOT + "/n11-16513-lane-completion-1050z-20261213"
K34263 = ROOT + "/n11-class34263-segment-1128-1180-battery-one-hundred-seventy-third-host"
K34197C = ROOT + "/n11-34197-closeout-preverify-0625z-20261209"
K34197R = ROOT + "/n11-34197-closeout-kit-reparse-0650z-20261209"
K34197I = ROOT + "/n11-34197-inflight-preverify-0220z-20261209"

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
# git blob SHA-1 of every consumed file, from the GitHub directory
# listings of main at session time (transport pinning).
PINS_BLOB = {
    K16513 + "/README.md": "b187a48058d76d90630266e44fe58c0f0afe4a83",
    K16513 + "/MANIFEST-sha256": "38f7891f3d41e633e6d5c31fbc17f9143e37aab3",
    K16513 + "/session-log.md": "2eb200f7597f0a0a9ef4ebab03d893d9b8196421",
    K16513 + "/output/raw-gate-passes.txt": "c18cc3c274479dd1d89671bd4ed653147af4638b",
    K16513 + "/output/raw-third.txt": "e0ecab2b073190cb6b5db4500b0e5b6129946c24",
    K16513 + "/output/results-gate-16513.csv": "c3eaba305c1e5ba33127036dd290f74beb1377c2",
    K16513 + "/output/pincheck-16513.txt": "f887925c2c3ea4e431373f8bd9c7d3ed8b077b30",
    K16513 + "/scripts/pincheck_16513.py": "dcaa2b6c5e4a01d75d22bdfbf24d4467826b0215",
    K16513 + "/input/rows651-703-facts.txt": "2838e2936da2306da034b5b2283c41c4465e46da",
    K16513 + "/input/third-pins-131st-premeasure.csv": "8d329c374ca134f0fcfe1900d2aa34014c8d4ea2",
    K34263 + "/README.md": "c4c3c31529dc6e796a9f776faf5d7c4cc0369f96",
    K34263 + "/output/raw-gate-passes.txt": "6dcd6eabeb3019d7120b65a19373d84e2a35e5d4",
    K34263 + "/output/raw-third.txt": "a7ac33ba2a30c94e3913fe93e27f897790b96569",
    K34263 + "/output/results-gate-34263.csv": "3b38cfd90d6ee04c094a3a78188b3aa637c5f92c",
    K34263 + "/input/r1136.input.csv": "32eb34db43318a4c19b3e176a45b18b59b533807",
    K34263 + "/input/r1137.input.csv": "64623b19696c8312513bcbc1af95c684af77591c",
    K34263 + "/input/rows1128-1180-facts.txt": "dfd615169a86e9c272d66ed792d95b80a53fc474",
    K34197C + "/README.md": "15477088db0972fa29b260b6f813be2bd2d71719",
    K34197C + "/output/preverify-output.txt": "859122e8f179ee84451de3dbe4cd9bea811d8f27",
    K34197C + "/output/snapshot.txt": "4abe636ac1d54a13cc1809d005ac23de70971568",
    K34197R + "/README.md": "21eabd40a7dc2fa287d03de3a15551900fdf91a8",
    K34197R + "/MANIFEST-sha256.txt": "72fd321a53e03b3925e0f6834930d04253f5f9c7",
    K34197R + "/output/reparse-output.txt": "7bf78a775d28e022055d10af6b395f00ab076af2",
    K34197I + "/dupkey-scan-0220z.txt": "18d944f5bbbb4082eb35ff9c4562021854124c8f",
}

print("== S0 transport pins (git blob SHA-1 vs GitHub listing) ==")
for path, want in sorted(PINS_BLOB.items()):
    got = blob_sha1(path)
    check("S0 blob " + path.split("experiments/")[1], got == want,
          "got " + got[:12] + " want " + want[:12])

# ------------------------------------------------------------- parsers
def parse_gate_passes(path):
    """r{row},{cap},pp{n},replay,... -> {row: {cap: [pass-dicts]}}"""
    out = {}
    pat = re.compile(r"^r(\d+),(\d+),(pp\d),replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$")
    for ln in lines(path):
        m = pat.match(ln)
        if not m:
            continue
        row, cap, pp = int(m.group(1)), int(m.group(2)), m.group(3)
        d = {
            "id": int(m.group(4)), "stones": int(m.group(5)),
            "legal": int(m.group(6)), "is_or": int(m.group(7)),
            "budget": int(m.group(8)), "result": int(m.group(9)),
            "nodes": int(m.group(10)), "wall_s": int(m.group(11)),
            "key_lo": m.group(12), "key_hi": m.group(13),
        }
        out.setdefault(row, {}).setdefault(cap, {})[pp] = d
    return out


def parse_third(path):
    """r{row},{cap},{side},third,... -> {row: {cap: {side: dict}}}"""
    out = {}
    pat = re.compile(
        r"^r(\d+),(\d+),([AB]),third,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)$")
    for ln in lines(path):
        m = pat.match(ln)
        if not m:
            continue
        row, cap, side = int(m.group(1)), int(m.group(2)), m.group(3)
        d = {
            "id": int(m.group(4)), "stones": int(m.group(5)),
            "legal": int(m.group(6)), "legal2": int(m.group(7)),
            "verdict": int(m.group(8)), "nodes": int(m.group(9)),
            "ttHits": int(m.group(10)), "wall_s": m.group(11),
            "key_lo": m.group(12), "key_hi": m.group(13),
            "clean": m.group(14), "quads": int(m.group(15)),
            "ttOverwrites": int(m.group(16)), "memoPower": int(m.group(17)),
        }
        out.setdefault(row, {}).setdefault(cap, {})[side] = d
    return out


def parse_results_csv(path):
    """row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair
    ('None' appears in some unresolved columns of other rows; kept as None.)"""
    def toint(s):
        return None if s == "None" else int(s)
    out = {}
    for ln in lines(path)[1:]:
        f = ln.split(",")
        if len(f) != 10:
            continue
        out[int(f[0])] = {
            "key": f[1], "legal": toint(f[2]), "cap": toint(f[3]),
            "verdict": toint(f[4]), "nodes": toint(f[5]),
            "third_verdict": toint(f[6]), "third_nodes": toint(f[7]),
            "third_cap": toint(f[8]), "third_pair": f[9],
        }
    return out


def parse_facts(path):
    out = {}
    for ln in lines(path):
        f = ln.split(",")
        if len(f) == 3 and f[0].isdigit():
            out[int(f[0])] = {"key": f[1], "legal": int(f[2])}
    return out


def parse_premeasure_csv(path):
    """row,key,legal,cap,verdict,nodes,ttHits,ttOverwrites,pair"""
    out = {}
    for ln in lines(path)[1:]:
        f = ln.split(",")
        if len(f) != 9:
            continue
        out[int(f[0])] = {
            "key": f[1], "legal": int(f[2]), "cap": int(f[3]),
            "verdict": int(f[4]), "nodes": int(f[5]),
            "ttHits": int(f[6]), "ttOverwrites": int(f[7]), "pair": f[8],
        }
    return out


def parse_input_csv(path):
    """target,0,5,key_lo,key_hi,legal,..."""
    for ln in lines(path):
        f = ln.split(",")
        if f and f[0] == "target":
            return {"key_lo": f[3], "key_hi": f[4], "legal": int(f[5])}
    return None


def parse_pincheck_transcript(path):
    """returns {row: [line-dicts]} for the three PASS line formats."""
    out = {}
    p1 = re.compile(r"^r(\d+): 131st third pin PASS v=(\d+) nodes=(\d+) cap=(\d+)$")
    p2 = re.compile(r"^r(\d+): gate pin PASS \((\d+), (\d+), (\d+)\)$")
    p3 = re.compile(r"^r(\d+): third pin PASS \((\d+), (\d+), (\d+)\)$")
    for ln in lines(path):
        for pat, kind in ((p1, "third131"), (p2, "gate"), (p3, "third")):
            m = pat.match(ln)
            if m:
                g = m.groups()
                if kind == "third131":
                    d = {"kind": kind, "v": int(g[1]), "nodes": int(g[2]), "cap": int(g[3])}
                else:
                    d = {"kind": kind, "v": int(g[1]), "nodes": int(g[2]), "cap": int(g[3])}
                out.setdefault(int(g[0]), []).append(d)
    return out


def parse_pincheck_constants(path):
    """PINS = { 659: ("...", 1, 6674221, None, None), ...}"""
    src = open(path).read()
    out = {}
    pat = re.compile(r"^\s*(\d+):\s*\(\"([^\"]+)\",\s*(\d+),\s*(\d+),\s*(\w+),\s*(\w+)\),",
                     re.MULTILINE)
    for m in pat.finditer(src):
        out[int(m.group(1))] = {
            "tag": m.group(2), "verdict": int(m.group(3)),
            "nodes": int(m.group(4)),
            "third_verdict": None if m.group(5) == "None" else int(m.group(5)),
            "third_nodes": None if m.group(6) == "None" else int(m.group(6)),
        }
    return out


# ------------------------------------------------------- load 16513 side
g16513 = parse_gate_passes(K16513 + "/output/raw-gate-passes.txt")
t16513 = parse_third(K16513 + "/output/raw-third.txt")
c16513 = parse_results_csv(K16513 + "/output/results-gate-16513.csv")
f16513 = parse_facts(K16513 + "/input/rows651-703-facts.txt")
pre131 = parse_premeasure_csv(K16513 + "/input/third-pins-131st-premeasure.csv")
pcheck = parse_pincheck_transcript(K16513 + "/output/pincheck-16513.txt")
pconsts = parse_pincheck_constants(K16513 + "/scripts/pincheck_16513.py")

# ------------------------------------------------------- load 34263 side
g34263 = parse_gate_passes(K34263 + "/output/raw-gate-passes.txt")
t34263 = parse_third(K34263 + "/output/raw-third.txt")
c34263 = parse_results_csv(K34263 + "/output/results-gate-34263.csv")
f34263 = parse_facts(K34263 + "/input/rows1128-1180-facts.txt")
in1136 = parse_input_csv(K34263 + "/input/r1136.input.csv")
in1137 = parse_input_csv(K34263 + "/input/r1137.input.csv")

# ------------------------------------------------------- load 34197 side
pv_txt = open(K34197C + "/output/preverify-output.txt").read()
rp_txt = open(K34197R + "/output/reparse-output.txt").read()
dk_txt = open(K34197I + "/dupkey-scan-0220z.txt").read()
snap = {}
for ln in lines(K34197C + "/output/snapshot.txt"):
    f = ln.split(" ")
    if len(f) == 2:
        snap[f[0]] = int(f[1])


def gate_pp_check(tag, g, row, cap, verdict, nodes, key, legal):
    d = g.get(row, {}).get(cap, {})
    check(tag + " gate 4 passes present", sorted(d.keys()) == ["pp1", "pp2", "pp3", "pp4"],
          "pps=" + ",".join(sorted(d.keys())))
    vals = set()
    for pp, p in sorted(d.items()):
        f = (p["id"], p["stones"], p["legal"], p["is_or"], p["budget"],
             p["result"], p["nodes"], p["key_lo"], p["key_hi"])
        vals.add(f)
    check(tag + " gate 4/4 node-exact (fields id..key, wall excluded)", len(vals) == 1,
          "distinct=" + str(len(vals)))
    if vals:
        v = vals.pop()
        check(tag + " gate verdict/nodes", v[5] == verdict and v[6] == nodes,
              "result=%d nodes=%d" % (v[5], v[6]))
        check(tag + " gate key", v[7] + ":" + v[8] == key, v[7] + ":" + v[8])
        check(tag + " gate legal", v[2] == legal, str(v[2]))


def third_pair_check(tag, t, row, cap, verdict, nodes, key, legal):
    d = t.get(row, {}).get(cap, {})
    check(tag + " third A/B present", sorted(d.keys()) == ["A", "B"],
          "sides=" + ",".join(sorted(d.keys())))
    if "A" not in d or "B" not in d:
        return None
    a, b = d["A"], d["B"]
    fa = (a["id"], a["stones"], a["legal"], a["legal2"], a["verdict"], a["nodes"],
          a["ttHits"], a["key_lo"], a["key_hi"], a["clean"], a["quads"],
          a["ttOverwrites"], a["memoPower"])
    fb = (b["id"], b["stones"], b["legal"], b["legal2"], b["verdict"], b["nodes"],
          b["ttHits"], b["key_lo"], b["key_hi"], b["clean"], b["quads"],
          b["ttOverwrites"], b["memoPower"])
    check(tag + " third A/B node-identical (wall_s excluded)", fa == fb)
    check(tag + " third verdict/nodes", a["verdict"] == verdict and a["nodes"] == nodes,
          "v=%d nodes=%d" % (a["verdict"], a["nodes"]))
    check(tag + " third key", a["key_lo"] + ":" + a["key_hi"] == key)
    check(tag + " third legal", a["legal"] == legal, str(a["legal"]))
    check(tag + " third clean", a["clean"] == "clean", a["clean"])
    return a


# ============================================== S1 16513 side (4 rows)
print("== S1 16513 kit side: r659, r668, r696, r703 ==")
ROWS_16513 = {
    659: dict(gate=6674221, third=7828962, verdict=1,
              key="1153202980657299457:67108864", legal=82),
    668: dict(gate=5638052, third=6602327, verdict=1,
              key="1153202980657303552:67108864", legal=80),
    696: dict(gate=10959714, third=13066851, verdict=1,
              key="1152921505680588801:67109120", legal=86),
    703: dict(gate=3306094, third=3804765, verdict=1,
              key="1152921505680592896:67109120", legal=78),
}
for row, exp in sorted(ROWS_16513.items()):
    tag = "S1 r%d" % row
    csv = c16513.get(row)
    check(tag + " CSV present", csv is not None)
    if not csv:
        continue
    check(tag + " CSV key", csv["key"] == exp["key"], csv["key"])
    check(tag + " CSV legal", csv["legal"] == exp["legal"])
    check(tag + " CSV gate verdict/nodes",
          csv["verdict"] == exp["verdict"] and csv["nodes"] == exp["gate"],
          "v=%d n=%d" % (csv["verdict"], csv["nodes"]))
    check(tag + " CSV third verdict/nodes",
          csv["third_verdict"] == exp["verdict"] and csv["third_nodes"] == exp["third"],
          "v=%d n=%d" % (csv["third_verdict"], csv["third_nodes"]))
    check(tag + " CSV caps 15M/15M", csv["cap"] == 15000000 and csv["third_cap"] == 15000000)
    check(tag + " CSV third_pair identical", csv["third_pair"] == "identical")
    check(tag + " CSV two-impl agreement (gate==third verdict)",
          csv["verdict"] == csv["third_verdict"])
    fac = f16513.get(row)
    check(tag + " facts key/legal", fac is not None and fac["key"] == exp["key"]
          and fac["legal"] == exp["legal"])
    gate_pp_check(tag, g16513, row, 15000000, exp["verdict"], exp["gate"],
                  exp["key"], exp["legal"])
    ta = third_pair_check(tag, t16513, row, 15000000, exp["verdict"], exp["third"],
                          exp["key"], exp["legal"])
    pre = pre131.get(row)
    check(tag + " 131st premeasure row present", pre is not None)
    if pre:
        check(tag + " 131st premeasure key/legal", pre["key"] == exp["key"]
              and pre["legal"] == exp["legal"])
        check(tag + " 131st premeasure third verdict/nodes",
              pre["verdict"] == exp["verdict"] and pre["nodes"] == exp["third"])
        check(tag + " 131st premeasure pair identical", pre["pair"] == "identical")
        if ta:
            check(tag + " 131st premeasure ttOverwrites == lane third ttOverwrites",
                  pre["ttOverwrites"] == ta["ttOverwrites"],
                  "pre=%d lane=%d" % (pre["ttOverwrites"], ta["ttOverwrites"]))
            check(tag + " 131st premeasure ttHits == lane third ttHits",
                  pre["ttHits"] == ta["ttHits"])
    # pincheck transcript
    tr = pcheck.get(row, [])
    t131 = [d for d in tr if d["kind"] == "third131"]
    check(tag + " pincheck transcript 131st-third PASS line", len(t131) == 1)
    if t131:
        check(tag + " pincheck 131st-third v/nodes/cap",
              t131[0]["v"] == exp["verdict"] and t131[0]["nodes"] == exp["third"]
              and t131[0]["cap"] == 15000000)
    if row in (668, 703):
        gp = [d for d in tr if d["kind"] == "gate"]
        tp = [d for d in tr if d["kind"] == "third"]
        check(tag + " pincheck gate PASS line", len(gp) == 1)
        check(tag + " pincheck third PASS line", len(tp) == 1)
        if gp:
            check(tag + " pincheck gate v/nodes/cap",
                  gp[0]["v"] == exp["verdict"] and gp[0]["nodes"] == exp["gate"]
                  and gp[0]["cap"] == 15000000)
        if tp:
            check(tag + " pincheck third v/nodes/cap",
                  tp[0]["v"] == exp["verdict"] and tp[0]["nodes"] == exp["third"]
                  and tp[0]["cap"] == 15000000)
    pc = pconsts.get(row)
    check(tag + " pincheck_16513.py PINS constant present", pc is not None)
    if pc:
        check(tag + " PINS gate verdict/nodes",
              pc["verdict"] == exp["verdict"] and pc["nodes"] == exp["gate"])
        if row in (668, 703):
            check(tag + " PINS third verdict/nodes",
                  pc["third_verdict"] == exp["verdict"]
                  and pc["third_nodes"] == exp["third"])
        else:
            check(tag + " PINS fwd-anchor third fields None",
                  pc["third_verdict"] is None and pc["third_nodes"] is None)

# ============================================== S2 34263 side (2 rows)
print("== S2 34263 kit side: r1136, r1137 ==")
ROWS_34263 = {
    1136: dict(gate=5638052, third=6602327, verdict=1,
               key="1153202980657303552:67108864", legal=80, inp=in1136),
    1137: dict(gate=3306094, third=3804765, verdict=1,
               key="1152921505680592896:67109120", legal=78, inp=in1137),
}
for row, exp in sorted(ROWS_34263.items()):
    tag = "S2 r%d" % row
    csv = c34263.get(row)
    check(tag + " CSV present", csv is not None)
    if not csv:
        continue
    check(tag + " CSV key", csv["key"] == exp["key"], csv["key"])
    check(tag + " CSV legal", csv["legal"] == exp["legal"])
    check(tag + " CSV gate verdict/nodes",
          csv["verdict"] == exp["verdict"] and csv["nodes"] == exp["gate"])
    check(tag + " CSV third verdict/nodes",
          csv["third_verdict"] == exp["verdict"] and csv["third_nodes"] == exp["third"])
    check(tag + " CSV caps 15M/15M", csv["cap"] == 15000000 and csv["third_cap"] == 15000000)
    check(tag + " CSV third_pair identical", csv["third_pair"] == "identical")
    fac = f34263.get(row)
    check(tag + " facts key/legal", fac is not None and fac["key"] == exp["key"]
          and fac["legal"] == exp["legal"])
    inp = exp["inp"]
    check(tag + " input csv key/legal", inp is not None
          and inp["key_lo"] + ":" + inp["key_hi"] == exp["key"]
          and inp["legal"] == exp["legal"])
    gate_pp_check(tag, g34263, row, 15000000, exp["verdict"], exp["gate"],
                  exp["key"], exp["legal"])
    third_pair_check(tag, t34263, row, 15000000, exp["verdict"], exp["third"],
                     exp["key"], exp["legal"])

# ============================================== S3 34197 side (2 rows)
print("== S3 34197 side: r3013, r3014 (closeout + reparse + dupkey-scan) ==")
ROWS_34197 = {
    3013: dict(gate=6674221, third=7828962, verdict=1,
               key="1153202980657299457:67108864", legal=82, partner=659),
    3014: dict(gate=10959714, third=13066851, verdict=1,
               key="1152921505680588801:67109120", legal=86, partner=696),
}
for row, exp in sorted(ROWS_34197.items()):
    tag = "S3 r%d" % row
    # closeout preverify kit (owner session)
    m = re.search(r"S3 ok: r%d gate (\d+) @ (\d+) @ (\d+): 4/4 pp node-exact" % row, pv_txt)
    check(tag + " closeout S3 gate line", m is not None)
    if m:
        check(tag + " closeout S3 gate verdict/nodes/cap",
              int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["gate"]
              and int(m.group(3)) == 15000000)
    m = re.search(r"S4 ok: r%d third (\d+) @ (\d+) @ (\d+): A/B node-identical" % row, pv_txt)
    check(tag + " closeout S4 third line", m is not None)
    if m:
        check(tag + " closeout S4 third verdict/nodes/cap",
              int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["third"]
              and int(m.group(3)) == 15000000)
    m = re.search(r"S5 ok: r%d two-impl agreement: gate (\d+) @ (\d+) @ (\d+) == third (\d+) @ (\d+)" % row, pv_txt)
    check(tag + " closeout S5 two-impl line", m is not None)
    if m:
        check(tag + " closeout S5 values",
              int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["gate"]
              and int(m.group(4)) == exp["verdict"] and int(m.group(5)) == exp["third"])
    # reparse kit (independent second session)
    m = re.search(r"Q3 ok: r%d gate (\d+) @ (\d+) @ (\d+): 4/4 pp node-exact" % row, rp_txt)
    check(tag + " reparse Q3 gate line", m is not None)
    if m:
        check(tag + " reparse Q3 gate verdict/nodes/cap",
              int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["gate"]
              and int(m.group(3)) == 15000000)
    m = re.search(r"Q4 ok: r%d third (\d+) @ (\d+) @ (\d+): A/B node-identical" % row, rp_txt)
    check(tag + " reparse Q4 third line", m is not None)
    if m:
        check(tag + " reparse Q4 third verdict/nodes/cap",
              int(m.group(1)) == exp["verdict"] and int(m.group(2)) == exp["third"]
              and int(m.group(3)) == 15000000)
    # dup-key equality records
    m = re.search(r"Q8 ok: r%d == r(\d+) by worklist key \('(\d+)', '(\d+)'\)" % row, rp_txt)
    check(tag + " reparse Q8 key line", m is not None)
    if m:
        check(tag + " reparse Q8 partner row", int(m.group(1)) == exp["partner"],
              "r" + m.group(1))
        check(tag + " reparse Q8 key",
              m.group(2) + ":" + m.group(3) == exp["key"])
    m = re.search(r"r%d = r(\d+) \(143rd lane, class 16513\): PASS node-exact" % row, dk_txt)
    check(tag + " dupkey-scan PASS line", m is not None)
    if m:
        check(tag + " dupkey-scan partner row", int(m.group(1)) == exp["partner"])
    m = re.search(r"key (\d+):(\d+) legal=(\d+)", dk_txt.split("r%d " % row)[1].split("\n")[1]) if ("\nr%d " % row) in dk_txt else None
    # grounding note: per-row raws NOT in repo; snapshot has sizes only
    for suffix in (".done", ".third.done", ".15000000.pp1.out", ".third.A.15000000"):
        name = "r%d%s" % (row, suffix)
        check(tag + " snapshot lists lane file " + name, name in snap,
              "size=%d" % snap.get(name, -1) if name in snap else "absent")

# ============================================== S4 pair closures
print("== S4 dup-pair closures ==")
PAIRS = [
    (668, 1136, "34263", "205th SHV pin"),
    (703, 1137, "34263", "205th SHV pin"),
    (659, 3013, "34197", "fwd anchor"),
    (696, 3014, "34197", "fwd anchor"),
]
for a, b, cls, kind in PAIRS:
    tag = "S4 r%d==r%d (%s, %s)" % (a, b, cls, kind)
    ca, cb = c16513.get(a), c34263.get(b) if cls == "34263" else None
    if cls == "34197":
        # 34197 side values from the kit records already checked in S3
        exp = ROWS_34197[b]
        check(tag + " key equality",
              ca["key"] == exp["key"], ca["key"] + " vs " + exp["key"])
        check(tag + " legal equality", ca["legal"] == exp["legal"])
        check(tag + " gate verdict/nodes equality",
              ca["verdict"] == exp["verdict"] and ca["nodes"] == exp["gate"])
        check(tag + " third verdict/nodes equality",
              ca["third_verdict"] == exp["verdict"] and ca["third_nodes"] == exp["third"])
        ta = t16513.get(a, {}).get(15000000, {}).get("A")
        print("note: %s closed at record level; 34197 per-row raws are not "
              "in repo (grounding: closeout S3/S4/S5 + reparse Q3/Q4/Q8 + "
              "dupkey-scan, three independent in-repo records)" % tag)
    else:
        check(tag + " key equality", ca["key"] == cb["key"], ca["key"] + " vs " + cb["key"])
        check(tag + " legal equality", ca["legal"] == cb["legal"])
        check(tag + " gate verdict equality", ca["verdict"] == cb["verdict"])
        check(tag + " gate nodes equality", ca["nodes"] == cb["nodes"],
              "%d vs %d" % (ca["nodes"], cb["nodes"]))
        check(tag + " third verdict equality", ca["third_verdict"] == cb["third_verdict"])
        check(tag + " third nodes equality", ca["third_nodes"] == cb["third_nodes"],
              "%d vs %d" % (ca["third_nodes"], cb["third_nodes"]))
        ta = t16513.get(a, {}).get(15000000, {}).get("A")
        tb = t34263.get(b, {}).get(15000000, {}).get("A")
        if ta and tb:
            check(tag + " third ttOverwrites equality (same 15M cap)",
                  ta["ttOverwrites"] == tb["ttOverwrites"],
                  "%d vs %d" % (ta["ttOverwrites"], tb["ttOverwrites"]))
            check(tag + " third ttHits equality", ta["ttHits"] == tb["ttHits"])
            check(tag + " third quads equality", ta["quads"] == tb["quads"])

# ============================================== S5 errata
print("== S5 erratum group (machine-determined) ==")
readme = open(K16513 + "/README.md").read()
# E1: README typo 5,638,072 vs true 5,638,052
check("E1 README contains typo 5,638,072", "5,638,072" in readme)
check("E1 README does NOT contain 5,638,052", "5,638,052" not in readme)
raw16513 = open(K16513 + "/output/raw-gate-passes.txt").read()
check("E1 typo 5638072 absent from all 16513 raws/CSV/transcript",
      "5638072" not in raw16513
      and "5638072" not in open(K16513 + "/output/raw-third.txt").read()
      and "5638072" not in open(K16513 + "/output/results-gate-16513.csv").read()
      and "5638072" not in open(K16513 + "/output/pincheck-16513.txt").read()
      and "5638072" not in open(K34263 + "/output/raw-gate-passes.txt").read())
check("E1 true value 5638052 in both kits' gate raws",
      "5638052" in raw16513
      and "5638052" in open(K34263 + "/output/raw-gate-passes.txt").read())
# E2: README r659 fwd anchor 9,842,426
check("E2 README r659 anchor contains 9,842,426", "9,842,426" in readme)
check("E2 9842426 absent from all 16513-side records",
      "9842426" not in raw16513
      and "9842426" not in open(K16513 + "/output/raw-third.txt").read()
      and "9842426" not in open(K16513 + "/output/results-gate-16513.csv").read()
      and "9842426" not in open(K16513 + "/output/pincheck-16513.txt").read()
      and "9842426" not in open(K16513 + "/input/rows651-703-facts.txt").read()
      and "9842426" not in open(K16513 + "/input/third-pins-131st-premeasure.csv").read()
      and "9842426" not in pv_txt and "9842426" not in rp_txt
      and "9842426" not in dk_txt)
check("E2 README r659 anchor first number 7,828,962 is the THIRD value "
      "(gate is 6,674,221; anchor format elsewhere is gate/third)",
      "WIN @7,828,962/9,842,426" in readme)
check("E2 true r659 gate/third 6674221/7828962 machine-grounded "
      "(CSV+raws+pincheck+premeasure all agree)",
      c16513[659]["nodes"] == 6674221 and c16513[659]["third_nodes"] == 7828962)
# E3: pincheck docstring typo
pcsrc = open(K16513 + "/scripts/pincheck_16513.py").read()
check("E3 pincheck docstring contains 6,674,215", "6,674,215" in pcsrc)
check("E3 PINS constant is 6674221 (docstring-only typo)",
      pconsts[659]["nodes"] == 6674221)
check("E3 6674215 absent from all raws/CSV/transcript",
      "6674215" not in raw16513
      and "6674215" not in open(K16513 + "/output/results-gate-16513.csv").read()
      and "6674215" not in open(K16513 + "/output/pincheck-16513.txt").read())
# F3: stale MANIFEST README entry
man = {}
for ln in lines(K16513 + "/MANIFEST-sha256"):
    f = ln.split("  ")
    if len(f) == 2:
        man[f[1]] = f[0]
actual_readme = sha256_file(K16513 + "/README.md")
check("F3 MANIFEST README.md entry stale",
      man.get("README.md") == "931fb74504d4ae7dc4afc4a85ecae8ef4ff7d12e4731d9e1fa05a81d671f41b0"
      and actual_readme != man.get("README.md"),
      "manifest=" + str(man.get("README.md"))[:12] + " actual=" + actual_readme[:12])
check("F3 actual README sha256 is 60afb758...",
      actual_readme == "60afb7587ed1d3151b105efe37286e68293f3e8489a9ffe766586366916dd69c")
# every other MANIFEST entry we hold locally must match (README.md is the
# F3 stale entry itself, checked above)
for name, want in sorted(man.items()):
    if name == "README.md":
        continue
    path = K16513 + "/" + name
    import os
    if os.path.exists(path):
        check("F3 MANIFEST entry ok: " + name, sha256_file(path) == want)
# stale fwd-anchor phrasing observation
check("OBS README fwd-anchor phrasing says 'future class-34197 lane' "
      "(34197 lane had already closed Dec-9; anchors now discharged)",
      "future class-34197 lane" in readme)

print()
print("CLOSURE_OK=%d CLOSURE_BAD=%d" % (OK, BAD))
if BAD:
    sys.exit(1)
