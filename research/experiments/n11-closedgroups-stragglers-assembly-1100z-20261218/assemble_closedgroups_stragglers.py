#!/usr/bin/env python3
"""assemble_closedgroups_stragglers.py -- n11 closed-groups stragglers
results-gate assembly (1100z long-lane session, 2026-12-18).

Systematic assemblability survey of ALL 158 rows of the 0830Z census
closed-groups registry (79 closed dup-key groups, published in the 0830z
closed-groups kit, sha-pinned below) against the 0700z refreshed public
ledger and every results-gate CSV published on public main:

  - 132 rows already in the ledger (baseline / earlier refreshes)
  -  20 rows already in published kit CSVs (0900z kit-4: 14165/14170,
     1000z kit-5: 14161/14171/34197) -- consumed by the next refresh
  -   6 rows in NEITHER -> this kit assembles them (the stragglers):
       14171 r2777, 34197 r3058, 18683 r6675/r6701/r6717/r6723

Every assembled value is cross-checked node-exact against TWO
independently published records: the 0830Z closed-groups row (owner
mount .done pair verification) and the ledger partner row sharing the
same key (verdict/decisive_nodes/third all identical). Zero WIN/LOSS
conflicts. After this kit the closed-groups assembly lane is EXHAUSTED:
all 158 rows are accounted for (machine-checked, audit A5).

Not assemblable from public main (disclosed):
  - all other unmeasured lane rows: keys live in the mount-side
    probe-worklist only (no public key source), so no further assembly
    is possible without new public key-bearing evidence.

No new measurements. Assembly + audits only. Verdict semantics: 1 =
WIN, 2 = LOSS (per-row df-pn engine results at a cap, NOT board
verdicts). Verdicts are NOT consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. 11x11 empty
board: UNKNOWN.

Usage: python3 assemble_closedgroups_stragglers.py <input_dir> <output_dir>
Exits nonzero on any audit failure. Deterministic (no time/random).
"""
import hashlib
import os
import sys

IN = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ------------------------------------------------------------- input pins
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
    "closed-groups-0830z.csv":
        "b05ecb558bf1f4f76fde7f45a834762c5c8431da81f82d83cd092471529ef139",
    "class-health-refresh.csv":
        "6308d881c14b1dc9194cb5116d26c04cfbe819d381c6b5c698a2d0905bcad492",
    "k5-results-gate-14161.csv":
        "8177d594baa8099aa707b5dde266c6afc34985d9d088a8b5b69d383598ea271a",
    "k5-results-gate-14171.csv":
        "aa3f0ca47688611cb825678f8b980a794975d7da10a5cc2630410c9506254c6a",
    "k5-results-gate-34197.csv":
        "7402dc5e883a2de973fd8f927f792efabd12dda8d2c4e7485b170be4230d7b04",
    "k4-results-gate-14165.csv":
        "8ee29c89045131bbebf8dbc20c79c1fac85c05582c51bf2de3f06c0ba33e99a8",
    "k4-results-gate-14170.csv":
        "aa2df6d476f33928038db6e3375f725b7371d64b504b052c5066fc03377e10f7",
}

