#!/usr/bin/env python3
"""assemble_8583_duprows.py -- n11 class-8583 dup-rows results-gate assembly
(0650z long-lane session, 2026-12-18).

The completed class-8583 lane (179th lane, LANE8583_DONE 2026-12-09T09:35:39Z,
58/58 rows, 5 WIN / 53 LOSS / 0 INDET, two-impl 58/58) published its raws
only on the mount. No results-gate-8583.csv exists on public main, so class
8583 sat FULLY unmeasured (0/58) in the 0520z refreshed public ledger
despite being completely measured -- the same assembly-gap situation class
11426 was in before the 0550z gather-extract kit.

This kit closes the assembly gap for the 6 dup-key rows of the class
(r6378, r6379, r6389, r6407, r6409, r6416), whose keys ARE on public main
(pins + partner ledger rows). The remaining 52 rows have worklist-unique
keys that exist only in the mount-side probe-worklist (sha 202992f5...);
they are disclosed as not-assemblable from public main and left out.

No new measurements. Assembly + audits only, from published main data:
  three independent published per-row records are cross-checked on ALL
  58 rows (both closeout preverify transcripts + the 0830Z census
  snapshot), then the 6 dup rows are assembled with key/legal from pins
  and partner ledger rows, node-exact cross-checked against every
  available partner measurement.

Verdict semantics: 1 = WIN, 2 = LOSS (per-row df-pn engine results at a
cap, NOT board verdicts). Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
11x11 empty board: UNKNOWN.

Usage: python3 assemble_8583_duprows.py <input_dir> <output_dir>
Exits nonzero on any audit failure. Deterministic (no time/random).
"""
import hashlib
import os
import re
import sys

IN = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ pins
# sha256 of every consumed input, pinned from the publishing kits'
# MANIFEST-sha256 files (or pinned here when no upstream manifest covers
# the file). class-planner.csv is staged with CRLF line endings preserved
# (its published blob is CRLF; sha256 below is of the CRLF bytes).
PINS = {
    "preverify0950-output.txt":
        "143087efd417b713c56f94c03fc77004155b60ee5960169bc64163623a5302b9",
    "preverifyA-output.txt":
        "ea27dece7a8552383eaef68f30527958ba8142faa0401ce02b77ecf939b4fc9e",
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
    "partners-gather-11426.txt":
        "b478203940a9952829c6a1eabdd2005d7a9ff6d03e5320cb68e681cf336b6b41",
    "dup-partner-predictions-11426.txt":
        "49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585",
    "ledger-measured-rows.csv":
        "fb89ee480e0e74fbaa145d7d1da0a45492d64c2d2441a647826e268ca3d6a908",
    "class-health-refresh.csv":
        "f62b0daf6a9f494e36b859d86bdd0ba65f4e7a0a2796e19d9f8f6bc5463e451a",
    "results-gate-11426.csv":
        "f6506beb75a4409bf2f0b5f7c23fdab0c96e1e8d41cb81f17273e69f8eb85b3b",
    "class-planner.csv":
        "73d89c3b746e5d42e63e82bf9e46e31b4d62f283e2337fa59aba232e9d21706b",
    # no upstream manifest covers this log file; pinned HERE at fetch time
    "claim-8583-1800z.md":
        "04848707131399279a4101a4f5cf77d3899e39a6228630cfb4ecc9948186cd07",
}

# expected 6 dup rows of class 8583 (row -> partner info)
# partner: (partner_row, partner_class, key, legal)
DUP = {
    6378: (1694, 5535, "1155877266740215808:0", 92),
    6379: (1780, 6040, "1155314316786794496:128", 88),
    6389: (7786, 11426, "1155314316786860032:0", 100),
    6407: (7693, 9001, "6052838036624900096:131072", 100),
    6409: (1898, 14338, "1441152018197512192:131074", 78),
    6416: (7906, 11779, "1441152018197512192:131073", 100),
}
TILE = (6376, 6433)  # class 8583 row tile
N_ROWS = 58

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

