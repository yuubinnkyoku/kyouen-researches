#!/usr/bin/env python3
"""Independent xcheck of pin-horizon kits b21/b22 (2053z third-party, second leg).
Re-derives every pin from PRIMARY sources only:
  - partner lane dirs in the knowledge mount (done markers, pp raws, third ledgers)
  - the pinned probe worklist (sha256 202992f5...)
  - kit output raws (blob-verified vs repo) for the far rows
Never imports the published verifier code. Compares PINS constants parsed from
the published verifier scripts against the mount primary sources."""
import hashlib, json, os, re, sys

M = "/home/user/knowledge/kyouen-research"
WORK = "/home/user/kwork/xck2053z"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

LANE_BY_CLASS = {
  "23966": "_n11-215th-class23966-lane", "25835": "_n11-156th-class25835-lane",
  "11641": "_n11-174th-class11641-lane", "8956": "_n11-165th-class8956-lane",
  "19749": "_n11-153rd-class19749-lane", "30565": "_n11-160th-class30565-lane",
  "14295": "_n11-199th-class14295-lane", "23482": "_n11-154th-class23482-lane",
  "1016": "_n11-172nd-class1016-lane", "23960": "_n11-212th-class23960-lane",
  "14743": "_n11-169th-class14743-lane", "31600": "_n11-150th-class31600-lane",
  "16008": "_n11-171st-class16008-lane", "14338": "_n11-205th-class14338-lane",
  "22637": "_n11-210th-class22637-lane", "11490": "_n11-168th-class11490-lane",
  "6203": "_n11-173rd-class6203-lane", "34948": "_n11-163rd-class34948-lane",
}

# parse PINS with generic member tuples
def parse_pins(path):
    src = open(path).read()
    body = re.search(r"PINS = \[(.*?)^\]", src, re.S | re.M).group(1)
    entries = re.findall(r'\("(\d+)", "(\d+)", "(worklist-lines-for-r\d+\.txt)",\s*\n\s*"(r\d+\.third\.A\.15000000\.witness)", \(([^)]*)\),\s*\n\s*"(\d+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)",\s*\n\s*"([\d,]+)", "(\d+)", "(\d+)", "(\d+)", "(\d+)"\)', body, re.S)
    out = []
    for m in entries:
        members = re.findall(r'"(\d+)"', m[4])
        out.append(dict(row=m[0], partner=m[1], wl=m[2], wit=m[3], members=members,
                        lo=m[5], hi=m[6], legal=m[7], s5=m[8], rcls=m[9], pcls=m[10],
                        gate_f48=m[11], tres=m[12], tnodes=m[13], tsec=m[14], ttow=m[15]))
    return out

checks = 0; bad = []
def ok(cond, label):
    global checks
    checks += 1
    if not cond: bad.append(label)

# ---- primary worklist ----
wl_path = None
cand = os.path.join(M, LANE_BY_CLASS["23966"], "input", "probe-worklist.csv")
ok(hashlib.sha256(open(cand,'rb').read()).hexdigest() == WL_SHA, "P0 probe worklist sha256 pin (215th lane input)")
wl_lines = open(cand).read().strip().split("\n")
ok(wl_lines[0].startswith("probe_order,"), "P0 worklist header")
wl = {}   # row -> fields
for line in wl_lines[1:]:
    f = line.split(",")
    wl[f[0]] = f
# dup groups by exact string key (lo,hi,legal) per 1731z erratum
groups = {}
for rid, f in wl.items():
    groups.setdefault((f[2], f[3], f[4]), []).append(rid)