# rows to assemble:
# (class, row, key, legal, gate(v,n,c), third(v,n,c,pair),
#  partner_row, partner_class)
ROWS = [
    (14171, 2777, "1152921504606847008:70368811286530", 100,
     (2, 10287374, 15000000), (2, 12166790, 15000000, "identical"),
     5911, 14168),
    (34197, 3058, "1152921504623625216:73014444032", 82,
     (2, 2875877, 15000000), (2, 3298421, 15000000, "identical"),
     1175, 34263),
    (18683, 6675, "1153203529339375616:32", 94,
     (2, 4808485, 15000000), (2, 5578960, 15000000, "identical"),
     1964, 16686),
    (18683, 6701, "1152922054379442176:32", 100,
     (2, 4223674, 15000000), (2, 4901213, 15000000, "identical"),
     6810, 19299),
    (18683, 6717, "1152921642046849024:67109376", 100,
     (2, 12132825, 15000000), (2, 14301147, 15000000, "identical"),
     6927, 20423),
    (18683, 6723, "1152921642046849024:66048", 98,
     (2, 4719242, 15000000), (2, 5449443, 15000000, "identical"),
     6869, 20417),
]
# census class-lane sections carrying the .done evidence
LANES = {
    14171: ("_n11-218th-class14171-lane/output", 2724, 2779, 56),
    34197: ("_n11-217th-class34197-lane/output", 3004, 3059, 56),
    18683: ("_n11-180th-class18683-lane/output", 6666, 6723, 58),
}
# published kit CSVs (double-count guard + survey accounting)
PUB_CSVS = [
    ("k4-results-gate-14165.csv", 14165),
    ("k4-results-gate-14170.csv", 14170),
    ("k5-results-gate-14161.csv", 14161),
    ("k5-results-gate-14171.csv", 14171),
    ("k5-results-gate-34197.csv", 34197),
]
# class-health-refresh base rows for the 3 classes:
# class -> (rows_total, rows_measured_base, win, loss, status)
CH_BASE = {
    14171: (56, 2, 2, 0, "win_hit"),
    34197: (56, 2, 2, 0, "win_hit"),
    18683: (58, 2, 1, 1, "win_hit"),
}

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


def die(msg):
    print(f"FATAL: {msg}")
    sys.exit(2)


# ------------------------------------------------------------------ A0
for fn, want in PINS.items():
    p = os.path.join(IN, fn)
    if not os.path.exists(p):
        die(f"A0 missing input {fn}")
    got = sha256_file(p)
    if got == want:
        ok(f"A0 sha256 {fn} == {want[:16]}...")
    else:
        bad(f"A0 sha256 {fn} {got} != {want}")

# ------------------------------------------------- load ledger + census
ledger = {}   # probe_order -> [fields]
with open(os.path.join(IN, "ledger-measured-rows.csv")) as f:
    hdr = f.readline().strip().split(",")
    if hdr[:5] != ["probe_order", "lo", "hi", "legal", "serving_class"]:
        die(f"unexpected ledger header {hdr}")
    for line in f:
        p = line.strip().split(",")
        ledger[int(p[0])] = p

# census: section -> {row: "v n c"} ; also section row sets for lanes
import re
sec_re = re.compile(r"^### DIR (\S+)")
ent_re = re.compile(r"^==> r(\d+)\.done <==")
val_re = re.compile(r"^([012]) (\d+) (\d+)")
census = {}   # section -> dict row -> (v, n, c)
cur = None
for part in range(1, 7):
    with open(os.path.join(IN, f"census-snapshot.part{part}of6")) as f:
        for line in f:
            m = sec_re.match(line)
            if m:
                cur = m.group(1)
                census.setdefault(cur, {})
                continue
            m = ent_re.match(line)
            if m and cur is not None:
                row = int(m.group(1))
                # value line follows
                census[cur][row] = None
                continue
            if cur is not None and census[cur] and \
                    list(census[cur].values())[-1] is None:
                m2 = val_re.match(line.strip())
                if m2:
                    census[cur][list(census[cur].keys())[-1]] = (
                        int(m2.group(1)), int(m2.group(2)), int(m2.group(3)))

# closed-groups registry: key -> [(row, status, gate, third)]
cg = {}   # row -> dict
with open(os.path.join(IN, "closed-groups-0830z.csv")) as f:
    hdr = f.readline().strip().split(",")
    if hdr[0] != "key" or hdr[1] != "rows":
        die(f"unexpected closed-groups header {hdr}")
    for line in f:
        p = line.strip().split(",")
        cg[int(p[1][1:])] = dict(
            key=p[0], status=p[2],
            gate=(int(p[3]), int(p[4]), int(p[5])),
            third=(int(p[6]), int(p[7]), int(p[8])) if p[6] else None)

