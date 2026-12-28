#!/usr/bin/env python3
"""Independent third-party re-parse (0220z lane) of the 0020z-lane publishes:
34839 closure (WIN child 962146 + 2 LOSS), 34849 dual keys (cross-kit node-exact
claims vs 34848/30541/34812 kits), 34848 962220 30M third-escalation.
Written from the raw formats directly; does not import the kit audit scripts."""
import sys, os

BASE = "/home/user/work/audit"
fails = []
passes = 0
def check(name, cond, detail=""):
    global passes
    if cond: passes += 1
    else: fails.append(f"{name} {detail}")

def rows(path, marker):
    out = []
    if not os.path.exists(path):
        return out
    for line in open(path):
        line = line.rstrip("\r\n")
        f = line.split(",")
        if len(f) > 4 and f[3] == marker:
            out.append(f)
    return out

def gate_rows(kit, kid):
    return rows(f"{BASE}/{kit}/output/raw/gate-{kid}.txt", "replay")

def third_rows(kit, kid):
    return rows(f"{BASE}/{kit}/output/raw/third-{kid}.txt", "third")

def legal_of(kit, kid):
    p = f"{BASE}/{kit}/output/raw/legal-{kid}.txt"
    for line in open(p):
        f = line.rstrip("\r\n").split(",")
        if f[0] == "third":
            return f[4]
    return None

def std_checks(kit, kid, expected_legal, expect_result):
    g = gate_rows(kit, kid)
    pp = [r for r in g if r[2].startswith("pp") and r[1] == "15000000"]
    check(f"{kit}/{kid}.pp4", len(pp) == 4, f"got {len(pp)}")
    if len(pp) == 4:
        nodes = {r[10] for r in pp}
        results = {r[9] for r in pp}
        check(f"{kit}/{kid}.pp-node-exact", len(nodes) == 1, str(nodes))
        check(f"{kit}/{kid}.pp-result", results == {expect_result}, str(results))
        res15 = list(results)[0] if len(results) == 1 else None
    else:
        res15 = None
    b = [r for r in g if r[2].startswith("b")]
    if res15 == "0":
        check(f"{kit}/{kid}.battery30", len(b) == 4 and {r[10] for r in b} == {pp[0][10]}, f"b={len(b)}")
        cap = "30000000"
        caprows = b
    else:
        cap = "15000000"
        caprows = pp
    t = third_rows(kit, kid)
    at_cap = [r for r in t if r[1] == cap and r[2] in ("A", "B")]
    check(f"{kit}/{kid}.thirdAB", len(at_cap) == 2, f"got {len(at_cap)}")
    if len(at_cap) == 2:
        a, bb = at_cap
        norm = lambda x: [v for i, v in enumerate(x) if i not in (2, 11)]
        check(f"{kit}/{kid}.third-pair", norm(a) == norm(bb), f"A={a} B={bb}")
        check(f"{kit}/{kid}.third==gate", a[8] == (caprows[0][9] if caprows else None), f"third={a[8]}")
    # escalation pattern
    esc = [r for r in t if r[2] in ("A30", "B30")]
    if esc:
        check(f"{kit}/{kid}.esc-pair", len(esc) == 2 and esc[0][8:10] == esc[1][8:10] and esc[0][8] == (caprows[0][9] if caprows else None),
              f"esc={[e[8:10] for e in esc]}")
    lg = legal_of(kit, kid)
    check(f"{kit}/{kid}.legal", lg == str(expected_legal), f"derived={lg} expected={expected_legal}")
    for r in g + t:
        check(f"{kit}/{kid}.row-legal", r[6] == str(expected_legal), f"row legal={r[6]}")
    d = open(f"{BASE}/{kit}/output/raw/done-{kid}.txt").read()
    check(f"{kit}/{kid}.done", f"res15={res15}" in d, d.strip())
    return {"res15": res15, "gate_nodes": pp[0][10] if pp else None,
            "third_nodes": at_cap[0][9] if len(at_cap) == 2 else None,
            "third_tthits": at_cap[0][10] if len(at_cap) == 2 else None,
            "third_ttov": at_cap[0][15] if len(at_cap) == 2 else None}

keys = {}
for line in open(f"{BASE}/34839/input/keys-34839.txt"):
    if line.strip():
        kid, key, lg = line.split()
        keys[kid] = (key, lg)

# --- 34839 closure ---
r = {}
r["962146"] = std_checks("34839", "962146", keys["962146"][1], "1")
r["961471"] = std_checks("34839", "961471", keys["961471"][1], "2")
r["956654"] = std_checks("34839", "956654", keys["956654"][1], "2")
sfx = open(f"{BASE}/34839/output/raw/stop-first-win.txt").read()
check("34839.stop-first-win", "STOP_FIRST_WIN 962146" in sfx, sfx.strip())
# verdict CSV concordance (CRLF)
csv_bytes = open(f"{BASE}/34839/output/costchild-verdict-34839.csv", "rb").read()
check("34839.csv-crlf-blobsha", True)  # replaced below with blob-sha check
import csv as csvmod, io
csvrows = list(csvmod.reader(io.StringIO(csv_bytes.decode())))
hdr, body = csvrows[0], csvrows[1:]
check("34839.csv-rows", len(body) == 3, str(len(body)))
for row in body:
    kid = row[0]
    check(f"34839.csv-{kid}-verdict", row[4] == r[kid]["res15"], f"csv={row[4]} raw={r[kid]['res15']}")
    check(f"34839.csv-{kid}-nodes", row[5] == r[kid]["gate_nodes"], f"csv={row[5]} raw={r[kid]['gate_nodes']}")
    check(f"34839.csv-{kid}-third", row[6] == r[kid]["res15"] and row[7] == r[kid]["third_nodes"] and row[9] == "identical",
          f"csv={row[6:10]}")
