#!/usr/bin/env python3
"""assemble_14161_14171_34197_duprows.py -- n11 class-14161 +
class-14171 + class-34197 dup-rows results-gate assembly
(1000z long-lane session, 2026-12-18).

The completed class-14161 lane (220th, tile r5738-r5795, 58/58 rows),
class-14171 lane (218th, tile r2724-r2779, 56/56 rows) and class-34197
lane (217th, tile r3004-r3059, 56/56 rows) published their raws only on
the mount. No results-gate-14161.csv / -14171.csv / -34197.csv exists on
public main (search_code 0-hit confirmed at fetch time), so class 14161
sat at 2/58 (baseline battery rows r5772/r5779), 14171 at 2/56 (r2759/
r2766) and 34197 at 2/56 (r3013/r3014, verdict-only baseline rows from
the 143rd 16513 assembly) in the 0700z refreshed public ledger despite
all three lanes being completely measured -- the same assembly gap
classes 8583 (0650z kit), 5160 (0800z kit) and 14165/14170 (0900z kit,
commit 18f094a9) were in.

This kit closes the gap for the 11 dup-key rows whose key AND legal are
on public main, minus the two 34197 rows already ledgered (r3013/r3014,
double-count guard): 10 rows are assembled (14161: 5, 14171: 4, 34197:
1). Every assembled value is cross-checked node-exact against at least
one independently published record: partner ledger row, 0900z kit-4
published CSV row, supplement-c FULLY-VERIFIED pair, 0830Z census
closed-groups row, or owner preverify S3/S4/S5 line. Zero WIN/LOSS
conflicts.

Not assemblable from public main (disclosed):
  - 34197 r3013 / r3014: already in the ledger as verdict-only
    baseline rows (serving_class 34197, source baseline:143rd-asm-
    16513); counted in rows_measured_base=2; NOT re-assembled. Their
    census thirds are recorded in row-evidence.txt for the record and
    cross-checked against ledger partners r659/r696 node-exact.
  - 15601: lane complete (219th, tile r2780-r2835, 56/56) but ZERO of
    its rows appear in the 0830Z closed-groups (machine-checked
    overlap=0) -> no dup rows assemblable this kit.
  - all remaining rows of the three tiles: worklist-unique keys,
    mount-side probe-worklist (sha256 202992f5...) only.

No new measurements. Assembly + audits only. Verdict semantics: 1 =
WIN, 2 = LOSS (per-row df-pn engine results at a cap, NOT board
verdicts). Verdicts are NOT consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. 11x11 empty
board: UNKNOWN.

Usage: python3 assemble_14161_14171_34197_duprows.py <input_dir> <output_dir>
Exits nonzero on any audit failure. Deterministic (no time/random).
"""
import hashlib
import os
import re
import sys

IN = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

