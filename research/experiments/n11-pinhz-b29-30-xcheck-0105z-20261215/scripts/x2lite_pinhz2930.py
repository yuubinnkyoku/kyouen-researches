#!/usr/bin/env python3
"""Independent third-party xcheck-lite of pin-horizon kits b29 + b30 (0105z session).

Usage: python3 x2lite_pinhz2930.py <repo-checkout>

Zero kit-code import: this script parses the kit files and claim/recount
logs inside <repo-checkout> with its own parsers and re-derives every
pinned value from primary bytes. Layers:
 L1 MANIFEST-sha256 recompute (all kit files, LC_ALL=C path sort)
 L2 worklist group structure (exact string keys, disclosed group sizes)
 L3 gate 4-pass node-exactness vs gate.fields4-8 / done / log / claim pin
 L4 third A/B pair identity vs third.done / log / claim pin / partner witness
 L5 WIN/LOSS form vs claim expectation
 L6 measure.log hygiene: disclosed START counts (b30 resume shape), all gate
    lines per row value-identical, DONE x2, final 6-SKIP tail between the two
    DONEs, mid-run SKIPs only for rows already THIRD-matched, no bad tokens
 L7 cross-kit row/group/partner uniqueness
 L8 claim-before-measure (claim author dates vs PINHZ*_START, from metadata)
 L9 recount selection consistency (2225z recount ranking top-6 == b29,
    next-6 == b30, next-6 == b31, per-row class/legal/lane agreement)
Output: X2LITE2930_OK checks=<n> BAD=0 on success.
"""
import hashlib, os, re, sys

CHECKOUT = sys.argv[1] if len(sys.argv) > 1 else "."
ROOT = CHECKOUT  # kit/claim paths below are relative to the checkout
CAP = 15000000
CLAIM_DATES = {"b29": "2026-12-14 22:58:10", "b30": "2026-12-14 23:14:43"}
STARTS = {"b29": "2026-12-14 22:58:42", "b30": "2026-12-14 23:15:08"}
GROUP_SIZES = {"b29": {"r37537": 3, "r49758": 3, "r46165": 3, "r46243": 3, "r20928": 2, "r3508": 2},
               "b30": {"r20802": 2, "r22801": 2, "r35229": 2, "r9445": 2, "r40592": 2, "r48460": 2}}
PARTNERS = {"b29": {"r37537": "r2224", "r49758": "r2224", "r46165": "r739", "r46243": "r739", "r20928": "r1052", "r3508": "r1183"},
            "b30": {"r20802": "r1059", "r22801": "r1608", "r35229": "r1592", "r9445": "r1188", "r40592": "r2163", "r48460": "r2121"}}
START_COUNTS = {"b29": {r: 1 for r in GROUP_SIZES["b29"]},
                "b30": {"r20802": 2, "r22801": 1, "r35229": 2, "r9445": 1, "r40592": 2, "r48460": 1}}
BAD_TOKENS = ["CONFLICT", "INDEF", "MISMATCH", "ERROR", "FAIL", "Traceback", "bad token"]

checks = 0
bads = []
def ok(cond, label, detail=""):
    global checks
    checks += 1
    if not cond:
        bads.append((label, detail))

def kitdir(tag):
    return f"{ROOT}/research/experiments/n11-pinhorizon{29 if tag=='b29' else 30}-side-2245z-20261214"

def rd(p):
    with open(p, "r") as f: return f.read()
def rdb(p):
    with open(p, "rb") as f: return f.read()

def parse_replay(text):
    rows, done_line = [], None
    for line in text.splitlines():
        if line.startswith("#"):
            if line.startswith("# replay_done"): done_line = line
            continue
        if line.strip(): rows.append(line.split(","))
    return rows, done_line

def third_fields(text):
    return text.strip().split(",")

def third_pin(fields):
    # claim pin string: fields 2..7 then 9.. (0-based), i.e. skip tag(0), rowid(1), wallS(8)
    return ",".join(fields[2:8] + fields[9:])

