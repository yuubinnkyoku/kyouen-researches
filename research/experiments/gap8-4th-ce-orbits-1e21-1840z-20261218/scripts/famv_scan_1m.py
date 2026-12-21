#!/usr/bin/env python3
"""Session s11: Family V / Family A necessary-condition scan, m <= 1000000.

For every odd m <= LIMIT with |B| >= 5 and W != D:
  - w2 classes (W % 4 == 2):
      Family V candidates: rungs r with 2h(r) in {W, W+4}  (necessary condition
        for any same-rung-extremes threat; covers S0/S+/any-type Family V).
        For each: diamond population n0 (|x-r|+|y| <= h) and n3 (<= h+3).
      Family A candidates: adjacent rung pairs with h-sum == W (margin 0,
        necessary for adjacent-rung threat) and their cong8 flag / k.
  - w0 classes (W % 4 == 0): Family A margin-0 pairs (contrast, expect hits).

Checkpointed: outputs/famV-scan-1000000.jsonl (one line per class with any
candidate, plus a final summary line). Progress in outputs/famV-progress.txt.
"""
import sys, json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 1000001
OUT = os.path.join(HERE, "..", "outputs", "famV-scan-1000000.jsonl")
PROG = os.path.join(HERE, "..", "outputs", "famV-progress.txt")


def rung_heights(B):
    rh = {}
    for (x, y) in B:
        h = abs(y)
        rh[x] = h
    return rh


def main():
    spf = spf_sieve(LIMIT)
    start = 1
    if os.path.exists(PROG):
        try:
            start = int(open(PROG).read().strip()) + 2
        except Exception:
            start = 1
    t0 = time.time()
    ncls = 0
    nw2 = 0
    nV = 0
    nA = 0
    nA0 = 0
    with open(OUT, "a") as f:
        for m in range(start, LIMIT, 2):
            if m % 2 == 0:
                continue
            B = coset_B(m, spf)
            if len(B) < 5:
                continue
            W, D = spans(B)
            if W == D:
                continue
            ncls += 1
            w2 = (W % 4 == 2)
            w0 = (W % 4 == 0)
            if not (w2 or w0):
                continue
            rh = rung_heights(B)
            rungs = sorted(rh)
            rec = {"m": m, "W": W, "D": D}
            hit = False
            if w2:
                nw2 += 1
                # Family V
                Vc = []
                for r, h in rh.items():
                    s2 = 2 * h
                    if s2 in (W, W + 4):
                        n0 = sum(1 for (x, y) in B if x != r and abs(x - r) + abs(y) <= h)
                        n3 = sum(1 for (x, y) in B if x != r and abs(x - r) + abs(y) <= h + 3)
                        Vc.append({"r": r, "h": h, "spanV": s2, "n0": n0, "n3": n3})
                        nV += 1
                        hit = True
                if Vc:
                    rec["famV"] = Vc
                # Family A
                Ac = []
                for i in range(len(rungs) - 1):
                    r1, r2 = rungs[i], rungs[i + 1]
                    if r2 - r1 != 4:
                        continue
                    c, d = max(rh[r1], rh[r2]), min(rh[r1], rh[r2])
                    span = c + d
                    if span == W:
                        Ac.append({"rungs": [r1, r2], "c": c, "d": d,
                                   "cong8": (c - d) % 8 == 0, "k": (c - d) // 8})
                        nA += 1
                        hit = True
                if Ac:
                    rec["famA_margin0"] = Ac
            else:
                # w0 contrast: Family A margin-0
                Ac = []
                for i in range(len(rungs) - 1):
                    r1, r2 = rungs[i], rungs[i + 1]
                    if r2 - r1 != 4:
                        continue
                    c, d = max(rh[r1], rh[r2]), min(rh[r1], rh[r2])
                    if c + d == W:
                        Ac.append({"rungs": [r1, r2], "c": c, "d": d})
                        nA0 += 1
                        hit = True
                if Ac:
                    rec["famA_margin0_w0"] = Ac
            if hit:
                f.write(json.dumps(rec) + "\n")
            if m % 40001 == 1:
                with open(PROG, "w") as pf:
                    pf.write(str(m))
                f.flush()
                el = time.time() - t0
                print(f"m={m} cls={ncls} w2={nw2} famV={nV} famA0={nA} famA0w0={nA0} el={el:.0f}s", flush=True)
                if el > 250:
                    print("checkpoint stop", flush=True)
                    return
    with open(PROG, "w") as pf:
        pf.write(str(LIMIT))
    print(f"done: cls={ncls} w2={nw2} famV={nV} famA0={nA} famA0w0={nA0} elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