PINS = {
    "census-snapshot.part1of6":
        "08547d4d7b414653be9c5ef33dc6c69a92c9dd7153a6bd40dafc023da2fec4c7",
    "census-snapshot.part2of6":
        "e6cdfedd54ef839d96ae9051c15b60aadbbe0c88acf4c5503c51212a8e89cc65",
    "census-snapshot.part3of6":
        "17fb6869aaf55a2131b965cd3082e9fa3671d2ec926cf5a633ac11c723afb3d8",
    "census-snapshot.part4of6":
        "35ed211280dffbbb8999ec2ab61654fcc48413b2d5515f5f814323b022bcdaf7",
    "census-snapshot.part5of6":
        "79b7bdf2447da6cbea48c1b4f0738df4fa7f78c4f9acf0811e2fb20311e641f5",
    "census-snapshot.part6of6":
        "2ea80d0a4f26252515139d03ef1c1d95e28a1b914c01763e2df275d76e483950",
    "ledger-measured-rows.csv":
        "6a677b0602e2095bd4f6a5d9b697d19a05624309fe86202d0a57904ef4fab7f3",
    "class-health-refresh.csv":
        "6308d881c14b1dc9194cb5116d26c04cfbe819d381c6b5c698a2d0905bcad492",
    "vdc1.sh":
        "f02cbc32f41b6bc55665a489c885131cc26efee22cb536f800691c2867e6d4a4",
    "vdc4.sh":
        "5853dd4ab737e95093aaed1e1b54e371d5255d07f729eb992013676472de8f0b",
    "confirm-output.txt":
        "38a9954c5dbbdf1a3bbeee19311f0c2172e1512cb279251e4eb15be509544c9a",
    "confirm-output-run2.txt":
        "38a9954c5dbbdf1a3bbeee19311f0c2172e1512cb279251e4eb15be509544c9a",
    "r5969-confirmed-README.md":
        "64e451951e60669fc3b976791675ca67c75f232a8e347648da8aedc08ce34b2b",
    "prereg-output.txt":
        "340168208993fefd3ce237cf35d9fa0df741e0ef51c56dc70a1868e5f36dc0a9",
    "closed-groups-0830z.csv":
        "b05ecb558bf1f4f76fde7f45a834762c5c8431da81f82d83cd092471529ef139",
    "results-gate-14165.csv":
        "8ee29c89045131bbebf8dbc20c79c1fac85c05582c51bf2de3f06c0ba33e99a8",
    "results-gate-14170.csv":
        "aa2df6d476f33928038db6e3375f725b7371d64b504b052c5066fc03377e10f7",
    "pv14161-extract.txt":
        "381e3584d35b9808e6bbbcf1d0d0668bedb1ab3b4dd227a16ccfb31b4941aa28",
    "pv14171-extract.txt":
        "9616135334de980727a426e2b9988fd8ae7be22a7fc4bd5742b121a83faea232",
    "supplC-extract.txt":
        "25c2aa1dd778f71f388abbdd2a58543286ce920278d6e121de531ae403a5f946",
}

# rows to assemble: (class, row, key, legal, gate(v,n,c), third(v,n,c,pair))
ROWS = [
    (14161, 5755, "1152921504607895584:66", 92,
     (1, 9974293, 15000000), (1, 11769370, 15000000, "identical")),
    (14161, 5786, "1152921504606847008:67108930", 104,
     (2, 8010719, 15000000), (2, 9523143, 15000000, "identical")),
    (14161, 5791, "1152921504606847008:65602", 104,
     (1, 14107041, 15000000), (1, 16848100, 30000000, "identical")),
    (14161, 5793, "1152921504606847008:70368744177730", 98,
     (1, 5365380, 15000000), (1, 6297761, 15000000, "identical")),
    (14161, 5794, "1152921504606847008:68719476802", 104,
     (2, 11227634, 15000000), (2, 13241289, 15000000, "identical")),
    (14171, 2742, "1152921504607895584:70368744177666", 84,
     (2, 3829414, 15000000), (2, 4316276, 15000000, "identical")),
    (14171, 2771, "1152921504606847008:70368744177730", 98,
     (1, 5365380, 15000000), (1, 6297761, 15000000, "identical")),
    (14171, 2775, "1152921504606847008:70368744243202", 98,
     (1, 5114744, 15000000), (1, 5988723, 15000000, "identical")),
    (14171, 2779, "1152921504606847008:70437463654402", 100,
     (2, 7147849, 15000000), (2, 8417208, 15000000, "identical")),
    (34197, 3054, "1152921505680592897:67108864", 84,
     (2, 2853238, 15000000), (2, 3244254, 15000000, "identical")),
]
# already-ledgered rows (verdict-only baseline, NOT re-assembled):
# cross-checked only, recorded in row-evidence for the record
LEDGERED = [
    (34197, 3013, "1153202980657299457:67108864", 82,
     (1, 6674221, 15000000), (1, 7828962, 15000000, "identical")),
    (34197, 3014, "1152921505680588801:67109120", 86,
     (1, 10959714, 15000000), (1, 13066851, 15000000, "identical")),
]
# ledger partner rows: row -> (partner_row, partner_serving_class)
PARTNER_LEDGER = {
    5755: (1272, 12857), 5786: (5902, 14168), 2742: (1280, 12857),
    3054: (1174, 34263), 3013: (659, 16513), 3014: (696, 16513),
}
# kit-4 (0900z, commit 18f094a9) published CSV partners:
# row -> (partner_row, kit4_csv_class)
PARTNER_KIT4 = {
    5791: (5844, 14165), 5794: (5960, 14170),
    2775: (5851, 14165), 2779: (5969, 14170),
}
# expected ledger row count per assembled/ledgered key
LEDGER_KEY_COUNTS = {
    "1152921504607895584:66": 1,
    "1152921504606847008:67108930": 1,
    "1152921504606847008:65602": 0,
    "1152921504606847008:70368744177730": 0,
    "1152921504606847008:68719476802": 0,
    "1152921504607895584:70368744177666": 1,
    "1152921504606847008:70368744243202": 0,
    "1152921504606847008:70437463654402": 0,
    "1152921505680592897:67108864": 1,
    "1153202980657299457:67108864": 2,
    "1152921505680588801:67109120": 2,
}
TILES = {14161: (5738, 5795), 14171: (2724, 2779), 34197: (3004, 3059),
         15601: (2780, 2835)}
