"""verify49_mag_k1213.py - P-band magnitude engine verification for law49,
k in {12,13}, via the DP engine (rowdp; extends beyond the lru_cache OOM
ceiling - boxes up to ~1.4M comps are reachable).

The exhaustive s<=40 engine runs see only AS claims at k=12,13 (the P band
starts at larger s, e.g. (8^11,6) P(0) at s=94). This script verifies
P-predicted comps against the engine with window = tau+12, stratified:
one+ representative per (family, o, tau-bucket) class from the balanced and
near-max families over the entry region, plus the (m^k) entry ladder, plus
explicit coverage of the j-specific novel substitution events (core min
value == k-5: trailing 7s at k=12, trailing 8s at k=13).

Entry region / box caps: max <= 11 for k=12, max <= 9 for k=13 (larger-M
novel comps are covered by the mining probes (10^11,7), (11^11,7),
(10^12,8), (11^12,8)); tau <= 26.

Chunked driver: argv = k budget_seconds; checkpoints mag_progress_k<k>.json;
appends to output/out_mag_k<k>.txt.
"""
import itertools, json, os, sys, time
import rowdp
from law49 import law49
from law4 import form_vals

k = int(sys.argv[1])
BUDGET = float(sys.argv[2]) if len(sys.argv) > 2 else 250.0
HERE = os.path.dirname(os.path.abspath(__file__))
prog_path = os.path.join(HERE, f"mag_progress_k{k}.json")
out_path = os.path.join(HERE, "output", f"out_mag_k{k}.txt")
TAU_CAP = 26
MAXCAP = 11 if k == 12 else 9
ALPHA = tuple(range(1, k - 4))

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

comps = []
for m in range(6, MAXCAP + 1):          # (m^k) entry ladder
    X = (m,) * k
    f = law49(X)
    if f[0] == "P" and f[1] <= TAU_CAP:
        comps.append((X, f[1], "m^k"))
for M in range(6, MAXCAP + 1):          # balanced
    for a in range(1, k + 1):
        b = k - a
        rests = multisets(b, ALPHA) if b > 0 else [()]
        for r in rests:
            X = tuple(sorted((M,) * a + r, reverse=True))
            f = law49(X)
            if f[0] == "P" and f[1] <= TAU_CAP:
                comps.append((X, f[1], "bal"))
for M in range(8, MAXCAP + 1):          # near-max
    vals = sorted(set((M - 1, M)) | set(ALPHA), reverse=True)
    for r in multisets(k, vals):
        if max(r) < M - 1:
            continue
        f = law49(r)
        if f[0] == "P" and f[1] <= TAU_CAP:
            comps.append((r, f[1], "nmax"))

def stratum(X, tau):
    o = X.count(1)
    return (o, tau // 4)

seen = {}
sel = []
novel = []   # comps whose core min value == k-5 (the j-specific substitution
             # event: 7@12 for k=12, 8@13 for k=13) - explicit coverage
for X, tau, fam in comps:
    if fam == "m^k":
        sel.append((X, tau, fam))
        continue
    core = tuple(p for p in X if p > 1)
    if core and min(core) == k - 5:
        novel.append((X, tau, fam))
        continue
    st = (fam,) + stratum(X, tau)
    if seen.get(st, 0) < 1:
        seen[st] = 1
        sel.append((X, tau, fam))
# sample the novel-event comps across (fam, o, tau) strata
nseen = {}
for X, tau, fam in novel:
    st = (fam,) + stratum(X, tau)
    if nseen.get(st, 0) < (2 if k == 12 else 1):
        nseen[st] = nseen.get(st, 0) + 1
        sel.append((X, tau, fam))

print(f"k={k}: P comps collected {len(comps)}, stratified selection {len(sel)}", flush=True)

if os.path.exists(prog_path):
    with open(prog_path) as f:
        prog = json.load(f)
else:
    prog = {"done": {}, "bad": 0}

t_start = time.time()
for idx, (X, tau, fam) in enumerate(sel):
    if str(idx) in prog["done"]:
        continue
    if time.time() - t_start > BUDGET:
        print(f"budget reached; next mag index: {idx}", flush=True)
        break
    ts = time.time()
    f = law49(X); sig = sum(X) % 2
    ymax = tau + 12
    vals = rowdp.rowdp(X, ymax)
    lv = form_vals(f, sig, ymax)
    ok = vals == lv
    if not ok:
        prog["bad"] += 1
        line = f"BAD k={k} {X} law={f} engine={vals[:16]} lawvals={lv[:16]}"
    else:
        line = f"OK k={k} idx={idx} {fam} {X} P({tau}) window {ymax} ({time.time()-ts:.0f}s)"
    prog["done"][str(idx)] = ok
    with open(prog_path, "w") as f2:
        json.dump(prog, f2)
    with open(out_path, "a") as f2:
        f2.write(line + "\n")
    print(line, flush=True)

if len(prog["done"]) == len(sel):
    print(f"MAG COMPLETE k={k}: {len(sel)} comps verified, bad: {prog['bad']}", flush=True)