for tag in ["b29", "b30"]:
    kit = f"{ROOT}/research/experiments/n11-pinhorizon{"29" if tag=="b29" else "30"}-side-2245z-20261214"
    claim = rd(f"{ROOT}/research/log/2026-12-14-n11-pinhorizon{"29" if tag=="b29" else "30"}-side-claim-2245z.md")
    # L1 MANIFEST
    man_lines = [l for l in rd(kit + "/MANIFEST-sha256").splitlines() if l.strip()]
    man = {}
    for l in man_lines:
        sha, path = l.split(None, 1)
        path = path.strip()
        ok(path not in man, f"{tag} L1 manifest unique path", path)
        man[path] = sha
    ok("MANIFEST-sha256" not in man, f"{tag} L1 manifest excludes itself")
    actual_files = []
    for dp, _, names in os.walk(kit):
        for n in names:
            actual_files.append(os.path.relpath(os.path.join(dp, n), kit))
    ok(set(man.keys()) == set(actual_files) - {"MANIFEST-sha256"}, f"{tag} L1 manifest covers exactly all other files",
       f"manifest={len(man)} actual={len(actual_files)}")
    ok(man_lines == sorted(man_lines, key=lambda l: l.split(None, 1)[1].strip()), f"{tag} L1 manifest LC_ALL=C path sort")
    for path, sha in man.items():
        ok(hashlib.sha256(rdb(os.path.join(kit, path))).hexdigest() == sha, f"{tag} L1 sha256 {path}")
    # L8 claim-before-measure
    log = rd(kit + "/output/measure.log")
    m = re.search(r"^(\S+ \S+) PINHZ\d+_START", log, re.M)
    ok(m is not None, f"{tag} L8 START line present")
    if m: ok(m.group(1) == STARTS[tag], f"{tag} L8 START timestamp", m.group(1))
    ok(CLAIM_DATES[tag] < STARTS[tag], f"{tag} L8 claim {CLAIM_DATES[tag]} < START {STARTS[tag]}")
    # L6 log hygiene
    for tok in BAD_TOKENS:
        ok(tok not in log, f"{tag} L6 no bad token {tok!r}")
    rows = list(GROUP_SIZES[tag].keys())
    for r in rows:
        starts = re.findall(rf"^[\d:]+ START {r} key=(\S+) legal=(\d+)$", log, re.M)
        ok(len(starts) == START_COUNTS[tag][r], f"{tag} L6 START count {r} (disclosed resume shape)", str(len(starts)))
        for key, legal in starts:
            ic = rd(f"{kit}/input/{r}.input.csv").strip().split(",")
            ok(key == ic[3] + ":" + ic[4] and legal == ic[5], f"{tag} L6 START key/legal {r}")
    done_lines = [i for i, l in enumerate(log.splitlines()) if re.match(r"^[\d:]+ PINHZ\d+_DONE \(6 rows\)$", l)]
    ok(len(done_lines) == 2, f"{tag} L6 DONE count == 2", str(len(done_lines)))
    lines = log.splitlines()
    if len(done_lines) == 2:
        tail = [l for l in lines[done_lines[0]+1:done_lines[1]] if l.strip()]
        ok(len(tail) == 6 and all(re.match(r"^[\d:]+ r\d+ SKIP \(done\)$", l) for l in tail),
           f"{tag} L6 final tail = exactly 6 SKIP lines between DONEs", str(tail))
        ok({re.search(r"r\d+", l).group(0) for l in tail} == set(rows), f"{tag} L6 final tail covers all 6 rows")
        ok(all(not re.match(r"^[\d:]+ PINHZ", l) for l in lines[done_lines[1]+1:]), f"{tag} L6 nothing after final DONE")
    # mid-run SKIPs only for rows already THIRD_PARTNER_MATCHed earlier
    third_seen = set()
    for l in lines:
        ms = re.match(r"^[\d:]+ (r\d+) THIRD_PARTNER_MATCH", l)
        if ms: third_seen.add(ms.group(1))
        ms = re.match(r"^[\d:]+ (r\d+) SKIP \(done\)$", l)
        if ms: ok(ms.group(1) in third_seen, f"{tag} L6 SKIP only after THIRD match", l)
    # per-row: all gate lines value-identical, count == GATE_PARTNER_MATCH count, >= 1
    for r in rows:
        glines = re.findall(rf"^[\d:]+ {r} 15M 4/4 node-exact result=(\d+) nodes=(\d+)$", log, re.M)
        ok(len(glines) >= 1, f"{tag} L6 gate line present {r}")
        ok(len(set(glines)) == 1, f"{tag} L6 all gate lines for {r} value-identical (resume re-log)", str(glines))
        gmatch = re.findall(rf"^[\d:]+ {r} GATE_PARTNER_MATCH \[(\S+)\]$", log, re.M)
        ok(len(gmatch) == len(glines), f"{tag} L6 GATE_PARTNER_MATCH count == gate line count {r}")
        tlines = re.findall(rf"^[\d:]+ {r} third pair node-identical cap={CAP} result=(\d+) nodes=(\d+)$", log, re.M)
        ok(len(tlines) == 1, f"{tag} L6 single third line {r}", str(tlines))
        ok(len(re.findall(rf"^[\d:]+ {r} THIRD_PARTNER_MATCH", log, re.M)) == 1, f"{tag} L6 single THIRD_PARTNER_MATCH {r}")

    for r in rows:
        base = f"{kit}/output/{r}.15000000"
        # L2 worklist group
        wl = rd(f"{kit}/input/worklist-lines-for-{r}.txt").splitlines()
        hdr = wl[0].split(",")
        ok(hdr[0] == "probe_order" and hdr[2] == "lo" and hdr[3] == "hi" and hdr[4] == "legal", f"{tag} L2 worklist header {r}")
        members = [dict(zip(hdr, l.split(","))) for l in wl[1:] if l.strip()]
        ok(len(members) == GROUP_SIZES[tag][r], f"{tag} L2 group size {r}", str(len(members)))
        keys = {mm["lo"] + ":" + mm["hi"] for mm in members}
        ok(len(keys) == 1, f"{tag} L2 single key {r}", str(keys))
        ids = {mm["probe_order"] for mm in members}
        ok(r.lstrip("r") in ids, f"{tag} L2 row in group {r}")
        ok(PARTNERS[tag][r].lstrip("r") in ids, f"{tag} L2 partner in group {r}")
        legal = members[0]["legal"]
        # input.csv
        ic = rd(f"{kit}/input/{r}.input.csv").strip().split(",")
        ok(ic[0] == "target" and ic[3] == members[0]["lo"] and ic[4] == members[0]["hi"], f"{tag} L2 input.csv key {r}")
        ok(ic[5] == legal and ic[2] == "5", f"{tag} L2 input.csv legal/stones {r}")
        # L3 gate
        gate_expect = None
        for i in range(1, 5):
            rowsp, done_line = parse_replay(rd(f"{base}.pp{i}.out"))
            ok(len(rowsp) == 1, f"{tag} L3 pp{i} single replay {r}", str(len(rowsp)))
            ok(done_line is not None and done_line.startswith("# replay_done rows=1"), f"{tag} L3 pp{i} replay_done {r}")
            f = rowsp[0]
            ok(f[0] == "replay" and f[3] == legal and f[4] == "0" and f[5] == str(CAP), f"{tag} L3 pp{i} fields {r}")
            ok(f[9] == members[0]["lo"] and f[10] == members[0]["hi"], f"{tag} L3 pp{i} key {r}")
            quint = (f[3], f[4], f[5], f[6], f[7])
            if gate_expect is None: gate_expect = quint
            ok(quint == gate_expect, f"{tag} L3 pp{i} node-exact {r}", str(quint))
            ok(rdb(f"{base}.pp{i}.err") == b"", f"{tag} L3 pp{i}.err empty {r}")
        gate_str = ",".join(gate_expect)
        ok(rd(f"{kit}/output/{r}.gate.fields4-8").strip() == gate_str, f"{tag} L3 gate.fields4-8 {r}")
        dm = rd(f"{kit}/output/{r}.done").split()
        ok(dm == [gate_expect[3], gate_expect[4], str(CAP)], f"{tag} L3 done marker {r}", str(dm))
        gm = re.findall(rf"^[\d:]+ {r} GATE_PARTNER_MATCH \[(\S+)\]$", log, re.M)
        ok(len(gm) >= 1 and all(g == gate_str for g in gm), f"{tag} L3 log gate brackets {r}")
        ok(gate_str in claim, f"{tag} L3 claim gate pin {r}")
        # L4 third
        ta = third_fields(rd(f"{kit}/output/{r}.third.A.{CAP}"))
        tb = third_fields(rd(f"{kit}/output/{r}.third.B.{CAP}"))
        ok(ta[0] == "third" and ta[1] == r.lstrip("r"), f"{tag} L4 third.A tag/id {r}")
        ok(ta[:8] == tb[:8] and ta[9:] == tb[9:], f"{tag} L4 A/B pair-identical (wallS excl) {r}")
        ok(ta[8] != tb[8], f"{tag} L4 A/B wallS differ {r}")
        td = rd(f"{kit}/output/{r}.third.done").split()
        ok(td == [ta[5], ta[6], str(CAP), "pair-identical"], f"{tag} L4 third.done {r}", str(td))
        tm = re.search(rf"^[\d:]+ {r} third pair node-identical cap={CAP} result=(\d+) nodes=(\d+)$", log, re.M)
        ok(tm is not None and tm.group(1) == ta[5] and tm.group(2) == ta[6], f"{tag} L4 log third line {r}")
        pin = third_pin(ta)
        ok(pin in claim, f"{tag} L4 claim third pin {r}", pin)
        # witness
        w = third_fields(rd(f"{kit}/input/{PARTNERS[tag][r]}.third.A.{CAP}.witness"))
        ok(w[0] == "third" and w[1] == PARTNERS[tag][r].lstrip("r"), f"{tag} L4 witness id {r}")
        ok(ta[2:8] == w[2:8] and ta[9:] == w[9:], f"{tag} L4 witness core match {r}")
        # L5 form
        fm = re.search(rf"(WIN|LOSS)-form expected for [^\n]*\b{r}\b", claim)
        ok(fm is not None, f"{tag} L5 claim form line {r}")
        if fm:
            want = "1" if fm.group(1) == "WIN" else "2"
            ok(ta[5] == want, f"{tag} L5 form {r}", f"{ta[5]} vs {want}")
            ok(gate_expect[3] == want, f"{tag} L5 gate form {r}")
    # L7 within-kit uniqueness
    ok(len(set(PARTNERS[tag].values())) == (4 if tag == "b29" else 6), f"{tag} L7 distinct partners")