LANE_MARKERS = {
    14161: "_n11-220th-class14161-lane/output",
    14171: "_n11-218th-class14171-lane/output",
    34197: "_n11-217th-class34197-lane/output",
    15601: "_n11-219th-class15601-lane/output",
}
# closed-groups status: all rows (gate+third) except r3014/r696 (gate)
CG_STATUS = {"gate+third": "PASS node-exact (gate+third)",
             "gate": "PASS node-exact (gate)"}
ROW_CG_STATUS = {3014: "gate", 696: "gate"}  # default gate+third
# supplement-c pairs consumed: (a, ca, b, cb, key, legal)
SUPPC_PAIRS = [
    ("r5786", "14161", "r5902", "14168",
     "1152921504606847008:67108930", 104),
    ("r2771", "14171", "r5793", "14161",
     "1152921504606847008:70368744177730", 98),
    ("r1280", "12857", "r2742", "14171",
     "1152921504607895584:70368744177666", 84),
    ("r1174", "34263", "r3054", "34197",
     "1152921505680592897:67108864", 84),
    ("r659", "16513", "r3013", "34197",
     "1153202980657299457:67108864", 82),
]

log_lines = []
n_ok = 0
n_bad = 0


def ok(msg):
    global n_ok
    n_ok += 1
    log_lines.append(f"AUDIT_OK {n_ok}: {msg}")
    print(f"ok {n_ok}: {msg}")


def bad(msg):
    global n_bad
    n_bad += 1
    log_lines.append(f"AUDIT_BAD {n_bad}: {msg}")
    print(f"BAD {n_bad}: {msg}")


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(name):
    with open(os.path.join(IN, name), "r") as f:
        return f.read()


# ------------------------------------------------------------- A0 inputs
for name, pin in sorted(PINS.items()):
    p = os.path.join(IN, name)
    if not os.path.exists(p):
        bad(f"A0 input missing: {name}")
        continue
    h = sha256_file(p)
    if h == pin:
        ok(f"A0 input sha256 == pin: {name} {h[:16]}...")
    else:
        bad(f"A0 input sha256 MISMATCH: {name} got {h} want {pin}")

# --------------------------------------------- A1 census sections (4 lanes)
snap = "".join(rd(f"census-snapshot.part{i}of6") for i in range(1, 7))
sections = {}
for cls, marker in LANE_MARKERS.items():
    sec = snap.split(f"### DIR {marker}", 1)
    if len(sec) < 2:
        bad(f"A1 census snapshot: {cls} lane section not found")
        sections[cls] = ""
        continue
    sections[cls] = sec[1].split("### DIR", 1)[0]
    ok(f"A1 census snapshot: {cls} lane section found")

