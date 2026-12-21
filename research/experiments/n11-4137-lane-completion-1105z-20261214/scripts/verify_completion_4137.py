#!/usr/bin/env python3
"""verify_completion_4137.py <kit-dir> -- self-contained verification of the
class-4137 lane completion kit (probe worklist rows 2276-2331, 56 rows).

Re-derives everything from the kit's OWN published files (no lane mount
needed): the lane-output gather file, the results CSV, the lane log, the
facts file and MANIFEST-sha256. Checks:

  V1  gather internal parse-exact (840 files, unique names, exact sizes)
  V2  per-row gate battery: 4 passes node-exact identical at the final cap,
      15M battery present+INDET-identical whenever the final cap is 30M,
      replay key/legal == facts file, budget == cap
  V3  per-row third: resolved rows -> A/B pair identical on all fields but
      wallS, clean marker, values == .third.done, two-impl agreement with
      the gate; indef rows -> A at 30M runlimit:cap with nodes=cap+1
  V4  results CSV agreement with the derived per-row values (all 10 fields)
  V5  summary tallies: 56 measured, win=16 loss=32 indef=8, two_impl 44/44
  V6  pincheck obligations: r2317 backward cache pin (ledger r544end.cache
      values), r2328 forward dup pin form
  V7  WIN-form node-ratio band [1.10, 1.25] for rows with resolved third
  V8  cross-references to the published side kits (0840z/0900z/1002z/2155z):
      lane-side raws consistent with every side-kit resolution
  V9  residue accounting: exactly 12 indef-marker rows, 7 side-resolved,
      r2312 lane-closed with node-exact 2155z agreement, 5 new open rows
  V10 lane log: LANE4137_DONE present, no conflict markers
  V11 MANIFEST-sha256: every kit file hash matches its pin

Prints one line per check group and a final COMPLETION4137_OK <n> / BAD <n>.
Exit 0 iff BAD==0."""
import os, sys, hashlib

kit = sys.argv[1] if len(sys.argv) > 1 else "."
GPATH = os.path.join(kit, "input", "lane-output-gather-4137.txt")
FACTS = os.path.join(kit, "input", "rows2276-2331-facts.txt")
CSV = os.path.join(kit, "output", "results-gate-4137.csv")
LOG = os.path.join(kit, "output", "lane4137.log")

ok = 0
bad = 0
def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f"BAD {name}: {detail}")

# ---------- V1 gather parse ----------
data = open(GPATH, "rb").read()
files = {}
i = 0
v1bad = 0
while i < len(data):
    nl = data.find(b"\n", i)
    if nl < 0:
        v1bad += 1; print(f"BAD v1 trailing bytes at {i}"); break
    header = data[i:nl]
    if not header.startswith(b"==> "):
        v1bad += 1; print(f"BAD v1 header at {i}: {header[:60]!r}"); break
    name, szs = header[4:].rsplit(b" ", 1)
    name = name.decode(); sz = int(szs)
    body = data[nl+1: nl+1+sz]
    if len(body) != sz:
        v1bad += 1; print(f"BAD v1 short body {name}")
    if name in files:
        v1bad += 1; print(f"BAD v1 duplicate name {name}")
    files[name] = body
    i = nl + 1 + sz
check("v1-gather-parse", v1bad == 0 and len(files) == 840, f"files={len(files)} v1bad={v1bad}")

def txt(name):
    return files[name].decode()

# ---------- facts ----------
facts = {}
for line in open(FACTS):
    line = line.strip()
    if not line or not line[0].isdigit():
        continue
    row, key, legal = line.split(",")
    facts[int(row)] = (key, int(legal))
check("v1-facts-56", len(facts) == 56, f"facts={len(facts)}")

ROWS = list(range(2276, 2332))

def parse_done(name):
    parts = txt(name).split()
    return int(parts[0]), int(parts[1]), int(parts[2]), (parts[3] if len(parts) > 3 else "")

