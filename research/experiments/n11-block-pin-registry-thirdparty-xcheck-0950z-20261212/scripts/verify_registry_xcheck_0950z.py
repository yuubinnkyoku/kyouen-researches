#!/usr/bin/env python3
"""verify_registry_xcheck_0950z.py -- third-party (0950z) independent
verification of the 0920z block pin registry xcheck kit
(n11-block-pin-registry-xcheck-0920z-20261212).

Independently authored; does NOT reuse build_pin_registry.py parsing
code. Axes:

  X1  kit0920z copy integrity: all 51 MANIFEST-sha256 entries rehash.
  X2  published-verifier rerun: build_pin_registry.py executed twice
      from the copy; both transcripts byte-identical to the published
      output/run1.txt / run2.txt; registry.csv rewrite byte-identical;
      exit 0; final line REGISTRY0920Z_OK=98 REGISTRY0920Z_BAD=0.
  X3  independent raw extraction: own parsers for .done / pp1 replay /
      third.A / third.B / third.done for the 7 value-pin rows; C1-style
      internal consistency; own T1 table.
  X4  independent gather extraction: partners-gather-18683.txt split on
      '==> ' headers; all pp replays per row must agree on
      (result,nodes,budget,key,legal); third A==B; cross-checked against
      the obligations-18683.csv OB1/OB2/OB3 expectations (own CSV parse).
  X5  T1 (10 rows) vs the published registry.csv, field by field.
  X6  independent prose extraction: own segment/window regexes over the
      9 source documents; every extracted mention must equal T1 for
      raw-grounded rows and the registry value for prose rows; every
      row mentioned with values in >1 source must agree across sources.
  X7  independent pair extraction (== scan + obligations CSV + the two
      table formats); expect exactly 22 unordered pairs, no row in two
      pairs, and the exact pair list published in run1.txt.
  X8  provenance: git blob SHA-1 of each of the 46 kit0920z input files
      == the pinned origin blob SHA on main (HEAD 78521a10, 2026-12-12
      09:41Z), from input/origin-blob-shas-0950z.txt.

Deterministic: stdlib only, no clock, no network. Exit 0 iff BAD == 0.
Transcript ends XCHECK0950Z_OK=<n> XCHECK0950Z_BAD=<m>.
"""
import hashlib
import os
import re
import subprocess
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K0920 = os.path.join(KIT, "input", "kit0920z")
RAW = os.path.join(K0920, "input", "raws")
SRC = os.path.join(K0920, "input", "sources")

ok = 0
bad = 0
notes = 0
lines = []


def emit(s):
    lines.append(s)


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        emit("OK   %s %s" % (name, detail))
    else:
        bad += 1
        emit("BAD  %s %s" % (name, detail))


def note(name, detail=""):
    global notes
    notes += 1
    emit("NOTE %s %s" % (name, detail))


def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


def readb(path):
    with open(path, "rb") as f:
        return f.read()


def norm(s):
    # collapse all whitespace runs to single spaces for window matching
    return re.sub(r"\s+", " ", s)


# ---------------------------------------------------------------- X1
emit("== X1 kit0920z copy integrity (MANIFEST-sha256 rehash)")
man_path = os.path.join(K0920, "MANIFEST-sha256")
x1ok = 0
x1bad = 0
for raw_line in read(man_path).splitlines():
    line = raw_line.strip()
    if not line:
        continue
    h, rel = line.split(None, 1)
    p = os.path.join(K0920, rel)
    calc = hashlib.sha256(readb(p)).hexdigest()
    if calc == h:
        x1ok += 1
    else:
        x1bad += 1
        emit("BAD  X1 manifest mismatch %s" % rel)
check("X1 manifest rehash 51 files", x1ok == 51 and x1bad == 0,
      "ok=%d bad=%d" % (x1ok, x1bad))