census = {}  # class -> (gate, third)
for cls in TILES:
    body = sections[cls]
    gate = {}
    third = {}
    for m in re.finditer(
            r"==> r(\d+)\.done <==\n(\d) (\d+) (\d+)(?: ([a-z-]+))?\n",
            body):
        gate[int(m.group(1))] = (int(m.group(2)), int(m.group(3)),
                                 int(m.group(4)))
    for m in re.finditer(
            r"==> r(\d+)\.third\.done <==\n(\d) (\d+) (\d+) ([a-z-]+)\n",
            body):
        third[int(m.group(1))] = (int(m.group(2)), int(m.group(3)),
                                  int(m.group(4)), m.group(5))
    lo, hi = TILES[cls]
    want = set(range(lo, hi + 1))
    if set(gate) == want and set(third) == want:
        ok(f"A1 census {cls}: {len(want)}/{len(want)} gate + third "
           f".done markers, tile r{lo}-r{hi} complete, no extras")
    else:
        bad(f"A1 census {cls} tile: gate={len(gate)} third={len(third)} "
            f"want rows r{lo}-r{hi}")
    census[cls] = (gate, third)

# -------------------------------------- A2 closed-groups cross-checks
cg = rd("closed-groups-0830z.csv")
cg_lines = cg.splitlines()
if cg_lines[0] == ("key,rows,status,gate_res,gate_nodes,gate_cap,"
                   "third_res,third_nodes,third_cap"):
    ok(f"A2 closed-groups header ok, {len(cg_lines) - 1} data rows")
else:
    bad("A2 closed-groups header unexpected")
cg_by_key = {}
for line in cg_lines[1:]:
    f = line.split(",")
    cg_by_key.setdefault(f[0], {})[f[1]] = f

ALL12 = ROWS + LEDGERED
for cls, r, key, legal, gate, third in ALL12:
    entries = cg_by_key.get(key, {})
    me = entries.get(f"r{r}")
    if me is None:
        bad(f"A2 closed-groups: {cls} r{r} entry not found for {key}")
        continue
    exp_status = CG_STATUS[ROW_CG_STATUS.get(r, "gate+third")]
    if me[2] != exp_status:
        bad(f"A2 closed-groups r{r}: status {me[2]!r} != {exp_status!r}")
        continue
    cg_gate = (int(me[3]), int(me[4]), int(me[5]))
    cg_third = (int(me[6]), int(me[7]), int(me[8])) if me[6] else None
    if cg_gate == gate and cg_third == (third[0], third[1], third[2]):
        ok(f"A2 closed-groups r{r} ({cls}): status+gate+third values "
           f"== assembled ({me[2]})")
    else:
        bad(f"A2 closed-groups r{r}: {cg_gate}/{cg_third} vs "
            f"{gate}/{third}")
    if len(entries) != 2:
        bad(f"A2 closed-groups key {key}: {len(entries)} entries, "
            f"want exactly 2 (target + partner)")
    else:
        partner = [k for k in entries if k != f"r{r}"][0]
        pe = entries[partner]
        pe_gate = (int(pe[3]), int(pe[4]), int(pe[5]))
        pe_third = (int(pe[6]), int(pe[7]), int(pe[8])) if pe[6] else None
        if pe_gate == gate and (pe_third is None or
                                pe_third == (third[0], third[1],
                                             third[2])):
            ok(f"A2 closed-groups r{r}: partner {partner} present, "
               f"gate node-exact identical"
               + ("" if pe_third else " (partner gate-only)"))
        else:
            bad(f"A2 closed-groups r{r}: partner {partner} values "
                 f"{pe_gate}/{pe_third} differ")