def parse_replay(name):
    for line in txt(name).splitlines():
        if line.startswith("replay,"):
            f = line.split(",")
            return dict(id=f[1], stones=f[2], legal=int(f[3]), is_or=f[4],
                        budget=int(f[5]), result=int(f[6]), nodes=int(f[7]),
                        wall=f[8], key_lo=f[9], key_hi=f[10])
    return None

def parse_third(name):
    for line in txt(name).splitlines():
        if line.startswith("third,"):
            f = line.split(",")
            return dict(row=f[1], stones=f[2], legalA=int(f[3]), legalB=int(f[4]),
                        result=int(f[5]), nodes=int(f[6]), nodes2=f[7],
                        wall=f[8], key_lo=f[9], key_hi=f[10], marker=f[11])
    return None

derived = {}
for r in ROWS:
    key, legal = facts[r]
    klo, khi = key.split(":")
    dres, dnodes, dcap, dmark = parse_done(f"r{r}.done")
    # ---- V2 gate battery ----
    passes = [parse_replay(f"r{r}.{dcap}.pp{k}.out") for k in (1, 2, 3, 4)]
    sig = [(p["legal"], p["budget"], p["result"], p["nodes"], p["key_lo"], p["key_hi"]) for p in passes]
    check(f"v2-r{r}-gate-4pass-identical", len(set(sig)) == 1, f"{sig}")
    p = passes[0]
    check(f"v2-r{r}-gate-budget", p["budget"] == dcap, f"{p['budget']} vs {dcap}")
    check(f"v2-r{r}-gate-key", p["key_lo"] == klo and p["key_hi"] == khi, f"{p['key_lo']}:{p['key_hi']} vs {key}")
    check(f"v2-r{r}-gate-legal", p["legal"] == legal, f"{p['legal']} vs {legal}")
    if dres != 0:
        check(f"v2-r{r}-gate-resolved", p["result"] == dres and p["nodes"] == dnodes,
              f"pass=({p['result']},{p['nodes']}) done=({dres},{dnodes})")
    else:
        check(f"v2-r{r}-gate-indef", p["result"] == 0 and p["nodes"] == dcap and dmark == "indef",
              f"pass=({p['result']},{p['nodes']}) done=({dres},{dnodes},{dmark})")
    if dcap == 30000000:
        p15 = [parse_replay(f"r{r}.15000000.pp{k}.out") for k in (1, 2, 3, 4)]
        sig15 = [(q["legal"], q["budget"], q["result"], q["nodes"], q["key_lo"], q["key_hi"]) for q in p15]
        check(f"v2-r{r}-15m-identical", len(set(sig15)) == 1, f"{sig15}")
        check(f"v2-r{r}-15m-indef", p15[0]["result"] == 0 and p15[0]["nodes"] == 15000000,
              f"{sig15[0]}")
    # ---- V3 third ----
    tres, tnodes, tcap, tmark = parse_done(f"r{r}.third.done")
    if tmark == "indef":
        A = parse_third(f"r{r}.third.A.30000000")
        check(f"v3-r{r}-third-indef", A is not None and A["result"] == 0 and A["nodes"] == 30000001
              and A["marker"] == "runlimit:cap" and tres == 0 and tnodes == 30000001,
              f"A={A} td=({tres},{tnodes},{tmark})")
        if f"r{r}.third.A.15000000" in files:
            A15 = parse_third(f"r{r}.third.A.15000000")
            check(f"v3-r{r}-third15-indef", A15["result"] == 0 and A15["nodes"] == 15000001
                  and A15["marker"] == "runlimit:cap", f"{A15}")
    else:
        A = parse_third(f"r{r}.third.A.{tcap}")
        B = parse_third(f"r{r}.third.B.{tcap}")
        fa = txt(f"r{r}.third.A.{tcap}").split(",")
        fb = txt(f"r{r}.third.B.{tcap}").split(",")
        del fa[8], fb[8]  # wallS
        check(f"v3-r{r}-pair-identical", fa == fb, f"A={fa} B={fb}")
        check(f"v3-r{r}-third-values", A["result"] == tres and A["nodes"] == tnodes
              and A["marker"] == "clean", f"A={A} td=({tres},{tnodes})")
        check(f"v3-r{r}-third-key", A["key_lo"] == klo and A["key_hi"] == khi, f"{A['key_lo']}:{A['key_hi']}")
        if dres != 0:
            check(f"v3-r{r}-two-impl-agree", tres == dres, f"gate={dres} third={tres}")
        if tcap == 30000000 and f"r{r}.third.A.15000000" in files:
            A15 = parse_third(f"r{r}.third.A.15000000")
            check(f"v3-r{r}-third15-runlimit", A15["result"] == 0 and A15["nodes"] == 15000001
                  and A15["marker"] == "runlimit:cap", f"{A15}")
    derived[r] = dict(key=key, legal=legal, cap=dcap, res=dres, nodes=dnodes,
                      tres=tres, tnodes=tnodes, tcap=tcap, tmark=tmark)