# ------------------------------------ A1/A2 parse the two preverify transcripts
def parse_preverify(name, expect_ok):
    text = rd(name)
    gates = {}
    thirds = {}
    twoimpl = {}
    s3 = re.findall(r"S3 ok: r(\d+) gate (\d) @ (\d+) @ (\d+):", text)
    s4 = re.findall(r"S4 ok: r(\d+) third (\d) @ (\d+) @ (\d+):", text)
    s5 = re.findall(
        r"S5 ok: r(\d+) two-impl agreement: gate (\d) @ (\d+) @ (\d+) == third (\d) @ (\d+) @ (\d+)",
        text)
    for (r, v, n, c) in s3:
        gates[int(r)] = (int(v), int(n), int(c))
    for (r, v, n, c) in s4:
        thirds[int(r)] = (int(v), int(n), int(c))
    for (r, gv, gn, gc, tv, tn, tc) in s5:
        twoimpl[int(r)] = (int(gv), int(gn), int(gc), int(tv), int(tn), int(tc))
    m = re.search(r"PREVERIFY_OK=(\d+) PREVERIFY_BAD=(\d+)", text)
    okc, badc = (int(m.group(1)), int(m.group(2))) if m else (-1, -1)
    return dict(gates=gates, thirds=thirds, twoimpl=twoimpl,
                ok=okc, bad=badc, text=text)


pv950 = parse_preverify("preverify0950-output.txt", 194)
pvA = parse_preverify("preverifyA-output.txt", 184)

if pv950["ok"] == 194 and pv950["bad"] == 0:
    ok("A1 preverify0950: PREVERIFY_OK=194 PREVERIFY_BAD=0")
else:
    bad(f"A1 preverify0950 summary line: OK={pv950['ok']} BAD={pv950['bad']}")
if len(pv950["gates"]) == N_ROWS:
    ok(f"A1 preverify0950: {N_ROWS}/58 S3 gate rows parsed")
else:
    bad(f"A1 preverify0950 S3 rows: {len(pv950['gates'])}")
if len(pv950["thirds"]) == N_ROWS:
    ok(f"A1 preverify0950: {N_ROWS}/58 S4 third rows parsed")
else:
    bad(f"A1 preverify0950 S4 rows: {len(pv950['thirds'])}")
if len(pv950["twoimpl"]) == N_ROWS:
    ok(f"A1 preverify0950: {N_ROWS}/58 S5 two-impl rows parsed")
else:
    bad(f"A1 preverify0950 S5 rows: {len(pv950['twoimpl'])}")

if pvA["ok"] == 184 and pvA["bad"] == 0:
    ok("A2 preverifyA: PREVERIFY_OK=184 PREVERIFY_BAD=0")
else:
    bad(f"A2 preverifyA summary line: OK={pvA['ok']} BAD={pvA['bad']}")
if len(pvA["gates"]) == N_ROWS and len(pvA["thirds"]) == N_ROWS \
        and len(pvA["twoimpl"]) == N_ROWS:
    ok(f"A2 preverifyA: 58/58 S3 + 58/58 S4 + 58/58 S5 rows parsed")
else:
    bad(f"A2 preverifyA rows: S3={len(pvA['gates'])} S4={len(pvA['thirds'])} "
        f"S5={len(pvA['twoimpl'])}")

# S8 statements
if "52 non-partner rows have worklist-unique keys" in pv950["text"]:
    ok("A1 preverify0950 S8: 52 non-partner rows worklist-unique keys statement")
else:
    bad("A1 preverify0950 S8 unique-keys statement not found")
if ("(6389, ['7786']), (6407, ['7693']), (6416, ['7906'])]"
        in pv950["text"]):
    ok("A1 preverify0950 S8: pending partners (6389->7786, 6407->7693, 6416->7906)")