# ------------------- A3 owner preverify extracts vs assembled values
for name, cls, rows, okn in [
    ("pv14161-extract.txt", 14161, [5755, 5786, 5791, 5793, 5794], 180),
    ("pv14171-extract.txt", 14171, [2742, 2771, 2775, 2779], 171),
]:
    pv = rd(name)
    s3 = {}
    s4 = {}
    for m in re.finditer(
            r"S3 ok: r(\d+) gate (\d) @ (\d+) @ (\d+): 4/4 pp "
            r"node-exact, key/legal == worklist", pv):
        s3[int(m.group(1))] = (int(m.group(2)), int(m.group(3)),
                               int(m.group(4)))
    for m in re.finditer(
            r"S4 ok: r(\d+) third (\d) @ (\d+) @ (\d+): A/B "
            r"node-identical \(wall [0-9.]+/[0-9.]+ excluded\), "
            r"facts == worklist, pair-identical", pv):
        s4[int(m.group(1))] = (int(m.group(2)), int(m.group(3)),
                               int(m.group(4)))
    if f"PREVERIFY_OK={okn} PREVERIFY_BAD=0" in pv:
        ok(f"A3 {cls} preverify extract: PREVERIFY_OK={okn} BAD=0")
    else:
        bad(f"A3 {cls} preverify extract: PREVERIFY counters not found")
    for r in rows:
        row = next(x for x in ROWS if x[1] == r)
        gate, third = row[4], row[5]
        gP, tP = s3.get(r), s4.get(r)
        if gP == gate and tP == (third[0], third[1], third[2]):
            ok(f"A3 preverify {cls} r{r}: S3 gate + S4 third node-exact "
               f"== assembled")
        else:
            bad(f"A3 preverify {cls} r{r}: {gP}/{tP} vs {gate}/{third}")
        if re.search(rf"S5 ok: r{r} two-impl agreement: gate {gate[0]} "
                     rf"@ {gate[1]} @ {gate[2]} == third {third[0]} "
                     rf"@ {third[1]} @ {third[2]}", pv):
            ok(f"A3 preverify {cls} r{r}: S5 two-impl agreement line "
               f"matches assembled gate == third")
        else:
            bad(f"A3 preverify {cls} r{r}: S5 line not found/mismatch")

# --------------------------------------------- A4 per-row census agreement
for cls, r, key, legal, gate, third in ALL12:
    gC = census[cls][0].get(r)
    tC = census[cls][1].get(r)
    exp_third = (third[0], third[1], third[2],
                 "pair-identical" if third[3] == "identical" else third[3])
    if gC == gate and tC == exp_third:
        ok(f"A4 census {cls} r{r}: gate {gate} + third {third} == "
           f"assembled values")
    else:
        bad(f"A4 census {cls} r{r}: {gC}/{tC} vs {gate}/{third}")

# ------------------------- A5 ledger partner node-exact cross-checks
ledger = rd("ledger-measured-rows.csv")
lrows = {}
for line in ledger.splitlines()[1:]:
    f = line.split(",")
    lrows[int(f[0])] = f
for cls, r, key, legal, gate, third in ALL12:
    if r not in PARTNER_LEDGER:
        continue  # partner is a kit-4 CSV row or intra-kit, checked in A6/A7
    pr, psc = PARTNER_LEDGER[r]
    f = lrows[pr]
    pk = f[1] + ":" + f[2]
    pg = (int(f[5]), int(f[8]), int(f[7]))
    pt = (int(f[9]), int(f[10]), int(f[11]), f[12]) if f[9] else None
    if pk != key or int(f[3]) != legal:
        bad(f"A5 partner r{pr}: key/legal {pk}/{f[3]} vs {key}/{legal}")
        continue
    if int(f[4]) != psc:
        bad(f"A5 partner r{pr}: serving_class {f[4]} != {psc}")
        continue
    if pg == gate:
        ok(f"A5 node-exact gate: {cls} r{r} == ledger r{pr} {pg} "
           f"(key/legal/sc identical) -- zero conflict")
    else:
        bad(f"A5 gate conflict: {cls} r{r} {gate} vs ledger r{pr} {pg}")
    if pt is not None:
        if pt == third:
            ok(f"A5 node-exact third: {cls} r{r} == ledger r{pr} {pt}")
        else:
            bad(f"A5 third conflict: {cls} r{r} {third} vs r{pr} {pt}")
    else:
        ok(f"A5 ledger r{pr} is gate-only; {cls} r{r} third taken from "
           f"lane records, gate cross-checked")

# already-ledgered own rows r3013/r3014: verdict-only baseline rows
for cls, r, key, legal, gate, third in LEDGERED:
    f = lrows[r]
    if f[1] + ":" + f[2] != key or int(f[3]) != legal:
        bad(f"A5 ledgered r{r}: key/legal mismatch")
        continue
    if int(f[4]) != cls:
        bad(f"A5 ledgered r{r}: serving_class {f[4]} != {cls}")
        continue
    if int(f[5]) == gate[0] and f[9] == "" \
            and "baseline:143rd-asm-16513" in f[15]:
        ok(f"A5 ledgered r{r}: verdict-only baseline row (sc {cls}, "
           f"verdict {f[5]} == census gate {gate[0]}, no third in "
           f"ledger, source 143rd-asm-16513) -- NOT re-assembled, no "
           f"double count")
    else:
        bad(f"A5 ledgered r{r}: unexpected ledger shape v={f[5]} "
            f"third={f[9]!r} src={f[15]!r}")

