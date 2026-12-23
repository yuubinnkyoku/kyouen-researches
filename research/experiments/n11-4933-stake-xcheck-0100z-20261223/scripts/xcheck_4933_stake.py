#!/usr/bin/env python3
"""xcheck_4933_stake.py -- independent xcheck of the published n11-4933 battery
stake kit (2350z session, u62 band rank 141). Fresh-host re-verification from
published sources only. Read-only: no verdict consumed. 11x11 UNKNOWN."""
import hashlib, re, sys
from pathlib import Path

W = Path("/home/user/work")
KIT = W / "kit4933"
CSV = W / "u62" / "u62-crlf.csv"   # CRLF-restored, git-blob 121584c039ce... verified

PASS, FAIL = [], []
def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    return ok

def sha256(b): return hashlib.sha256(b).hexdigest()
def gitblob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()

# ---------- X0: u62 children CSV identity ----------
csv_bytes = CSV.read_bytes()
chk("X0_u62_csv_gitblob", gitblob(csv_bytes) == "121584c039ce3b9c59ef7c7f2942ebcf45587347",
    "git blob 121584c039ce... (published bandscan u62 children CSV, 663,972 B)")

# ---------- X1: keys extraction byte-exact ----------
rows = []
lines = csv_bytes.decode("utf-8").split("\r\n")
hdr = lines[0].split(",")
assert hdr[:7] == ["priority","s5_index","key","legal","serves_count","serves_classes","serves_unknown_counts"], hdr[:7]
for ln in lines[1:]:
    if not ln: continue
    f = ln.split(",")
    rows.append({"s5_index": f[1], "key": f[2], "legal": int(f[3]),
                 "serves": f[5].split(" "), "winchild": f[7]})

def extract(token):
    sel = [r for r in rows if token in r["serves"]]
    out = "\r\n".join(f"{r['s5_index']} {r['key']} {r['legal']}" for r in sel) + "\r\n"
    return sel, out.encode()

for token, fname in (("4933", "input/keys-4933.txt"), ("3984", "/home/user/work/keys-3984.txt"), ("4508", "/home/user/work/keys-4508.txt")):
    sel, outb = extract(token)
    pub = (KIT / fname).read_bytes() if token == "4933" else Path(fname).read_bytes()
    # published file may be CRLF (repo) ; local fetch copy may be LF-normalized
    pub_lf = pub.replace(b"\r\n", b"\n")
    match_crlf = (pub == outb)
    match_lf = (pub_lf == outb.replace(b"\r\n", b"\n"))
    chk(f"X1_keys_{token}_byte_exact", match_crlf or match_lf,
        f"{len(sel)} rows, crlf={match_crlf} lf={match_lf}")

sel4933, _ = extract("4933")
legals = [r["legal"] for r in sel4933]
keys = [r["key"] for r in sel4933]
kids = [r["s5_index"] for r in sel4933]
chk("X1_keys_count_62", len(sel4933) == 62, f"n={len(sel4933)}")
chk("X1_legal_mean", abs(sum(legals)/len(legals) - 105.7258) < 5e-5,
    f"mean={sum(legals)/len(legals):.4f} min={min(legals)} max={max(legals)}")
chk("X1_legal_minmax", min(legals) == 86 and max(legals) == 113)
chk("X1_0_dup_s5_index", len(set(kids)) == 62)
chk("X1_0_dup_key", len(set(keys)) == 62)
chk("X1_0_winchild_keys", all(r["winchild"] == "0" for r in sel4933))
dual = sorted(r["s5_index"] for r in sel4933 if len(r["serves"]) == 2)
chk("X1_dual_service_2_keys", dual == ["143718", "185847"],
    "dual-service kids: 185847 (4933 6126), 143718 (4933 13547)")