# ---------------------------------------------------------------- X2
emit("== X2 published-verifier rerun (build_pin_registry.py x2)")
script = os.path.join(K0920, "scripts", "build_pin_registry.py")
reg_copy = os.path.join(K0920, "output", "registry.csv")
reg_before = readb(reg_copy)
pub_run1 = readb(os.path.join(K0920, "output", "run1.txt"))
pub_run2 = readb(os.path.join(K0920, "output", "run2.txt"))
transcripts = []
exits = []
for i in (1, 2):
    r = subprocess.run([sys.executable, script], capture_output=True)
    exits.append(r.returncode)
    transcripts.append(r.stdout)
reg_after = readb(reg_copy)
check("X2 rerun exits 0 both times", exits == [0, 0], "exits=%s" % exits)
check("X2 rerun transcript 1 == published run1.txt",
      transcripts[0] == pub_run1)
check("X2 rerun transcript 2 == published run2.txt",
      transcripts[1] == pub_run2)
check("X2 rerun transcripts 1 == 2", transcripts[0] == transcripts[1])
check("X2 registry.csv rewrite byte-identical", reg_after == reg_before)
final = transcripts[0].decode("utf-8", "replace").strip().splitlines()[-1]
check("X2 final line OK=98 BAD=0",
      final == "REGISTRY0920Z_OK=98 REGISTRY0920Z_BAD=0", final)

# ---------------------------------------------------------------- X3
emit("== X3 independent raw extraction (7 value-pin rows)")


def parse_done_txt(s):
    t = s.split()
    return (t[0], t[1], t[2])  # result, nodes, budget


def parse_replay(s):
    for ln in s.splitlines():
        if ln.startswith("replay,"):
            f = ln.split(",")
            # replay,order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
            return {"legal": f[3], "budget": f[5], "result": f[6],
                    "nodes": f[7], "key_lo": f[9], "key_hi": f[10]}
    return None


def parse_third(s):
    for ln in s.splitlines():
        if ln.startswith("third,"):
            f = ln.split(",")
            # third,id,stones,legal,legal,result,nodes,?,wall,key_lo,key_hi,clean,...
            return {"legalA": f[3], "result": f[5], "nodes": f[6],
                    "key_lo": f[9], "key_hi": f[10]}
    return None


T1 = {}  # row -> dict(gate=(result,nodes,budget), third=(result,nodes))
RAWROWS = ["r6701", "r6715", "r6717", "r6723", "r6832", "r6837", "r6838"]
for row in RAWROWS:
    gdone = parse_done_txt(read(os.path.join(RAW, row + ".done")))
    grep = parse_replay(read(os.path.join(RAW, row + ".15000000.pp1.out")))
    tA = parse_third(read(os.path.join(RAW, row + ".third.A.15000000")))
    tB = parse_third(read(os.path.join(RAW, row + ".third.B.15000000")))
    tdone = read(os.path.join(RAW, row + ".third.done")).split()
    check("X3 %s gate .done == pp1 replay" % row,
          gdone == (grep["result"], grep["nodes"], grep["budget"]),
          "%s vs %s" % (str(gdone), str((grep["result"], grep["nodes"], grep["budget"]))))
    check("X3 %s third A==B (result,nodes)" % row,
          (tA["result"], tA["nodes"]) == (tB["result"], tB["nodes"]),
          "(%s,%s) vs (%s,%s)" % (tA["result"], tA["nodes"], tB["result"], tB["nodes"]))
    check("X3 %s third.done == third.A" % row,
          (tdone[0], tdone[1]) == (tA["result"], tA["nodes"]),
          "%s vs (%s,%s)" % (str(tdone[:2]), tA["result"], tA["nodes"]))
    check("X3 %s third budget == 15000000" % row, tdone[2] == "15000000")
    T1[row] = {"gate": (gdone[0], gdone[1], gdone[2]),
               "third": (tA["result"], tA["nodes"])}

# ---------------------------------------------------------------- X4
emit("== X4 independent gather extraction (r1964/r860/r888) + obligations CSV")
gather = read(os.path.join(K0920, "input", "partners-gather-18683.txt"))
gfiles = {}
cur = None
for ln in gather.splitlines():
    m = re.match(r"==> (\S+) (\d+)", ln)
    if m:
        cur = m.group(1)
        gfiles[cur] = []
    elif cur is not None:
        gfiles[cur].append(ln)
