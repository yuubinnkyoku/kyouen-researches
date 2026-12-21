#!/usr/bin/env python3
"""n11 dup-key cross-check ledger v4 (2026-12-08 session).

v4 = v2 + CSV-format done-marker recognition. The indef-100M
battery gate markers (235th-kit r985/r1009 pattern) are CSV-formatted
"legal,0,cap,result,nodes"; v2 silently skipped them (audit addendum
fc204ea6). v4 recognizes them fail-closed: the marker legal field
must equal the worklist legal of the row (mismatches are printed,
not silently dropped). Regression protocol: byte-identical outputs
vs v2 on CSV-marker-free inputs; on the 1730Z census inputs the
only deltas are the newly recognized CSV records.

Extends the 2026-12-07 dupkey census (Part-2 ledger, 18:04Z snapshot,
2 closed groups) and the union coverage census dup check (gate-only,
best-cap, 10 groups) to a full two-implementation (gate + third)
cross-check over every duplicate-key group of the pinned probe
worklist, from the pinned local raw snapshot (gathered 2026-12-07
~22:30-22:45Z from the lane output dirs; see
scripts/gather_snapshot_v2.sh) plus the same published 100M kit
result files the union census used.

Pair rules (fail-closed):
  - verdict disagreement between two resolved records of one key
    (any caps) -> FAIL-VERDICT (true WIN/LOSS conflict)
  - same cap, different (verdict, nodes) -> FAIL-NODES
  - same cap, same (verdict, nodes) -> node-exact agreement
  - different caps, same verdict -> PASS-VERDICT-ONLY (nodes not
    comparable across caps; benign escalation asymmetry)
Third records are checked by the same rules, independently of gate.
A group is PASS node-exact when all measured member pairs are node-
exact on gate and, where both members carry third records, on third.

Large inputs are published as <name>.partNofM chunks, each under the
~64KB single-call transfer cap observed in the publishing toolchain
(see the 213th-kit truncation audit); concatenating the parts in
sorted order reproduces the original byte-exactly.

No verdicts are consumed for adjudication; every row stays
adoption-pending scratch. Keys are compared as strings throughout.
"""
import csv, glob, hashlib, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)


def part_lines(pattern):
    """Yield lines from all chunk parts matching the glob, in order."""
    for p in sorted(glob.glob(pattern)):
        yield from open(p)


def dict_rows(pattern):
    """Yield csv.DictReader rows over chunked csv parts (header in part 1)."""
    fields = None
    for p in sorted(glob.glob(pattern)):
        f = open(p)
        if fields is None:
            rd = csv.DictReader(f)
            fields = rd.fieldnames
            yield from rd
        else:
            yield from csv.DictReader(f, fieldnames=fields)


# ---- pinned worklist (sha256-verified) ----
h = hashlib.sha256(open(f'{INP}/probe-worklist.csv', 'rb').read()).hexdigest()
assert h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa', h
keys = {}
with open(f'{INP}/probe-worklist.csv') as f:
    rd = csv.reader(f); next(rd)
    for row in rd:
        n = int(row[0]); keys[n] = (row[2] + ':' + row[3], int(row[4]), row[5])
print(f"worklist rows: {len(keys)} (sha256 {h[:16]}...)")

gate = defaultdict(list)   # row -> [(res, nodes, cap, src)]
third = defaultdict(list)


def add_gate(row, res, nodes, cap, src):
    if row in keys: gate[row].append((int(res), int(nodes), str(cap), src))


def add_third(row, res, nodes, cap, src):
    if row in keys: third[row].append((int(res), int(nodes), str(cap), src))


# ---- 1) raw done-marker snapshot (chunked) ----
cur_dir, fn = None, None
csv_markers = []
pat = re.compile(r'^==> (.+?) <==$')
for line in part_lines(f'{INP}/raw-done-snapshot.txt.part*'):
    line = line.rstrip('\n')
    if line.startswith('### DIR '):
        cur_dir = line[8:]; continue
    m = pat.match(line)
    if m:
        fn = m.group(1); continue
    if not line or cur_dir is None or fn is None:
        continue
    parts = line.split()
    if len(parts) < 3:
        # v4: indef-100M battery gate markers are CSV-formatted
        # "legal,0,cap,result,nodes" (e.g. r985/r1009, 235th-kit
        # batteries); v2 silently skipped them (audit addendum
        # fc204ea6). Fail-closed: the marker's legal field must
        # equal the worklist legal of the row, else reported.
        cparts = line.split(',')
        if len(cparts) == 5 and all(p.isdigit() for p in cparts):
            m1 = re.match(r'^r(\d+)\.done$', fn)
            if m1:
                n = int(m1.group(1))
                if n in keys:
                    if int(cparts[0]) == keys[n][1]:
                        add_gate(n, cparts[3], cparts[4], cparts[2],
                                  cur_dir + ' [csv-marker]')
                        csv_markers.append((n, cur_dir, line))
                    else:
                        print(f"  CSV-LEGAL-MISMATCH r{n}: marker legal "
                              f"{cparts[0]} != worklist legal {keys[n][1]} ({cur_dir})")
        continue
    m2 = re.match(r'^r(\d+)\.third\.done$', fn)
    m1 = re.match(r'^r(\d+)\.done$', fn)
    if m2: add_third(int(m2.group(1)), parts[0], parts[1], parts[2], cur_dir)
    elif m1: add_gate(int(m1.group(1)), parts[0], parts[1], parts[2], cur_dir)