d1 = [r for r in sel4933 if r["s5_index"] == "185847"][0]
d2 = [r for r in sel4933 if r["s5_index"] == "143718"][0]
chk("X1_dual_partners", d1["serves"] == ["4933", "6126"] and d2["serves"] == ["4933", "13547"],
    f"185847 serves {d1['serves']}, 143718 serves {d2['serves']}")

# ---------- X2: MANIFEST-sha256 pin audit ----------
man = (KIT / "MANIFEST-sha256").read_text()
pins = {}
for ln in man.splitlines():
    if not ln.strip(): continue
    h, p = ln.split(None, 1)
    pins[p.strip()] = h
chk("X2_manifest_13_lines", len(pins) == 13, f"{len(pins)} lines")
chk("X2_selfline_true_empty", pins.get("MANIFEST-sha256") == sha256(b""),
    "self-line = true empty sha256 e3b0c442...7852b855")
ok_all = True
details = []
for p, h in sorted(pins.items()):
    if p == "MANIFEST-sha256": continue
    b = (KIT / p).read_bytes()
    got = sha256(b)
    got_crlf = sha256(b.replace(b"\n", b"\r\n")) if b"\r\n" not in b else got
    ok = got == h
    if not ok and got_crlf == h:
        ok = True
    ok_all &= ok
    details.append(f"{p}:{'OK' if ok else 'MISMATCH'}")
chk("X2_manifest_pins_12_12", ok_all, " ".join(details))

# ---------- X3: sed equivalence vs published 4508 kit ----------
sed_map = {"audit_4508.py": "scripts/audit_4933.py",
           "build_verdict_4508.py": "scripts/build_verdict_4933.py",
           "k18cal_4508.sh": "scripts/k18cal_4933.sh",
           "measure_one_4508.sh": "scripts/measure_one_4933.sh",
           "merge_raw_4508.sh": "scripts/merge_raw_4933.sh",
           "parallel_slice_4508.sh": "scripts/parallel_slice_4933.sh"}
ok_all = True; det = []
for s4508, s4933 in sed_map.items():
    b4508 = (W / "kit4508scripts" / s4508).read_bytes()
    target_sha = pins[s4933]
    # try LF and CRLF variants of the 4508 source
    variants = [b4508, b4508.replace(b"\n", b"\r\n") if b"\r\n" not in b4508 else b4508]
    ok = False
    for v in variants:
        if b"4508" not in v: continue
        sedded = v.replace(b"4508", b"4933")
        if sha256(sedded) == target_sha:
            ok = True; break
    # inverse roundtrip: 4933 -> 4508 on the published 4933 bytes
    b4933 = (KIT / s4933).read_bytes()
    inv = None
    for v in [b4933, b4933.replace(b"\n", b"\r\n") if b"\r\n" not in b4933 else b4933]:
        if sha256(v.replace(b"4933", b"4508")) == sha256(b4508) or v.replace(b"4933", b"4508") == b4508:
            inv = True; break
    ok_all &= ok
    det.append(f"{s4933.split('/')[-1]}:sed={'OK' if ok else 'FAIL'},inv={'OK' if inv else 'FAIL'}")
chk("X3_sed_equivalence_6_6", ok_all, " ".join(det))

# non-sed token scan: 4933 scripts must not contain 4508 and vice versa
ns = []
for s4508, s4933 in sed_map.items():
    b4933 = (KIT / s4933).read_bytes()
    if b"4508" in b4933: ns.append(s4933)
chk("X3_0_residual_4508_tokens", len(ns) == 0, "no 4508 tokens left in staged scripts")

# ---------- X4: engine pins ----------
chk("X4_jsreplay_pin", sha256((KIT / "scripts/jsreplay.js").read_bytes()) ==
    "845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df")
chk("X4_third_impl_pin", sha256((KIT / "scripts/third_impl.js").read_bytes()) ==
    "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998")