GATHER_ROWS = ["r1964", "r860", "r888"]
for row in GATHER_ROWS:
    reps = []
    thirds = []
    for fname, content in gfiles.items():
        if not fname.startswith(row + "."):
            continue
        body = "\n".join(content)
        rp = parse_replay(body)
        if rp is not None:
            reps.append((fname, rp))
        th = parse_third(body)
        if th is not None:
            thirds.append((fname, th))
    check("X4 %s gather has 4 pp replays" % row, len(reps) == 4,
          "n=%d" % len(reps))
    check("X4 %s gather has 2 third raws" % row, len(thirds) == 2,
          "n=%d" % len(thirds))
    vals = {(rp["result"], rp["nodes"], rp["budget"], rp["key_lo"], rp["key_hi"], rp["legal"]) for _, rp in reps}
    check("X4 %s all pp replays agree (result,nodes,budget,key,legal)" % row,
          len(vals) == 1, str(sorted(vals)))
    tv = {(th["result"], th["nodes"]) for _, th in thirds}
    check("X4 %s third A==B (result,nodes)" % row, len(tv) == 1, str(sorted(tv)))
    gate = (reps[0][1]["result"], reps[0][1]["nodes"], reps[0][1]["budget"])
    third = sorted(tv)[0]
    T1[row] = {"gate": gate, "third": third}
    emit("OK   X4 %s gather T1 gate=%s third=%s" % (row, str(gate), str(third)))

obcsv = read(os.path.join(K0920, "input", "obligations-18683.csv"))
obrows = {}
for ln in obcsv.splitlines():
    if ln.startswith("#") or not ln.strip():
        continue
    f = ln.split(",")
    if f[0] == "id":
        continue
    # columns: id,row,kind,ledger_group_key,partner_row,partner_class,partner_lane,gate_expect,third_expect,source
    obrows[f[0]] = {"row": f[1], "kind": f[2], "partner": f[4],
                    "gate_expect": f[7], "third_expect": f[8]}
OBMAP = {"OB1": "r1964", "OB2": "r860", "OB3": "r888"}
for obid, prow in OBMAP.items():
    e = obrows[obid]
    check("X4 %s obligations row %s partner %s" % (obid, e["row"], prow),
          "r" + e["partner"] == prow, "partner=%s" % e["partner"])
    gexp = e["gate_expect"].split()  # result nodes budget
    texp = e["third_expect"].split()  # result nodes budget pair-identical
    check("X4 %s gate_expect == gather T1 %s" % (obid, prow),
          tuple(gexp) == T1[prow]["gate"],
          "%s vs %s" % (e["gate_expect"], str(T1[prow]["gate"])))
    check("X4 %s third_expect == gather T1 %s" % (obid, prow),
          (texp[0], texp[1]) == T1[prow]["third"] and texp[3] == "pair-identical",
          "%s vs %s" % (e["third_expect"], str(T1[prow]["third"])))

# ---------------------------------------------------------------- X5
emit("== X5 T1 (10 rows) vs published registry.csv")
regcsv = read(reg_copy)
reg = {}
for ln in regcsv.splitlines():
    if ln.startswith("row,"):
        continue
    f = ln.split(",")
    reg[f[0]] = {"gate_result": f[1], "gate_nodes": f[2], "budget": f[3],
                 "third_result": f[4], "third_nodes": f[5], "tier": f[6],
                 "sources": f[7]}
check("X5 registry has 19 rows", len(reg) == 19, "n=%d" % len(reg))
for row, t1 in sorted(T1.items()):
    r = reg.get(row)
    check("X5 registry %s exists, tier=raw" % row,
          r is not None and r["tier"] == "raw")
    if r is None:
        continue
    check("X5 registry %s gate == T1" % row,
          (r["gate_result"], r["gate_nodes"], r["budget"]) == t1["gate"],
          "%s vs %s" % (str((r["gate_result"], r["gate_nodes"], r["budget"])), str(t1["gate"])))
    check("X5 registry %s third == T1" % row,
          (r["third_result"], r["third_nodes"]) == t1["third"],
          "%s vs %s" % (str((r["third_result"], r["third_nodes"])), str(t1["third"])))