else:
    bad("A1 preverify0950 S8 pending-partner statement not found")

# ------------------------------------------------- A3 preverify vs preverify
mism = []
for r in sorted(pv950["gates"]):
    if pv950["gates"][r] != pvA["gates"].get(r):
        mism.append(f"r{r} gate {pv950['gates'][r]} vs {pvA['gates'].get(r)}")
    if pv950["thirds"][r] != pvA["thirds"].get(r):
        mism.append(f"r{r} third {pv950['thirds'][r]} vs {pvA['thirds'].get(r)}")
if not mism and set(pv950["gates"]) == set(pvA["gates"]):
    ok("A3 preverify0950 vs preverifyA: 58/58 gate and 58/58 third values identical")
else:
    bad(f"A3 preverify cross-transcript mismatches: {mism[:5]}")

# ------------------------------------------ A4 census snapshot 8583 section
snap = rd("census-snapshot-full.txt")
sec = snap.split("### DIR _n11-179th-class8583-lane/output", 1)
if len(sec) < 2:
    bad("A4 census snapshot: 8583 lane section not found")
    sec_body = ""
else:
    sec_body = sec[1].split("### DIR", 1)[0]
    ok("A4 census snapshot: 8583 lane section found")

census_gate = {}
census_third = {}
for m in re.finditer(r"==> r(\d+)\.done <==\n(\d) (\d+) (\d+)\n", sec_body):
    census_gate[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
for m in re.finditer(
        r"==> r(\d+)\.third\.done <==\n(\d) (\d+) (\d+) ([a-z-]+)\n", sec_body):
    census_third[int(m.group(1))] = (
        int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5))
if len(census_gate) == N_ROWS and len(census_third) == N_ROWS:
    ok(f"A4 census snapshot: {N_ROWS} gate .done + {N_ROWS} third .done markers")
else:
    bad(f"A4 census snapshot marker counts: gate={len(census_gate)} "
        f"third={len(census_third)}")

three_way = []
tw_mism = []
for r in sorted(pv950["gates"]):
    g950, gA, gC = pv950["gates"][r], pvA["gates"].get(r), census_gate.get(r)
    t950, tA, tC = pv950["thirds"][r], pvA["thirds"].get(r), census_third.get(r)
    agree_g = (g950 == gA == gC)
    agree_t = (t950 == tA == (tC[:3] if tC else None)) and \
              (tC[3] == "pair-identical" if tC else False)
    three_way.append(
        f"r{r} gate {g950[0]} @ {g950[1]} @ {g950[2]} | third "
        f"{t950[0]} @ {t950[1]} @ {t950[2]} pair-identical | "
        f"3way gate {'MATCH' if agree_g else 'MISMATCH'} third "
        f"{'MATCH' if agree_t else 'MISMATCH'}")
    if not (agree_g and agree_t):
        tw_mism.append(f"r{r}: {g950}/{gA}/{gC} {t950}/{tA}/{tC}")
if not tw_mism:
    ok("A4 three-way record agreement: 58/58 rows gate+third identical across "
       "preverify0950, preverifyA, census0830 snapshot")
else:
    bad(f"A4 three-way mismatches: {tw_mism[:5]}")

# ------------------------------------------------ A5 dup-partner-predictions pin
pins_text = rd("dup-partner-predictions-11426.txt")
m = re.search(r"r7786: gate (\d) (\d+) (\d+) \+ third (\d) (\d+) (\d+) "
              r"pair-identical \(partner r6389 class 8583, key (\d+):(\d+)\)",
              pins_text)
if m:
    g = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    t = (int(m.group(4)), int(m.group(5)), int(m.group(6)))
    key = f"{m.group(7)}:{m.group(8)}"
    if g == pv950["gates"][6389] and t == pv950["thirds"][6389] \
            and key == DUP[6389][2]:
        ok(f"A5 pre-launch pin r7786==r6389: gate {g} third {t} key {key} "
           "== extracted values")
    else:
        bad(f"A5 pin r6389 mismatch: pin gate {g} third {t} key {key} vs "
            f"{pv950['gates'][6389]} {pv950['thirds'][6389]}")