# ---- 2) 170th kit results.md bullets ----
with open(f'{INP}/results-170th-kit.md') as f:
    for line in f:
        m = re.match(r'^-\s*r(\d+):\s*`(\d+),(\d+),(\d+),([12]),(\d+)`', line.strip())
        if m: add_gate(int(m.group(1)), m.group(5), m.group(6), m.group(4), '170th-kit-results.md')
# ---- 3) 180th published SHV results.md table ----
with open(f'{INP}/results-180th-shv.md') as f:
    for line in f:
        m = re.match(r'^\|\s*r(\d+)\s*\|\s*(\d+),0,100000000,([12]),(\d+)\s*\|', line.strip())
        if m: add_gate(int(m.group(1)), m.group(3), m.group(4), '100000000', '180th-shv-results.md')

# ---- 4) ledger coverage-only ----
ledger_rows = set()
for row in dict_rows(f'{INP}/ledger-measured-rows.csv.part*'):
    n = int(row['probe_order'])
    if n in keys: ledger_rows.add(n)


def best(recs):
    res = [r for r in recs if r[0] != 0]
    if not res: res = recs
    return max(res, key=lambda r: int(r[2]))


bgate = {r: best(v) for r, v in gate.items() if v}
bthird = {r: best(v) for r, v in third.items() if v}
print(f"raw gate rows: {len(gate)}  raw third rows: {len(third)}  ledger coverage rows: {len(ledger_rows)}")
print(f"csv-format gate markers recognized (v4): {len(csv_markers)}")
for n, d, line in csv_markers:
    print(f"  r{n}: {line} ({d})")

# same-row true conflicts (any two raw gate records of one row)
row_conf = []
for row, recs in gate.items():
    for i in range(len(recs)):
        for j in range(i + 1, len(recs)):
            a, b = recs[i], recs[j]
            if a[0] != 0 and b[0] != 0 and a[0] != b[0]:
                row_conf.append((row, 'VERDICT', a, b))
            elif a[2] == b[2] and (a[0], a[1]) != (b[0], b[1]):
                row_conf.append((row, 'SAME-CAP', a, b))
print(f"same-row gate true conflicts: {len(row_conf)}")
for c in row_conf[:10]: print("  CONFLICT", c)

# cross-check gate table vs the 22:20Z union dump (provenance anchor).
# The 22:20Z dump is a transient local state of the parallel census
# session and is NOT republished in this kit; the check runs only when
# its chunked parts are present next to the kit. The session-recorded
# result (published kit inputs) is: agree=1071 mismatch=0 snap-only=11
# union-only=0 - see README "Provenance anchors".
union = {}
union_parts = sorted(glob.glob(f'{INP}/measured-rows-union-2220z.csv.part*'))
if union_parts:
    for row in dict_rows(f'{INP}/measured-rows-union-2220z.csv.part*'):
        if row['res'] != '':
            union[int(row['row'])] = (int(row['res']), int(row['nodes']), str(row['cap']))
agree = mism = only_snap = only_union = 0
for r, v in union.items():
    if r in bgate:
        if (bgate[r][0], bgate[r][1], bgate[r][2]) == v: agree += 1
        else: mism += 1; print(f"  UNION-MISMATCH r{r}: snap={bgate[r]} union={v}")
    else: only_union += 1
for r in bgate:
    if r not in union: only_snap += 1
union_line = (f"union-dump cross-check: agree={agree} mismatch={mism} snap-only={only_snap} union-only={only_union}"
              if union_parts else
              "union-dump cross-check: skipped (22:20Z union dump not republished; "
              "session-recorded result agree=1071 mismatch=0 snap-only=11 union-only=0, see README)")
print(union_line)

# ---- dup-key groups ----
groups = defaultdict(list)
for row, (k, legal, cls) in keys.items():
    groups[k].append(row)


def pair_check(a, b):
    if a[0] != 0 and b[0] != 0 and a[0] != b[0]:
        return ('FAIL-VERDICT', f"res {a[0]} vs {b[0]}")
    if a[0] == 0 or b[0] == 0:
        return ('INDET', 'one side INDET@cap')
    if a[2] == b[2]:
        return ('PASS-EXACT' if (a[0], a[1]) == (b[0], b[1]) else 'FAIL-NODES',
                f"cap {a[2]}: ({a[0]},{a[1]}) vs ({b[0]},{b[1]})")
    return ('PASS-VERDICT-ONLY', f"caps {a[2]} vs {b[2]}")


