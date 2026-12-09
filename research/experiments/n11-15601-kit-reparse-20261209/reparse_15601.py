#!/usr/bin/env python3
"""reparse_15601.py -- second-session independent re-parse of the 15601
closeout preverify kit (main commit fa105feb, pushed 2026-12-09T08:51:57Z
by the owner session). LANE15601_DONE 08:47:16Z, 56/56 rows r2780-r2835.

This script does NOT reuse preverify_15601.py's logic for its own checks:
P3/P4/P5 are a fresh implementation over the same primary sources. The
pinned preverify is additionally re-executed twice as a subprocess (P2).

Sections (exit 0 iff REPARSE_BAD == 0):
  P1  transport: 9 staged kit files byte-exact vs main (git blob SHA1)
  P2  pinned preverify rerun x2: byte-identical to each other AND to the
      published outputs; regenerated snapshot.txt / hashes-manifest.txt
      byte-identical to the published ones (lane output dir unchanged
      since closeout)
  P3  independent in-lane re-derivation: worklist pin, 56 gate rows
      (53 resolved 4/4 node-exact + 3 INDET 4/4 runlimit at 15M/30M),
      56 third rows (53 resolved A/B pair-identical + 3 INDET A-runlimit),
      two-impl 53/53 agreement 0 conflicts, distributions 19W/34L/3I both,
      single LANE15601_DONE line
  P4  external closure of the 3 full-INDET rows re-derived from the mount
      battery raws (_n11-r2795/r2802/r2809-indef100m-battery-*): gate 4/4
      node-exact @100M + third A/B node-identical + two-impl agreement,
      cross-checked against the published kit claims (53ea773e / 2868abed
      / f4917a65, each already second-session re-parsed: dcd8a30f /
      57d583e3 / c59e81e6)
  P5  lane log START lines vs pinned worklist (independent regex)

Deterministic output (no timestamps). 11x11 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit")
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-219th-class15601-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

# git blob SHA1 of each kit file on main (GitHub API, this session)
MAIN_BLOBS = {
    "README.md": "650c030e69234a5f2e5f5e8b0456f19093fb433a",
    "MANIFEST-sha256": "8808c3d94318245c1cbe280bcaf6fe7ab46bba3e",
    "preverify_15601.py": "6d651031284231e3aa794358479eae6649028479",
    "session-log.md": "c5f5369d3fc44bd919cce45ba7a61be4a4054b6d",
    "output/preverify-output.txt": "4adb8da27c66ac93589850d620e756c1e8484e51",
    "output/preverify-output-run2.txt": "4adb8da27c66ac93589850d620e756c1e8484e51",
    "output/snapshot.txt": "2f4900761920699e3d0d01d1e88850edfd11d9c6",
    "output/hashes-manifest.txt": "4e59753a596b894e33583177d00f0f7dfa34fb3c",
}

# published external-closure claims for the 3 full-INDET rows
# (row: (battery_dir, gate_result, gate_nodes, third_result, third_nodes, kit_ref))
EXT = {
    2795: ("_n11-r2795-indef100m-battery-20261208", "1", "52449892", "1", "62742681", "53ea773e (re-parse dcd8a30f)"),
    2802: ("_n11-r2802-indef100m-battery-20261208", "1", "48747560", "1", "58565986", "2868abed (re-parse 57d583e3)"),
    2809: ("_n11-r2809-indef100m-battery-20261209", "2", "34554078", "2", "41673622", "f4917a65 (third-party c59e81e6)"),
}

BAD = 0
N_OK = 0

def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} PASS: {msg}")

def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")

def rb(p):
    with open(p, "rb") as f:
        return f.read()

def rd(p):
    return rb(p).decode("utf-8", errors="replace")

def sha256(p):
    return hashlib.sha256(rb(p)).hexdigest()

def gitblob(p):
    b = rb(p)
    return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()

def replay_fields(path):
    """independent replay-line parser: returns list of field lists"""
    out = []
    for ln in rd(path).splitlines():
        if ln.startswith("replay,"):
            out.append(ln.split(","))
    return out

# ---------------- P1 transport ----------------
p1bad = []
for rel, want in sorted(MAIN_BLOBS.items()):
    fp = os.path.join(KIT, rel)
    if not os.path.exists(fp):
        p1bad.append(f"missing {rel}")
    elif gitblob(fp) != want:
        p1bad.append(f"blob mismatch {rel}")
if p1bad:
    fail("P1", str(p1bad))
else:
    ok("P1", f"{len(MAIN_BLOBS)} staged kit files byte-exact vs main (git blob SHA1, 2nd transport)")

# ---------------- P2 pinned preverify rerun x2 ----------------
r1 = subprocess.run([sys.executable, os.path.join(KIT, "preverify_15601.py")], capture_output=True, text=True)
r2 = subprocess.run([sys.executable, os.path.join(KIT, "preverify_15601.py")], capture_output=True, text=True)
pub = rd(os.path.join(KIT, "published", "preverify-output.txt"))
p2bad = []
if r1.returncode != 0 or r2.returncode != 0:
    p2bad.append(f"rc {r1.returncode}/{r2.returncode}")
if not (r1.stdout == r2.stdout == pub):
    p2bad.append("outputs not byte-identical to each other/published")
for art in ("snapshot.txt", "hashes-manifest.txt"):
    if rb(os.path.join(KIT, "output", art)) != rb(os.path.join(KIT, "published", art)):
        p2bad.append(f"regenerated {art} differs from published (lane dir changed since closeout?)")
if p2bad:
    fail("P2", str(p2bad))
else:
    ok("P2", "pinned preverify rerun x2: exit 0, byte-identical to published output; regenerated snapshot.txt/hashes-manifest.txt byte-identical to published (lane output dir unchanged since closeout)")

# ---------------- P3 independent in-lane re-derivation ----------------
p3 = []
if sha256(WORKLIST) != WL_SHA:
    p3.append("worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
cls = sorted(int(r) for r, f in WL.items() if f[5] == "15601")
if len(cls) != 56 or cls != list(range(2780, 2836)):
    p3.append(f"class rows {len(cls)} {cls[:3]}..{cls[-3:] if cls else []}")
else:
    ok("P3", "pinned worklist sha OK; class-15601 rows = 56 (r2780-r2835)")

gate = {}
third = {}
for r in cls:
    d = rd(os.path.join(LANE, f"r{r}.done")).split()
    gate[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")
    t = rd(os.path.join(LANE, f"r{r}.third.done")).split()
    third[r] = (t[0], t[1], t[2], t[3] if len(t) > 3 else "")

g_res = [r for r in cls if gate[r][0] != "0"]
g_ind = [r for r in cls if gate[r][0] == "0"]
t_res = [r for r in cls if third[r][0] != "0"]
t_ind = [r for r in cls if third[r][0] == "0"]
if sorted(g_ind) != [2795, 2802, 2809] or sorted(t_ind) != [2795, 2802, 2809]:
    p3.append(f"INDET sets gate {sorted(g_ind)} third {sorted(t_ind)}")

# gate resolved rows: 4/4 node-exact at done cap
gbad = []
for r in g_res:
    v, nodes, cap, _ = gate[r]
    wl = WL[str(r)]
    seen = set()
    for pp in (1, 2, 3, 4):
        fl = replay_fields(os.path.join(LANE, f"r{r}.{cap}.pp{pp}.out"))
        if len(fl) != 1:
            gbad.append(f"r{r} pp{pp}: {len(fl)} replay lines")
            continue
        f = fl[0]
        seen.add(f[7])
        if f[6] != v or f[7] != nodes or f[5] != cap:
            gbad.append(f"r{r} pp{pp}: {f[6]}/{f[7]}/{f[5]} != {v}/{nodes}/{cap}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            gbad.append(f"r{r} pp{pp}: facts vs worklist")
    if seen != {nodes}:
        gbad.append(f"r{r}: node set {seen}")
if gbad:
    p3.append(f"gate resolved problems {gbad[:5]}")
else:
    ok("P3", f"{len(g_res)} resolved gate rows: 4/4 pp node-exact at done cap, key/legal == worklist (independent re-derivation)")

# gate INDET rows: 4/4 runlimit at 15M and 30M, marker indef
for r in g_ind:
    v, nodes, cap, marker = gate[r]
    wl = WL[str(r)]
    ibad = []
    if marker != "indef" or nodes != cap:
        ibad.append(f"done {v},{nodes},{cap},{marker}")
    for c in ("15000000", cap):
        for pp in (1, 2, 3, 4):
            fl = replay_fields(os.path.join(LANE, f"r{r}.{c}.pp{pp}.out"))
            if len(fl) != 1:
                ibad.append(f"{c} pp{pp}: {len(fl)} lines")
                continue
            f = fl[0]
            if f[6] != "0" or f[7] != c or f[5] != c:
                ibad.append(f"{c} pp{pp}: {f[6]}/{f[7]}/{f[5]}")
            if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                ibad.append(f"{c} pp{pp}: facts")
    if ibad:
        p3.append(f"r{r} INDET gate {ibad[:4]}")
if not any(str(r) in " ".join(p3) for r in g_ind):
    ok("P3", f"{len(g_ind)} INDET gate rows (r2795/r2802/r2809): 4/4 runlimit node-exact at 15M AND 30M, marker indef, facts == worklist")

# third resolved rows: A/B pair identity, clean, nodes<cap, marker
tbad = []
for r in t_res:
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    a = rd(os.path.join(LANE, f"r{r}.third.A.{tcap}")).strip().split(",")
    b = rd(os.path.join(LANE, f"r{r}.third.B.{tcap}")).strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    if na != nb:
        tbad.append(f"r{r}: pair mismatch")
    if a[5] != tv or a[6] != tnodes or a[11] != "clean":
        tbad.append(f"r{r}: {a[5]}/{a[6]}/{a[11]} vs {tv}/{tnodes}")
    if int(tnodes) >= int(tcap):
        tbad.append(f"r{r}: nodes >= cap")
    if marker != "pair-identical":
        tbad.append(f"r{r}: marker {marker}")
    if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4] or a[4] != wl[4]:
        tbad.append(f"r{r}: facts vs worklist")
if tbad:
    p3.append(f"third resolved problems {tbad[:5]}")
else:
    ok("P3", f"{len(t_res)} resolved third rows: A/B node-identical (fields 1-8,10-), clean, nodes < cap, marker pair-identical, facts == worklist")

# third INDET rows: A-side runlimit at every A cap
for r in t_ind:
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    ibad = []
    if marker != "indef" or tnodes != str(int(tcap) + 1):
        ibad.append(f"third.done {tv},{tnodes},{tcap},{marker}")
    acaps = sorted(int(e.split(".")[-1]) for e in os.listdir(LANE) if e.startswith(f"r{r}.third.A."))
    for c in acaps:
        f = rd(os.path.join(LANE, f"r{r}.third.A.{c}")).strip().split(",")
        if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
            ibad.append(f"A.{c}: {f[5]}/{f[6]}/{f[11]}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            ibad.append(f"A.{c}: facts")
    if ibad:
        p3.append(f"r{r} INDET third {ibad[:4]}")
if not any(f"r{r} INDET third" in " ".join(p3) for r in t_ind):
    ok("P3", f"{len(t_ind)} INDET third rows: A-side runlimit:cap at every A cap, third.done indef (in-lane INDEF at protocol 30M cap)")

# two-impl agreement
conf = [r for r in t_res if gate[r][0] != third[r][0]]
if conf:
    p3.append(f"TWO-IMPL CONFLICTS {conf}")
else:
    ok("P3", f"two-impl agreement {len(t_res)}/{len(t_res)} resolved-third rows, 0 conflicts")

# distributions
from collections import Counter
gd = Counter(gate[r][0] for r in cls)
td = Counter(third[r][0] for r in cls)
if gd["1"] != 19 or gd["2"] != 34 or gd["0"] != 3:
    p3.append(f"gate dist {dict(gd)}")
if td["1"] != 19 or td["2"] != 34 or td["0"] != 3:
    p3.append(f"third dist {dict(td)}")
if not any("dist" in x for x in p3):
    ok("P3", "distributions: gate 19W/34L/3I, third 19W/34L/3I (56 rows each)")

# DONE line
log = rd(os.path.join(LANE, "lane15601.log"))
if log.count("LANE15601_DONE") == 1 and "08:47:16 LANE15601_DONE" in log:
    ok("P3", "single LANE15601_DONE line at 08:47:16 (queue complete 56/56)")
else:
    p3.append("LANE15601_DONE line problem")

if p3:
    for x in p3:
        fail("P3", x)
else:
    print("P3 NOTE: all in-lane checks passed with the fresh implementation")

# ---------------- P4 external closure re-derivation ----------------
p4 = []
for r, (bdir, gv, gn, tv, tn, ref) in EXT.items():
    bo = os.path.join(KJ, bdir, "output")
    # battery gate .done: "pass,?,cap,result,nodes"
    d = rd(os.path.join(bo, f"r{r}.done")).strip().split(",")
    if len(d) != 5 or d[3] != gv or d[4] != gn or d[2] != "100000000":
        p4.append(f"r{r}: battery gate done {d}")
        continue
    seen = set()
    for pp in (1, 2, 3, 4):
        fl = replay_fields(os.path.join(bo, f"r{r}.100000000.pp{pp}.out"))
        if len(fl) != 1:
            p4.append(f"r{r} pp{pp}: {len(fl)} lines")
            continue
        f = fl[0]
        seen.add(f[7])
        if f[6] != gv or f[7] != gn or f[5] != "100000000":
            p4.append(f"r{r} pp{pp}: {f[6]}/{f[7]}/{f[5]}")
    if seen != {gn}:
        p4.append(f"r{r}: gate node set {seen}")
    # third pair
    tdd = rd(os.path.join(bo, f"r{r}.third.done")).split()
    if tdd[0] != tv or tdd[1] != tn or tdd[3] != "pair-identical":
        p4.append(f"r{r}: third.done {tdd}")
    a = rd(os.path.join(bo, f"r{r}.third.A.100000000")).strip().split(",")
    b = rd(os.path.join(bo, f"r{r}.third.B.100000000")).strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    if na != nb or a[5] != tv or a[6] != tn or a[11] != "clean":
        p4.append(f"r{r}: third pair {a[5]}/{a[6]}/{a[11]} identical={na == nb}")
    if gv != tv:
        p4.append(f"r{r}: TWO-IMPL CONFLICT battery gate {gv} vs third {tv}")
if p4:
    for x in p4:
        fail("P4", x)
else:
    ok("P4", "3 full-INDET rows closed externally, re-derived from mount battery raws: r2795 WIN(1) gate@52,449,892 third@62,742,681; r2802 WIN(1) gate@48,747,560 third@58,565,986; r2809 LOSS(2) gate@34,554,078 third@41,673,622; all 4/4 node-exact @100M + A/B pair-identical + two-impl agreement; matches published kits 53ea773e/2868abed/f4917a65 (each already second-session re-parsed)")

# ---------------- P5 lane log START lines ----------------
nstart = 0
lbad = []
for m in re.finditer(r"START r(\d+) key=(\d+):(\d+) legal=(\d+)", log):
    row, lo, hi, legal = m.groups()
    if row in WL:
        nstart += 1
        f = WL[row]
        if f[2] != lo or f[3] != hi or f[4] != legal:
            lbad.append(f"r{row}")
if lbad:
    fail("P5", f"START vs worklist mismatches {lbad[:5]}")
else:
    ok("P5", f"lane log: {nstart} START lines for worklist rows, all key/legal agree (independent regex)")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