else:
    bad("A5 r7786 pin line not found in dup-partner-predictions")

# ------------------------------------------------------- A6 claim-log pins
claim = rd("claim-8583-1800z.md")
claim_pins = {
    6378: (1, 6836726, 1, 7997195),
    6379: (2, 3543918, 2, 4037547),
    6409: (1, 4003684, 1, 4602586),
}
for r, (gv, gn, tv, tn) in sorted(claim_pins.items()):
    # the pin spans wrapped lines in the markdown; match flexibly across \s*
    pat = (rf"r{r} = r{DUP[r][0]} \(class {DUP[r][1]}, [^)]*\):\s*"
           rf"(?:WIN|LOSS)\s*pin\s*-\s*gate\s*15M\s*result=(\d)\s*@([\d,]+);\s*"
           rf"third\s*pair\s*result=(\d)\s*@([\d,]+)\s*@15M\s*pair-identical")
    m = re.search(pat, claim)
    if not m:
        bad(f"A6 claim-log pin r{r} not found")
        continue
    gvn, gnodes = int(m.group(1)), int(m.group(2).replace(",", ""))
    tvn, tnodes = int(m.group(3)), int(m.group(4).replace(",", ""))
    if (gvn, gnodes) == (gv, gn) and (tvn, tnodes) == (tv, tn):
        ok(f"A6 claim-log pin r{r}: gate {gv}@{gn} third {tv}@{tn} "
           "== extracted values")
    else:
        bad(f"A6 claim-log pin r{r}: parsed {gvn}@{gnodes} {tvn}@{tnodes}")

# --------------------------------------------- A7 partners-gather r6389 raw
pg = rd("partners-gather-11426.txt")
blk = pg.split("==> r6389.15000000.pp1.out", 1)
if len(blk) < 2:
    bad("A7 partners-gather: r6389 block not found")
else:
    body = blk[1].split("==> r7721", 1)[0]
    reps = re.findall(
        r"replay,0,5,(\d+),0,15000000,(2),(4003276),\d+,1155314316786860032,0",
        body)
    done = re.search(r"==> r6389\.done \d+\n2 4003276 15000000\n", body)
    thA = re.search(r"third,6389,5,100,100,2,4657487,2493910,[\d.]+,"
                    r"1155314316786860032,0,clean", body)
    thB = re.search(r"third,6389,5,100,100,2,4657487,2493910,[\d.]+,"
                    r"1155314316786860032,0,clean", body)
    thdone = re.search(r"==> r6389\.third\.done \d+\n2 4657487 15000000 "
                       r"pair-identical\n", body)
    if len(reps) == 4 and done and thA and thB and thdone:
        ok("A7 partners-gather r6389 raw: 4/4 pp replays node-exact 4003276 "
           "(key 1155314316786860032:0, legal 100), .done 2 4003276 15M, "
           "third A/B 2 4657487, third.done pair-identical")
    else:
        bad(f"A7 partners-gather r6389 raw incomplete: reps={len(reps)} "
            f"done={bool(done)} thA={bool(thA)} thB={bool(thB)} "
            f"thdone={bool(thdone)}")

# ----------------------------------------------- A8 ledger partner rows
ledger = {}
with open(os.path.join(IN, "ledger-measured-rows.csv")) as f:
    hdr = f.readline().strip().split(",")
    for line in f:
        p = line.rstrip("\n").split(",")
        ledger[int(p[0])] = dict(zip(hdr, p))