# key uniqueness in ledger
for cls, r, key, legal, gate, third in ALL12:
    n = sum(1 for f in lrows.values() if f[1] + ":" + f[2] == key)
    if n == LEDGER_KEY_COUNTS[key]:
        ok(f"A5 key {key} ({cls} r{r}): {n} ledger row(s) as expected "
           f"(no intra-ledger conflict surface)")
    else:
        bad(f"A5 key {key}: {n} ledger rows, want {LEDGER_KEY_COUNTS[key]}")

# ------------------- A6 kit-4 published CSV partner cross-checks
for cls, r, key, legal, gate, third in ROWS:
    if r not in PARTNER_KIT4:
        continue
    pr, pcls = PARTNER_KIT4[r]
    k4 = rd(f"results-gate-{pcls}.csv")
    prow = None
    for line in k4.splitlines()[1:]:
        f = line.split(",")
        if f[0] == str(pr):
            prow = f
            break
    if prow is None:
        bad(f"A6 kit4 CSV: partner r{pr} not found in "
            f"results-gate-{pcls}.csv")
        continue
    pk = prow[1]
    pg = (int(prow[4]), int(prow[5]), int(prow[3]))
    pt = (int(prow[6]), int(prow[7]), int(prow[8]), prow[9])
    if pk != key or int(prow[2]) != legal:
        bad(f"A6 kit4 r{pr}: key/legal {pk}/{prow[2]} vs {key}/{legal}")
        continue
    if pg == gate and pt == third:
        ok(f"A6 kit4 node-exact: {cls} r{r} == 0900z kit "
           f"results-gate-{pcls}.csv r{pr} (key/legal/gate/third "
           f"identical) -- zero conflict")
    else:
        bad(f"A6 kit4 conflict: {cls} r{r} {gate}/{third} vs r{pr} "
            f"{pg}/{pt}")

# supplement-c extract: 5 FULLY-VERIFIED pairs
supc = rd("supplC-extract.txt")
for a, ca, b, cb, key, legal in SUPPC_PAIRS:
    kline = (f"PASS {a}({ca})=={b}({cb})-key key {key} legal {legal} "
             f"identical in pinned worklist")
    if kline in supc:
        ok(f"A6 supplC: {a}=={b} key/legal pin ({key}, legal {legal})")
    else:
        bad(f"A6 supplC key line not found: {kline[:60]}")
    if f"PASS {a}({ca})=={b}({cb})-FULLY-VERIFIED" in supc:
        ok(f"A6 supplC: {a}=={b} FULLY-VERIFIED (gate two-lane "
           f"node-exact + third pair-identical both lanes + cross-lane "
           f"third raw identity)")
    else:
        bad(f"A6 supplC FULLY-VERIFIED line not found for {a}=={b}")
if "SUPPC_OK=208 SUPPC_BAD=0" in supc:
    ok("A6 supplC extract: SUPPC_OK=208 SUPPC_BAD=0")
else:
    bad("A6 supplC summary counters not found")

# published verifier script / kit pins for key+legal
v1 = rd("vdc1.sh")
if "chk F2a_r5844_row 483900,1152921504606847008,65602,104" in v1:
    ok("A6 vdc1.sh worklist-row pin: r5844 483900,...,65602,104 "
       "(key+legal for 14161 r5791 via partner)")
else:
    bad("A6 vdc1.sh r5844 pin not found")
v4 = rd("vdc4.sh")
if "chk J2a_r5851_row 483944,1152921504606847008,70368744243202,98" in v4:
    ok("A6 vdc4.sh worklist-row pin: r5851 483944,...,70368744243202,98 "
       "(key+legal for 14171 r2775 via partner)")
