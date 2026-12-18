#!/usr/bin/env python3
"""assemble_5160_duprows.py -- n11 class-5160 dup-rows results-gate assembly
(0800z long-lane session, 2026-12-18).

The completed class-5160 lane (167th lane, LANE5160_DONE 2026-12-09T10:10:31Z,
55/55 rows r1396-r1450, gate 41 WIN / 14 LOSS / 0 INDET, third 40 WIN / 13 LOSS
/ 2 INDET, two-impl closed 53/53 resolved-third rows, closeout preverify
174 OK / 0 BAD) published its raws only on the mount. No
results-gate-5160.csv exists on public main, so class 5160 sat FULLY
unmeasured (0/55) in the refreshed public ledger (0520z and 0700z editions)
despite being completely measured -- the same assembly-gap situation class
8583 was in before the 0650z dup-rows kit.

This kit closes the assembly gap for the 1 dup-key row whose partner is now
measured: r1415 == r2558 (class 8247, measured by the 222nd class-8247 lane
harvest kit 1420z 2026-12-16, which itself discharged the r1415 backward-pin
obligation with PIN_CHECK PASS=10 BAD=0). The other 2 dup rows
(r1416 == r3625, r1430 == r2464) have partners still UNMEASURED in the 0700z
ledger, and the remaining 52 rows have worklist-unique keys that exist only
in the mount-side probe-worklist; both groups are disclosed as
not-assemblable from public main.

No new measurements. Assembly + audits only, from published main data:
  the closeout preverify transcript and the 0830Z census snapshot's 5160
  lane section are cross-checked on ALL 55 rows (two-way published-record
  agreement), then r1415 is assembled with key/legal from the partner
  ledger row and the pin header of the published backward-pin discharge
  checker, node-exact cross-checked against the partner measurement.

Verdict semantics: 1 = WIN, 2 = LOSS (per-row df-pn engine results at a
cap, NOT board verdicts). Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
11x11 empty board: UNKNOWN.

Usage: python3 assemble_5160_duprows.py <input_dir> <output_dir>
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
# MANIFEST-sha256 files. class-planner.csv is staged with CRLF line endings
# preserved (its published blob is CRLF; sha256 below is of the CRLF bytes).
PINS = {
    "preverify5160-output.txt":
        "d7af017c4aa200b7fda4465c14d779e627859872099d8caaed0589cb8fc511b3",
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
    "results-gate-8247.csv":
        "1c8dfa43273c3d63ca5ffa29858894d4ae2a2db502b47c959833cd4524b3d419",
    "pin_run1.txt":
        "0c6f4816f6f665617727ff4b7a28faf36f10a6f3641b0f2d264a8c48509b5b21",
    "check_r2558_pin.sh":
        "a18cdd3c412b1cbbbf8815f3d5fefb584dc747fba7f74f66313e4d6d7f74c686",
    "ledger-measured-rows.csv":
        "6a677b0602e2095bd4f6a5d9b697d19a05624309fe86202d0a57904ef4fab7f3",
    "class-health-refresh.csv":
        "6308d881c14b1dc9194cb5116d26c04cfbe819d381c6b5c698a2d0905bcad492",
    "class-planner.csv":
        "73d89c3b746e5d42e63e82bf9e46e31b4d62f283e2337fa59aba232e9d21706b",
}

# the one assemblable dup row: (row, partner_row, partner_class, key, legal)
DUP = (1415, 2558, 8247, "1153485897669279744:0", 86)
# dup rows whose partners are still unmeasured in the 0700z ledger
PENDING = [(1416, 3625), (1430, 2464)]
TILE = (1396, 1450)  # class 5160 row tile
N_ROWS = 55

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

# --------------------------------------------- A1 parse the preverify transcript
text = rd("preverify5160-output.txt")
m = re.search(r"PREVERIFY_OK=(\d+) PREVERIFY_BAD=(\d+)", text)
if m and int(m.group(1)) == 174 and int(m.group(2)) == 0:
    ok("A1 preverify5160: PREVERIFY_OK=174 PREVERIFY_BAD=0")
else:
    bad(f"A1 preverify5160 summary: {m.groups() if m else None}")

s3 = {int(r): (int(v), int(n), int(c)) for r, v, n, c in re.findall(
    r"^S3 ok: r(\d+) gate (\d) @ (\d+) @ (\d+):", text, re.M)}
if len(s3) == N_ROWS:
    ok(f"A1 preverify5160: {N_ROWS}/55 S3 gate rows parsed (r{min(s3)}-r{max(s3)})")
else:
    bad(f"A1 preverify5160 S3 rows: {len(s3)}")

# S4 normal rows: "S4 ok: rN third V @ N @ C: ... pair-identical"
s4 = {}
for mm in re.finditer(
        r"^S4 ok: r(\d+) third (\d) @ (\d+) @ (\d+): ([^\n]*?)pair-identical",
        text, re.M):
    s4[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)),
                             int(mm.group(4)), "pair-identical")
# S4 INDEF rows: "third.done 0 30000001 30000000 indef"
for mm in re.finditer(
        r"^S4 ok: r(\d+) third INDEF: .*?third\.done (\d) (\d+) (\d+) indef",
        text, re.M):
    s4[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)),
                             int(mm.group(4)), "indef")
if len(s4) == N_ROWS:
    ok(f"A1 preverify5160: {N_ROWS}/55 S4 third rows parsed "
       f"({sum(1 for v in s4.values() if v[3] == 'pair-identical')} "
       f"pair-identical + {sum(1 for v in s4.values() if v[3] == 'indef')} indef)")
else:
    bad(f"A1 preverify5160 S4 rows: {len(s4)}")

s5ok = len(re.findall(r"^S5 ok: r(\d+) two-impl agreement:", text, re.M))
s5note = len(re.findall(r"^S5 note: r(\d+)", text, re.M))
if s5ok == 53 and s5note == 2:
    ok("A1 preverify5160: 53 S5 two-impl agreements + 2 S5 notes (open rows)")
else:
    bad(f"A1 preverify5160 S5: ok={s5ok} note={s5note}")

if ("S8 ok: dup map r1396..r1450 is exactly "
        "[(1415, 2558), (1416, 3625), (1430, 2464)]"
        " (recomputed from pinned worklist)" in text):
    ok("A1 preverify5160 S8: dup map exactly "
       "[(1415,2558),(1416,3625),(1430,2464)] statement")
else:
    bad("A1 preverify5160 S8 dup-map statement not found")

pinvals = {1415: (1, 4318696, 15000000), 1416: (1, 4005442, 15000000),
           1430: (1, 3826299, 15000000)}
for r, (v, n, c) in sorted(pinvals.items()):
    if (f"this lane's r{r} values pinned: '{v} {n} {c}'") in text:
        ok(f"A1 preverify5160 S8: r{r} pinned gate '{v} {n} {c}'")
    else:
        bad(f"A1 preverify5160 S8 r{r} pin line not found")

if ("SUMMARY: gate 55 rows = 41W/14L/0I; third 55 rows = 40W/13L/2I;"
        " two-impl closed 53/53 resolved-third rows" in text):
    ok("A1 preverify5160: summary 41W/14L/0I gate, 40W/13L/2I third, "
       "53/53 two-impl closed")
else:
    bad("A1 preverify5160 summary line not found")

# ------------------------------------------ A2 census snapshot 5160 section
snap = "".join(rd(f"census-snapshot.part{i}of6") for i in range(1, 7))
sec = snap.split("### DIR _n11-167th-class5160-lane/output", 1)
if len(sec) < 2:
    bad("A2 census snapshot: 5160 lane section not found")
    sec_body = ""
else:
    sec_body = sec[1].split("### DIR", 1)[0]
    ok("A2 census snapshot: 5160 lane section found")

census_gate = {}
census_third = {}
for mm in re.finditer(r"==> r(\d+)\.done <==\n(\d) (\d+) (\d+)\n", sec_body):
    census_gate[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)),
                                      int(mm.group(4)))
for mm in re.finditer(
        r"==> r(\d+)\.third\.done <==\n(\d) (\d+) (\d+) ([a-z-]+)\n", sec_body):
    census_third[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)),
                                      int(mm.group(4)), mm.group(5))
if len(census_gate) == N_ROWS and len(census_third) == N_ROWS:
    ok(f"A2 census snapshot: {N_ROWS} gate .done + {N_ROWS} third .done markers")
else:
    bad(f"A2 census snapshot marker counts: gate={len(census_gate)} "
         f"third={len(census_third)}")
want_rows = set(range(TILE[0], TILE[1] + 1))
if set(census_gate) == want_rows and set(census_third) == want_rows:
    ok(f"A2 census snapshot: tile r{TILE[0]}-r{TILE[1]} complete "
       f"({N_ROWS} rows), no extras")
else:
    bad(f"A2 census snapshot tile: gate rows {sorted(set(census_gate))[:3]}"
        f"... vs want r{TILE[0]}-r{TILE[1]}")

# ------------------------------- A3 two-way agreement preverify vs census
two_way = []
tw_mism = []
for r in sorted(s3):
    gP, gC = s3[r], census_gate.get(r)
    tP, tC = s4[r], census_third.get(r)
    agree_g = (gP == gC)
    agree_t = (tP == tC)
    two_way.append(
        f"r{r} gate {gP[0]} @ {gP[1]} @ {gP[2]} | third "
        f"{tP[0]} @ {tP[1]} @ {tP[2]} {tP[3]} | "
        f"2way gate {'MATCH' if agree_g else 'MISMATCH'} third "
        f"{'MATCH' if agree_t else 'MISMATCH'}")
    if not (agree_g and agree_t):
        tw_mism.append(f"r{r}: {gP}/{gC} {tP}/{tC}")
if not tw_mism:
    ok(f"A3 two-way record agreement: {N_ROWS}/{N_ROWS} rows gate+third "
       f"identical across preverify5160 and census0830 snapshot")
else:
    bad(f"A3 two-way mismatches: {tw_mism[:5]}")

# ---------------------------------- A4 partner status in the 0700z ledger
ledger = rd("ledger-measured-rows.csv")
lrows = {}
for line in ledger.splitlines()[1:]:
    f = line.split(",")
    lrows[int(f[0])] = f
r, prow, pcls, key, legal = DUP
if prow in lrows:
    f = lrows[prow]
    ok(f"A4 ledger: partner r{prow} present (class {f[4]}, source "
       f"{f[15]})")
    if f[1] + ":" + f[2] == key and f[3] == str(legal):
        ok(f"A4 ledger: r{prow} key {key} legal {legal} == DUP pin")
    else:
        bad(f"A4 ledger r{prow} key/legal: {f[1]}:{f[2]} {f[3]}")
else:
    bad(f"A4 ledger: partner r{prow} MISSING")
for pr, pp in PENDING:
    if pp in lrows:
        bad(f"A4 ledger: pending partner r{pp} unexpectedly present")
    else:
        ok(f"A4 ledger: pending partner r{pp} absent "
           f"(r{pr} not assemblable yet, disclosed)")
nkey = sum(1 for f in lrows.values() if f[1] + ":" + f[2] == key)
if nkey == 1:
    ok(f"A4 ledger: key {key} appears in exactly 1 measured row "
       f"(no intra-ledger dup, no conflict surface)")
else:
    bad(f"A4 ledger: key {key} appears {nkey} times")

# class-health: 5160 currently unmeasured 0/55
# schema: class_id,root,group_third,rows_total,rows_measured_base,
#         rows_measured_now,win,loss,indef,status_base,status_now
ch = rd("class-health-refresh.csv")
m5160 = re.search(r"^5160,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),"
                  r"(\w+),(\w+)$", ch, re.M)
if m5160:
    f = m5160.groups()
    if f[2] == "55" and f[4] == "0" and f[8] == "unmeasured" \
            and f[9] == "unmeasured":
        ok(f"A4 class-health: class 5160 rows_total 55, measured_now 0, "
           f"status unmeasured (base unmeasured) -- assembly adds its first "
           f"measured row")
    else:
        bad(f"A4 class-health 5160 line: {f}")
else:
    bad("A4 class-health: class 5160 row not found")

# class-planner tile
cp = rd("class-planner.csv")
mcp = re.search(r"^5160,(\d+),(\d+),(\d+),(\d+),(\d+),(\w+),(\w+),(\d+),"
                r"(\d+),(\d+)$", cp, re.M)
if mcp:
    f = mcp.groups()
    if f[0] == "55" and f[8] == "1396" and f[9] == "1450":
        ok(f"A5 class-planner: class 5160 rows 55, tile r1396-r1450 == "
           f"preverify/census tile")
    else:
        bad(f"A5 class-planner 5160: {f}")
else:
    bad("A5 class-planner: class 5160 row not found")

# ------------------- A5 node-exact cross-check r1415 (5160) vs r2558 (8247)
# vocabulary note: the 5160-side records (preverify transcript, census
# .third.done markers) write the third pair state as "pair-identical";
# the results-gate CSV schema (and the 0700z ledger) writes "identical".
# Same state, different vocabularies; the comparison maps explicitly.
gP = s3[r]
tP = s4[r]
f = lrows[prow]
g8247 = (int(f[5]), int(f[8]), int(f[7]))       # verdict, nodes, cap
t8247 = (int(f[9]), int(f[10]), int(f[11]), f[12])
pair_map = {"pair-identical": "identical", "indef": "indef"}
if gP == g8247:
    ok(f"A5 node-exact gate: 5160 r{r} {gP} == 8247 r{prow} {g8247} "
       f"(verdict/nodes/cap) -- zero conflict")
else:
    bad(f"A5 gate conflict: 5160 r{r} {gP} vs 8247 r{prow} {g8247}")
if (tP[0], tP[1], tP[2]) == (t8247[0], t8247[1], t8247[2]) \
        and pair_map[tP[3]] == t8247[3]:
    ok(f"A5 node-exact third: 5160 r{r} {tP} == 8247 r{prow} {t8247} "
       f"(verdict/nodes/cap; pair 'pair-identical'=='identical' "
       f"vocabulary map) -- zero conflict")
else:
    bad(f"A5 third conflict: 5160 r{r} {tP} vs 8247 r{prow} {t8247}")
cg = census_gate.get(r)
ct = census_third.get(r)
if cg == g8247 and (ct[0], ct[1], ct[2]) == (t8247[0], t8247[1], t8247[2]) \
        and pair_map[ct[3]] == t8247[3]:
    ok(f"A5 census snapshot r{r} markers also node-exact vs 8247 "
       f"(three published records agree)")
else:
    bad(f"A5 census vs 8247: {cg}/{ct} vs {g8247}/{t8247}")

# ------------------------- A6 published backward-pin discharge (8247 kit)
pinrun = rd("pin_run1.txt")
if "PIN_CHECK PASS=10 BAD=0" in pinrun:
    ok("A6 8247-kit pin_run1: PIN_CHECK PASS=10 BAD=0 "
       "(published r1415 backward-pin discharge)")
else:
    bad("A6 pin_run1: PASS=10 line not found")
need_pin_lines = [
    "OK: 167th ref r1415 gate done exact [1 4318696 15000000]",
    "OK: 167th ref r1415 third done exact [1 5010375 15000000 "
    "pair-identical]",
    "OK: 167th ref r1415 facts key/legal exact",
    "OK: r2558 gate node-exact vs pin: [1 4318696 15000000]",
    "OK: r2558 third verdict=1 agrees with gate verdict 1 (two-impl)",
    "OK: r2558 third line field-for-field identical to 167th r1415 pin",
]
for ln in need_pin_lines:
    if ln in pinrun:
        ok(f"A6 pin_run1 line: {ln[4:60]}...")
    else:
        bad(f"A6 pin_run1 line not found: {ln[:60]}")

chk = rd("check_r2558_pin.sh")
mkey = re.search(r"key (\d+:\d+), legal (\d+)", chk)
if mkey and mkey.group(1) == key and int(mkey.group(2)) == legal:
    ok(f"A6 check_r2558_pin.sh header pin: key {key} legal {legal} "
       f"== assembled row key/legal")
else:
    bad(f"A6 check_r2558_pin.sh header pin: {mkey.groups() if mkey else None}")
if ("gate 15M result=1 @4,318,696" in chk
        and "third pair result=1 @5,010,375 pair-identical" in chk):
    ok("A6 check_r2558_pin.sh header pin: gate/third values == "
       "assembled row values")
else:
    bad("A6 check_r2558_pin.sh header gate/third pins not found")

# ---------------------------------------------- A7 assemble the output CSV
row, prow2, pcls2, key2, legal2 = DUP
assert (row, prow2, pcls2, key2, legal2) == (r, prow, pcls, key, legal)
v, n, c = s3[r]
tv, tn, tc, tp = s4[r]
line = (f"{row},{key},{legal},{c},{v},{n},{tv},{tn},{tc},"
        f"{'identical' if tp == 'pair-identical' else tp}")
expected = ("1415,1153485897669279744:0,86,15000000,1,4318696,"
            "1,5010375,15000000,identical")
if line == expected:
    ok(f"A7 assembled row byte-exact vs expectation: {line}")
else:
    bad(f"A7 assembled row mismatch: {line}")

csv = ("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,"
       "third_cap,third_pair\n" + line + "\n")
with open(os.path.join(OUT, "results-gate-5160.csv"), "w") as f:
    f.write(csv)
ok("A7 wrote output/results-gate-5160.csv (1 row, standard schema)")

# two-way record file
with open(os.path.join(OUT, "two-way-55rows.txt"), "w") as f:
    f.write("# class-5160 two-way published-record agreement "
            "(closeout preverify 1025z 2026-12-09 vs 0830Z planalign "
            "census snapshot 2026-12-13), all 55 rows\n")
    f.write("# gate = verdict @ nodes @ cap; third = verdict @ nodes @ "
            "cap pair-state\n")
    for ln in two_way:
        f.write(ln + "\n")
ok(f"A7 wrote output/two-way-55rows.txt ({N_ROWS} rows, "
   f"{sum(1 for l in two_way if 'MISMATCH' not in l)} fully MATCH)")

# disclosure lines
with open(os.path.join(OUT, "not-assemblable-disclosure.txt"), "w") as f:
    f.write("# class-5160 rows NOT assemblable from public main "
            "(disclosure)\n")
    f.write("# 52 worklist-unique-key rows (mount-side probe-worklist "
            "only, sha256 202992f5...): r1396-r1414, r1417-r1429, "
            "r1431-r1450\n")
    f.write("# 2 dup rows with partners still unmeasured in the 0700z "
            "ledger:\n")
    for pr, pp in PENDING:
        f.write(f"#   r{pr} == r{pp} (partner absent from ledger; "
                f"byte-check obligation from preverify S8 still pending)\n")
ok("A7 wrote output/not-assemblable-disclosure.txt "
   "(52 unique-key rows + 2 pending dup rows)")

# ------------------------------------------------------------ summary
print(f"\nSUMMARY: audits {n_ok} PASS / {n_bad} FAIL; assembled rows 1 "
      f"(r1415, WIN, two-impl closed); class 5160 projection "
      f"unmeasured -> win_hit with 1/55 rows measured (1W/0L)")
log_lines.append(f"SUMMARY: audits {n_ok} PASS / {n_bad} FAIL; "
                 f"assembled rows 1 (r1415, WIN, two-impl closed); "
                 f"class 5160 projection unmeasured -> win_hit with "
                 f"1/55 rows measured (1W/0L)")
with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(log_lines) + "\n")

sys.exit(1 if n_bad else 0)