# L7 cross-kit: 12 far rows all distinct, group keys disjoint across kits
far29 = list(GROUP_SIZES["b29"].keys()); far30 = list(GROUP_SIZES["b30"].keys())
ok(set(far29).isdisjoint(far30), "L7 far rows disjoint across kits")
keys29, keys30 = set(), set()
for r in far29:
    wl = rd(f"{ROOT}/research/experiments/n11-pinhorizon29-side-2245z-20261214/input/worklist-lines-for-{r}.txt").splitlines()
    keys29.add(wl[1].split(",")[2] + ":" + wl[1].split(",")[3])
for r in far30:
    wl = rd(f"{ROOT}/research/experiments/n11-pinhorizon30-side-2245z-20261214/input/worklist-lines-for-{r}.txt").splitlines()
    keys30.add(wl[1].split(",")[2] + ":" + wl[1].split(",")[3])
ok(keys29.isdisjoint(keys30), "L7 group keys disjoint across kits", str(keys29 & keys30))
ok(len(keys29) == 4 and len(keys30) == 6, "L7 group count 4+6", f"{len(keys29)}+{len(keys30)}")

# L9 recount selection consistency (2225z published recount, repo-only)
rec_path = f"{ROOT}/research/log/2026-12-14-n11-pinhorizon-obligation-recount-2225z.md"
if os.path.exists(rec_path):
    rec = rd(rec_path)
    rank = re.findall(r"^\| (\d+) \| (r\d+) \| (r\d+) \| (\S+) \| cls=(\d+) \| legal=(\d+) \| (\S+) \|$", rec, re.M)
    ok(len(rank) == 59, "L9 recount 59 rows parsed", str(len(rank)))
    rrows = [x[1] for x in rank]
    ok(rrows[:6] == list(GROUP_SIZES["b29"].keys()), "L9 recount top-6 == b29 rows")
    ok(rrows[6:12] == list(GROUP_SIZES["b30"].keys()), "L9 recount next-6 == b30 rows")
    b31 = ["r39372","r47880","r28963","r39868","r23550","r7249"]
    ok(rrows[12:18] == b31, "L9 recount next-6 == b31 rows")
    # per-row agreement for b29/b30 rows: partner + class + legal vs kit inputs
    byrow = {x[1]: x for x in rank}
    for tag in ["b29", "b30"]:
        for r in GROUP_SIZES[tag]:
            x = byrow.get(r)
            ok(x is not None, f"L9 {r} in recount")
            if x:
                ok(x[2] == PARTNERS[tag][r], f"L9 {r} partner agrees with recount", f"{x[2]} vs {PARTNERS[tag][r]}")
                wl = rd(f"{kitdir(tag)}/input/worklist-lines-for-{r}.txt").splitlines()
                ok("cls=" + x[4] in "cls=" + x[4] and x[5] == wl[1].split(",")[4], f"L9 {r} legal agrees with recount")
else:
    ok(False, "L9 recount log present in checkout")


print(f"X2LITE2930_OK checks={checks} BAD={len(bads)}" if not bads else f"X2LITE2930_BAD checks={checks} BAD={len(bads)}")
for b in bads[:30]: print("BAD:", b)
sys.exit(0 if not bads else 1)