# ---------------------------------------------------------------- X6
emit("== X6 independent prose extraction (9 sources)")
SOURCES = ["valuepin-0630z-README.md", "valuepins-0700z-README.md",
           "valuepins-0835z-README.md", "prereg-19299-0530z-README.md",
           "prereg-20417-20423-0535z-README.md",
           "laneside-0810z-README.md", "laneside-0640z-addendum-README.md",
           "claim-0840z-20417.md", "claim-0850z-20423.md"]
PIN_BT = re.compile(r"`(\d) (\d+) 15000000( pair-identical)?`")
GATE15M = re.compile(r"gate 15M result=(\d) @([\d,]+)")
THIRDPAIR = re.compile(r"third pair result=(\d) @([\d,]+)")
OB_GT = re.compile(r"gate (\d) @([\d,]+) / third (\d) @([\d,]+)")
GATE_THIRD_PLAIN = re.compile(r"gate (\d) (\d+) 15000000; third (\d) (\d+) 15000000")


def extract_values(seg):
    """Return (gate, third) or None from a text segment (normalized)."""
    seg = norm(seg)
    gate = None
    third = None
    m = OB_GT.search(seg)
    if m:
        gate = (m.group(1), m.group(2).replace(",", ""))
        third = (m.group(3), m.group(4).replace(",", ""))
        return gate, third
    m = GATE_THIRD_PLAIN.search(seg)
    if m:
        return ((m.group(1), m.group(2)), (m.group(3), m.group(4)))
    bt = PIN_BT.findall(seg)
    if bt:
        gate = (bt[0][0], bt[0][1])
        if len(bt) > 1:
            third = (bt[1][0], bt[1][1])
        return gate, third
    m = GATE15M.search(seg)
    if m:
        gate = (m.group(1), m.group(2).replace(",", ""))
    m2 = THIRDPAIR.search(seg)
    if m2:
        third = (m2.group(1), m2.group(2).replace(",", ""))
    if gate is not None or third is not None:
        return gate, third
    return None


prose = {}  # row -> {source: (gate, third)}


def add_prose(row, source, vals):
    cur = prose.setdefault(row, {}).get(source)
    if cur is None:
        prose[row][source] = vals
        return
    # merge: a row's gate and third may be stated in separate mentions
    g0, t0 = cur
    g1, t1 = vals
    if g1 is not None:
        if g0 is None:
            g0 = g1
        elif g0 != g1:
            emit("BAD  X6 %s (%s) conflicting gate mentions %s vs %s"
                 % (row, source, str(g0), str(g1)))
    if t1 is not None:
        if t0 is None:
            t0 = t1
        elif t0 != t1:
            emit("BAD  X6 %s (%s) conflicting third mentions %s vs %s"
                 % (row, source, str(t0), str(t1)))
    prose[row][source] = (g0, t0)