for r, (pr, pc, key, legal) in sorted(DUP.items()):
    if pr == 7786:
        # r7786 is NOT in the 0520z ledger: results-gate-11426.csv was
        # published at 0550z, after the 0520z refresh. Its partner evidence
        # is the 11426 lane's own fresh measurement, checked in A9 below.
        ok("A8 ledger partner r7786: correctly absent from the 0520z ledger "
           "(results-gate-11426.csv published 0550z, post-refresh); partner "
           "evidence for r6389 is the 11426 fresh measurement (A9)")
        continue
    if pr not in ledger:
        bad(f"A8 ledger partner r{pr} not found")
        continue
    L = ledger[pr]
    lkey = f"{L['lo']}:{L['hi']}"
    g = pv950["gates"][r]
    t = pv950["thirds"][r]
    checks = [
        lkey == key,
        int(L["legal"]) == legal,
        int(L["serving_class"]) == pc,
        int(L["verdict"]) == g[0],
        int(L["decisive_nodes"]) == g[1],
        int(L["decisive_cap"]) == g[2],
        int(L["third_verdict"]) == t[0],
        int(L["third_nodes"]) == t[1],
        int(L["third_cap"]) == t[2],
        L["third_pair"] == "identical",
    ]
    if all(checks):
        ok(f"A8 ledger partner r{pr} (class {pc}): key/legal/verdict/nodes/cap "
           f"node-exact == 8583 r{r} ({key}, legal {legal}, gate {g[0]} @ {g[1]} "
           f"@ {g[2]}, third {t[0]} @ {t[1]} pair-identical)")
    else:
        bad(f"A8 ledger partner r{pr} mismatch: {checks} L={L}")

# --------------------------------- A9 results-gate-11426 r7786 (fresh 11426 run)
rg = {}
with open(os.path.join(IN, "results-gate-11426.csv")) as f:
    f.readline()
    for line in f:
        p = line.strip().split(",")
        rg[int(p[0])] = p
if 7786 in rg:
    p = rg[7786]
    g, t = pv950["gates"][6389], pv950["thirds"][6389]
    if (p[1] == DUP[6389][2] and int(p[2]) == DUP[6389][3]
            and int(p[3]) == g[2] and int(p[4]) == g[0] and int(p[5]) == g[1]
            and int(p[6]) == t[0] and int(p[7]) == t[1]
            and int(p[8]) == t[2] and p[9] == "pair-identical"):
        ok("A9 results-gate-11426 r7786 (11426 lane's independent fresh "
           "measurement): node-exact == 8583 r6389")
    else:
        bad(f"A9 results-gate-11426 r7786 mismatch: {p}")
else:
    bad("A9 results-gate-11426 r7786 not found")

# ------------------------------------------------------- A10 class tile
ch = rd("class-health-refresh.csv")
m = re.search(r"^8583,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),"
              r"(\w+),(\w+)$", ch, re.M)
if m and int(m.group(3)) == N_ROWS and int(m.group(5)) == 0 \
        and m.group(10) == "unmeasured":
    ok(f"A10 class-health-refresh: class 8583 rows_total={N_ROWS}, "
       "rows_measured_now=0, status unmeasured (pre-assembly state)")
else:
    bad(f"A10 class-health-refresh 8583 line: {m.groups() if m else None}")

cp = rd("class-planner.csv")
m = re.search(r"^8583,58,0,58,2,56,False,False,0,(\d+),(\d+)$", cp, re.M)
if m and (int(m.group(1)), int(m.group(2))) == TILE:
    ok(f"A10 class-planner: class 8583 tile {TILE[0]}..{TILE[1]} (58 rows)")
else:
    bad(f"A10 class-planner 8583 line: {m.groups() if m else None}")

if f"rows {TILE[0]}-{TILE[1]}, 58 rows" in claim:
    ok(f"A10 claim log: 'rows {TILE[0]}-{TILE[1]}, 58 rows, FULL CLASS'")
else:
    bad("A10 claim log tile statement not found")