# published CSV row ids
pub_rows = {}   # row -> (csv_class, csv_file)
for fn, cls in PUB_CSVS:
    with open(os.path.join(IN, fn)) as f:
        h = f.readline().strip().split(",")
        if h[0] != "row":
            die(f"unexpected CSV header in {fn}: {h}")
        for line in f:
            p = line.strip().split(",")
            if p and p[0].isdigit():
                pub_rows[int(p[0])] = (cls, fn)

# ------------------------------------------------------------------ A1
for cls, r, key, legal, gate, third, pr, pcls in ROWS:
    lane, tmin, tmax, tcount = LANES[cls]
    sec = census.get(lane)
    if sec is None:
        bad(f"A1 lane section {lane} not found")
        continue
    if r not in sec:
        bad(f"A1 r{r} not in lane {lane}")
        continue
    if sec[r] != gate:
        bad(f"A1 r{r} census .done {sec[r]} != gate {gate}")
        continue
    rows_in_lane = sorted(sec)
    if not (tmin <= r <= tmax):
        bad(f"A1 r{r} outside tile {tmin}-{tmax}")
    if len(rows_in_lane) != tcount:
        bad(f"A1 lane {lane} count {len(rows_in_lane)} != {tcount}")
    ok(f"A1 r{r} census .done {gate[0]} {gate[1]} {gate[2]} node-exact in "
       f"{lane} (tile r{tmin}-r{tmax}, {tcount}/{tcount})")

# ------------------------------------------------------------------ A2
for cls, r, key, legal, gate, third, pr, pcls in ROWS:
    e = cg.get(r)
    if e is None:
        bad(f"A2 r{r} not in closed-groups registry")
        continue
    if e["key"] != key:
        bad(f"A2 r{r} cg key {e['key']} != {key}")
    if e["status"] != "PASS node-exact (gate+third)":
        bad(f"A2 r{r} cg status {e['status']!r} != gate+third")
    if e["gate"] != gate:
        bad(f"A2 r{r} cg gate {e['gate']} != {gate}")
    if e["third"] != third[:3]:
        bad(f"A2 r{r} cg third {e['third']} != {third[:3]}")
    pe = cg.get(pr)
    if pe is None:
        bad(f"A2 partner r{pr} not in closed-groups registry")
    elif pe["key"] != key:
        bad(f"A2 partner r{pr} cg key {pe['key']} != {key}")
    else:
        ok(f"A2 r{r} closed-groups node-exact (gate+third), key {key}, "
           f"partner r{pr} same key")

# ------------------------------------------------------------------ A3
LEDGER_COLS = {"verdict": 5, "decisive_cap": 7, "decisive_nodes": 8,
               "third_verdict": 9, "third_nodes": 10, "third_cap": 11,
               "third_pair": 12}
for cls, r, key, legal, gate, third, pr, pcls in ROWS:
    if r in ledger:
        bad(f"A3 double-count: r{r} ALREADY in ledger (serving_class "
            f"{ledger[r][4]})")
        continue
    if pr not in ledger:
        bad(f"A3 partner r{pr} not in ledger")
        continue
    pf = ledger[pr]
    pkey = pf[1] + ":" + pf[2]
    if pkey != key:
        bad(f"A3 partner r{pr} key {pkey} != {key}")
        continue
    if int(pf[3]) != legal:
        bad(f"A3 partner r{pr} legal {pf[3]} != {legal}")
        continue
    if int(pf[4]) != pcls:
        bad(f"A3 partner r{pr} serving_class {pf[4]} != {pcls}")
    if int(pf[5]) != gate[0]:
        bad(f"A3 partner r{pr} verdict {pf[5]} != {gate[0]}")
    if int(pf[8]) != gate[1]:
        bad(f"A3 partner r{pr} decisive_nodes {pf[8]} != {gate[1]}")
    if int(pf[7]) != gate[2]:
        bad(f"A3 partner r{pr} decisive_cap {pf[7]} != {gate[2]}")
    if int(pf[9]) != third[0] or int(pf[10]) != third[1] or \
            int(pf[11]) != third[2] or pf[12] != third[3]:
        bad(f"A3 partner r{pr} third mismatch: {pf[9]}/{pf[10]}/{pf[11]}/"
            f"{pf[12]} vs {third}")
    # exactly one ledger row per key
    n_with_key = sum(1 for p in ledger.values()
                     if p[1] + ":" + p[2] == key)
    if n_with_key != 1:
        bad(f"A3 key {key} ledger row count {n_with_key} != 1")
    ok(f"A3 r{r} partner r{pr} ({pcls}) ledger node-exact: verdict "
       f"{gate[0]}, nodes {gate[1]}, cap {gate[2]}, third "
       f"{third[0]}/{third[1]}/{third[2]} identical -- zero conflict")

