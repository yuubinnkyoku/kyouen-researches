#!/usr/bin/env python3
"""xcheck_pinhz_batches.py -- independent third-party xcheck of the four
pin-horizon forward-side kits (1530z / 1540z / 1545z / 1600z), session 1620z.

Zero import from the kits' code. Re-derives everything from:
  - the pinned probe worklist (sha 202992f5...),
  - the kit files fetched from main (transport-verified vs MANIFEST pins),
  - the partner lane raws re-read from the knowledge mount,
  - the 1545z bank raws on the knowledge mount.
Checks: dup-key equality both directions, per-pass gate node-exactness,
third A/B pair identity, partner-ledger node-exact match (gate and third),
two-implementation verdict agreement, cross-kit overlap agreement,
claim-before-measure ordering, obligation-map reconciliation.
Prints XCHECKPINHZ_OK / _BAD and a check count.
"""
import os, sys, hashlib, csv, json, re

KM = "/home/user/knowledge/kyouen-research"
XD = "/home/user/kwork/xcheck1620z"
WL = os.path.join(KM, "_n11-230th-class5596-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

checks = 0
bad = 0
lines = []
def chk(cond, msg):
    global checks, bad
    checks += 1
    if cond:
        lines.append("OK " + msg)
    else:
        bad += 1
        lines.append("BAD " + msg)

# ---------- worklist ----------
wl_bytes = open(WL, "rb").read()
chk(hashlib.sha256(wl_bytes).hexdigest() == WL_SHA, "worklist sha256 pin")
wl = {}
with open(WL) as f:
    for rec in csv.DictReader(f):
        wl[int(rec["probe_order"])] = rec

def wlkey(n):
    r = wl[n]
    return f"{r['lo']}:{r['hi']}"

# ---------- raw parsers (independent) ----------
REPLAY = re.compile(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+)$")
def parse_gate_pp(path):
    """Return dict of semantic fields from a gate pass .out file."""
    txt = open(path).read()
    m = None
    for line in txt.splitlines():
        mm = REPLAY.match(line.strip())
        if mm:
            m = mm
    if m is None:
        return None
    return {
        "id": int(m.group(1)), "stones": int(m.group(2)), "legal": int(m.group(3)),
        "is_or": int(m.group(4)), "budget": int(m.group(5)), "result": int(m.group(6)),
        "nodes": int(m.group(7)), "wall": m.group(8), "lo": int(m.group(9)), "hi": int(m.group(10)),
    }

def parse_third(path):
    """third,row,stones,legal,legal2,result,nodes,secondary,wall,lo,hi,clean,..."""
    line = open(path).read().strip()
    f = line.split(",")
    if f[0] != "third":
        return None
    return {
        "row": int(f[1]), "stones": int(f[2]), "legal": int(f[3]), "legal2": int(f[4]),
        "result": int(f[5]), "nodes": int(f[6]), "secondary": int(f[7]), "wall": f[8],
        "lo": int(f[9]), "hi": int(f[10]), "clean": f[11],
        "tail": ",".join(f[12:]),
    }

def gate_of(dirpath, row, cap=15000000):
    """4-pass gate from a directory; returns list of parsed passes."""
    passes = []
    for pp in (1, 2, 3, 4):
        p = os.path.join(dirpath, f"r{row}.{cap}.pp{pp}.out")
        if not os.path.exists(p):
            return None
        g = parse_gate_pp(p)
        if g is None:
            return None
        passes.append(g)
    return passes

def third_pair(dirpath, row, cap=15000000):
    a = parse_third(os.path.join(dirpath, f"r{row}.third.A.{cap}"))
    b = parse_third(os.path.join(dirpath, f"r{row}.third.B.{cap}"))
    if a is None or b is None:
        return None, None
    return a, b

def pair_identical(a, b):
    """fields 1-8,10- (wall excluded) pair identity."""
    for k in ("row", "stones", "legal", "legal2", "result", "nodes", "secondary", "lo", "hi", "clean", "tail"):
        if a[k] != b[k]:
            return False
    return True

def gate_fields(g):
    return (g["legal"], g["is_or"], g["budget"], g["result"], g["nodes"])

# ---------- kit definitions ----------
K1530 = os.path.join(XD, "n11-pinhorizon-side-1530z-20261214")
K1540 = os.path.join(XD, "n11-pinhorizon-side-1540z-20261214")
K1600 = os.path.join(XD, "n11-pinhorizon-side-1600z-20261214")
B1545 = os.path.join(KM, "_n11-pinhorizon-side-1545z-20261214-bank", "output")

ROWS = {
    # row: (partner_row, partner_lane, kit_output_dir, kit_name)
    52025: (1065, "_n11-160th-class30565-lane", os.path.join(K1530, "output"), "1530z"),
    19133: (1029, "_n11-160th-class30565-lane", os.path.join(K1530, "output"), "1530z"),
    3625:  (1416, "_n11-167th-class5160-lane",  os.path.join(K1530, "output"), "1530z"),
    23952: (2096, "_n11-212th-class23960-lane", os.path.join(K1540, "output"), "1540z"),
    23933: (2046, "_n11-210th-class22637-lane", os.path.join(K1540, "output"), "1540z"),
    40461: (951,  "_n11-154th-class23482-lane", os.path.join(K1540, "output"), "1540z"),
    34849: (2262, "_n11-173rd-class6203-lane",  os.path.join(K1540, "output"), "1540z"),
    30820: (2071, "_n11-212th-class23960-lane", os.path.join(K1540, "output"), "1540z"),
    31507: (927,  "_n11-154th-class23482-lane", os.path.join(K1540, "output"), "1540z"),
    21162: (1668, "_n11-171st-class16008-lane", os.path.join(K1600, "output"), "1600z"),
    48489: (2012, "_n11-210th-class22637-lane", os.path.join(K1600, "output"), "1600z"),
    3622:  (1185, "_n11-163rd-class34948-lane", os.path.join(K1600, "output"), "1600z"),
    52556: (2109, "_n11-212th-class23960-lane", os.path.join(K1600, "output"), "1600z"),
    36048: (953,  "_n11-154th-class23482-lane", os.path.join(K1600, "output"), "1600z"),
    10164: (768,  "_n11-153rd-class10968-lane", os.path.join(K1600, "output"), "1600z"),
}
# 1545z batch rows (bank raws); partners identical to the above mapping
B1545_ROWS = [23952, 23933, 40461, 30820, 34849, 31507, 21162, 48489]

# ---------- X2: per-row independent re-derivation ----------
summary = {}
for row, (partner, plane, outdir, kit) in sorted(ROWS.items()):
    poutdir = os.path.join(KM, plane, "output")
    # worklist dup-key both directions
    chk(row in wl and partner in wl, f"r{row}/r{partner} both in worklist")
    chk(wlkey(row) == wlkey(partner), f"r{row}==r{partner} dup key {wlkey(row)}")
    chk(wl[row]["legal"] == wl[partner]["legal"], f"r{row}/r{partner} legal agree ({wl[row]['legal']})")
    # kit gate 4-pass
    kg = gate_of(outdir, row)
    chk(kg is not None, f"r{row} kit gate 4 passes parseable")
    if kg is None:
        continue
    chk(all(gate_fields(x) == gate_fields(kg[0]) for x in kg), f"r{row} kit gate 4/4 node-exact {','.join(map(str, gate_fields(kg[0])))}")
    chk(all(x["lo"] == int(wl[row]["lo"]) and x["hi"] == int(wl[row]["hi"]) for x in kg), f"r{row} kit gate key fields == worklist lo/hi")
    # partner gate 4-pass
    pg = gate_of(poutdir, partner)
    chk(pg is not None, f"r{partner} partner gate 4 passes parseable")
    if pg is not None:
        chk(all(gate_fields(x) == gate_fields(kg[0]) for x in pg), f"r{row} GATE partner node-exact vs r{partner} lane")
    # kit third pair
    ta, tb = third_pair(outdir, row)
    chk(ta is not None and tb is not None, f"r{row} kit third A/B parseable")
    if ta is not None:
        chk(pair_identical(ta, tb), f"r{row} kit third A/B pair-identical (wallS excluded)")
        chk(ta["lo"] == int(wl[row]["lo"]) and ta["hi"] == int(wl[row]["hi"]), f"r{row} kit third key fields == worklist")
        # partner third
        pa, pb = third_pair(poutdir, partner)
        chk(pa is not None and pb is not None, f"r{partner} partner third A/B parseable")
        if pa is not None:
            chk(pair_identical(pa, pb), f"r{partner} partner third A/B pair-identical")
            for k in ("stones", "legal", "result", "nodes", "secondary", "lo", "hi"):
                chk(ta[k] == pa[k], f"r{row} THIRD partner field {k} node-exact ({ta[k]})")
        # two-impl verdict
        chk(ta["result"] == kg[0]["result"], f"r{row} two-impl verdict agree (gate={kg[0]['result']} third={ta['result']})")
    summary[row] = {"gate": gate_fields(kg[0]), "third": (ta["result"], ta["nodes"], ta["secondary"]) if ta else None, "kit": kit}

# ---------- X3: 1545z bank rows ----------
bank_summary = {}
for row in B1545_ROWS:
    partner, plane, _, _ = ROWS[row]
    poutdir = os.path.join(KM, plane, "output")
    bg = gate_of(B1545, row)
    chk(bg is not None, f"bank r{row} gate 4 passes parseable")
    if bg is None:
        continue
    chk(all(gate_fields(x) == gate_fields(bg[0]) for x in bg), f"bank r{row} gate 4/4 node-exact")
    ta, tb = third_pair(B1545, row)
    chk(ta is not None and tb is not None, f"bank r{row} third A/B parseable")
    if ta is not None:
        chk(pair_identical(ta, tb), f"bank r{row} third A/B pair-identical")
    pg = gate_of(poutdir, partner)
    if pg is not None:
        chk(all(gate_fields(x) == gate_fields(bg[0]) for x in pg), f"bank r{row} GATE partner node-exact vs r{partner}")
    pa, pb = third_pair(poutdir, partner)
    if pa is not None and ta is not None:
        for k in ("result", "nodes", "secondary"):
            chk(ta[k] == pa[k], f"bank r{row} THIRD partner field {k} ({ta[k]})")
    bank_summary[row] = {"gate": gate_fields(bg[0]), "third": (ta["result"], ta["nodes"], ta["secondary"]) if ta else None}
    # cross-kit agreement with the 1540z/1600z kit raws
    if row in summary:
        chk(summary[row]["gate"] == bank_summary[row]["gate"], f"r{row} CROSS-KIT gate agree 1540z/1600z vs 1545z {bank_summary[row]['gate']}")
        chk(summary[row]["third"] == bank_summary[row]["third"], f"r{row} CROSS-KIT third agree {bank_summary[row]['third']}")

# 1545z bank stderr hygiene
errs = [f for f in os.listdir(B1545) if f.endswith(".err")]
chk(len(errs) == 32 and all(os.path.getsize(os.path.join(B1545, f)) == 0 for f in errs), f"1545z bank 32 .err files all 0 bytes (found {len(errs)})")

# ---------- X4: obligation-map reconciliation ----------
ph = json.load(open(os.path.join(XD, "pin-horizon-1515z.json")))
oblig = ph["future_pin_obligations_by_partner_class"]
chk(len(oblig) == 154, f"pin-horizon map has 154 partner classes ({len(oblig)})")
map_by_row = {}
n_map_rows = 0
for cls, entries in oblig.items():
    for e in entries:
        n_map_rows += 1
        map_by_row[e["row"]] = (cls, e)
chk(n_map_rows == 220, f"pin-horizon map has 220 obligation rows ({n_map_rows})")
discharged = 0
for row, (partner, _, _, kit) in ROWS.items():
    key = wlkey(row)
    if row in map_by_row:
        cls, e = map_by_row[row]
        discharged += 1
        chk(e["key"] == key, f"r{row} map key matches worklist dup key ({key})")
        chk(e["measured_row"] == partner, f"r{row} map partner row == {partner}")
        # map gate [result, nodes] must equal the partner ledger gate we re-read
        poutdir = os.path.join(KM, ROWS[row][1], "output")
        pg = gate_of(poutdir, partner)
        if pg is not None:
            chk(e["gate"][0] == pg[0]["result"] and e["gate"][1] == pg[0]["nodes"],
                f"r{row} map gate {e['gate']} == partner lane gate re-read")
    else:
        chk(False, f"r{row} discharged obligation present in pin-horizon map")
chk(discharged == 15, f"all 15 unique discharged rows found in map (found {discharged})")
# the 1545z batch re-measured 8 of the same obligations; unique rows = 15
uniq = len(ROWS)
chk(uniq == 15, f"unique discharged rows == 15 ({uniq})")

# ---------- X2b: claim-before-measure ordering + in-driver markers ----------
# claim commit timestamps (author time, from list_commits on main):
CLAIMS = {
    "1530z": ("b4e0172d", "2026-12-14 15:33:09"),
    "1540z": ("dc09f2ed", "2026-12-14 15:41:26"),
    "1545z": ("370db849", "2026-12-14 15:39:44"),
    "1600z": ("4452ee77", "2026-12-14 15:46:01"),
}
import datetime
def parse_ts(s):
    return datetime.datetime.strptime(s, "%Y-%m-%d %H:%M:%S")

logs = {
    "1530z": (os.path.join(K1530, "output", "measure.log"), "PINHZ_START"),
    "1540z": (os.path.join(K1540, "output", "measure.log"), "PINHZ2_START"),
    "1600z": (os.path.join(K1600, "output", "measure.log"), "PINHZ3_START"),
}
for kit, (logp, tag) in logs.items():
    first = open(logp).readline().strip()
    m = re.match(r"^(2026-12-14 \d\d:\d\d:\d\d) ", first)
    chk(m is not None and tag in first, f"{kit} measure.log starts with {tag} banner")
    if m:
        start = parse_ts(m.group(1))
        claim = parse_ts(CLAIMS[kit][1])
        chk(claim < start, f"{kit} claim {CLAIMS[kit][0]} {CLAIMS[kit][1]} < measure start {m.group(1)}")
    body = open(logp).read()
    nrows = len(ROWS) if kit != "1540z" else 6
    nstart = body.count(" START r")
    chk(body.count("PINHZ_CONFLICT") == 0, f"{kit} zero PINHZ_CONFLICT lines")
    ng = body.count("GATE_PARTNER_MATCH")
    nt = body.count("THIRD_PARTNER_MATCH")
    expect = {"1530z": 3, "1540z": 6, "1600z": 6}[kit]
    chk(ng == expect, f"{kit} GATE_PARTNER_MATCH count == {expect} ({ng})")
    chk(nt == expect, f"{kit} THIRD_PARTNER_MATCH count == {expect} ({nt})")

# 1545z: surviving post-reset log + bank mtime ordering
log1545 = open(os.path.join(XD, "n11-pinhorizon-fwd-batch2-1545z-20261214", "output", "fwdpin1545-log.txt")).read()
chk("FWDPIN1545_START" in log1545.splitlines()[0], "1545z surviving log starts with FWDPIN1545_START (post-resume)")
chk(log1545.count("SKIP (done)") >= 6, f"1545z resume SKIP scan re-verified done rows ({log1545.count('SKIP (done)')} lines)")
chk("PINHZ_CONFLICT" not in log1545, "1545z log zero PINHZ_CONFLICT")
earliest = None
for f in os.listdir(B1545):
    mt = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(B1545, f)))
    if earliest is None or mt < earliest:
        earliest = mt
chk(parse_ts(CLAIMS["1545z"][1]) < earliest, f"1545z claim 15:39:44 < earliest bank raw mtime {earliest.strftime('%H:%M:%S')}")

# ---------- report ----------
print("\n".join(lines))
tail = f"XCHECKPINHZ_OK checks={checks} BAD={bad}" if bad == 0 else f"XCHECKPINHZ_BAD checks={checks} BAD={bad}"
print(tail)
with open(os.path.join(XD, "xcheck-pinhz-report.txt"), "w") as f:
    f.write("\n".join(lines) + "\n" + tail + "\n")
sys.exit(0 if bad == 0 else 1)
