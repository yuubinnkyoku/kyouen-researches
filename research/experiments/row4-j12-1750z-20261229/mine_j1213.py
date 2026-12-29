"""mine_j1213.py - prediction-free Lambda mining for j=12,13 via the DP engine
(+ j=14,15,16 boundary CLOSURE probes, conjecture support only).

Chunked driver (environment kills background processes between calls): each
invocation processes probes until the time budget (argv[1], default 250s) is
exhausted, checkpointing mine_progress.json after each probe. Results append
to output/out_mine1213.txt.

For each probe comp: compute the engine row with rowdp (independent DP
implementation, xcheck'd against the pinned rowengine on 948 comps), read
off the form and tau directly from the engine row (position of the unique
2), then implied Lambda = tau + 4o + t. Compare with the master formula
LamF and the full law49 prediction. Windows fixed a priori (30/34 for P
candidates, 16 for AS candidates); the form and tau are still read
prediction-free from the engine row.

Probes isolate the new substitution events at j=12/13:
  7@12 (+2), 8@13 (+2), 7@12+7@13 (+6), 6@13 (+6), 6@12 (+4), 5s/4s ladders,
plus h(j) baselines ((9^12) P(8), (10^13) P(9)), large-M versions, and
o=1 (1s-mixed) probes. j=14 engine probes + j=14..16 closure probes are
OUT OF SCOPE boundary support.

Box guard: max <= 11 (box C(m+k,k) <= ~1.35M for k=12/13; the (20^11,7)
probe of the pre-reset run OOMed at box C(32,12)=225M - lesson recorded).
"""
import json, os, sys, time
import rowdp
from law49 import LamF, law49
from law4 import B

BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 250.0
HERE = os.path.dirname(os.path.abspath(__file__))
prog_path = os.path.join(HERE, "mine_progress.json")
out_path = os.path.join(HERE, "output", "out_mine1213.txt")

def engine_form(X, ymax):
    s = sum(X); sig = s % 2
    vals = rowdp.rowdp(X, ymax)
    if all(v == sig for v in vals):
        return ("AS", None, vals)
    twos = [y for y, v in enumerate(vals) if v == 2]
    if len(twos) == 1:
        tau = twos[0]
        ok = all(v == 1 - sig for y, v in enumerate(vals) if y < tau)
        tail_ok = all(v == sig for y, v in enumerate(vals) if y > tau)
        if ok and tail_ok:
            return ("P", tau, vals)
    return ("OTHER", None, vals)

probes = [
    ((6,)*12, 16, "j12 AS baseline (6^12)"),
    ((7,)*12, 16, "j12 AS baseline (7^12)"),
    ((8,)*12, 16, "j12 AS baseline (8^12)"),
    ((2,)*12, 16, "j12 all-2s"),
    ((9,)*12, 30, "j12 h(12) baseline (9^12)"),
    ((9,)*11+(7,), 30, "j12 7@12 isolator (9^11,7)"),
    ((9,)*10+(7,7), 30, "j12 7@12 (9^10,7,7)"),
    ((9,)*9+(7,7,7), 30, "j12 7@12 (9^9,7,7,7)"),
    ((9,)*8+(7,7,7,7), 30, "j12 7@12 (9^8,7^4)"),
    ((11,)*11+(7,), 34, "j12 7@12 large-M (11^11,7)"),
    ((8,)*11+(6,), 30, "j12 6@12 (8^11,6)"),
    ((8,)*10+(6,6), 30, "j12 6@11+6@12 (8^10,6,6)"),
    ((8,)*10+(7,5), 30, "j12 7@11+5@12 (8^10,7,5)"),
    ((8,)*10+(5,5), 30, "j12 5@11+5@12 (8^10,5,5)"),
    ((8,)*9+(5,5,5), 30, "j12 5@10..12 (8^9,5,5,5)"),
    ((8,)*9+(4,4,4), 30, "j12 4@10..12 (8^9,4,4,4)"),
    ((8,)*8+(4,4,4,4), 30, "j12 4@9..12 (8^8,4^4)"),
    ((10,)*12, 30, "j12 h(12) large (10^12)"),
    ((10,)*11+(7,), 30, "j12 7@12 large (10^11,7)"),
    ((9,)*10+(7,1), 30, "j12 o=1 (9^10,7,1)"),
    ((8,)*10+(6,1), 30, "j12 o=1 (8^10,6,1)"),
    ((9,)*11+(1,), 30, "j12 o=1 (9^11,1)"),
    ((7,)*13, 16, "j13 AS baseline (7^13)"),
    ((8,)*13, 16, "j13 AS baseline (8^13)"),
    ((9,)*13, 16, "j13 AS baseline (9^13)"),
    ((2,)*13, 16, "j13 all-2s"),
    ((10,)*13, 30, "j13 h(13) baseline (10^13)"),
    ((10,)*12+(8,), 30, "j13 8@13 isolator (10^12,8)"),
    ((10,)*11+(8,8), 30, "j13 8@13 (10^11,8,8)"),
    ((9,)*11+(7,7), 30, "j13 7@12+7@13 (9^11,7,7)"),
    ((9,)*12+(6,), 30, "j13 6@13 (9^12,6)"),
    ((9,)*12+(7,), 30, "j13 7@13 (9^12,7)"),
    ((9,)*11+(6,6), 30, "j13 6@12+6@13 (9^11,6,6)"),
    ((9,)*10+(6,6,6), 30, "j13 6@11..13 (9^10,6,6,6)"),
    ((11,)*12+(8,), 34, "j13 8@13 large-M (11^12,8)"),
    ((11,)*11+(7,7), 34, "j13 7@12+7@13 large (11^11,7,7)"),
    ((9,)*12+(1,), 30, "j13 o=1 (9^12,1)"),
    ((9,)*11+(7,1), 30, "j13 o=1 (9^11,7,1)"),
    ((9,)*11+(5,5,5), 30, "j14 boundary (9^11,5,5,5)"),
    ((10,)*12+(6,6), 30, "j14 boundary (10^12,6,6)"),
]

