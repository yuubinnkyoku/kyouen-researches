#!/usr/bin/env python3
"""xcheck_20418.py -- third-party full-face verification of the n11-20418
lane completion kit (published 2026-12-13 14:12Z, commits d33022bd + 9a628240).

Usage: xcheck_20418.py <kit-dir>

<kit-dir> is the published kit root (README.md, MANIFEST-sha256, input/,
output/, scripts/ as in research/experiments/n11-20418-lane-completion-1410z-20261213).
Everything is derived from the kit's own files; partner pin values come from
the in-repo 1100z 7pins kit (constants below, cross-checked there against
partner raws). No lane container or knowledge mount needed.

Checks:
  V0  gather parse walk (728 sections, sorted, unique) + laneout reconstruction
  V1  MANIFEST-sha256 16/16
  V2  kit's own verify_gather_parse_exact.py -> PARSE_EXACT_OK 728
  V3  consolidate re-derivation: raw-gate-passes / raw-third / raw-k18cal
      rebuilt from per-pass sections, byte-identity vs published outputs
  V4  independent from-scratch assembler -> results CSV byte-identity
      + win/loss/indef + two-impl agreement
  V5  invariants: .done/.third.done markers, r8216 15M-INDET->30M escalation,
      .err files empty, k18cal pins, log START key/legal + node lines,
      START banners/SKIP/DONE, seven pins node-exact vs 1100z partner values
  V6  kit's own assembler + consolidate re-run -> byte-identity
"""
import hashlib, os, re, shutil, subprocess, sys, tempfile

KIT = os.path.abspath(sys.argv[1])
GATHER = os.path.join(KIT, "input/lane-output-gather-20418.txt")
OUT = os.path.join(KIT, "output")
SCRIPTS = os.path.join(KIT, "scripts")
WORK = tempfile.mkdtemp(prefix="xcheck20418-")
LANEOUT = os.path.join(WORK, "laneout")

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(detail) if detail else ""))

def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---------- V0 parse gather ----------
data = open(GATHER, "rb").read()
sections = {}
order = []
i = 0
parse_ok = True
while i < len(data):
    nl = data.find(b"\n", i)
    if nl < 0:
        parse_ok = False
        break
    header = data[i:nl]
    if not header.startswith(b"==> "):
        parse_ok = False
        break
    name, szs = header[4:].rsplit(b" ", 1)
    name = name.decode()
    sz = int(szs)
    body = data[nl + 1: nl + 1 + sz]
    if len(body) != sz:
        parse_ok = False
        break
    sections[name] = body
    order.append(name)
    i = nl + 1 + sz
check("V0 gather parse walk (728 sections, no gaps/trailing)", parse_ok and len(order) == 728, f"n={len(order)}")
check("V0 gather sorted+unique", order == sorted(order) and len(set(order)) == len(order))

os.makedirs(LANEOUT, exist_ok=True)
for n, b in sections.items():
    with open(os.path.join(LANEOUT, n), "wb") as f:
        f.write(b)
check("V0 laneout reconstructed (728 files)", len(os.listdir(LANEOUT)) == 728)

# ---------- V1 MANIFEST ----------
man_ok, man_bad = 0, []
for line in open(os.path.join(KIT, "MANIFEST-sha256")).read().strip().split("\n"):
    h, p = line.split()
    if p.startswith("./"):
        p = p[2:]
    fp = os.path.join(KIT, p)
    if os.path.isfile(fp) and sha256(fp) == h:
        man_ok += 1
    else:
        man_bad.append(p)
check("V1 MANIFEST-sha256 16/16", man_ok == 16 and not man_bad, f"ok={man_ok} bad={man_bad}")

# ---------- V2 kit's own parse-exact verifier ----------
r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "verify_gather_parse_exact.py"), GATHER, LANEOUT],
                   capture_output=True, text=True)
check("V2 kit verify_gather_parse_exact.py", r.returncode == 0 and "PARSE_EXACT_OK 728" in r.stdout, r.stdout.strip())

# ---------- V3 consolidate re-derivation ----------
def rebuild_gate():
    lines = []
    for n in sorted(n for n in sections if re.match(r"r\d+\.(15000000|30000000)\.pp\d+\.out$", n)):
        row, cap, pp, _ = n.split(".")
        for line in sections[n].decode().split("\n"):
            if (line.startswith("replay,") or line.startswith("#")) and line:
                lines.append(f"{row},{cap},{pp},{line}")
    return ("\n".join(lines) + "\n").encode()

def rebuild_third():
    lines = []
    for n in sorted(n for n in sections if re.match(r"r\d+\.third\.[AB]\.\d+$", n)):
        parts = n.split(".")
        row, side, cap = parts[0], parts[2], parts[3]
        for line in sections[n].decode().split("\n"):
            if (line.startswith("third,") or line.startswith("#")) and line:
                lines.append(f"{row},{cap},{side},{line}")
    return ("\n".join(lines) + "\n").encode()