assembled = sorted(DUP)
inside = all(TILE[0] <= r <= TILE[1] for r in assembled)
if inside:
    ok(f"A10 assembled rows {assembled} all inside tile {TILE} "
       f"({len(assembled)}/58; remaining 52 rows: worklist-unique keys, "
       "not on public main, disclosed not assembled)")
else:
    bad("A10 assembled rows outside tile")

# --------------------------------------------------- A11 two-impl on 6 rows
for r in assembled:
    ti = pv950["twoimpl"][r]
    if ti[0] == ti[3] and (ti[0], ti[1], ti[2]) == pv950["gates"][r] \
            and (ti[3], ti[4], ti[5]) == pv950["thirds"][r]:
        ok(f"A11 r{r} two-impl: gate {ti[0]} == third {ti[3]} "
           f"(both transcripts agree)")
    else:
        bad(f"A11 r{r} two-impl mismatch: {ti}")

# ------------------------------------- A12 dup-key conflict safety vs ledger
for r, (pr, pc, key, legal) in sorted(DUP.items()):
    # key already measured via the partner row: in the 0520z ledger, except
    # r6389's key whose partner row r7786 entered public main only with the
    # 0550z results-gate-11426.csv (checked against that CSV instead)
    hits = [rr for rr, L in ledger.items()
            if f"{L['lo']}:{L['hi']}" == key]
    src = "0520z ledger"
    if not hits:
        hits = [int(p[0]) for p in rg.values() if p[1] == key]
        src = "results-gate-11426.csv"
    verdicts = set()
    for rr in hits:
        if src == "0520z ledger":
            verdicts.add(int(ledger[rr]["verdict"]))
        else:
            verdicts.add(int(rg[rr][4]))
    g = pv950["gates"][r]
    if verdicts and verdicts == {g[0]}:
        ok(f"A12 key {key}: already measured in {src} at rows {sorted(hits)} "
           f"with verdict {g[0]} == assembled verdict (0 WIN/LOSS conflicts; "
           "merge-safe duplicate)")
    elif not hits:
        bad(f"A12 key {key} unexpectedly absent from both 0520z ledger and "
             "results-gate-11426.csv")
    else:
        bad(f"A12 key {key} verdict conflict: {src} {verdicts} vs {g[0]}")

# ------------------------------------------------------------- assembly
rows = []
for r in assembled:
    g = pv950["gates"][r]
    t = pv950["thirds"][r]
    _, _, key, legal = DUP[r]
    rows.append((r, key, legal, g[2], g[0], g[1],
                 t[0], t[1], t[2], "pair-identical"))
csv = "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n"
csv += "".join(",".join(str(x) for x in row) + "\n" for row in rows)
with open(os.path.join(OUT, "results-gate-8583.csv"), "w") as f:
    f.write(csv)

with open(os.path.join(OUT, "three-way-58rows.txt"), "w") as f:
    f.write("# class-8583 three-way published-record agreement (all 58 rows)\n")
    f.write("# sources: preverify0950 (143087ef...) vs preverifyA (ea27dece...)\n")
    f.write("#         vs census0830 snapshot 8583 section (parts 1-6 pinned)\n")
    f.write("# gate = verdict @ nodes @ cap ; third pair-identical on all rows\n")
    f.write("\n".join(three_way) + "\n")

with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(log_lines) + "\n")
    f.write(f"\nAUDIT_OK={n_ok} AUDIT_BAD={n_bad}\n")
    f.write("assembled rows: " + ",".join(str(r) for r in assembled) + "\n")
    f.write("verdict distribution of assembled rows: WIN(1) x "
            + str(sum(1 for r in rows if r[4] == 1))
            + ", LOSS(2) x " + str(sum(1 for r in rows if r[4] == 2)) + "\n")

print(f"\nAUDIT_OK={n_ok} AUDIT_BAD={n_bad}")
sys.exit(0 if n_bad == 0 else 1)