# ------------------------------------------------------------------ A4
for cls, r, key, legal, gate, third, pr, pcls in ROWS:
    if r in pub_rows:
        bad(f"A4 double-count: r{r} already in published CSV "
            f"{pub_rows[r][1]}")
    else:
        ok(f"A4 r{r} not in any published kit CSV (5 checked)")
# also: the 5 published CSVs parse cleanly and carry expected classes
for fn, cls in PUB_CSVS:
    n = sum(1 for rr, (rc, rf) in pub_rows.items() if rf == fn)
    ok(f"A4 {fn}: {n} rows parsed, class {cls}")

# ------------------------------------------------------------------ A5
# full 158-row survey accounting from pinned inputs alone
n_ledger = n_pub = n_kit = 0
for r in sorted(cg):
    in_l = r in ledger
    in_p = r in pub_rows
    in_k = any(rr == r for _, rr, _, _, _, _, _, _ in ROWS)
    if in_l + in_p + in_k != 1:
        bad(f"A5 r{r} accounting: ledger={in_l} pub={in_p} kit={in_k}")
    elif in_l:
        n_ledger += 1
    elif in_p:
        n_pub += 1
    else:
        n_kit += 1
if len(cg) == 158 and n_ledger == 132 and n_pub == 20 and n_kit == 6:
    ok(f"A5 survey: 158 closed-groups rows = {n_ledger} ledger + {n_pub} "
       f"published-CSV + {n_kit} this-kit -- assembly lane EXHAUSTED")
else:
    bad(f"A5 survey counts: total {len(cg)}, ledger {n_ledger}, pub "
        f"{n_pub}, kit {n_kit} (expected 158/132/20/6)")
# closed-groups pair structure: every key appears exactly twice
from collections import Counter
keycount = Counter(e["key"] for e in cg.values())
if set(keycount.values()) == {2}:
    ok(f"A5 closed-groups pair structure: {len(keycount)} keys x 2 rows "
       f"= {len(cg)} rows")
else:
    bad(f"A5 closed-groups key multiplicity {sorted(set(keycount.values()))}")

# ------------------------------------------------------------------ A6
ch = {}
with open(os.path.join(IN, "class-health-refresh.csv")) as f:
    h = f.readline().strip().split(",")
    for line in f:
        p = line.strip().split(",")
        ch[int(p[0])] = p
for cls in (14171, 34197, 18683):
    rt, rm, w, l, st = CH_BASE[cls]
    p = ch.get(cls)
    if p is None:
        bad(f"A6 class {cls} not in class-health-refresh")
        continue
    if int(p[3]) != rt or int(p[4]) != rm or int(p[6]) != w or \
            int(p[7]) != l or p[9] != st:
        bad(f"A6 class {cls} health {p[3:7] + [p[9]]} != base "
            f"({rt},{rm},{w},{l},{st})")
        continue
    kit_rows = [t for t in ROWS if t[0] == cls]
    kw = sum(1 for t in kit_rows if t[4][0] == 1)
    kl = sum(1 for t in kit_rows if t[4][0] == 2)
    ok(f"A6 class {cls}: base {rm}/{rt} measured ({w}W/{l}L) {st}; this "
       f"kit +{len(kit_rows)} rows ({kw}W/{kl}L) -> projection "
       f"{rm + len(kit_rows)}/{rt} ({w + kw}W/{l + kl}L)")