chk("X4_k18csv_pin", sha256((KIT / "input/k18.csv").read_bytes()) ==
    "ece228430fce678e0e33cfd90fc827026ac6b64cb9b3ea85a506b76b5c8c8cac")

# ---------- X5: k18cal START raws pins ----------
g = (KIT / "output/raw/raw-k18cal-gate.txt").read_text()
replays = [ln for ln in g.splitlines() if ",replay," in ln]
chk("X5_gate_2_replay_rows", len(replays) == 2, f"{len(replays)} rows")
ok = all(r.split(",")[3:11] == "replay,0,5,88,0,15000000,2,2794769".split(",") for r in replays)
chk("X5_gate_node_exact_2794769", ok, "pp1/pp2 both node-exact 2,794,769 @15M result=2")
t = (KIT / "output/raw/raw-k18cal-third.txt").read_text().strip()
tf = t.split(",")
chk("X5_third_row", tf[3] == "third" and tf[9] == "3206199" and tf[10] == "1825665",
    "third nodes 3,206,199 ttHits 1,825,665")
chk("X5_third_pins", "ttOverwrites=66792" in t and "clean" in t and "quads=95670" in t and "memoPower=22" in t,
    "ttOv=66,792 clean quads=95,670 memoPower=22")

# ---------- X6: ck2 raws for key 185847 (1/62 done) ----------
g1 = (KIT / "output/raw/gate-185847.txt").read_text()
r1 = [ln for ln in g1.splitlines() if ",replay," in ln]
tags = [ln.split(",")[2] for ln in r1]
res = [ln.split(",")[9] for ln in r1]
nodes = [ln.split(",")[10] for ln in r1]
chk("X6_gate185847_4rows", len(r1) == 4 and tags == ["pp1","pp2","pp3","pp4"], f"tags={tags}")
chk("X6_gate185847_all_res2_15M", set(res) == {"2"} and all(ln.split(",")[1] == "15000000" for ln in r1),
    "4/4 LOSS(2) @15M")
chk("X6_gate185847_node_exact", len(set(nodes)) == 1, f"nodes={nodes[0]}")
t1 = (KIT / "output/raw/third-185847.txt").read_text().strip().splitlines()
chk("X6_third185847_AB_pair", len(t1) == 2 and t1[0].split(",")[2] == "A" and t1[1].split(",")[2] == "B",
    f"{len(t1)} rows")
fa = t1[0].split(","); fb = t1[1].split(",")
# pair-identical on all decisive fields; passtag (idx 2) and wall_s (idx 11) excluded per convention
fa_d = [x for i, x in enumerate(fa) if i not in (2, 11)]
fb_d = [x for i, x in enumerate(fb) if i not in (2, 11)]
chk("X6_third185847_pair_identical", fa_d == fb_d, "A/B pair-identical (wall_s-only diff)")
chk("X6_third185847_res2_cap15", fa[8] == "2" and fa[1] == "15000000", f"result={fa[8]} cap={fa[1]}")
lgl = (KIT / "output/raw/legal-185847.txt").read_text()
m = re.search(r"third,[^,]*,[^,]*,[^,]*,(\d+),", lgl)
chk("X6_legal185847_102", m and m.group(1) == "102", "legal derived 102 == expected 102")
dn = (KIT / "output/raw/done-185847.txt").read_text()
chk("X6_done_marker", "KEY_DONE 185847" in dn and "capres=15000000" in dn and "res15=2" in dn)
# key 185847 in keys file must have legal 102 and match CSV row
krow = [r for r in sel4933 if r["s5_index"] == "185847"][0]
chk("X6_key185847_matches_keys_file", krow["legal"] == 102 and krow["key"] == "1153493259243225088:128",
    f"key={krow['key']}")

print()
print(f"XCHECK-4933-STAKE: {len(PASS)} PASS {len(FAIL)} FAIL")
if FAIL:
    print("FAILED: " + ", ".join(FAIL))
    sys.exit(1)
print("ALL PASS")
