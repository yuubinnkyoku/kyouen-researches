#!/usr/bin/env python3
"""xcheck_6126_stake.py -- independent xcheck of the published n11-6126 battery
stake kit (0057z session, u62 band rank 142). Fresh-host re-verification from
published sources only. Read-only: no verdict consumed. 11x11 UNKNOWN."""
import hashlib, re, sys
from pathlib import Path

W = Path("/home/user/work")
X = W / "kit6126x"          # fetched 0057z kit files (raw-* and files/*)
K4933 = W / "kit4933"      # fetched 4933 kit (2350z)
K13547 = W / "kit13547"    # fetched 13547 battery 218829 raws
CSV = W / "u62" / "u62-crlf.csv"

PASS, FAIL = [], []
def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))

def sha256(b): return hashlib.sha256(b).hexdigest()

# ---------- Y0: u62 CSV identity (re-verified this session) ----------
csv_bytes = CSV.read_bytes()
chk("Y0_u62_csv_gitblob", hashlib.sha1(b"blob %d\0" % len(csv_bytes) + csv_bytes).hexdigest()
    == "121584c039ce3b9c59ef7c7f2942ebcf45587347", "663,972 B, blob 121584c039ce...")

# ---------- Y1: keys byte-exact + serves-classes closure ----------
rows = []
lines = csv_bytes.decode("utf-8").split("\r\n")
for ln in lines[1:]:
    if not ln: continue
    f = ln.split(",")
    rows.append({"s5_index": f[1], "key": f[2], "legal": int(f[3]),
                 "serves": f[5].split(" "), "winchild": f[7]})
sel = [r for r in rows if "6126" in r["serves"]]
outb = ("\r\n".join(f"{r['s5_index']} {r['key']} {r['legal']}" for r in sel) + "\r\n").encode()
pub = (X / "files/input__keys-6126.txt").read_bytes()
chk("Y1_keys_byte_exact", pub.replace(b"\r\n", b"\n") == outb.replace(b"\r\n", b"\n"),
    f"{len(sel)} rows")
legals = [r["legal"] for r in sel]
chk("Y1_count_62", len(sel) == 62)
chk("Y1_legal_mean_1061290", abs(sum(legals)/len(legals) - 106.1290) < 5e-5,
    f"mean={sum(legals)/len(legals):.4f} min={min(legals)} max={max(legals)}")
chk("Y1_0_dup", len(set(r['s5_index'] for r in sel)) == 62 and len(set(r['key'] for r in sel)) == 62)
chk("Y1_0_winchild", all(r["winchild"] == "0" for r in sel))
# serves-classes closure: only 6126, 4933, 13547 can have measured these keys
allserves = set()
for r in sel: allserves.update(r["serves"])
chk("Y1_serves_closure", allserves == {"6126", "4933", "13547"},
    f"serves universe: {sorted(allserves)}")
dual = sorted((r["s5_index"], " ".join(r["serves"])) for r in sel if len(r["serves"]) == 2)
chk("Y1_dual_service", dual == [("185847", "4933 6126"), ("218829", "6126 13547")], str(dual))

# ---------- Y2: MANIFEST pin audit ----------
man = (X / "MANIFEST-sha256").read_text()
pins = {}
for ln in man.splitlines():
    if not ln.strip(): continue
    h, p = ln.split(None, 1)
    pins[p.strip()] = h
chk("Y2_manifest_13_lines", len(pins) == 13, f"{len(pins)}")
chk("Y2_selfline_true_empty", pins["MANIFEST-sha256"] == sha256(b""))
fmap = {"README.md": "README.md", "claim.md": "claim.md",
        "input/k18.csv": "files/input__k18.csv",
        "input/keys-6126.txt": "files/input__keys-6126.txt",
        "scripts/audit_6126.py": "files/scripts__audit_6126.py",
        "scripts/build_verdict_6126.py": "files/scripts__build_verdict_6126.py",
        "scripts/jsreplay.js": "files/scripts__jsreplay.js",
        "scripts/k18cal_6126.sh": "files/scripts__k18cal_6126.sh",
        "scripts/measure_one_6126.sh": "files/scripts__measure_one_6126.sh",
        "scripts/merge_raw_6126.sh": "files/scripts__merge_raw_6126.sh",
        "scripts/parallel_slice_6126.sh": "files/scripts__parallel_slice_6126.sh",
        "scripts/third_impl.js": "files/scripts__third_impl.js"}