results = {}
for n in (21, 22):
    pins = parse_pins(f"{WORK}/kits2/b{n}/scripts/verify_pinhz{n}.py")
    kit = f"{WORK}/kits2/b{n}"
    results[n] = len(pins)
    ok(len(pins) == 6, f"P{n} pin count {len(pins)}")
    for p in pins:
        row, partner = p["row"], p["partner"]
        tag = f"[b{n} r{row}==r{partner}]"
        # ---- A: worklist group from primary source ----
        grp = groups.get((p["lo"], p["hi"], p["legal"]))
        ok(grp is not None, f"{tag} dup group exists in pinned worklist")
        if grp is None: continue
        ok(set(grp) == set(p["members"]), f"{tag} group members {sorted(grp)} == claimed {sorted(p['members'])}")
        ok(len(grp) == len(p["members"]), f"{tag} group size {len(grp)}")
        rme = wl[row]; pme = wl[partner]
        ok(rme[2:5] == [p["lo"], p["hi"], p["legal"]], f"{tag} row key fields")
        ok(pme[2:5] == [p["lo"], p["hi"], p["legal"]], f"{tag} partner key fields")
        ok(rme[1] == pme[1] == p["s5"], f"{tag} s5 agreement {rme[1]}")
        ok(rme[5] == p["rcls"] and pme[5] == p["pcls"], f"{tag} serving classes {rme[5]}/{pme[5]}")
        # ---- B: partner lane primary source ----
        lane = os.path.join(M, LANE_BY_CLASS[p["pcls"]], "output")
        ok(os.path.exists(os.path.join(lane, f"r{partner}.done")), f"{tag} partner lane r{partner}.done exists")
        # gate: lane pp raws
        lane_f48 = set()
        for i in (1,2,3,4):
            try:
                t = open(os.path.join(lane, f"r{partner}.15000000.pp{i}.out")).read()
            except FileNotFoundError:
                ok(False, f"{tag} lane pp{i} missing"); continue
            rep = [l for l in t.split("\n") if l.startswith("replay,")]
            ok(len(rep) == 1, f"{tag} lane pp{i} single replay line")
            f = rep[0].split(",")
            lane_f48.add(",".join(f[3:8]))
            ok(f[9] == p["lo"] and f[10] == p["hi"], f"{tag} lane pp{i} key")
        ok(lane_f48 == {p["gate_f48"]}, f"{tag} lane gate 4/4 == PINS gate_f48 {p['gate_f48']}")
        # done marker
        dn = open(os.path.join(lane, f"r{partner}.done")).read().strip().split(" ")
        ok(dn[0] == p["gate_f48"].split(",")[3] and dn[1] == p["gate_f48"].split(",")[4],
           f"{tag} lane done marker {dn}")
        # third ledger
        lth = open(os.path.join(lane, f"r{partner}.third.A.15000000")).read().strip().split(",")
        ok(lth[5] == p["tres"] and lth[6] == p["tnodes"] and lth[7] == p["tsec"],
           f"{tag} lane third result/nodes/secondary")
        ok(lth[13] == f"ttOverwrites={p['ttow']}", f"{tag} lane third ttOverwrites")
        # ---- C: kit witness == lane third byte-exact ----
        wit = open(os.path.join(kit, "input", p["wit"]), "rb").read()
        lth_raw = open(os.path.join(lane, f"r{partner}.third.A.15000000"), "rb").read()
        ok(wit == lth_raw, f"{tag} kit witness byte-equal to lane third.A primary source")
        # ---- D: kit row outputs vs PINS (independent recompute) ----
        kf = set()
        for i in (1,2,3,4):
            t = open(os.path.join(kit, "output", f"r{row}.15000000.pp{i}.out")).read()
            rep = [l for l in t.split("\n") if l.startswith("replay,")]
            ok(len(rep) == 1, f"{tag} kit pp{i} single replay line")
            ff = rep[0].split(",")
            kf.add(",".join(ff[3:8]))
            ok(ff[9] == p["lo"] and ff[10] == p["hi"], f"{tag} kit pp{i} key")
        ok(kf == {p["gate_f48"]} == lane_f48, f"{tag} kit gate 4/4 node-exact == partner lane ledger")
        # third pair identity (fields 1-8, 10-, wallS excluded)
        ta = open(os.path.join(kit, "output", f"r{row}.third.A.15000000")).read().strip().split(",")
        tb = open(os.path.join(kit, "output", f"r{row}.third.B.15000000")).read().strip().split(",")
        ok(ta[:8] + ta[9:] == tb[:8] + tb[9:], f"{tag} kit third A/B pair node-identical")
        ok(ta[5] == p["tres"] and ta[6] == p["tnodes"], f"{tag} kit third == PINS == partner")
        ok(ta[2:8] + ta[9:] == lth[2:8] + lth[9:], f"{tag} kit third == lane third (modulo row id, wallS)")
        # done markers in kit
        kdn = open(os.path.join(kit, "output", f"r{row}.done")).read().strip().split(" ")
        ok(kdn[0] == p["tres"] and kdn[1] == p["gate_f48"].split(",")[4],
           f"{tag} kit done marker {kdn}")
        ktdn = open(os.path.join(kit, "output", f"r{row}.third.done")).read().strip()
        ok(ktdn == f"{p['tres']} {p['tnodes']} 15000000 pair-identical", f"{tag} kit third.done marker")
        # input csv
        inc = open(os.path.join(kit, "input", f"r{row}.input.csv")).read()
        ok(inc == f"target,0,5,{p['lo']},{p['hi']},{p['legal']},0,0,0,0,0\n", f"{tag} kit input csv bytes")

print(f"XCHECK_X2 checks={checks} BAD={len(bad)}")
for b in bad[:40]: print("BAD:", b)
json.dump({"checks": checks, "bad": bad, "pins": results}, open(f"{WORK}/kits2/x2_report_2122.json","w"), indent=1)
sys.exit(1 if bad else 0)
