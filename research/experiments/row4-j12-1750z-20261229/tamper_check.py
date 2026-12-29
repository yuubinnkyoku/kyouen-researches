"""tamper_check.py - fail-closed sensitivity battery for the k=12,13 extension.

Purpose: demonstrate that the verification machinery (closure49.closure_check,
the same symbolic mex-closure checker used by the induction suite) actually
DETECTS plausible wrong variants of the master formula at the new j=12/13
events. A battery that passes on the true law but also passes on wrong laws
would be worthless; this script shows it fails loudly.

Four surgical tampers (all confined to j>=12; j<=11 semantics untouched):
  T1: h(j) + 1 for j >= 12                    (wrong baseline)
  T2: drop the 7@12 substitution term          (i==12, c==7 contributes 0)
  T3: drop the 8@13 substitution term          (i==13, c==8 contributes 0)
  T4: sign-flip the 6@12 substitution term     (i==12, c==6 contributes -4)

Canary battery: 15 comps (8 at j=12, 7 at j=13) chosen a priori to cover the
h baselines, the 7@12 / 8@13 / 6@12 / 6@13 / 7@13 / 7@12+7@13 events, and
both P and AS forms. A tamper is "detected" if >=1 canary comp fails
closure_check under that tamper. Criterion: clean 0/15 failures, each tamper
>=1 detected.

Chunked driver: argv[1] = budget seconds (default 270). Progress checkpointed
to tamper_progress.json; results appended to output/out_tamper.txt.
"""
import json, os, sys, time
import law49
from closure49 import closure_check

BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 270.0
HERE = os.path.dirname(os.path.abspath(__file__))
prog_path = os.path.join(HERE, "tamper_progress.json")
out_path = os.path.join(HERE, "output", "out_tamper.txt")

CANARY = [
    # j=12 (alphabet {1..7}; cores values >=2)
    ((9,)*12,          "h(12) baseline, P(8)"),
    ((9,)*11 + (7,),   "7@12 isolator"),
    ((8,)*12,          "j=12 all-8s baseline"),
    ((7,)*12,          "7@11+7@12 ladder"),
    ((6,)*12,          "6@9..6@12 ladder (T4 target)"),
    ((9,)*10 + (7, 7), "double 7@11,7@12"),
    ((9,)*11 + (6,),   "6@12 isolator (T4 target)"),
    ((10,)*11 + (7,),  "large-M 7@12"),
    # j=13 (alphabet {1..8})
    ((10,)*13,         "h(13) baseline, P(9)"),
    ((10,)*12 + (8,),  "8@13 isolator (T3 target)"),
    ((9,)*13,          "j=13 all-9s baseline"),
    ((8,)*13,          "8@12+8@13 ladder (T3 target)"),
    ((9,)*12 + (6,),   "6@13 isolator"),
    ((9,)*11 + (7, 7), "7@12+7@13 double event"),
    ((9,)*12 + (7,),   "7@13 isolator"),
]

VARIANTS = ["clean", "T1", "T2", "T3", "T4"]

ORIG_LamF = law49.LamF

def make_LamF(kind):
    def LamF_t(core):
        j = len(core)
        h = -j*j + 5*j - 9
        corr = 0
        for i, c in enumerate(core, 1):
            d = i - 4 - c
            if d <= 0:
                continue
            if kind == "T2" and i == 12 and c == 7:
                continue
            if kind == "T3" and i == 13 and c == 8:
                continue
            if kind == "T4" and i == 12 and c == 6:
                corr -= 2*d
                continue
            corr += 2*d
        if kind == "T1" and j >= 12:
            h += 1
        return h + corr
    return LamF_t

def main():
    t0 = time.time()
    if os.path.exists(prog_path):
        with open(prog_path) as f:
            prog = json.load(f)
    else:
        prog = {"idx": 0, "results": []}   # idx over (variant, canary) pairs
    results = prog["results"]
    idx = prog["idx"]
    total = len(VARIANTS) * len(CANARY)
    done_any = False
    while idx < total:
        if time.time() - t0 > BUDGET:
            break
        vi = idx // len(CANARY)
        ci = idx % len(CANARY)
        kind = VARIANTS[vi]
        X, note = CANARY[ci]
        law49.LamF = make_LamF(kind) if kind != "clean" else ORIG_LamF
        try:
            ok, bad, ymax = closure_check(X)
            steps = len(bad)
            results.append({
                "variant": kind, "comp": list(X), "note": note,
                "ok": bool(ok), "nbad": len(bad), "ymax": ymax,
            })
        finally:
            law49.LamF = ORIG_LamF
        done_any = True
        idx += 1
        prog["idx"] = idx
        prog["results"] = results
        with open(prog_path, "w") as f:
            json.dump(prog, f)
    prog["idx"] = idx
    prog["results"] = results
    with open(prog_path, "w") as f:
        json.dump(prog, f)
    if idx >= total:
        with open(out_path, "w") as f:
            f.write("tamper_check: fail-closed sensitivity battery (j=12,13 events)\n")
            f.write("checker: closure49.closure_check (same machinery as induction suite)\n\n")
            for kind in VARIANTS:
                rs = [r for r in results if r["variant"] == kind]
                nf = sum(1 for r in rs if not r["ok"])
                f.write(f"{kind}: {nf}/{len(rs)} canary comps FAILED\n")
                for r in rs:
                    if not r["ok"]:
                        f.write(f"  detected on {tuple(r['comp'])} ({r['note']})\n")
            f.write("\nCriterion: clean 0/15, each tamper >=1 detected.\n")
        print("TAMPER COMPLETE")
        print(open(out_path).read())
    else:
        print(f"progress {idx}/{total}; re-run to continue")

main()