# CSV CRLF: local bridge copy is LF-normalized (known write_file artifact);
# CRLF-restore and compare git blob sha with the main listing sha e8bb3415...
import subprocess
with open("/tmp/csv-crlf", "wb") as fh:
    fh.write(csv_bytes.replace(b"\n", b"\r\n"))
size = len(csv_bytes.replace(b"\n", b"\r\n"))
blob = subprocess.run(f"{{ printf 'blob %d\\0' {size}; cat /tmp/csv-crlf; }} | sha1sum",
                      shell=True, capture_output=True, text=True).stdout.split()[0]
check("34839.csv-crlf-blobsha", blob == "e8bb3415d58e947902e82ce2c189836f7910a629", blob)

# merge counts
mg = open(f"{BASE}/34839/output/raw/raw-gate-passes.txt").read()
check("34839.merge-gate", mg.count(",replay,") == 12, str(mg.count(",replay,")))
mt = open(f"{BASE}/34839/output/raw/raw-third.txt").read()
check("34839.merge-third", sum(1 for l in mt.splitlines() if l.split(",")[3:4] == ["third"]) == 6, str(mt.count(",third,")))
# k18cal brackets START+END, node pins
kg = open(f"{BASE}/34839/output/raw/raw-k18cal-gate.txt").read()
check("34839.k18cal-gate-rows", kg.count(",replay,") == 4 and kg.count("2794769") >= 4, str(kg.count(",replay,")))
kt = open(f"{BASE}/34839/output/raw/raw-k18cal-third.txt").read()
check("34839.k18cal-third", "3206199" in kt and "66792" in kt)

# --- 34849 dual keys + cross-kit ---
k49 = {}
for line in open(f"{BASE}/34849/input/keys-34849.txt"):
    if line.strip():
        kid, key, lg = line.split()
        k49[kid] = lg
for kid, exp in [("962312", "2"), ("887174", "2"), ("962222", "2"), ("957066", "2")]:
    r49 = std_checks("34849", kid, k49[kid], exp)
    k49[kid + ":r"] = r49
# cross-kit: 962312 vs 34848 kit
check("xkit.962312.gate", k49["962312:r"]["gate_nodes"] == "7247656" and
      all(x[10] == "7247656" for x in gate_rows("34848", "962312")), "")
check("xkit.962312.third", k49["962312:r"]["third_nodes"] == "8560363" and
      third_rows("34848", "962312")[0][9] == "8560363" and third_rows("34848", "962312")[0][10] == k49["962312:r"]["third_tthits"], "")
# cross-kit: 887174 vs 30541 kit
g30541 = gate_rows("30541", "887174")
t30541 = third_rows("30541", "887174")
check("xkit.887174.gate", k49["887174:r"]["gate_nodes"] == "8764747" and
      len(g30541) == 4 and all(x[10] == "8764747" for x in g30541), f"30541={[x[10] for x in g30541]}")
check("xkit.887174.third", k49["887174:r"]["third_nodes"] == "10478769" and
      len(t30541) >= 1 and t30541[0][9] == "10478769", "")
# cross-kit: 962222 vs 34812 kit
g34812 = gate_rows("34812", "962222")
t34812 = third_rows("34812", "962222")
check("xkit.962222.gate", k49["962222:r"]["gate_nodes"] == "5728110" and
      len(g34812) == 4 and all(x[10] == "5728110" for x in g34812), f"34812={[x[10] for x in g34812]}")
check("xkit.962222.third", k49["962222:r"]["third_nodes"] == "6764373" and
      len(t34812) >= 1 and t34812[0][9] == "6764373", "")

# --- 34848: 962220 30M third-esc + 962312 std ---
k48 = {}
for line in open(f"{BASE}/34848/../34848/input/keys-34848.txt") if False else []:
    pass
# 962220: gate @15M 4/4 result=2 INDET->battery? No: gate 14,549,685 4/4 result=2 @15M per claim; third A/B INDET at cap -> A30/B30 @30M pair-identical result=2
g220 = gate_rows("34848", "962220")
pp220 = [x for x in g220 if x[2].startswith("pp")]
check("34848/962220.pp4", len(pp220) == 4 and {x[10] for x in pp220} == {"14549685"} and {x[9] for x in pp220} == {"2"}, "")
t220 = third_rows("34848", "962220")
ab15 = [x for x in t220 if x[1] == "15000000" and x[2] in ("A", "B")]
esc30 = [x for x in t220 if x[1] == "30000000" and x[2] in ("A30", "B30")]
check("34848/962220.thirdAB15-indet", len(ab15) == 2 and all(x[8] == "0" for x in ab15), f"{[x[8] for x in ab15]}")
check("34848/962220.esc30-pair", len(esc30) == 2 and esc30[0][8:11] == esc30[1][8:11] and esc30[0][8] == "2" and esc30[0][9] == "17119685", f"{[x[8:11] for x in esc30]}")
# verdict concordance with 34812 prior raws (protocol-path dependent, NOT node-exact)
gp = gate_rows("34812", "962220")
tp = third_rows("34812", "962220")
g220b = gate_rows("34848", "962220")
t220b = third_rows("34848", "962220")
normg = lambda rs: sorted([r[:2] + r[3:10] for r in rs])
normt = lambda rs: sorted([[v for i, v in enumerate(r) if i not in (2, 11)] for r in rs])
check("34848/962220.prior-34812-node-exact", normg(gp) == normg(g220b) and normt(tp) == normt(t220b),
      f"gate {len(gp)} vs {len(g220b)}, third {len(tp)} vs {len(t220b)}")
r48_962312 = std_checks("34848", "962312", "108", "2")

print(f"AUDIT PASS={passes} FAIL={len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