def rebuild_k18():
    lines = []
    for i in (1, 2):
        n = f"k18cal.pp{i}.out"
        if n in sections:
            for line in sections[n].decode().split("\n"):
                if (line.startswith("replay,") or line.startswith("#")) and line:
                    lines.append(f"k18cal,15000000,pp{i},{line}")
    n = "k18cal.third.txt"
    if n in sections:
        lines.append("k18cal,15000000,third," + sections[n].decode().rstrip("\n"))
    return ("\n".join(lines) + "\n").encode()

for label, reb, pub in (("raw-gate-passes.txt", rebuild_gate(), "raw-gate-passes.txt"),
                        ("raw-third.txt", rebuild_third(), "raw-third.txt"),
                        ("raw-k18cal.txt", rebuild_k18(), "raw-k18cal.txt")):
    published = open(os.path.join(OUT, pub), "rb").read()
    check(f"V3 consolidate re-derivation {label}", reb == published and sections.get(pub) == published,
          f"rebuilt={len(reb)} published={len(published)}")

# ---------- V4 independent assembler ----------
ROWS = list(range(8194, 8253))

def gate_fields(row, cap, p):
    n = f"r{row}.{cap}.pp{p}.out"
    if n not in sections:
        return None
    for line in sections[n].decode().split("\n"):
        if line.startswith("replay,"):
            parts = line.strip().split(",")
            return ",".join(parts[3:8])
    return None