# ---------- V4 CSV ----------
lines = [l for l in open(CSV).read().splitlines() if l and not l.startswith("row,")]
check("v4-csv-56", len(lines) == 56, f"{len(lines)}")
for line in lines:
    f = line.split(",")
    r = int(f[0])
    d = derived[r]
    tv = str(d["tres"]) if d["tmark"] != "indef" else "None"
    tn = str(d["tnodes"]) if d["tmark"] != "indef" else "None"
    tc = str(d["tcap"]) if d["tmark"] != "indef" else "None"
    tp = "identical" if d["tmark"] != "indef" else "None"
    want = [str(r), d["key"], str(d["legal"]), str(d["cap"]), str(d["res"]),
            str(d["nodes"]), tv, tn, tc, tp]
    check(f"v4-r{r}-csv", f == want, f"got={f} want={want}")

# ---------- V5 summary ----------
win = [r for r in ROWS if derived[r]["res"] == 1]
loss = [r for r in ROWS if derived[r]["res"] == 2]
indef = [r for r in ROWS if derived[r]["res"] == 0]
two = [r for r in ROWS if derived[r]["res"] != 0 and derived[r]["tmark"] != "indef"]
agree = [r for r in two if derived[r]["tres"] == derived[r]["res"]]
check("v5-win-16", win == [2280, 2285, 2287, 2292, 2303, 2304, 2306, 2307, 2308,
                           2312, 2315, 2316, 2317, 2322, 2328, 2330], f"{win}")
check("v5-loss-32", len(loss) == 32, f"{len(loss)}")
check("v5-indef-8", indef == [2281, 2288, 2301, 2302, 2319, 2321, 2324, 2325], f"{indef}")
check("v5-two-impl-44-44", len(two) == 44 and len(agree) == 44, f"{len(two)}/{len(agree)}")

# ---------- V6 pincheck obligations ----------
d = derived[2317]
check("v6-r2317-backward-pin", d["res"] == 1 and d["nodes"] == 9505485
      and d["tres"] == 1 and d["tnodes"] == 11092888,
      f"r2317={d}")  # ledger r544end.cache: gate @9,505,485, third pair 11,092,888
d = derived[2328]
check("v6-r2328-forward-pin-armed", d["res"] == 1 and d["tres"] == 1 and d["tmark"] != "indef",
      f"r2328={d}")

# ---------- V7 WIN node-ratio band ----------
for r in win:
    d = derived[r]
    if d["tmark"] != "indef":
        ratio = d["tnodes"] / d["nodes"]
        check(f"v7-r{r}-ratio-band", 1.10 <= ratio <= 1.25, f"{ratio:.4f}")