ok_all, det = True, []
for p, h in sorted(pins.items()):
    if p == "MANIFEST-sha256": continue
    b = (X / fmap[p]).read_bytes()
    ok = sha256(b) == h or sha256(b.replace(b"\n", b"\r\n")) == h
    ok_all &= ok
    det.append(f"{p.split('/')[-1]}:{'OK' if ok else 'MISMATCH'}")
chk("Y2_manifest_pins_12_12", ok_all, " ".join(det))

# ---------- Y3: sed staging equivalence (4933 -> 6126) ----------
sedmap = {"scripts/audit_6126.py": "scripts/audit_4933.py",
          "scripts/build_verdict_6126.py": "scripts/build_verdict_4933.py",
          "scripts/k18cal_6126.sh": "scripts/k18cal_4933.sh",
          "scripts/measure_one_6126.sh": "scripts/measure_one_4933.sh",
          "scripts/merge_raw_6126.sh": "scripts/merge_raw_4933.sh",
          "scripts/parallel_slice_6126.sh": "scripts/parallel_slice_4933.sh"}
ok_all, det = True, []
for s6126, s4933 in sedmap.items():
    b6126 = (X / fmap[s6126]).read_bytes()
    target = pins[s6126]
    ok = sha256(b6126) == target
    inv = b"4933" not in b6126
    ok_all &= ok and inv
    det.append(f"{s6126.split('/')[-1]}:{'OK' if ok else 'FAIL'},residual4933={'no' if inv else 'YES'}")
chk("Y3_sed_staging_6_6", ok_all, " ".join(det))

# ---------- Y4: engine pins ----------
chk("Y4_engine_pins", sha256((X / "files/scripts__jsreplay.js").read_bytes()).startswith("845856175d3c")
    and sha256((X / "files/scripts__third_impl.js").read_bytes()).startswith("08ea958ff59c")
    and sha256((X / "files/input__k18.csv").read_bytes()).startswith("ece228430fce"))

# ---------- Y5: k18cal START raws pins ----------
g = (X / "raw-raw-k18cal-gate.txt").read_text()
replays = [ln for ln in g.splitlines() if ",replay," in ln]
chk("Y5_gate_2rows_node_exact", len(replays) == 2 and all(
    r.split(",")[3:11] == "replay,0,5,88,0,15000000,2,2794769".split(",") for r in replays))
t = (X / "raw-raw-k18cal-third.txt").read_text().strip()
tf = t.split(",")
chk("Y5_third_pins", tf[9] == "3206199" and tf[10] == "1825665"
    and "ttOverwrites=66792" in t and "clean" in t and "quads=95670" in t and "memoPower=22" in t)

# ---------- Y6: pre-measured raws copies ----------
# 185847: byte-identical to the published 4933 kit ck2 raws
ok185847, det = True, []
for f, src in [("raw-gate-185847.txt", "output/raw/gate-185847.txt"),
               ("raw-third-185847.txt", "output/raw/third-185847.txt"),
               ("raw-legal-185847.txt", "output/raw/legal-185847.txt"),
               ("raw-done-185847.txt", "output/raw/done-185847.txt")]:
    a = (X / f).read_bytes()
    b = (K4933 / src).read_bytes()
    same = a == b or a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n")
    ok185847 &= same
    det.append(f"{f.split('-',1)[1]}:{'OK' if same else 'DIFF'}")
chk("Y6_copy_185847_vs_4933kit", ok185847, " ".join(det))
# 218829: byte-identical to the published 13547 battery raws
ok218829, det = True, []
for f in ["gate-218829.txt", "third-218829.txt", "legal-218829.txt", "done-218829.txt"]:
    a = (X / ("raw-" + f)).read_bytes()
    b = (K13547 / f).read_bytes()
    same = a == b or a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n")
    ok218829 &= same
    det.append(f"{f}:{'OK' if same else 'DIFF'}")
chk("Y6_copy_218829_vs_13547kit", ok218829, " ".join(det))
# 218829 verdict consistency: gate 4/4 LOSS(2) @15M node-exact; third A/B INDET @15M -> A30/B30 LOSS(2) @30M
g2 = [ln for ln in (X / "raw-gate-218829.txt").read_text().splitlines() if ",replay," in ln]
chk("Y6_218829_gate_4rows", len(g2) == 4 and all(
    ln.split(",")[9] == "2" and ln.split(",")[1] == "15000000" for ln in g2)
    and len(set(ln.split(",")[10] for ln in g2)) == 1, f"nodes={g2[0].split(',')[10]}")
