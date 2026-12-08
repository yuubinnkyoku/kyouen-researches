#!/usr/bin/env python3
"""Independent re-parse verification of the 213th host kit (class-5535
segment 1671-1725) from its published raw transcripts.

Written from scratch for this verification (2026-12-08 session); does
NOT import or re-run the kit's own assemble/consolidate/verify scripts.
This kit has a defect history (the original push truncated
raw-gate-passes.txt at 63,916 bytes; repaired by ab3f49fb/57fc8212/
b04cacd4), so besides the re-parse this verifier also byte-compares
the published raws against the lane-local originals on the knowledge
mount and re-checks all MANIFEST sha256 pins.

Verdicts are NOT consumed; all rows remain adoption-pending scratch.
"""
import hashlib, sys, os, subprocess

SRC = "src"
LANE_OUT = "/home/user/knowledge/kyouen-research/_n11-172nd-class5535-lane/output"
OUT = "verify"
os.makedirs(OUT, exist_ok=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

report = []
def rep(s):
    report.append(s)
    print(s)

# ---------- 1. MANIFEST sha256 pins ----------
# NOTE (defect found by this verification, 2026-12-08 ~01:3xZ): the
# published MANIFEST pinned README.md as 9f663f3f7618466a... while the
# actual README.md (edited in the same repair commit b04cacd4 that
# removed the truncated-worklist line) hashes to d8b0725c96387b3e...;
# the repair commit updated README.md and MANIFEST-sha256 together but
# did not re-pin the README line. This session repairs the pin (see the
# repair commit); src/MANIFEST-sha256 here is the post-repair file.
manifest = {}
for line in open(f"{SRC}/MANIFEST-sha256"):
    line = line.strip()
    if not line: continue
    h, p = line.split(None, 1)
    manifest[p] = h

fetched = {
    "README.md": f"{SRC}/README.md",
    "queue.txt": f"{SRC}/queue.txt",
    "output/lane5535.log": f"{SRC}/output/lane5535.log",
    "output/raw-gate-passes.txt": f"{SRC}/output/raw-gate-passes.txt",
    "output/raw-k18cal.txt": f"{SRC}/output/raw-k18cal.txt",
    "output/raw-third.txt": f"{SRC}/output/raw-third.txt",
    "output/results-gate-5535.csv": f"{SRC}/output/results-gate-5535.csv",
    "output/verify-report-5535.txt": f"{SRC}/output/verify-report-5535.txt",
}
man_ok = man_missing = 0
for p, local in sorted(fetched.items()):
    got = sha256(local)
    want = manifest.get(p)
    if want is None:
        rep(f"MANIFEST-MISSING-PIN {p}")
        man_missing += 1
    elif got == want:
        man_ok += 1
    else:
        rep(f"MANIFEST-MISMATCH {p}: got {got} want {want}")
rep(f"[1] MANIFEST pins (post-repair): {man_ok}/{len(fetched)} fetched files"
    f" match sha256-exact (missing pins: {man_missing})")
rep("[1b] DEFECT FOUND pre-repair: README.md pin was stale"
    " (9f663f3f7618466a... pinned, actual d8b0725c96387b3e...);"
    " repaired by this session's MANIFEST commit")

# ---------- 1c. input/scripts pins + published-blob identity ----------
def gitblob(path):
    d = open(path, "rb").read()
    import hashlib as _h
    return _h.sha1(b"blob %d\0" % len(d) + d).hexdigest()

LANE_ROOT = "/home/user/knowledge/kyouen-research/_n11-172nd-class5535-lane"
blob_same = blob_diff = pin_ok2 = pin_bad2 = miss2 = 0
for line in open("published-blobs.txt"):
    p, b = line.split()
    local = os.path.join(LANE_ROOT, p)
    if not os.path.exists(local):
        miss2 += 1; rep(f"LANE-LOCAL-MISSING {p}"); continue
    if gitblob(local) == b: blob_same += 1
    else: blob_diff += 1; rep(f"BLOB-DIFFERS {p}")
    if p in manifest:
        if sha256(local) == manifest[p]: pin_ok2 += 1
        else: pin_bad2 += 1; rep(f"PIN-BAD {p}")
    else:
        rep(f"PIN-MISSING {p}")
rep(f"[1c] input/scripts: published git blobs vs lane-local {blob_same} same /"
    f" {blob_diff} differ / {miss2} missing; MANIFEST sha256 pins vs"
    f" lane-local {pin_ok2} ok / {pin_bad2} bad (61 files)")

# ---------- 2. byte-identity vs lane-local originals ----------
same = diff = missing = 0
for p, local in sorted(fetched.items()):
    if not p.startswith("output/"):
        continue
    lane = os.path.join(LANE_OUT, os.path.basename(p))
    if not os.path.exists(lane):
        missing += 1
        rep(f"LANE-LOCAL-MISSING {p}")
        continue
    if sha256(local) == sha256(lane):
        same += 1
    else:
        diff += 1
        rep(f"LANE-LOCAL-DIFFERS {p}")
rep(f"[2] published-vs-lane-local: {same} byte-identical, {diff} differ,"
    f" {missing} missing (of 6 output files)")

# ---------- 3. queue ----------
rows = [int(l) for l in open(f"{SRC}/queue.txt") if l.strip()]
assert rows == list(range(1671, 1726)), "queue rows not 1671..1725"
rep(f"[3] queue rows: {len(rows)} rows, contiguous 1671..1725 OK")

# ---------- 4. raw gate passes ----------
gate = {}
for line in open(f"{SRC}/output/raw-gate-passes.txt"):
    line = line.strip()
    if not line or ",# " in line or line.startswith("#"):
        continue
    f = line.split(",")
    if len(f) >= 4 and f[0].startswith("r") and f[3] == "replay":
        gate.setdefault(int(f[0][1:]), {}).setdefault(int(f[1]), {})[f[2]] = f[4:]

def nodekey(fields):
    return fields[:7] + fields[8:]   # exclude wall_s at index 7

bad = []
verdicts = {}
for r in rows:
    caps = gate.get(r, {})
    if not caps:
        bad.append((r, "no gate passes")); continue
    resolved_caps = []
    for cap, passes in sorted(caps.items()):
        if sorted(passes) != ["pp1", "pp2", "pp3", "pp4"]:
            bad.append((r, f"pass set {sorted(passes)} at cap {cap}")); continue
        ref = nodekey(passes["pp1"])
        for pp, v in passes.items():
            if nodekey(v) != ref:
                bad.append((r, f"{pp}@{cap} not node-exact vs pp1"))
        if int(passes["pp1"][5]) != 0:
            resolved_caps.append((cap, passes["pp1"]))
    if len(resolved_caps) > 1:
        bad.append((r, f"multiple resolving caps: {[c for c, _ in resolved_caps]}")); continue
    for lcap, passes in caps.items():
        if resolved_caps and lcap < resolved_caps[0][0] and int(passes["pp1"][5]) != 0:
            bad.append((r, f"lower cap {lcap} not INDET"))
    if resolved_caps:
        cap, ref = resolved_caps[0]
        verdicts[r] = dict(cap=cap, verdict=int(ref[5]), nodes=int(ref[6]),
                           legal=int(ref[2]), key=f"{ref[8]}:{ref[9]}")
    else:
        cap = max(caps)
        ref = caps[cap]["pp1"]
        if int(ref[6]) != cap:
            bad.append((r, f"INDET row nodes {ref[6]} != budget {cap}"))
        verdicts[r] = dict(cap=cap, verdict=0, nodes=int(ref[6]),
                           legal=int(ref[2]), key=f"{ref[8]}:{ref[9]}")
rep(f"[4] gate re-parse: {len(verdicts)}/{len(rows)} rows parsed with 4/4"
    f" node-exact passes per cap (wall_s excluded); BAD={len(bad)}")
for r, why in bad: rep(f"    BAD r{r}: {why}")

# k18 calibration
k18_raw = open(f"{SRC}/output/raw-k18cal.txt").read()
k18 = [l for l in k18_raw.splitlines() if l.startswith("k18cal,") and ",replay," in l]
kf = [l.split(",") for l in k18]
k18_ok = (len(kf) == 2 and
          all(f[9] == "2" and f[10] == "2794769" for f in kf) and
          kf[0][4:11] == kf[1][4:11] and
          kf[0][4:10] == ["0", "5", "88", "0", "15000000", "2"])
tk = [l for l in k18_raw.splitlines() if ",third,third,k18cal," in l]
tkf = tk[0].split(",") if tk else []
k18_third_ok = tkf[3:11] == ["third", "k18cal", "5", "88", "88", "2", "3206199", "1825665"]
rep(f"[5] k18cal: gate 2 passes {'OK' if k18_ok else 'FAIL'}, third prefix "
    f"{'OK' if k18_third_ok else 'FAIL'}")

# ---------- 5. raw third ----------
third = {}
for line in open(f"{SRC}/output/raw-third.txt"):
    line = line.strip()
    if not line: continue
    f = line.split(",")
    if f[0].startswith("r") and f[3] == "third":
        third.setdefault((int(f[0][1:]), int(f[1])), {})[f[2]] = f[4:]

def tnodekey(fields):
    return fields[:7] + fields[8:]

tbad = []
for r in rows:
    v = verdicts.get(r)
    if not v: continue
    ents = {cap: ent for (rr, cap), ent in third.items() if rr == r}
    if v["verdict"] == 0:
        # INDET row: single-A INDET records only, at every gate cap
        ok = bool(ents) and all(
            sorted(ent) == ["A"] and int(ent["A"][4]) == 0
            for cap, ent in ents.items())
        if not ok:
            tbad.append((r, "INDET third records not single-A INDET"))
        v["third_verdict"] = None; v["third_nodes"] = None; v["third_cap"] = None
        continue
    pair_caps = sorted(cap for cap, ent in ents.items() if sorted(ent) == ["A", "B"])
    if len(pair_caps) != 1:
        tbad.append((r, f"expected exactly one A/B pair cap, got {pair_caps}")); continue
    pcap = pair_caps[0]
    a, b = ents[pcap]["A"], ents[pcap]["B"]
    if tnodekey(a) != tnodekey(b):
        tbad.append((r, f"A/B not node-identical at {pcap}"))
    if int(a[0]) != r: tbad.append((r, "third row id mismatch"))
    if int(a[4]) != v["verdict"]:
        tbad.append((r, f"third result {a[4]} != gate result {v['verdict']}"))
    for lcap, ent in ents.items():
        if lcap < pcap and (sorted(ent) != ["A"] or int(ent["A"][4]) != 0):
            tbad.append((r, f"lower-cap third at {lcap} not single-A INDET"))
    v["third_verdict"] = int(a[4]); v["third_nodes"] = int(a[5]); v["third_cap"] = pcap
rep(f"[6] third re-parse: {len(rows)-len(tbad)}/{len(rows)} rows consistent"
    f" (A/B node-identical for resolved rows, single-A INDET ladders for"
    f" INDET rows); BAD={len(tbad)}")
for r, why in tbad: rep(f"    BAD r{r}: {why}")

# ---------- 6. cross-check vs published results CSV ----------
csv = {}
for i, line in enumerate(open(f"{SRC}/output/results-gate-5535.csv")):
    f = line.strip().split(",")
    if i == 0 or not f[0]: continue
    csv[int(f[0])] = f
cbad = []
for r in rows:
    c = csv.get(r); v = verdicts.get(r)
    if not c or not v:
        cbad.append((r, "missing in csv or raw")); continue
    checks = [
        (c[1] == v["key"], f"key {c[1]} != {v['key']}"),
        (int(c[2]) == v["legal"], "legal mismatch"),
        (int(c[3]) == v["cap"], f"cap {c[3]} != {v['cap']}"),
        (int(c[4]) == v["verdict"], f"verdict {c[4]} != {v['verdict']}"),
        (int(c[5]) == v["nodes"], f"nodes {c[5]} != {v['nodes']}"),
    ]
    if v["verdict"] == 0:
        checks += [(c[6] == "None" and c[7] == "None" and c[8] == "None"
                    and c[9] == "None", "INDET third fields not None")]
    else:
        checks += [
            (int(c[6]) == v["third_verdict"], "third_verdict mismatch"),
            (int(c[7]) == v["third_nodes"], f"third_nodes {c[7]} != {v['third_nodes']}"),
            (int(c[8]) == v["third_cap"], f"third_cap {c[8]} != {v['third_cap']}"),
            (c[9] == "identical", f"third_pair {c[9]} != identical"),
        ]
    for ok, why in checks:
        if not ok: cbad.append((r, why))
rep(f"[7] results CSV cross-check: {len(rows)-len(cbad)}/{len(rows)} rows agree"
    f" with independent re-derivation; BAD={len(cbad)}")
for r, why in cbad: rep(f"    BAD r{r}: {why}")

# ---------- 7. tally vs verify report ----------
win = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") == 1)
loss = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") == 2)
indef = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") == 0)
rep(f"[8] tally: win={len(win)} loss={len(loss)} indef={len(indef)}"
    f" win_rows={win} indef_rows={indef}")
claims = {
    "win=9 loss=45 indef=1": (len(win), len(loss), len(indef)) == (9, 45, 1),
    "win_rows list": win == [1672, 1692, 1693, 1694, 1696, 1703, 1704, 1709, 1722],
    "indef_rows=[1690]": indef == [1690],
    "two_impl 54/54": len([r for r in rows if verdicts[r]["verdict"] != 0]) - len(tbad) == 54,
    "measured=55 pending=0": len(verdicts) == 55,
}
for k, ok in claims.items():
    rep(f"    claim '{k}': {'PASS' if ok else 'FAIL'}")
all_ok = (man_ok == len(fetched) and man_missing == 0 and diff == 0 and missing == 0
          and not bad and not tbad and not cbad and k18_ok and k18_third_ok
          and all(claims.values()))
rep(f"[9] OVERALL: {'ALL PASS' if all_ok else 'FAILURES PRESENT'}"
    f" (verdicts NOT consumed; rows remain adoption-pending scratch;"
    f" the INDET row r1690 remains covered separately by the 211th"
    f" indef-100m battery kit)")

open(f"{OUT}/reparse-report-213kit.txt", "w").write("\n".join(report) + "\n")
print("wrote", f"{OUT}/reparse-report-213kit.txt")
sys.exit(0 if all_ok else 1)