else:
    bad("A6 vdc4.sh r5851 pin not found")

cf = rd("confirm-output.txt")
cf2 = rd("confirm-output-run2.txt")
for frag in [
    "OK  C4a lane log has START r5960 | 09:40:31 START r5960 "
    "key=1152921504606847008:68719476802 legal=104",
    "OK  C3a r5960.done == r5794.done (partner, 14161 lane)",
    "CONFIRM_OK=7 BAD=0",
]:
    if frag in cf:
        ok(f"A6 r5960 prereg-confirm: {frag[:58]}... (key/legal for "
           f"14161 r5794 via partner r5960)")
    else:
        bad(f"A6 r5960 prereg-confirm line not found: {frag[:58]}")
if cf == cf2:
    ok("A6 r5960 prereg-confirm: run1 == run2 byte-identical "
       "(published 2-run determinism, MANIFEST-sha256 38a9954c...)")
else:
    bad("A6 r5960 prereg-confirm: run1 != run2")

r5969r = rd("r5969-confirmed-README.md")
if ("1152921504606847008:70437463654402, legal 100, class 14170"
        in r5969r):
    ok("A6 r5969-confirmed README: key "
       "1152921504606847008:70437463654402 legal 100 pin (key+legal "
       "for 14171 r2779 via partner)")
else:
    bad("A6 r5969-confirmed README key/legal pin not found")

pr = rd("prereg-output.txt")
for frag in [
    "r5969 key=1152921504606847008:70437463654402 partners=[2779]",
    "OK  E3 r2779.done byte-match | '2 7147849 15000000'",
    "OK  E3 r2779.third.done byte-match | '2 8417208 15000000 "
    "pair-identical'",
]:
    if frag in pr:
        ok(f"A6 prereg: {frag[:60]}...")
    else:
        bad(f"A6 prereg line not found: {frag[:60]}")

# ------------------- A7 intra-kit cross-class pair r2771 == r5793
row2771 = next(x for x in ROWS if x[1] == 2771)
row5793 = next(x for x in ROWS if x[1] == 5793)
if (row2771[2] == row5793[2] and row2771[4] == row5793[4]
        and row2771[5] == row5793[5]):
    ok("A7 intra-kit pair: 14171 r2771 == 14161 r5793 key/gate/third "
       "node-exact identical (both sides assembled in this kit; "
       "supplC FULLY-VERIFIED)")
else:
    bad("A7 intra-kit pair r2771/r5793 mismatch")

# ------------------------------------------- A7 assemble the output CSVs
header = ("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,"
          "third_cap,third_pair")
for cls, rows in [(14161, [5755, 5786, 5791, 5793, 5794]),
                  (14171, [2742, 2771, 2775, 2779]),
                  (34197, [3054])]:
    lines = [header]
    for r in rows:
        _, rr, key, legal, (v, n, c), (tv, tn, tc, tp) = next(
            x for x in ROWS if x[1] == r)
        lines.append(f"{rr},{key},{legal},{c},{v},{n},{tv},{tn},{tc},{tp}")
    with open(os.path.join(OUT, f"results-gate-{cls}.csv"), "w") as f:
        f.write("\n".join(lines) + "\n")
    ok(f"A7 wrote output/results-gate-{cls}.csv ({len(rows)} rows, "
       f"standard schema)")

# per-row evidence record
rec = []
for cls, r, key, legal, (v, n, c), (tv, tn, tc, tp) in ROWS:
    rec.append(f"r{r} (class {cls}) key {key} legal {legal}: gate {v} "
               f"@ {n} @ {c} | third {tv} @ {tn} @ {tc} {tp}")
rec.append("# 34197 r3013 / r3014: already in the ledger (verdict-only "
           "baseline rows, source baseline:143rd-asm-16513); NOT "
           "re-assembled; lane records for the record:")
g97, t97 = census[34197]
for r in (3013, 3014):
    rec.append(f"r{r} gate {g97[r][0]} @ {g97[r][1]} @ {g97[r][2]} | "
               f"third {t97[r][0]} @ {t97[r][1]} @ {t97[r][2]} "
               f"{t97[r][3]} (lane record; ledger verdict-only row "
               f"agrees on verdict; partners r659/r696 node-exact)")
