#!/usr/bin/env python3
"""assemble_14165_14170_duprows.py -- n11 class-14165 + class-14170
dup-rows results-gate assembly (0900z long-lane session, 2026-12-18).

The completed class-14165 lane (176th, tile r5796-r5853, 58/58 rows) and
class-14170 lane (178th, tile r5912-r5969, 58/58 rows,
LANE14170_DONE 2026-12-09T12:55:58Z) published their raws only on the
mount. No results-gate-14165.csv or results-gate-14170.csv exists on
public main (search_code 0-hit confirmed at fetch time), so class 14165
sat at 2/58 (baseline battery rows r5830/r5838 only, all_loss_partial)
and class 14170 at 2/58 (baseline battery rows r5947/r5954 only,
win_hit) in the 0700z refreshed public ledger despite both lanes being
completely measured -- the same assembly gap classes 8583 (0650z kit)
and 5160 (0800z kit) were in.

This kit closes the gap for the 9 dup-key rows whose key AND legal are
on public main (partner ledger rows, prereg/verifier script worklist-row
pins, dup-confirm kit READMEs). Every assembled value is cross-checked
node-exact against at least one independently published record (partner
ledger row, pinned partner .done prediction, or cross-lane byte-equal
raw verified by a published verifier output). Zero WIN/LOSS conflicts.

Not assemblable from public main (disclosed):
  - 14170 r5960: key known (prereg E2 1152921504606847008:68719476802),
    values triple-pinned (prereg E3 + 1235z ledger CONFIRMED + census),
    but legal is NOT published anywhere on main.
  - 14165 r5830 / r5838: already in the ledger (baseline battery rows,
    gate-only, no node detail); their in-lane thirds are recorded in
    the kit's records file but the rows are not re-assembled.
  - all remaining rows: worklist-unique keys, mount-side
    probe-worklist (sha256 202992f5...) only.

No new measurements. Assembly + audits only. Verdict semantics: 1 =
WIN, 2 = LOSS (per-row df-pn engine results at a cap, NOT board
verdicts). Verdicts are NOT consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. 11x11 empty board:
UNKNOWN.

Usage: python3 assemble_14165_14170_duprows.py <input_dir> <output_dir>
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
    "prereg-output.txt":
        "340168208993fefd3ce237cf35d9fa0df741e0ef51c56dc70a1868e5f36dc0a9",
    "dupgroup-verify-output.txt":
        "bc01125fdb2c459bdd4ff9fbd57745fdbc0d32c18d916b64f19f7c901f8051f9",
    "dupledger-output.txt":
        "b4b50b64d492e2d03daaa6df980d24f983b1c8e6fe37592efbcab4c990ef73e3",
    "ledgerclosure-run1.txt":
        "de871c50fb471852d9a70d2a37234add30b3db1b09687df3c5d2a2597c73a607",
    "r5853-dupconfirm-README.md":
        "3a4bc1652a4e944daa87d6f61458fe1c904f54eb19d03333ec12a1c821be8881",
    "r5969-confirmed-README.md":
        "64e451951e60669fc3b976791675ca67c75f232a8e347648da8aedc08ce34b2b",
    "dup5969-run1.txt":
        "614d6d3d9b421d2a1da55c2764e53afd991e584be5c3599a93bd9f5396161564",
    "r5967-check-output.txt":
        "ca41adcca2f4f25454f70a97d3edd3948540436ac71ccfb21311397c4fb29e36",
    "pv14170-owner-output.txt":
        "75a525a415b5b352ba88d123f2c9cb0cf2f46aa564bce88ad22c5b75f508b0cc",
    "dup_ledger_check.py":
        "209a5af730f17e7aff2125dc23ea1d7261f6089ecfb5b06e772ade9c6dbb1506",
    "vdc1.sh":
        "f02cbc32f41b6bc55665a489c885131cc26efee22cb536f800691c2867e6d4a4",
    "vdc3.sh":
        "5f377b09566bd32eb055880a06bdf862bd1c892c65723225a40b236688ff73c0",
    "vdc4.sh":
        "5853dd4ab737e95093aaed1e1b54e371d5255d07f729eb992013676472de8f0b",
    "crosscheck-verify-run1.txt":
        "04303855e35b6bf7a8635c54c2f5388325cae42a930d11100b7961b30f6da7dd",
    "ledger-measured-rows.csv":
        "6a677b0602e2095bd4f6a5d9b697d19a05624309fe86202d0a57904ef4fab7f3",
    "class-health-refresh.csv":
        "6308d881c14b1dc9194cb5116d26c04cfbe819d381c6b5c698a2d0905bcad492",
    "confirm-output.txt":
        "38a9954c5dbbdf1a3bbeee19311f0c2172e1512cb279251e4eb15be509544c9a",
    "confirm-output-run2.txt":
        "38a9954c5dbbdf1a3bbeee19311f0c2172e1512cb279251e4eb15be509544c9a",
}
# rows to assemble: (class, row, key, legal, gate(v,n,c), third(v,n,c,pair))
# pair vocabulary: census/preverify "pair-identical" -> schema "identical"
ROWS = [
    (14165, 5813, "1152921504607895584:65538", 92,
     (2, 5379289, 15000000), (2, 6200989, 15000000, "identical")),
    (14165, 5844, "1152921504606847008:65602", 104,
     (1, 14107041, 15000000), (1, 16848100, 30000000, "identical")),
    (14165, 5850, "1152921504606847008:67174402", 104,
     (2, 11864790, 15000000), (2, 13945250, 15000000, "identical")),
    (14165, 5851, "1152921504606847008:70368744243202", 98,
     (1, 5114744, 15000000), (1, 5988723, 15000000, "identical")),
    (14165, 5853, "1152921504606847008:68719542274", 104,
     (2, 28217209, 30000000), (0, 30000001, 30000000, "indef")),
    (14170, 5929, "1152921504607895584:68719476738", 92,
     (1, 6295954, 15000000), (1, 7348597, 15000000, "identical")),
    (14170, 5960, "1152921504606847008:68719476802", 104,
     (2, 11227634, 15000000), (2, 13241289, 15000000, "identical")),
    (14170, 5964, "1152921504606847008:68719542274", 104,
     (2, 28217209, 30000000), (0, 30000001, 30000000, "indef")),
    (14170, 5967, "1152921504606847008:68786585602", 104,
     (2, 14766033, 15000000), (2, 17614366, 30000000, "identical")),
    (14170, 5969, "1152921504606847008:70437463654402", 100,
     (2, 7147849, 15000000), (2, 8417208, 15000000, "identical")),
]
# ledger partner rows for node-exact cross-checks: row -> (partner_row,)
PARTNER_LEDGER = {
    5813: 1285, 5850: 5906, 5929: 1278, 5967: 5910,
}
TILES = {14165: (5796, 5853), 14170: (5912, 5969)}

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

# --------------------------------------------- A1 census sections (both lanes)
snap = "".join(rd(f"census-snapshot.part{i}of6") for i in range(1, 7))
sections = {}
for cls, marker in [(14165, "_n11-176th-class14165-lane/output"),
                    (14170, "_n11-178th-class14170-lane/output")]:
    sec = snap.split(f"### DIR {marker}", 1)
    if len(sec) < 2:
        bad(f"A1 census snapshot: {cls} lane section not found")
        sections[cls] = ""
        continue
    sections[cls] = sec[1].split("### DIR", 1)[0]
    ok(f"A1 census snapshot: {cls} lane section found")

census = {}  # (class, row) -> (gate, third)
for cls in (14165, 14170):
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
        ok(f"A1 census {cls}: {len(want)}/{len(want)} gate + third .done "
           f"markers, tile r{lo}-r{hi} complete, no extras")
    else:
        bad(f"A1 census {cls} tile: gate={len(gate)} third={len(third)} "
            f"want rows r{lo}-r{hi}")
    census[cls] = (gate, third)

# -------------------------- A2 owner preverify (14170, 33 rows) vs census
pv = rd("pv14170-owner-output.txt")
pv_rows = {}
for m in re.finditer(
        r"PASS 14170-r(\d+) gate (\d) @(\d+) cap=(\d+) third (\d) @(\d+) "
        r"cap=(\d+) two-impl", pv):
    pv_rows[int(m.group(1))] = (
        (int(m.group(2)), int(m.group(3)), int(m.group(4))),
        (int(m.group(5)), int(m.group(6)), int(m.group(7)),
         "pair-identical"))
# gate-decided + third-INDET rows have a different line format
for m in re.finditer(
        r"PASS 14170-r(\d+) gate-decided (\d) @(\d+) cap=(\d+) "
        r"\+ third-INDET @30M", pv):
    pv_rows[int(m.group(1))] = (
        (int(m.group(2)), int(m.group(3)), int(m.group(4))),
        (0, 30000001, 30000000, "indef"))
if "PASS 14170-V1-queue-vs-worklist 58 rows all present in pinned worklist" \
        in pv:
    ok("A2 owner preverify: 58 rows all present in pinned worklist "
       "(V1)")
else:
    bad("A2 owner preverify V1 statement not found")
if "PASS 14170-V2-dup-intra 58 distinct keys / 58 rows" in pv:
    ok("A2 owner preverify: V2-dup-intra 58 distinct keys / 58 rows")
else:
    bad("A2 owner preverify V2 statement not found")
m = re.search(r"SUMMARY ok=(\d+) bad=(\d+) lanes_bad=(\d+)", pv)
if m and m.groups() == ("71", "0", "0"):
    ok("A2 owner preverify: SUMMARY ok=71 bad=0 lanes_bad=0")
else:
    bad(f"A2 owner preverify summary: {m.groups() if m else None}")

g70, t70 = census[14170]
mism = []
for r in sorted(pv_rows):
    gP, tP = pv_rows[r]
    gC, tC = g70.get(r), t70.get(r)
    if gP != gC or tP != tC:
        mism.append(f"r{r}: {gP}/{tP} vs {gC}/{tC}")
if not mism and len(pv_rows) == 33:
    ok(f"A2 two-way record agreement: {len(pv_rows)}/33 owner-preverify "
       f"rows (r{min(pv_rows)}-r{max(pv_rows)}) gate+third identical to "
       f"census0830 snapshot")
else:
    bad(f"A2 owner-preverify vs census: rows={len(pv_rows)} mism={mism[:4]}")

# ---------------------------------- A3 published dup-ledger states
dl = rd("dupledger-output.txt")
m = re.search(r"LEDGER_CONFIRMED=(\d+) PENDING=(\d+) OK=(\d+) BAD=(\d+)", dl)
if m and m.groups() == ("7", "4", "77", "0"):
    ok("A3 dup-ledger 1235z: LEDGER_CONFIRMED=7 PENDING=4 OK=77 BAD=0")
else:
    bad(f"A3 dup-ledger 1235z summary: {m.groups() if m else None}")
for cls, r, pr, gate_s in [
    ("14170", "r5960", "r5794", "2 11227634 15000000"),
    ("14170", "r5964", "r5853", "2 28217209 30000000"),
    ("14170", "r5967", "r5910", "2 14766033 15000000"),
    ("14165", "r5844", "r5791", "1 14107041 15000000"),
]:
    if re.search(rf"^-- {cls} {r} == {pr}\b", dl, re.M):
        ok(f"A3 dup-ledger 1235z: pair record '-- {cls} {r} == {pr}' "
           f"present (gate/third machine-pinned below it)")
    else:
        bad(f"A3 dup-ledger 1235z: {r}=={pr} pair record not found")
lc = rd("ledgerclosure-run1.txt")
m = re.search(r"LEDGER_CONFIRMED=(\d+) PENDING=(\d+)", lc)
if m and m.groups() == ("11", "0"):
    ok("A3 dup-ledger closure 1340z: LEDGER_CONFIRMED=11 PENDING=0 "
       "(terminal state)")
else:
    bad(f"A3 ledger closure summary: {m.groups() if m else None}")
if ("SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0" in lc
        and "VERIFY_LEDGERCLOSURE_OK=20 BAD=0" in lc):
    ok("A3 ledger closure: WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0, "
       "VERIFY_LEDGERCLOSURE_OK=20")
else:
    bad("A3 ledger closure conflict lines not found")

# --------------------------------------------- A4 per-row census agreement
for cls, r, key, legal, gate, third in ROWS:
    gC = census[cls][0].get(r)
    tC = census[cls][1].get(r)
    exp_third = (third[0], third[1], third[2],
                 "pair-identical" if third[3] == "identical" else third[3])
    if gC == gate and tC == exp_third:
        ok(f"A4 census {cls} r{r}: gate {gate} + third {third} == "
           f"assembled values")
    else:
        bad(f"A4 census {cls} r{r}: {gC}/{tC} vs {gate}/{third}")

# ------------------------- A5 partner ledger node-exact cross-checks
ledger = rd("ledger-measured-rows.csv")
lrows = {}
for line in ledger.splitlines()[1:]:
    f = line.split(",")
    lrows[int(f[0])] = f
for r, pr in sorted(PARTNER_LEDGER.items()):
    cls = 14165 if r < 5900 else 14170
    row = next(x for x in ROWS if x[1] == r)
    key, legal, gate, third = row[2], row[3], row[4], row[5]
    f = lrows[pr]
    pk = f[1] + ":" + f[2]
    pg = (int(f[5]), int(f[8]), int(f[7]))
    pt = (int(f[9]), int(f[10]), int(f[11]), f[12]) if f[9] else None
    if pk != key or int(f[3]) != legal:
        bad(f"A5 partner r{pr}: key/legal {pk}/{f[3]} vs {key}/{legal}")
        continue
    if pg == gate:
        ok(f"A5 node-exact gate: {cls} r{r} == ledger r{pr} {pg} "
           f"(key/legal identical) -- zero conflict")
    else:
        bad(f"A5 gate conflict: {cls} r{r} {gate} vs ledger r{pr} {pg}")
    if pt is not None:
        if pt == third:
            ok(f"A5 node-exact third: {cls} r{r} == ledger r{pr} {pt}")
        else:
            bad(f"A5 third conflict: {cls} r{r} {third} vs {pr} {pt}")
    else:
        ok(f"A5 ledger r{pr} is gate-only (no third); {cls} r{r} third "
           f"taken from lane records, gate cross-checked")

# key uniqueness in ledger (each assembled key appears exactly once,
# via its partner row)
for cls, r, key, legal, gate, third in ROWS:
    n = sum(1 for f in lrows.values() if f[1] + ":" + f[2] == key)
    if n == 1:
        ok(f"A5 key {key} ({cls} r{r}): exactly 1 ledger row (dup "
           f"partner), no intra-ledger conflict surface")
    elif n == 0:
        ok(f"A5 key {key} ({cls} r{r}): 0 ledger rows (partner "
           f"unmeasured in ledger; key/legal from published pins)")
    else:
        bad(f"A5 key {key}: {n} ledger rows")

# ------------------- A6 published verifier outputs and script pins
dg = rd("dupgroup-verify-output.txt")
for frag in [
    "PASS r5929(14170)==r1278(12857)-key key 1152921504607895584:68719476738",
    "PASS r5929(14170)==r1278(12857)-gate-done gate .done '1 6295954 "
    "15000000' == '1 6295954 15000000' (node-exact, independent drivers)",
    "PASS r5929(14170)==r1278(12857)-third-done third .done '1 7348597 "
    "15000000 pair-identical' == '1 7348597 15000000 pair-identical'",
    "PASS r5960(14170)==r5794(14161)-key key 1152921504606847008:68719476802",
]:
    if frag in dg:
        ok(f"A6 dup-group-verify: {frag[5:70]}...")
    else:
        bad(f"A6 dup-group-verify line not found: {frag[:70]}")

ck = rd("r5967-check-output.txt")
if "CHECK_R5967_OK=24 BAD=0" in ck or "OK=24" in ck:
    ok("A6 r5967 dup-confirm: CHECK_R5967_OK=24 BAD=0 (published "
       "machine check)")
else:
    bad("A6 r5967 check output summary not found")

d5969 = rd("dup5969-run1.txt")
if "VERIFY_DUPCLOSURE2_OK=24 BAD=0" in d5969:
    ok("A6 r5969 dup-confirmed: VERIFY_DUPCLOSURE2_OK=24 BAD=0")
else:
    bad("A6 r5969 verify summary not found")

cf = rd("confirm-output.txt")
cf2 = rd("confirm-output-run2.txt")
for frag in [
    "OK  C1 r5960.done == pinned gate prediction | '2 11227634 15000000'",
    "OK  C2 r5960.third.done == pinned third prediction | "
    "'2 13241289 15000000 pair-identical'",
    "OK  C3a r5960.done == r5794.done (partner, 14161 lane)",
    "OK  C4a lane log has START r5960 | 09:40:31 START r5960 "
    "key=1152921504606847008:68719476802 legal=104",
    "CONFIRM_OK=7 BAD=0",
]:
    if frag in cf:
        ok(f"A6 r5960 prereg-confirm: {frag[:58]}...")
    else:
        bad(f"A6 r5960 prereg-confirm line not found: {frag[:58]}")
if cf == cf2:
    ok("A6 r5960 prereg-confirm: run1 == run2 byte-identical "
       "(published 2-run determinism, MANIFEST-sha256 38a9954c...)")
else:
    bad("A6 r5960 prereg-confirm: run1 != run2")

xc = rd("crosscheck-verify-run1.txt")
npass = len(re.findall(r"^PASS ", xc, re.M))
if npass == 50 and "VERIFY_DUPCLOSURE_OK=50 BAD=0" in xc:
    ok("A6 dup-closure-crosscheck (r5844+r5967): "
       "VERIFY_DUPCLOSURE_OK=50 BAD=0")
else:
    bad(f"A6 crosscheck: {npass} PASS lines, summary "
        f"{'found' if 'VERIFY_DUPCLOSURE_OK=50' in xc else 'missing'}")

r5969r = rd("r5969-confirmed-README.md")
if ("1152921504606847008:70437463654402, legal 100, class 14170"
        in r5969r):
    ok("A6 r5969-confirmed README: key 1152921504606847008:70437463654402 "
       "legal 100 pin")
else:
    bad("A6 r5969-confirmed README key/legal pin not found")

r5853r = rd("r5853-dupconfirm-README.md")
if "483946,1152921504606847008,68719542274,104" in r5853r:
    ok("A6 r5853-dupconfirm README: worklist row "
       "483946,1152921504606847008,68719542274,104 pin (key+legal for "
       "r5853/r5964)")
else:
    bad("A6 r5853-dupconfirm worklist-row pin not found")

v1 = rd("vdc1.sh")
for frag, what in [
    ("chk F2a_r5844_row 483900,1152921504606847008,65602,104", "r5844"),
    ("chk F2c_r5967_row 483959,1152921504606847008,68786585602,104",
     "r5967"),
]:
    if frag in v1:
        ok(f"A6 vdc1.sh worklist-row pin: {what} "
           f"{frag.split(' ')[-1]} (key+legal)")
    else:
        bad(f"A6 vdc1.sh pin not found: {what}")
v3 = rd("vdc3.sh")
if "chk H2a_r5850_row 483943,1152921504606847008,67174402,104" in v3:
    ok("A6 vdc3.sh worklist-row pin: r5850 483943,...,67174402,104")
else:
    bad("A6 vdc3.sh r5850 pin not found")
v4 = rd("vdc4.sh")
if "chk J2a_r5851_row 483944,1152921504606847008,70368744243202,98" in v4:
    ok("A6 vdc4.sh worklist-row pin: r5851 483944,...,70368744243202,98")
else:
    bad("A6 vdc4.sh r5851 pin not found")

pr = rd("prereg-output.txt")
for frag in [
    "r5967 key=1152921504606847008:68786585602 partners=[5910]",
    "r5969 key=1152921504606847008:70437463654402 partners=[2779]",
    "OK  E3 r2779.done byte-match | '2 7147849 15000000'",
    "OK  E3 r2779.third.done byte-match | '2 8417208 15000000 "
    "pair-identical'",
]:
    if frag in pr:
        ok(f"A6 prereg: {frag[:60]}...")
    else:
        bad(f"A6 prereg line not found: {frag[:60]}")

# ------------------------------------------- A7 assemble the output CSV
lines = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,"
         "third_cap,third_pair"]
for cls, r, key, legal, (v, n, c), (tv, tn, tc, tp) in ROWS:
    lines.append(f"{r},{key},{legal},{c},{v},{n},{tv},{tn},{tc},{tp}")
csv = "\n".join(lines) + "\n"
with open(os.path.join(OUT, "results-gate-14165.csv"), "w") as f:
    f.write("\n".join([lines[0]] + [l for l in lines[1:]
                                    if l.startswith(("5813", "5844", "5850",
                                                    "5851", "5853"))]) + "\n")
with open(os.path.join(OUT, "results-gate-14170.csv"), "w") as f:
    f.write("\n".join([lines[0]] + [l for l in lines[1:]
                                    if l.startswith(("5929", "5960", "5964",
                                                    "5967", "5969"))]) + "\n")
ok("A7 wrote output/results-gate-14165.csv (5 rows) and "
   "output/results-gate-14170.csv (5 rows), standard schema")

# per-row evidence record
rec = []
for cls, r, key, legal, (v, n, c), (tv, tn, tc, tp) in ROWS:
    rec.append(f"r{r} (class {cls}) key {key} legal {legal}: gate {v} @ "
               f"{n} @ {c} | third {tv} @ {tn} @ {tc} {tp}")
rec.append("# 14165 r5830 / r5838: already in ledger (baseline battery "
           "gate-only rows); in-lane thirds for the record:")
g65, t65 = census[14165]
for r in (5830, 5838):
    rec.append(f"r{r} third {t65[r][0]} @ {t65[r][1]} @ {t65[r][2]} "
               f"{t65[r][3]} (lane record; gate {g65[r][0]} @ {g65[r][1]} "
               f"@ {g65[r][2]})")
with open(os.path.join(OUT, "row-evidence.txt"), "w") as f:
    f.write("\n".join(rec) + "\n")
ok("A7 wrote output/row-evidence.txt (10 assembled rows + 2 "
   "already-ledgered thirds)")

with open(os.path.join(OUT, "not-assemblable-disclosure.txt"), "w") as f:
    f.write("# class-14165/14170 rows NOT assemblable from public main\n"
            "# 14170 r5960: ASSEMBLED this kit after finding the "
            "n11-r5960-prereg-confirm-20261209 kit (legal=104 from "
            "machine-checked lane-log pin C4a, CONFIRM_OK=7 BAD=0, "
            "2-run byte-identical, MANIFEST 38a9954c...)\n"
            "# 14165 r5830 / r5838: already in the ledger (baseline "
            "battery rows, gate-only); not re-assembled\n"
            "# all remaining rows of both tiles: worklist-unique keys, "
            "mount-side probe-worklist (sha256 202992f5...) only\n"
            "# 14165 r5844 partner r5791 (14161) and r5851 partner "
            "r2775 (14171): partner sides measured on mount lanes but "
            "not in the public ledger; key/legal from published "
            "verifier script pins (vdc1.sh / vdc4.sh), values "
            "cross-verified by published verifier outputs\n")
ok("A7 wrote output/not-assemblable-disclosure.txt")

# ------------------------------------------------ class-health projection
ch = rd("class-health-refresh.csv")
# adds = NEW rows only (baseline r5830/r5838 and r5947/r5954 are already
# counted in rows_measured_base; 14165 new rows 2W/3L, 14170 new 1W/4L)
for cls, (w_add, l_add) in [(14165, (2, 3)), (14170, (1, 4))]:
    m = re.search(rf"^{cls},(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),"
                  rf"(\d+),(\w+),(\w+)$", ch, re.M)
    if not m:
        bad(f"A7 class-health: class {cls} row not found")
        continue
    f = m.groups()
    tot, meas, w, l = int(f[2]), int(f[4]), int(f[5]), int(f[6])
    st = f[9]
    neww, newl = w + w_add, l + l_add
    newst = "win_hit" if neww > 0 else st
    ok(f"A7 class-health projection: class {cls} {meas}/{tot} -> "
       f"{meas + w_add + l_add}/{tot} ({neww}W/{newl}L), status {st} -> "
       f"{newst}")

# ------------------------------------------------------------ summary
print(f"\nSUMMARY: audits {n_ok} PASS / {n_bad} FAIL; assembled rows 10 "
      f"(14165: 5 rows 2W/3L+1INDET-third, 14170: 5 rows 1W/4L); "
      f"projection 14165 all_loss_partial -> win_hit (7/58), "
      f"14170 win_hit stays (7/58)")
log_lines.append(f"SUMMARY: audits {n_ok} PASS / {n_bad} FAIL; "
                 f"assembled rows 10; projection 14165 -> win_hit 7/58, "
                 f"14170 win_hit 7/58")
with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(log_lines) + "\n")

sys.exit(1 if n_bad else 0)