# ---------- V8 side-kit cross-references ----------
SIDE = {
    2280: ("gate", 1, 25791918, "lane 30M; 0840z kit third 60M pair 1 @30,786,090"),
    2281: ("indef", None, None, "0900z kit: gate 60M 1 @30,929,258, third pair 1 @36,424,190"),
    2288: ("indef", None, None, "1002z kit: gate 60M 1 @43,554,336, third pair 1 @51,729,203"),
    2289: ("loss-third-indef", 2, 26342630, "1002z kit: third 60M pair 2 @31,412,128"),
    2292: ("gate", 1, 26006514, "2155z kit: third 60M pair 1 @30,758,630"),
    2301: ("indef", None, None, "2155z kit: gate 60M 2 @51,649,725, third 90M pair 2 @62,108,435"),
    2302: ("indef", None, None, "2155z kit: gate 60M 2 @40,008,003, third 60M pair 2 @48,402,489"),
    2312: ("third", 1, 16337165, "2155z kit third 60M pair 1 @16,337,165 == lane 30M re-run"),
}
for r, (kind, res, nodes, note) in SIDE.items():
    d = derived[r]
    if kind == "gate":
        check(f"v8-r{r}-side-gate", d["res"] == res and d["nodes"] == nodes, f"{d} ({note})")
    elif kind == "third":
        check(f"v8-r{r}-side-third", d["tres"] == res and d["tnodes"] == nodes, f"{d} ({note})")
    elif kind == "indef":
        check(f"v8-r{r}-side-indef-consistent", d["res"] == 0 and d["tmark"] == "indef",
              f"{d} (side kit resolved above 30M: {note})")
    elif kind == "loss-third-indef":
        check(f"v8-r{r}-side-loss-third-indef", d["res"] == 2 and d["nodes"] == nodes
              and d["tmark"] == "indef", f"{d} ({note})")

# ---------- V9 residue accounting ----------
residue = sorted(r for r in ROWS if derived[r]["res"] == 0 or derived[r]["tmark"] == "indef")
check("v9-residue-12", residue == [2280, 2281, 2288, 2289, 2292, 2301, 2302, 2319, 2321,
                                   2324, 2325, 2331], f"{residue}")
side_resolved = {2280, 2281, 2288, 2289, 2292, 2301, 2302}
lane_closed = {2312}  # third re-run at 30M resolved, node-exact == 2155z kit
new_open = set(residue) - side_resolved
check("v9-new-open-5", new_open == {2319, 2321, 2324, 2325, 2331}, f"{sorted(new_open)}")

# ---------- V10 lane log ----------
log = open(LOG).read()
check("v10-lane-done", "LANE4137_DONE (queue complete)" in log, "missing DONE marker")
check("v10-no-conflict", "CONFLICT" not in log, "conflict marker in log")
starts = sum(1 for l in log.splitlines() if " START r" in l)
check("v10-starts-positive", starts >= 56, f"starts={starts}")

# ---------- V11 MANIFEST ----------
mpath = os.path.join(kit, "MANIFEST-sha256")
pins = {}
for line in open(mpath):
    line = line.strip()
    if not line:
        continue
    h, rel = line.split(None, 1)
    rel = rel.split("*")[-1]
    pins[rel] = h
nman = 0
for root, dirs, fnames in os.walk(kit):
    for fn in sorted(fnames):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, kit)
        if rel == "MANIFEST-sha256" or rel.replace("\\", "/").startswith("output/verify-run"):
            continue  # self-referential: the verifier's own run logs
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        check(f"v11-manifest-{rel}", pins.get(rel) == h, f"pin={pins.get(rel)} actual={h}")
        nman += 1
pin_nonrun = {k: v for k, v in pins.items()
             if not k.replace("\\", "/").startswith("output/verify-run")}
check("v11-manifest-count", nman == len(pin_nonrun) and set(pin_nonrun) <= set(pins),
      f"files={nman} pins={len(pin_nonrun)}")

print(f"COMPLETION4137_OK checks={ok} BAD={bad}")
sys.exit(0 if bad == 0 else 1)