with open(os.path.join(OUT, "row-evidence.txt"), "w") as f:
    f.write("\n".join(rec) + "\n")
ok("A7 wrote output/row-evidence.txt (10 assembled rows + 2 "
   "already-ledgered 34197 rows for the record)")

with open(os.path.join(OUT, "not-assemblable-disclosure.txt"), "w") as f:
    f.write(
        "# class-14161/14171/34197 rows NOT assemblable from public main\n"
        "# 34197 r3013 / r3014: already in the ledger as verdict-only\n"
        "#   baseline rows (serving_class 34197, source\n"
        "#   baseline:143rd-asm-16513); counted in rows_measured_base=2;\n"
        "#   NOT re-assembled (double-count guard). Partners r659/r696\n"
        "#   are ledgered full rows and were cross-checked node-exact.\n"
        "# 15601: lane complete (219th, tile r2780-r2835, 56/56 gate +\n"
        "#   third in the 0830Z census) but ZERO of its rows appear in\n"
        "#   the 0830Z closed-groups (machine-checked overlap=0), so no\n"
        "#   dup rows are assemblable for 15601 from public main.\n"
        "# all remaining rows of the three tiles: worklist-unique keys,\n"
        "#   mount-side probe-worklist (sha256 202992f5...) only.\n")
ok("A7 wrote output/not-assemblable-disclosure.txt")

# 15601 overlap machine check (backs the disclosure)
cg_row_ids = set()
for line in cg_lines[1:]:
    cg_row_ids.add(int(line.split(",")[1][1:]))
lo, hi = TILES[15601]
overlap = sorted(x for x in cg_row_ids if lo <= x <= hi)
if not overlap:
    ok(f"A7 15601 disclosure machine check: closed-groups rows in tile "
       f"r{lo}-r{hi} = 0 (nothing assemblable)")
else:
    bad(f"A7 15601 disclosure: unexpected overlap {overlap[:5]}")

# ------------------------------------------------ class-health projection
ch = rd("class-health-refresh.csv")
# adds = NEW rows only (baselines already counted in rows_measured_base):
# 14161 new 3W/2L, 14171 new 2W/2L, 34197 new 0W/1L
for cls, (w_add, l_add) in [(14161, (3, 2)), (14171, (2, 2)),
                            (34197, (0, 1))]:
    m = re.search(rf"^{cls},(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),"
                  rf"(\d+),(\w+),(\w+)$", ch, re.M)
    if not m:
        bad(f"A7 class-health: class {cls} row not found")
        continue
    f = m.groups()
    tot, base, meas = int(f[2]), int(f[3]), int(f[4])
    w, l, st = int(f[5]), int(f[6]), f[9]
    if base != meas:
        bad(f"A7 class-health {cls}: base {base} != now {meas}; "
            f"projection adds would double-count")
        continue
    neww, newl = w + w_add, l + l_add
    newst = "win_hit" if neww > 0 else st
    ok(f"A7 class-health projection: class {cls} {meas}/{tot} ({w}W/"
       f"{l}L, base==now) -> {meas + w_add + l_add}/{tot} "
       f"({neww}W/{newl}L), status {st} -> {newst}")

# ------------------------------------------------------------ summary
print(f"\nSUMMARY: audits {n_ok} PASS / {n_bad} FAIL; assembled rows 10 "
      f"(14161: 5 rows 3W/2L, 14171: 4 rows 2W/2L, 34197: 1 row 0W/1L; "
      f"r3013/r3014 already-ledgered, not re-assembled); projection "
      f"14161 7/58 (4W/3L), 14171 6/56 (4W/2L), 34197 3/56 (2W/1L), "
      f"all win_hit stays")
log_lines.append(f"SUMMARY: audits {n_ok} PASS / {n_bad} FAIL; "
                 f"assembled rows 10; projection 14161 7/58 (4W/3L), "
                 f"14171 6/56 (4W/2L), 34197 3/56 (2W/1L), win_hit stays")
with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(log_lines) + "\n")

sys.exit(1 if n_bad else 0)