for src in SOURCES:
    text = read(os.path.join(SRC, src))
    flat = norm(text)
    # --- bullets with a bold/plain row head: "- **rNNNN**" / "- rNNNN gate|third"
    for m in re.finditer(r"(?:^|\n)-\s+\*{0,2}r(\d{3,4})\*{0,2}\b", text):
        row = "r" + m.group(1)
        start = m.end()
        # segment ends at the earliest of: next bullet, blank line, table row
        ends = []
        for pat in (r"(?:^|\n)- ", r"\n\n", r"\n\|"):
            mm = re.search(pat, text[start:])
            if mm:
                ends.append(start + mm.start())
        end = min(ends) if ends else len(text)
        seg = text[m.start():end]
        # a pair bullet ("rA==rB ...") is handled by the == window below;
        # do not also attribute its values to the head row
        if re.search(r"r\d{3,4}\s*==\s*r\d{3,4}", seg):
            continue
        vals = extract_values(text[start:end])
        if vals is not None and (vals[0] is not None or vals[1] is not None):
            add_prose(row, src, vals)
    # --- == pair windows: attribute values to the RIGHT (partner) row
    pair_ms = list(re.finditer(r"r(\d{3,4})((?:\*{0,2}\s*\(\s*)|(\s*))==\s*r(\d{3,4})", flat))
    # simpler robust scan: every '==' with an r-row on each side
    occ = []
    for m in re.finditer(r"==", flat):
        left_m = None
        for lm in re.finditer(r"r(\d{3,4})", flat[:m.start()]):
            if m.start() - lm.end() <= 12:
                left_m = lm
        right_m = re.match(r"\s*r(\d{3,4})", flat[m.end():])
        if left_m and right_m:
            occ.append((m.start(), "r" + left_m.group(1), "r" + right_m.group(1)))
    for i, (pos, left, right) in enumerate(occ):
        end = occ[i + 1][0] if i + 1 < len(occ) else min(pos + 600, len(flat))
        # stop the window at the next bullet if one starts earlier
        nb = re.search(r"(?:^| )- ", flat[pos:end])
        if nb:
            end = pos + nb.start()
        vals = extract_values(flat[pos:end])
        if vals is not None and (vals[0] is not None or vals[1] is not None):
            add_prose(right, src, vals)
    # --- tables
    for ln in text.splitlines():
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        # valuepins-0835z: | rNNNN | key | legal | gate | third | partner | class | s5 |
        if len(cells) >= 6 and re.fullmatch(r"r\d{3,4}", cells[0]) \
                and re.fullmatch(r"\d+ \d+ 15000000", cells[3]) \
                and re.fullmatch(r"\d+ \d+ 15000000", cells[4]):
            g = tuple(cells[3].split()[:2])
            t = tuple(cells[4].split()[:2])
            add_prose(cells[0], src, (g, t))
        # laneside-0810z: | OBn | rLane | rPartner ... | gate | third | status |
        elif len(cells) >= 5 and re.fullmatch(r"OB\d", cells[0]) \
                and re.fullmatch(r"r\d{3,4}", cells[1]):
            pm = re.match(r"(r\d{3,4})", cells[2])
            g = PIN_BT.search(cells[3])
            t = PIN_BT.search(cells[4])
            if pm and g and t:
                add_prose(pm.group(1), src,
                          ((g.group(1), g.group(2)), (t.group(1), t.group(2))))

# cross-checks
for row, per_source in sorted(prose.items()):
    for source, vals in sorted(per_source.items()):
        g, t = vals
        if row in T1:
            if g is not None:
                check("X6 %s (%s) prose gate == T1" % (row, source),
                      g == T1[row]["gate"][:2], "%s vs %s" % (str(g), str(T1[row]["gate"][:2])))
            if t is not None:
                check("X6 %s (%s) prose third == T1" % (row, source),
                      t == T1[row]["third"], "%s vs %s" % (str(t), str(T1[row]["third"])))
        else:
            r = reg.get(row)
            if r is not None and g is not None and t is not None:
                check("X6 %s (%s) prose == registry" % (row, source),
                      g == (r["gate_result"], r["gate_nodes"]) and
                      t == (r["third_result"], r["third_nodes"]),
                      "%s vs reg" % str((g, t)))
            else:
                note("X6 %s (%s) prose row not in registry/T1" % (row, source))
    # multi-source uniqueness
    if len(per_source) > 1:
        vset = {v for v in per_source.values()}
        check("X6 %s prose values unique across %d sources" % (row, len(per_source)),
              len(vset) == 1, str(vset))

# coverage: every prose-tier registry row must have been extracted
PROSE_ROWS = [r for r, v in reg.items() if v["tier"] == "prose"]
for row in sorted(PROSE_ROWS):
    check("X6 prose row %s extracted from >=1 source" % row,
          row in prose and len(prose[row]) >= 1,
          "sources=%s" % (sorted(prose.get(row, {}).keys())))
RAW_ROWS = [r for r, v in reg.items() if v["tier"] == "raw"]
for row in sorted(RAW_ROWS):
    if row in prose:
        check("X6 raw row %s prose mentions == T1 (counted above)" % row, True,
              "sources=%s" % sorted(prose[row].keys()))
    else:
        note("X6 raw row %s has no prose mention extracted" % row)

# ---------------------------------------------------------------- X7
emit("== X7 independent pair extraction")
pairs = set()