# ------------------------------------------------------------- outputs
header = ("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,"
          "third_cap,third_pair\n")
by_class = {}
for cls, r, key, legal, gate, third, pr, pcls in ROWS:
    by_class.setdefault(cls, []).append(
        f"{r},{key},{legal},{gate[2]},{gate[0]},{gate[1]},"
        f"{third[0]},{third[1]},{third[2]},{third[3]}\n")
for cls in sorted(by_class):
    path = os.path.join(OUT, f"results-gate-{cls}.csv")
    with open(path, "w") as f:
        f.write(header)
        for line in sorted(by_class[cls],
                           key=lambda s: int(s.split(",")[0])):
            f.write(line)
    ok(f"OUT results-gate-{cls}.csv: {len(by_class[cls])} rows")

with open(os.path.join(OUT, "row-evidence.txt"), "w") as f:
    f.write("row-evidence -- n11 closed-groups stragglers assembly "
            "(1100z, 2026-12-18)\n")
    f.write("every value cross-checked node-exact against BOTH the 0830Z "
            "closed-groups registry\n(owner mount .done pair verification) "
            "AND the ledger partner row\nsharing the same key. zero "
            "WIN/LOSS conflicts.\n\n")
    for cls, r, key, legal, gate, third, pr, pcls in sorted(
            ROWS, key=lambda t: t[1]):
        f.write(f"r{r} (class {cls} lane, key {key}, legal {legal})\n")
        f.write(f"  census .done  : {gate[0]} {gate[1]} {gate[2]} "
                f"(class-{cls} lane section)\n")
        f.write(f"  closed-groups : PASS node-exact (gate+third) gate "
                f"{gate[0]}/{gate[1]}/{gate[2]} third "
                f"{third[0]}/{third[1]}/{third[2]}\n")
        f.write(f"  ledger partner r{pr} (serving_class {pcls}): verdict "
                f"{gate[0]}, decisive_nodes {gate[1]}, cap {gate[2]}, "
                f"third {third[0]}/{third[1]}/{third[2]} identical\n")
        f.write(f"  -> assembled: results-gate-{cls}.csv row {r}, "
                f"two_impl=1\n\n")

with open(os.path.join(OUT, "survey-summary.txt"), "w") as f:
    f.write("survey-summary -- closed-groups assemblability survey "
            "(1100z, 2026-12-18)\n")
    f.write("scope: ALL 158 rows / 79 closed dup-key groups of the 0830Z "
            "closed-groups registry\n(b05ecb558bf1f4f76fde7f45a834762c5c843"
            "1da81f82d83cd092471529ef139)\nvs the 0700z refreshed public "
            "ledger (3197 rows) and every results-gate\nCSV published on "
            "public main at survey time.\n\n")
    f.write(f"  already in ledger        : {n_ledger} rows\n")
    f.write(f"  in published kit CSVs    : {n_pub} rows "
            f"(0900z kit-4 14165/14170, 1000z kit-5 14161/14171/34197)\n")
    f.write(f"  assembled by this kit    : {n_kit} rows "
            f"(14171 r2777, 34197 r3058, 18683 r6675/r6701/r6717/"
            f"r6723)\n")
    f.write(f"  total                    : {len(cg)} rows -- "
            f"accounting complete\n\n")
    f.write("conclusion: the closed-groups assembly lane is EXHAUSTED. "
            "Every row of the\n0830Z registry is now either ledgered, in a "
            "published kit CSV, or assembled by\nthis kit. No further "
            "closed-groups row can be assembled from public main.\n"
            "Remaining unmeasured lane rows have keys only in the "
            "mount-side probe-worklist\n(202992f5...), which is not "
            "public: new public key-bearing evidence would be\nrequired "
            "for any further assembly.\n")

with open(os.path.join(OUT, "audit-log.txt"), "w") as f:
    f.write("\n".join(log_lines) + "\n")

print(f"\n{n_ok} PASS / {n_bad} FAIL")
sys.exit(0 if n_bad == 0 else 1)