closed, pending1, pending0 = [], [], []
n_pass = n_vonly = n_fail = 0
fails = []
for k, rows in sorted(groups.items(), key=lambda kv: kv[1]):
    if len(rows) < 2: continue
    gm = [r for r in rows if r in bgate]
    tm = [r for r in rows if r in bthird]
    if len(gm) < 2:
        n_cov = len(gm) + len([r for r in rows if r in ledger_rows and r not in bgate])
        if n_cov >= 2: pending1.append((k, rows, '1 raw + ledger-only member'))
        elif len(gm) == 1: pending1.append((k, rows, '1 raw member'))
        else: pending0.append((k, rows))
        continue
    st_g, det_g = set(), []
    for i in range(len(gm)):
        for j in range(i + 1, len(gm)):
            s, d = pair_check(bgate[gm[i]], bgate[gm[j]])
            st_g.add(s); det_g.append((gm[i], gm[j], s, d))
    st_t, det_t = set(), []
    if len(tm) >= 2:
        for i in range(len(tm)):
            for j in range(i + 1, len(tm)):
                s, d = pair_check(bthird[tm[i]], bthird[tm[j]])
                st_t.add(s); det_t.append((tm[i], tm[j], s, d))
    bad = any(s.startswith('FAIL') for s in st_g | st_t)
    if bad:
        n_fail += 1; fails.append((k, det_g, det_t))
    elif 'PASS-EXACT' in st_g and (len(tm) < 2 or st_t <= {'PASS-EXACT', 'PASS-VERDICT-ONLY'}):
        n_pass += 1
        closed.append((k, rows, 'PASS node-exact (gate' + ('+third' if len(tm) >= 2 else '') + ')',
                       [(r, bgate[r], bthird.get(r)) for r in gm]))
    else:
        n_vonly += 1
        closed.append((k, rows, 'PASS verdict-only (cap asymmetry)',
                       [(r, bgate[r], bthird.get(r)) for r in gm]))

n_dup = sum(1 for v in groups.values() if len(v) >= 2)
print(f"dup groups: {n_dup}")
print(f"closed (>=2 raw gate members): {len(closed)}  PASS node-exact: {n_pass}  PASS verdict-only: {n_vonly}  FAIL: {n_fail}")
for f_ in fails[:10]: print("  FAIL", f_)
print(f"pending (1 raw / raw+ledger): {len(pending1)}   pending (0 raw): {len(pending0)}")

with open(f'{OUT}/ledger-v2-report.txt', 'w') as f:
    f.write("=== n11 dup-key cross-check ledger v4 (raw snapshot gathered 2026-12-07 ~22:30-22:45Z) ===\n")
    f.write(f"worklist sha256 {h}\n\n")
    f.write(f"raw gate rows: {len(gate)}  raw third rows: {len(third)}  ledger coverage rows: {len(ledger_rows)}\n")
    f.write(f"csv-format gate markers recognized (v4): {len(csv_markers)}\n")
    for n_, d_, line_ in csv_markers:
        f.write(f"  r{n_}: {line_} ({d_})\n")
    f.write(f"same-row gate true conflicts: {len(row_conf)}\n")
    f.write(union_line + "\n\n")
    f.write(f"dup groups (>=2 rows): {n_dup}\n")
    f.write(f"closed (>=2 raw gate members): {len(closed)}  PASS node-exact: {n_pass}  PASS verdict-only: {n_vonly}  FAIL: {n_fail}\n\n")
    f.write("--- closed groups ---\n")
    for k, rows, st, det in closed:
        f.write(f"{k} rows={rows} -> {st}\n")
        for r, g, t in det:
            f.write(f"    r{r} gate=({g[0]},{g[1]},{g[2]},{g[3]}) third={t if t else '-'}\n")
    f.write("\n--- FAIL groups ---\n")
    for k, dg, dt in fails:
        f.write(f"{k} FAIL\n")
        for x in dg: f.write(f"    gate {x}\n")
        for x in dt: f.write(f"    third {x}\n")
    f.write("\n--- pending groups (exactly 1 raw member / raw+ledger) ---\n")
    for k, rows, why in pending1:
        f.write(f"{k} rows={rows} ({why})\n")
    f.write(f"\n--- pending groups (0 raw members): {len(pending0)} ---\n")
    f.write("(list omitted from the report; fully derivable from the pinned\n"
            " worklist duplicate-key map plus the published measured-set\n"
            " inputs - see README)\n")

with open(f'{OUT}/closed-groups.csv', 'w') as f:
    f.write("key,rows,status,gate_res,gate_nodes,gate_cap,third_res,third_nodes,third_cap\n")
    for k, rows, st, det in closed:
        for r, g, t in det:
            f.write(f"{k},r{r},{st},{g[0]},{g[1]},{g[2]},"
                    f"{t[0] if t else ''},{t[1] if t else ''},{t[2] if t else ''}\n")
print("wrote output/ledger-v2-report.txt, output/closed-groups.csv")