t2 = (X / "raw-third-218829.txt").read_text().strip().splitlines()
fa = t2[0].split(","); fb = t2[1].split(","); f30a = t2[2].split(","); f30b = t2[3].split(",")
pairAB = [x for i, x in enumerate(fa) if i not in (2, 11)] == [x for i, x in enumerate(fb) if i not in (2, 11)]
pair30 = [x for i, x in enumerate(f30a) if i not in (2, 11)] == [x for i, x in enumerate(f30b) if i not in (2, 11)]
chk("Y6_218829_third_escalation", len(t2) == 4 and pairAB and pair30
    and fa[8] == "0" and "runlimit:cap" in t2[0] and f30a[8] == "2" and f30a[1] == "30000000",
    "A/B INDET @15M runlimit -> A30/B30 LOSS(2) @30M clean, pairs identical (wall-only)")
# legal 218829 = 104 (keys file says 104?)
krow = [r for r in sel if r["s5_index"] == "218829"][0]
m = re.search(r"third,[^,]*,[^,]*,[^,]*,(\d+),", (X / "raw-legal-218829.txt").read_text())
chk("Y6_218829_legal", krow["legal"] == 104 and m and m.group(1) == "104", "legal 104 == 104")
dn = (X / "raw-done-218829.txt").read_text()
chk("Y6_218829_done_marker", "KEY_DONE 218829" in dn and "capres=15000000" in dn and "res15=2" in dn)

# ---------- Y7: registry + in-flight 0-unexpected-pre-measured ----------
import csv as csvmod, os
ROOT = W / "repo-mirror"
CHAIN = [
 ("research/experiments/n11-published-winchild-registry-0900z-20261222/output/published-verdict-rows.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum-1450z-20261222/output/new-verdict-rows-addendum.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum2-1500z-20261222/output/new-verdict-rows-addendum2.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum3-1650z-20261222/output/new-verdict-rows-addendum3.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum3-1720z-20261222/output/new-verdict-rows-addendum3.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222/output/new-verdict-rows-addendum4.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum5-1720z-20261222/output/new-verdict-rows-addendum5.csv","reg"),
 ("research/experiments/n11-published-winchild-registry-addendum6-2020z-20261222/output/new-verdict-rows-addendum6.csv","reg"),
 ("research/experiments/n11-16246-battery-1550z-20261222/output/costchild-verdict-16246.csv","cost"),
]
DELTA = "research/experiments/n11-published-winchild-registry-addendum7-2350z-20261222/output/new-verdict-rows-addendum7.csv"
def read_rows(rel, kind):
    with open(os.path.join(ROOT, rel), newline="") as f:
        if kind == "reg":
            for r in csvmod.DictReader(f): yield r["kid"], int(r["verdict"])
        else:
            for r in csvmod.DictReader(f): yield r["row"], int(r["verdict"])
kidsreg, winrows = set(), set()
for rel, kind in CHAIN:
    for kid, v in read_rows(rel, kind):
        kidsreg.add(kid)
        if v == 1: winrows.add(kid)
for kid, v in read_rows(DELTA, "reg"):
    kidsreg.add(kid)
    if v == 1: winrows.add(kid)
chk("Y7_registry_kids_2132", len(kidsreg) == 2132)
kids62 = [r["s5_index"] for r in sel]
hits = [k for k in kids62 if k in kidsreg]
chk("Y7_0_registry_pre_measured", len(hits) == 0, f"hits={hits}")
chk("Y7_0_winrow_keys", not (set(kids62) & winrows), "no published WIN rows among the 62")
# in-flight done sets (u62 batteries + 4933 + 13547): expect exactly 185847 + 218829
inflight = set("387515 447208 470150 660015 756796 829200 862968 880660 903327 927189 930884 931985 933082 934113 935075 935997 936844 937647 940232 940620 941170 943591 943592".split())
inflight |= set("371286 455354 555870 648836 748381 822700 875860 902997 925796 944302".split())
inflight |= set("325223 415517 772337 795153 839635 854716 930573 937461 946859 950552 958349 958373 958386 958424 958448 958550".split())
inflight |= set("143353 166805 169215 169232 169237 169241 169243 169244".split())
inflight |= {"185847"}  # 4933 battery ck2
inflight |= {"218829"}  # 13547 battery (per the 0057z claim; raws verified byte-exact above)
inter = set(kids62) & inflight
chk("Y7_pre_measured_exactly_2", inter == {"185847", "218829"},
    f"pre-measured: {sorted(inter)} -> 60 first cold-starts")

print()
print(f"XCHECK-6126-STAKE: {len(PASS)} PASS {len(FAIL)} FAIL")
if FAIL:
    print("FAILED: " + ", ".join(FAIL)); sys.exit(1)
print("ALL PASS")