if os.path.exists(prog_path):
    with open(prog_path) as f:
        prog = json.load(f)
else:
    prog = {"done": {}, "mismatches": 0}

t_start = time.time()
for idx, (X, ymax, tag) in enumerate(probes):
    if str(idx) in prog["done"]:
        continue
    if time.time() - t_start > BUDGET:
        print(f"budget reached; next probe index: {idx}", flush=True)
        break
    ts = time.time()
    k = len(X)
    f_eng, tau_eng, vals = engine_form(X, ymax)
    s = sum(X); o = X.count(1); t = 2 * max(X) - B(X)
    core = tuple(p for p in X if p > 1)
    f_pred = law49(X)
    if f_eng == "P":
        lam_eng = tau_eng + 4 * o + t
        lam_f = LamF(core) if len(core) >= 7 else None
        match = "OK" if (f_pred == ("P", tau_eng)) else "MISMATCH"
        if f_pred != ("P", tau_eng):
            prog["mismatches"] += 1
        line = (f"{tag}: k={k} engine P({tau_eng}) Lambda_eng={lam_eng} "
                f"LamF={lam_f} pred={f_pred} {match} ({time.time()-ts:.0f}s)")
    elif f_eng == "AS":
        match = "OK" if f_pred[0] == "AS" else "MISMATCH"
        if f_pred[0] != "AS":
            prog["mismatches"] += 1
        line = f"{tag}: k={k} engine AS(window {ymax}) pred={f_pred} {match} ({time.time()-ts:.0f}s)"
    else:
        prog["mismatches"] += 1
        line = f"{tag}: k={k} engine OTHER vals={vals[:20]} pred={f_pred} MISMATCH ({time.time()-ts:.0f}s)"
    prog["done"][str(idx)] = line
    with open(prog_path, "w") as f:
        json.dump(prog, f)
    with open(out_path, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)

# ---- boundary closure probes (fast, run once at the end) ----
if len(prog["done"]) == len(probes) and "boundary" not in prog:
    from closure49 import closure_check
    bprobes = [
        ((11,)*13+(9,), "j14 9@14 isolator"),
        ((11,)*14, "j14 h(14) baseline"),
        ((10,)*12+(6,6), "j14 (10^12,6,6)"),
        ((9,)*11+(5,5,5), "j14 (9^11,5,5,5)"),
        ((12,)*14+(10,), "j15 10@15 isolator"),
        ((12,)*15, "j15 h(15) baseline"),
        ((11,)*13+(8,8), "j15 (11^13,8,8)"),
        ((13,)*15+(11,), "j16 11@16 isolator"),
        ((13,)*16, "j16 h(16) baseline"),
    ]
    blines = []
    bfail = 0
    for X, tag in bprobes:
        ok, b, ymax = closure_check(X)
        if not ok:
            bfail += 1
        blines.append(f"{tag} {X[0]}^{len(X)}-ish: closure {'PASS' if ok else 'FAIL'} {b[:1]}")
    blines.append(f"boundary closure: {len(bprobes)} probes, {bfail} fails (conjecture support only)")
    prog["boundary"] = blines
    with open(prog_path, "w") as f:
        json.dump(prog, f)
    with open(out_path, "a") as f:
        f.write("\n".join(blines) + "\n")
    print("\n".join(blines), flush=True)
    print(f"MINE COMPLETE: {len(probes)} probes, mismatches {prog['mismatches']}", flush=True)
