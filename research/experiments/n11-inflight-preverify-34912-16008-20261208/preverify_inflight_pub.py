#!/usr/bin/env python3
"""Read-only in-flight preverify of an n11 lane (local copy of output/).
Parses the per-pass .out / .third.AB file formats (no row prefix; the
row/cap/pass identity comes from the filename)."""
import os, re, sys, collections
lane_dir, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out = lane_dir
rows = [str(i) for i in range(lo, hi + 1)]
fails = []
def bad(m): fails.append(m); print("FAIL:", m)

gate = collections.defaultdict(lambda: collections.defaultdict(list))  # row -> cap -> [(pp, fields)]
for fn in os.listdir(out):
    m = re.match(r"r(\d+)\.(\d+)\.pp(\d)\.out$", fn)
    if not m: continue
    r, cap, pp = m.group(1), int(m.group(2)), int(m.group(3))
    for line in open(os.path.join(out, fn)):
        p = line.split(",")
        if len(p) >= 11 and p[0] == "replay":
            gate[r][cap].append((pp, p))
third = collections.defaultdict(dict)  # row -> impl -> (cap, fields)
for fn in os.listdir(out):
    m = re.match(r"r(\d+)\.third\.([AB])\.(\d+)$", fn)
    if not m: continue
    r, impl, cap = m.group(1), m.group(2), int(m.group(3))
    for line in open(os.path.join(out, fn)):
        p = line.split(",")
        if len(p) >= 12 and p[0] == "third":
            third[r][(impl, cap)] = p

gate_done_rows, third_done_rows, verdicts = [], [], {}
third_indef = []
for r in rows:
    if r not in gate: continue
    caps = gate[r]
    done_marker = os.path.exists(os.path.join(out, f"r{r}.done"))
    ok_caps = []
    for cap in sorted(caps):
        passes = caps[cap]
        # fields: replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
        norm = [(pp, tuple(p[:8]) + tuple(p[9:])) for pp, p in passes]  # drop wall_s idx8
        tuples = set(t for _, t in norm)
        if len(tuples) != 1:
            bad(f"r{r} cap{cap}: gate passes not node-exact ({len(tuples)} tuples)"); continue
        ok_caps.append((cap, norm[0][1]))
    if not ok_caps: continue
    res_cap, res_tuple = None, None
    for cap, t in ok_caps:
        if len(caps[cap]) == 4: res_cap, res_tuple = cap, t
    if res_cap is None:
        bad(f"r{r}: no cap with 4 passes (caps={[(c, len(caps[c])) for c in sorted(caps)]})"); continue
    if done_marker:
        gate_done_rows.append(r)
        verdicts[r] = (res_cap, int(res_tuple[6]), int(res_tuple[7]))
    tdone = os.path.exists(os.path.join(out, f"r{r}.third.done"))
    # collect complete pairs per cap (both A and B at the same cap)
    pairs = {}
    for impl in ("A", "B"):
        pass
    bycap = {}
    for (impl, cap), p in third.get(r, {}).items():
        bycap.setdefault(cap, {})[impl] = p
    complete_caps = sorted(c for c, d in bycap.items() if set(d) == {"A", "B"})
    if complete_caps:
        ca = complete_caps[-1]  # final escalation pair = highest cap
        pa, pb = bycap[ca]["A"], bycap[ca]["B"]
        na = tuple(pa[:8]) + tuple(pa[9:])
        nb = tuple(pb[:8]) + tuple(pb[9:])
        if na != nb: bad(f"r{r}: third A/B not node-identical @cap{ca}")
        st = pa[11]
        if st == "clean":
            if tdone:
                third_done_rows.append(r)
                if r in verdicts and int(pa[5]) != verdicts[r][1]:
                    bad(f"r{r}: two-impl DISAGREE gate={verdicts[r][1]} third={pa[5]} @cap{ca}")
            else:
                bad(f"r{r}: final third pair clean but no .third.done")
        else:
            # runlimit:cap at the final pair = third INDET (corroboration gap, disclosed)
            third_indef.append((r, ca, verdicts.get(r)))
    elif tdone:
        bad(f"r{r}: .third.done exists but no complete pair ({sorted(third.get(r, {}).keys())})")

logf = None
for fn in os.listdir(out):
    if fn.endswith(".log"): logf = os.path.join(out, fn); break
log_gate, log_third = set(), set()
if logf:
    for l in open(logf):
        m = re.match(r"\d\d:\d\d:\d\d r(\d+) \d+M 4/4", l)
        if m: log_gate.add(m.group(1))
        m = re.match(r"\d\d:\d\d:\d\d r(\d+) third pair", l)
        if m: log_third.add(m.group(1))
mg = [r for r in gate_done_rows if r not in log_gate]
mt = [r for r in third_done_rows if r not in log_third]
if mg: bad(f"gate-done rows absent from lane log: {mg}")
if mt: bad(f"third-done rows absent from lane log: {mt}")

wins = sorted(int(r) for r, v in verdicts.items() if v[1] == 1)
losses = sorted(int(r) for r, v in verdicts.items() if v[1] == 2)
esc = sorted(set(v[0] for v in verdicts.values() if v[0] != 15000000))
print(f"lane={lane_dir} rows={len(rows)}")
print(f"gate-complete rows: {len(gate_done_rows)} | third-complete: {len(third_done_rows)}")
print(f"verdicts re-derived: {len(verdicts)} | win={len(wins)} {wins} | loss={len(losses)}")
print(f"30M gate escalations among completed: {esc}")
print(f"in-flight/partial rows (disclosed): {sorted(int(r) for r in gate if r not in gate_done_rows)}")
print(f"third-INDET at final cap (corroboration gaps, disclosed): {third_indef}")
print(f"PREVERIFY_BAD={len(fails)}")