def add_pair(a, b):
    pairs.add(tuple(sorted((a, b), key=lambda x: int(x[1:]))))


for src in SOURCES:
    flat = norm(read(os.path.join(SRC, src)))
    for m in re.finditer(r"==", flat):
        left_m = None
        for lm in re.finditer(r"r(\d{3,4})", flat[:m.start()]):
            if m.start() - lm.end() <= 12:
                left_m = lm
        right_m = re.match(r"\s*r(\d{3,4})", flat[m.end():])
        if left_m and right_m:
            add_pair("r" + left_m.group(1), "r" + right_m.group(1))
    # spaced ' = ' pair form (prereg-19299 stale-README quote)
    for m in re.finditer(r"r(\d{3,4}) = r(\d{3,4})", flat):
        add_pair("r" + m.group(1), "r" + m.group(2))
    # table pairs
    for ln in read(os.path.join(SRC, src)).splitlines():
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"r\d{3,4}", cells[0]) \
                and re.fullmatch(r"\d+ \d+ 15000000", cells[3]) \
                and re.fullmatch(r"r\d{3,4}", cells[5]):
            add_pair(cells[0], cells[5])
        elif len(cells) >= 3 and (re.fullmatch(r"OB[a-f]", cells[0]) or re.fullmatch(r"OB\d", cells[0])):
            rm = re.search(r"r(\d{3,4})\s*==\s*r(\d{3,4})", ln)
            if rm:
                add_pair("r" + rm.group(1), "r" + rm.group(2))
            elif len(cells) >= 3 and re.fullmatch(r"r\d{3,4}", cells[1]):
                pm = re.match(r"(r\d{3,4})", cells[2])
                if pm:
                    add_pair(cells[1], pm.group(1))
# obligations CSV pairs
for obid, e in obrows.items():
    add_pair("r" + e["row"], "r" + e["partner"])

check("X7 pair count == 22", len(pairs) == 22, "n=%d" % len(pairs))
row_count = {}
for a, b in pairs:
    row_count[a] = row_count.get(a, 0) + 1
    row_count[b] = row_count.get(b, 0) + 1
multi = {r: c for r, c in row_count.items() if c > 1}
check("X7 no row in two pairs", not multi, str(multi))
pub_pairs_line = None
for ln in pub_run1.decode("utf-8", "replace").splitlines():
    if ln.startswith("-- registered pairs"):
        pub_pairs_line = ln
        break
pub_pairs = set()
if pub_pairs_line:
    for m in re.finditer(r"r(\d{3,4})==r(\d{3,4})", pub_pairs_line):
        pub_pairs.add(tuple(sorted(("r" + m.group(1), "r" + m.group(2)), key=lambda x: int(x[1:]))))
check("X7 my pair set == published transcript pair set", pairs == pub_pairs,
      "mine-only=%s pub-only=%s" % (str(sorted(pairs - pub_pairs)), str(sorted(pub_pairs - pairs))))

# ---------------------------------------------------------------- X8
emit("== X8 provenance (git blob SHA-1 vs origin pins on main)")


def git_blob_sha(data: bytes) -> str:
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


x8ok = 0
x8bad = 0
with open(os.path.join(KIT, "input", "origin-blob-shas-0950z.txt")) as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue
        rel, exp = line.split()
        p = os.path.join(K0920, rel)
        calc = git_blob_sha(readb(p))
        if calc == exp:
            x8ok += 1
        else:
            x8bad += 1
            emit("BAD  X8 provenance mismatch %s exp=%s got=%s" % (rel, exp, calc))
check("X8 provenance 46/46 git blob SHAs == origin pins on main",
      x8ok == 46 and x8bad == 0, "ok=%d bad=%d" % (x8ok, x8bad))

# ---------------------------------------------------------------- final
emit("")
emit("XCHECK0950Z_OK=%d XCHECK0950Z_BAD=%d" % (ok, bad))
out = "\n".join(lines) + "\n"
sys.stdout.write(out)
with open(os.path.join(KIT, "output", "transcript.txt"), "w") as f:
    f.write(out)
sys.exit(0 if bad == 0 else 1)
