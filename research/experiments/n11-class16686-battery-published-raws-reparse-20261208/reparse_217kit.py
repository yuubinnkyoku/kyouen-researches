#!/usr/bin/env python3
"""Independent re-parse verification of the 217th host kit (class-16686
segment 1946-2000) from its published raw transcripts.

Written from scratch for this verification (2026-12-08 session); does
NOT import or re-run the kit's own assemble/verify scripts. Re-derives
every per-row verdict from raw-gate-passes (4-pass node-exactness,
wall_s excluded), raw-third (A/B node-identity at the resolving cap,
single-side INDET records allowed at lower caps), and cross-checks
against the published results CSV and verify report. Also re-checks
the MANIFEST sha256 pins of every fetched file and the k18 calibration
records.

Verdicts are NOT consumed; all rows remain adoption-pending scratch.
"""
import hashlib, sys, os

SRC = "src"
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
manifest = {}
for line in open(f"{SRC}/MANIFEST-sha256"):
    line = line.strip()
    if not line: continue
    h, p = line.split(None, 1)
    manifest[p] = h

fetched = {
    "README.md": f"{SRC}/README.md",
    "queue.txt": f"{SRC}/queue.txt",
    "output/lane16686.log": f"{SRC}/output/lane16686.log",
    "output/raw-gate-passes.txt.part1of2": f"{SRC}/output/raw-gate-passes.txt.part1of2",
    "output/raw-gate-passes.txt.part2of2": f"{SRC}/output/raw-gate-passes.txt.part2of2",
    "output/raw-k18cal.txt": f"{SRC}/output/raw-k18cal.txt",
    "output/raw-third.txt": f"{SRC}/output/raw-third.txt",
    "output/results-gate-16686.csv": f"{SRC}/output/results-gate-16686.csv",
    "output/verify-report-16686.txt": f"{SRC}/output/verify-report-16686.txt",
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
rep(f"[1] MANIFEST pins: {man_ok}/{len(fetched)} fetched files match sha256-exact"
    f" (missing pins: {man_missing})")

# ---------- 2. queue ----------
rows = [int(l) for l in open(f"{SRC}/queue.txt") if l.strip()]
assert rows == list(range(1946, 2001)), "queue rows not 1946..2000"
rep(f"[2] queue rows: {len(rows)} rows, contiguous 1946..2000 OK")

# ---------- 3. raw gate passes ----------
raw = (open(f"{SRC}/output/raw-gate-passes.txt.part1of2").read()
       + open(f"{SRC}/output/raw-gate-passes.txt.part2of2").read())
gate = {}   # row -> {cap -> {pp -> fields}}; fields[7] is wall_s
for line in raw.splitlines():
    line = line.strip()
    if not line or ",# " in line or line.startswith("#"):
        continue
    f = line.split(",")
    if len(f) >= 4 and f[0].startswith("r") and f[3] == "replay":
        row = int(f[0][1:]); cap = int(f[1]); pp = f[2]
        # fields: id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        gate.setdefault(row, {}).setdefault(cap, {})[pp] = f[4:]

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
        res = int(passes["pp1"][5])
        if res != 0:
            resolved_caps.append((cap, passes["pp1"]))
    if len(resolved_caps) != 1:
        bad.append((r, f"expected exactly one resolving cap, got {len(resolved_caps)}"))
        continue
    cap, ref = resolved_caps[0]
    # lower-cap pass sets must be INDET (result=0) with nodes==budget
    for lcap, passes in caps.items():
        if lcap < cap and int(passes["pp1"][5]) != 0:
            bad.append((r, f"lower cap {lcap} not INDET"))
    verdicts[r] = dict(cap=cap, verdict=int(ref[5]), nodes=int(ref[6]),
                       legal=int(ref[2]), key=f"{ref[8]}:{ref[9]}")
rep(f"[3] gate re-parse: {len(verdicts)}/{len(rows)} rows resolved with 4/4"
    f" node-exact passes (wall_s excluded); BAD={len(bad)}")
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
rep(f"[4] k18cal: gate 2 passes {'OK' if k18_ok else 'FAIL'}"
    f" [expect 88,0,15000000,2,2794769 x2 node-exact], third prefix "
    f"{'OK' if k18_third_ok else 'FAIL'} [expect third,k18cal,5,88,88,2,3206199,1825665]")

# ---------- 4. raw third ----------
third = {}   # (row, cap) -> {side: fields}
for line in open(f"{SRC}/output/raw-third.txt"):
    line = line.strip()
    if not line: continue
    f = line.split(",")
    if f[0].startswith("r") and f[3] == "third":
        r = int(f[0][1:]); cap = int(f[1]); side = f[2]
        third.setdefault((r, cap), {})[side] = f[4:]

def tnodekey(fields):
    # fields after side: ROW,stones,legal,legal2,result,nodes,sub,wall_s,lo,hi,clean,...
    return fields[:7] + fields[8:]

tbad = []
for r in rows:
    v = verdicts.get(r)
    if not v: continue
    ents = {cap: ent for (rr, cap), ent in third.items() if rr == r}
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
    # lower-cap third records must be single-side INDET (result=0)
    for lcap, ent in ents.items():
        if lcap < pcap:
            if sorted(ent) != ["A"] or int(ent["A"][4]) != 0:
                tbad.append((r, f"lower-cap third at {lcap} not single-A INDET"))
    if pcap < v["cap"]:
        tbad.append((r, "third pair cap below gate resolving cap"))
    v["third_verdict"] = int(a[4]); v["third_nodes"] = int(a[5]); v["third_cap"] = pcap
rep(f"[5] third re-parse: {len(rows)-len(tbad)}/{len(rows)} rows A/B node-identical"
    f" at the resolving cap, result agrees with gate; BAD={len(tbad)}")
for r, why in tbad: rep(f"    BAD r{r}: {why}")

# ---------- 5. cross-check vs published results CSV ----------
csv = {}
for i, line in enumerate(open(f"{SRC}/output/results-gate-16686.csv")):
    f = line.strip().split(",")
    if i == 0 or not f[0]: continue
    csv[int(f[0])] = f
cbad = []
for r in rows:
    c = csv.get(r); v = verdicts.get(r)
    if not c or not v:
        cbad.append((r, "missing in csv or raw")); continue
    # row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair
    checks = [
        (c[1] == v["key"], f"key {c[1]} != {v['key']}"),
        (int(c[2]) == v["legal"], "legal mismatch"),
        (int(c[3]) == v["cap"], f"cap {c[3]} != {v['cap']}"),
        (int(c[4]) == v["verdict"], f"verdict {c[4]} != {v['verdict']}"),
        (int(c[5]) == v["nodes"], f"nodes {c[5]} != {v['nodes']}"),
        (int(c[6]) == v["third_verdict"], "third_verdict mismatch"),
        (int(c[7]) == v["third_nodes"], f"third_nodes {c[7]} != {v['third_nodes']}"),
        (int(c[8]) == v["third_cap"], f"third_cap {c[8]} != {v['third_cap']}"),
        (c[9] == "identical", f"third_pair {c[9]} != identical"),
    ]
    for ok, why in checks:
        if not ok: cbad.append((r, why))
rep(f"[6] results CSV cross-check: {len(rows)-len(cbad)}/{len(rows)} rows agree"
    f" with independent re-derivation; BAD={len(cbad)}")
for r, why in cbad: rep(f"    BAD r{r}: {why}")

# ---------- 6. tally vs verify report ----------
win = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") == 1)
loss = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") == 2)
indef = sorted(r for r in rows if verdicts.get(r, {}).get("verdict") not in (1, 2))
rep(f"[7] tally: win={len(win)} loss={len(loss)} indef={len(indef)}"
    f" win_rows={win}")
claims = {
    "win=4 loss=51 indef=0": f"win={len(win)} loss={len(loss)} indef={len(indef)}" == "win=4 loss=51 indef=0",
    "win_rows=[1948, 1949, 1982, 1998]": win == [1948, 1949, 1982, 1998],
    "indef_rows=[]": indef == [],
    "two_impl 55/55": (len(rows) - len(tbad)) == 55,
    "measured=55 pending=0": len(verdicts) == 55,
}
for k, ok in claims.items():
    rep(f"    claim '{k}': {'PASS' if ok else 'FAIL'}")
all_ok = (man_ok == len(fetched) and man_missing == 0 and not bad and not tbad
          and not cbad and k18_ok and k18_third_ok and all(claims.values()))
rep(f"[8] OVERALL: {'ALL PASS' if all_ok else 'FAILURES PRESENT'}"
    f" (verdicts NOT consumed; rows remain adoption-pending scratch)")

open(f"{OUT}/reparse-report-217kit.txt", "w").write("\n".join(report) + "\n")
print("wrote", f"{OUT}/reparse-report-217kit.txt")
sys.exit(0 if all_ok else 1)