def third_line(row, side, cap):
    n = f"r{row}.third.{side}.{cap}"
    if n not in sections:
        return None
    for line in sections[n].decode().split("\n"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

keylegal = {}
for row in ROWS:
    tl = None
    for cap in ("15000000", "30000000", "60000000"):
        tl = third_line(row, "A", cap)
        if tl:
            break
    assert tl is not None, row
    # third,row,stones,legal,legal,result,nodes,?,wallS,key_lo,key_hi,clean,...
    keylegal[row] = (f"{tl[9]}:{tl[10]}", int(tl[3]))

my_rows, bad, win_rows, loss_rows, indef_rows = [], [], [], [], []
for row in ROWS:
    key, legal = keylegal[row]
    f15 = [gate_fields(row, "15000000", p) for p in (1, 2, 3, 4)]
    assert all(x is not None for x in f15), row
    f30 = [gate_fields(row, "30000000", p) for p in (1, 2, 3, 4)]
    gres = gnodes = gcap = None
    if len(set(f15)) == 1:
        fl = f15[0].split(",")
        if fl[3] != "0":
            gres, gnodes, gcap = int(fl[3]), int(fl[4]), 15000000
        elif all(x is not None for x in f30) and len(set(f30)) == 1:
            fl2 = f30[0].split(",")
            gres, gnodes, gcap = int(fl2[3]), int(fl2[4]), 30000000
            if gres == 0:
                indef_rows.append(row)
        else:
            bad.append(f"r{row}: 15M INDET but 30M incomplete")
    else:
        bad.append(f"r{row}: 15M not node-exact")
    if int(f15[0].split(",")[0]) != legal:
        bad.append(f"r{row}: legal gate vs third-derived")
    tcap = 2 * gcap
    A, B = third_line(row, "A", str(tcap)), third_line(row, "B", str(tcap))
    if A is None or B is None:
        bad.append(f"r{row}: third pair missing at {tcap}")
        continue
    if ",".join(A[0:8] + A[9:]) != ",".join(B[0:8] + B[9:]):
        bad.append(f"r{row}: third pair mismatch")
    tres, tnodes = int(A[5]), int(A[6])
    if int(A[3]) != legal or int(A[4]) != legal:
        bad.append(f"r{row}: third legal declared/derived")
    if gres in (1, 2) and tres in (1, 2) and gres != tres:
        bad.append(f"r{row}: two-impl DISAGREE")
    if gres == 1: win_rows.append(row)
    elif gres == 2: loss_rows.append(row)
    my_rows.append((row, key, legal, gcap, gres, gnodes, tres, tnodes, tcap, "identical"))

csv_mine = "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n"
for r_ in my_rows:
    csv_mine += ",".join(str(x) for x in r_) + "\n"
csv_pub = open(os.path.join(OUT, "results-gate-20418.csv")).read()
check("V4 independent assembler CSV byte-identity", csv_mine == csv_pub,
      f"mine={len(csv_mine)}B pub={len(csv_pub)}B")
check("V4 win/loss/indef", win_rows == [8203, 8238] and len(loss_rows) == 57 and not indef_rows,
      f"win={win_rows} loss={len(loss_rows)} indef={indef_rows}")
check("V4 invariants (incl. two-impl 59/59)", not bad, f"bad={bad}")

# ---------- V5 invariants ----------
done_ok, done_detail = True, []
for row in ROWS:
    rec = next(r_ for r_ in my_rows if r_[0] == row)
    d = sections[f"r{row}.done"].decode().split()
    t = sections[f"r{row}.third.done"].decode().split()
    if not (int(d[0]) == rec[4] and int(d[1]) == rec[5] and int(d[2]) == rec[3]):
        done_ok = False; done_detail.append(f"r{row}.done {d}")
    if not (int(t[0]) == rec[6] and int(t[1]) == rec[7] and int(t[2]) == rec[8]):
        done_ok = False; done_detail.append(f"r{row}.third.done {t}")
check("V5 .done/.third.done markers 59/59 match CSV", done_ok, done_detail[:5])

f15_16 = [gate_fields(8216, "15000000", p) for p in (1, 2, 3, 4)]
f30_16 = [gate_fields(8216, "30000000", p) for p in (1, 2, 3, 4)]
r8216 = next(r_ for r_ in my_rows if r_[0] == 8216)
check("V5 r8216 15M-INDET -> 30M escalation decisive",
      len(set(f15_16)) == 1 and f15_16[0].split(",")[3] == "0"
      and len(set(f30_16)) == 1 and f30_16[0].split(",")[3] != "0" and r8216[3] == 30000000,
      f"15M={f15_16[0]} 30M={f30_16[0]} csvcap={r8216[3]}")
check("V5 all non-8216 rows decisive at 15M", all(r_[3] == 15000000 for r_ in my_rows if r_[0] != 8216))

err_sizes = {n: len(b) for n, b in sections.items() if n.endswith(".err")}
check("V5 all .err files empty (242)", len(err_sizes) == 242 and all(v == 0 for v in err_sizes.values()),
      f"count={len(err_sizes)} nonzero={[k for k, v in err_sizes.items() if v][:5]}")

k18_gate = {}
for i in (1, 2):
    for line in sections[f"k18cal.pp{i}.out"].decode().split("\n"):
        if line.startswith("replay,"):
            k18_gate[i] = ",".join(line.strip().split(",")[3:8])
k18_third = None
for line in sections["k18cal.third.txt"].decode().split("\n"):
    if line.startswith("third,"):
        k18_third = line.strip().split(",")
check("V5 k18cal gate pp1/pp2 pin 88,0,15000000,2,2794769",
      k18_gate.get(1) == "88,0,15000000,2,2794769" and k18_gate.get(2) == "88,0,15000000,2,2794769")
check("V5 k18cal third pin 2,3206199,1825665",
      k18_third is not None and k18_third[5] == "2" and k18_third[6] == "3206199" and k18_third[7] == "1825665")

log = sections["lane20418.log"].decode()
log_starts = {int(m.group(1)): (m.group(2), int(m.group(3)))
              for m in re.finditer(r"START r(\d+) key=([\d:]+) legal=(\d+)", log)}
log_ok, mismatch = len(log_starts) == 59, []
for row in ROWS:
    if log_starts.get(row) != keylegal[row]:
        log_ok = False
        mismatch.append(f"r{row} {log_starts.get(row)} vs {keylegal[row]}")
check("V5 log START key/legal vs third-derived 59/59", log_ok, mismatch[:5])

log15 = {int(m.group(1)): (int(m.group(2)), int(m.group(3)))
         for m in re.finditer(r"r(\d+) 15M 4/4 node-exact result=(\d+) nodes=(\d+)", log)}
logesc = {int(m.group(1)) for m in re.finditer(r"r(\d+) 15M 4/4 INDET -> 30M escalation", log)}
log30 = {int(m.group(1)): (int(m.group(2)), int(m.group(3)))
         for m in re.finditer(r"r(\d+) 30M 4/4 node-exact result=(\d+) nodes=(\d+)", log)}
log_thirds = {int(m.group(1)): (int(m.group(3)), int(m.group(4)), int(m.group(2)))
              for m in re.finditer(r"r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)", log)}
n_ok = len(log15) + len(log30) == 59 and len(log_thirds) == 59 and logesc == {8216}
n_mismatch = []
for r_ in my_rows:
    row = r_[0]
    if r_[3] == 15000000:
        if log15.get(row) != (r_[4], r_[5]) or row in logesc:
            n_ok = False; n_mismatch.append(f"r{row} gate log15 {log15.get(row)} vs {r_[4:6]}")
    else:
        if row not in logesc or log30.get(row) != (r_[4], r_[5]):
            n_ok = False; n_mismatch.append(f"r{row} gate esc/30M {log30.get(row)}")
    if log_thirds.get(row) != (r_[6], r_[7], r_[8]):
        n_ok = False; n_mismatch.append(f"r{row} third log {log_thirds.get(row)} vs {r_[6:9]}")
check("V5 log gate/third node lines vs sections 59/59", n_ok, n_mismatch[:5])
check("V5 log DONE banner 14:10:42Z", "14:10:42 LANE20418_DONE" in log)
check("V5 log initial START banner 10:07:28Z pinned bins",
      "LANE20418_START pid=414 deadline=1797170847 bin=36542394eb3f7ab0 third=08ea958ff59c3234" in log)
banners = re.findall(r"LANE20418_START pid=(\d+) deadline=(\d+) bin=36542394eb3f7ab0 third=08ea958ff59c3234", log)
check("V5 log 5 START banners (initial + 4 restarts), pinned bins", len(banners) == 5,
      f"pids={[b[0] for b in banners]}")
check("V5 log SKIP lines (restart re-scans)", log.count("SKIP") == 134, f"skip={log.count('SKIP')}")

PINS = {
    8203: ("r817", "1155454779397242881:131072", 86, 1, 3670429, 1, 4219297),
    8205: ("r1997", "1155173304420532225:131328", 94, 2, 6566159, 2, 7889833),
    8225: ("r6715", "1153062242095203328:68720001024", 100, 2, 9845678, 2, 11644822),
    8232: ("r6832", "1153062242095203328:67633152", 100, 2, 5752841, 2, 6767729),
    8238: ("r907", "1153062242095203328:589824", 86, 1, 4343605, 1, 4995320),
    8248: ("r6894", "1155173373140008961:131072", 102, 2, 7381639, 2, 8632350),
    8252: ("r6952", "1155173304437309441:131072", 102, 2, 6857128, 2, 8107003),
}
pin_ok, pin_detail = True, []
for fresh, (prow, pkey, plegal, gres, gnodes, tres, tnodes) in PINS.items():
    rec = next(r_ for r_ in my_rows if r_[0] == fresh)
    if not (rec[1] == pkey and rec[2] == plegal and rec[4] == gres and rec[5] == gnodes
            and rec[6] == tres and rec[7] == tnodes):
        pin_ok = False
        pin_detail.append(f"r{fresh}={prow}: {rec[1:8]}")
check("V5 seven pins discharge node-exact vs 1100z partner values", pin_ok, pin_detail)

# ---------- V6 kit's own assembler + consolidate re-run ----------
lane_stub = os.path.join(WORK, "lane")
os.makedirs(os.path.join(lane_stub, "input"), exist_ok=True)
os.makedirs(os.path.join(lane_stub, "output"), exist_ok=True)
for n in os.listdir(LANEOUT):
    shutil.copy(os.path.join(LANEOUT, n), os.path.join(lane_stub, "output", n))
with open(os.path.join(lane_stub, "input", "rows8194-8252-facts.txt"), "w") as f:
    for row in ROWS:
        key, legal = keylegal[row]
        f.write(f"{row},{key},{legal}\n")

def run_patched(script, outname):
    src = open(os.path.join(SCRIPTS, script)).read()
    src = src.replace('LANE = "/home/user/knowledge/kyouen-research/_n11-227th-class20418-lane"', f'LANE = "{lane_stub}"')
    p = os.path.join(WORK, outname)
    with open(p, "w") as f:
        f.write(src)
    return subprocess.run([sys.executable, p], capture_output=True, text=True)

r = run_patched("assemble_lane20418.py", "assemble_patched.py")
kit_csv = open(os.path.join(lane_stub, "output", "results-gate-20418.csv")).read()
check("V6 kit assembler re-run CSV byte-identity", r.returncode == 0 and kit_csv == csv_pub,
      f"rc={r.returncode}")
check("V6 kit assembler verify-report BAD=0", "BAD=0" in r.stdout and "win=2 loss=57" in r.stdout)
r = run_patched("consolidate_lane20418.py", "consolidate_patched.py")
cons_ok = (r.returncode == 0
           and open(os.path.join(lane_stub, "output", "raw-gate-passes.txt"), "rb").read() == open(os.path.join(OUT, "raw-gate-passes.txt"), "rb").read()
           and open(os.path.join(lane_stub, "output", "raw-third.txt"), "rb").read() == open(os.path.join(OUT, "raw-third.txt"), "rb").read()
           and open(os.path.join(lane_stub, "output", "raw-k18cal.txt"), "rb").read() == open(os.path.join(OUT, "raw-k18cal.txt"), "rb").read())
check("V6 kit consolidate re-run raws byte-identity", cons_ok, r.stdout.strip())

# ---------- summary ----------
npass = sum(1 for _, ok, _ in results if ok)
print(f"\nTOTAL: {npass}/{len(results)} PASS")
shutil.rmtree(WORK, ignore_errors=True)
sys.exit(0 if npass == len(results) else 1)
