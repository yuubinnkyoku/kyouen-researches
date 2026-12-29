"""run49_suite_k1213.py - chunked closure battery for the k in {12,13} extension.

The execution environment kills background processes between tool calls and
caps each call at ~300s, so the battery is split into M-range chunks. This
driver:
  - reads chunks.json (list of {phase, Mlo, Mhi} for RUN2/RUN3),
  - processes chunks until the time budget (default 270s) is exhausted,
  - records per-chunk results (checks, fails, distinct sigs, time) in
    progress_k<k>.json, and detailed output in output/out_suite_k<k>.txt.

RUN1 (exhaustive s<=36) and RUN4 (fuzz 3000, seed 20261229) run once each at
the start/end (recorded in the progress file with phase RUN1/RUN4).

The per-M memoized law49 wrapper is pure (law49 is a pure function);
equality of the memoized battery path with the published (unpatched)
closure49.closure_check is verified by xcheck_suite.py.

RUN2/RUN3 value alphabets are {1..j-5}: {1..7} for k=12, {1..8} for k=13 -
the j=12/13 contributing alphabets (the K3775 rationale generalizes:
generic values >= j-4 affect the closure only through j and the
small-value counts n_2..n_{j-5}, whose position-weights are fixed by
sortedness).
"""
import itertools, json, os, random, sys, time
import closure49
from closure49 import closure_check
import law49

k = int(sys.argv[1])
BUDGET = float(sys.argv[2]) if len(sys.argv) > 2 else 270.0
HERE = os.path.dirname(os.path.abspath(__file__))
MHI = 60 if k == 12 else 30
ALPHA = tuple(range(1, k - 4))  # {1..7} k=12, {1..8} k=13

# ---- per-phase memoized law49 (pure-function memo; cleared per M) ----
_orig_law49 = closure49.law49
_memo = {}

def memo_law49(X):
    v = _memo.get(X)
    if v is None:
        v = _orig_law49(X)
        if len(_memo) < 4_000_000:
            _memo[X] = v
    return v

closure49.law49 = memo_law49

def multisets(n, vals):
    return itertools.combinations_with_replacement(sorted(vals, reverse=True), n)

def partitions_k(s, k):
    out = []
    def rec(rem, mx, cur):
        if len(cur) == k:
            if rem == 0:
                out.append(tuple(cur))
            return
        for x in range(min(mx, rem - (k - len(cur) - 1)), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

prog_path = os.path.join(HERE, f"progress_k{k}.json")
out_path = os.path.join(HERE, "output", f"out_suite_k{k}.txt")

def load_prog():
    if os.path.exists(prog_path):
        with open(prog_path) as f:
            return json.load(f)
    return {"done": {}, "fails": []}

def save_prog(p):
    with open(prog_path, "w") as f:
        json.dump(p, f)

def log(line):
    with open(out_path, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)

prog = load_prog()
t_start = time.time()

# ---- RUN1 once ----
if "RUN1" not in prog["done"]:
    t0 = time.time()
    chk = 0; fails = []
    for s in range(k, 37):
        for X in partitions_k(s, k):
            ok, bad, ymax = closure_check(X)
            chk += 1
            if not ok:
                fails.append((list(X), [list(b[:2]) for b in bad[:2]]))
    prog["done"]["RUN1"] = {"checks": chk, "fails": len(fails), "time": round(time.time()-t0, 1)}
    prog["fails"].extend(fails)
    save_prog(prog)
    log(f"RUN1 k={k} s<=36 exhaustive: {chk} checks, {len(fails)} fails, {time.time()-t0:.1f}s")

# ---- RUN2/RUN3 chunks ----
def run_chunk(phase, Mlo, Mhi):
    t0 = time.time()
    chk = 0; fails = []
    if phase == "RUN2":
        for a in range(1, k + 1):
            b = k - a
            rests = list(multisets(b, ALPHA)) if b > 0 else [()]
            for r in rests:
                for M in range(Mlo, Mhi + 1):
                    if a > 1 and M == 1:
                        continue
                    X = tuple(sorted((M,) * a + r, reverse=True))
                    ok, bad, ymax = closure_check(X)
                    chk += 1
                    if not ok:
                        fails.append((list(X), [list(b[:2]) for b in bad[:2]]))
                if len(_memo) > 3_000_000:
                    _memo.clear()
    else:
        for M in range(Mlo, Mhi + 1):
            vals = sorted(set((M - 1, M)) | set(ALPHA), reverse=True)
            for r in multisets(k, vals):
                if max(r) < M - 1:
                    continue
                X = r
                ok, bad, ymax = closure_check(X)
                chk += 1
                if not ok:
                    fails.append((list(X), [list(b[:2]) for b in bad[:2]]))
            _memo.clear()
    dt = time.time() - t0
    sigs = len(closure49._sig_memo)
    closure49._sig_memo.clear()
    return {"checks": chk, "fails": len(fails), "sigs": sigs, "time": round(dt, 1)}, fails

if os.path.exists(os.path.join(HERE, "chunks.json")):
    with open(os.path.join(HERE, "chunks.json")) as f:
        chunks = json.load(f)
else:
    chunks = []
    step = 10 if k == 12 else 5
    for Mlo in range(1, 61, 20):
        chunks.append({"phase": "RUN2", "Mlo": Mlo, "Mhi": min(Mlo + 19, 60)})
    for Mlo in range(6, MHI + 1, step):
        chunks.append({"phase": "RUN3", "Mlo": Mlo, "Mhi": min(Mlo + step - 1, MHI)})

for c in chunks:
    key = f"{c['phase']}:{c['Mlo']}-{c['Mhi']}"
    if key in prog["done"]:
        continue
    if time.time() - t_start > BUDGET:
        log(f"budget reached; next chunk: {key}")
        break
    res, fails = run_chunk(c["phase"], c["Mlo"], c["Mhi"])
    prog["done"][key] = res
    prog["fails"].extend(fails)
    save_prog(prog)
    log(f"{key} k={k}: {res['checks']} checks, {res['fails']} fails, sigs {res['sigs']}, {res['time']}s")

# ---- RUN4 once, after all chunks ----
all_done = all(f"{c['phase']}:{c['Mlo']}-{c['Mhi']}" in prog["done"] for c in chunks)
if all_done and "RUN4" not in prog["done"]:
    random.seed(20261229)
    chk = 0; fails = []
    for _ in range(3000):
        X = tuple(sorted([random.randint(1, 60) for _ in range(k)], reverse=True))
        ok, bad, ymax = closure_check(X)
        chk += 1
        if not ok:
            fails.append((list(X), [list(b[:2]) for b in bad[:2]]))
    prog["done"]["RUN4"] = {"checks": chk, "fails": len(fails)}
    prog["fails"].extend(fails)
    save_prog(prog)
    log(f"RUN4 k={k} fuzz 3000 (seed 20261229): {chk} checks, {len(fails)} fails")

if all_done and "RUN4" in prog["done"]:
    tot = sum(v["checks"] for v in prog["done"].values())
    tf = sum(v["fails"] for v in prog["done"].values())
    log(f"COMPLETE k={k}: {tot} induction steps total, {tf} failures")
