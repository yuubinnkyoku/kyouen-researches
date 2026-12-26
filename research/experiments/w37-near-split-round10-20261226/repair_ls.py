"""Local search repair over all 400 isotropic lines: from a near-half H0
(100 lines chosen inside C), seek a valid 2-cover (100 lines, every point on
exactly 2) by swap SA minimizing P=sum_p (load_p-2)^2.  Every P=0 hit is
re-verified from scratch and saved immediately.
"""
from __future__ import annotations
import argparse, json, math, random, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def get_lines():
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    return [tuple(L) for L in wplane.build(7)["iso_lines"]]


def run_sa(lines, pmask, H0, seed, steps, T0, T1, init_perturb=0, record=None):
    rng = random.Random(seed)
    S = list(H0)
    if init_perturb:
        out = rng.sample(S, init_perturb)
        rest = [l for l in range(400) if l not in S]
        inn = rng.sample(rest, init_perturb)
        S = [l for l in S if l not in set(out)] + inn
    sel = [False] * 400
    for l in S:
        sel[l] = True
    loads = [0] * 400
    for l in S:
        for p in lines[l]:
            loads[p] += 1
    P = sum((loads[p] - 2) ** 2 for p in range(400))
    D = sum(abs(loads[p] - 2) for p in range(400))
    notS = [l for l in range(400) if not sel[l]]
    bestP, bestD, bestS = P, D, S[:]
    ratio = T1 / T0
    for it in range(steps):
        T = T0 * (ratio ** (it / steps))
        ia = rng.randrange(100)
        ib = rng.randrange(300)
        a = S[ia]
        b = notS[ib]
        A = pmask[a]
        B = pmask[b]
        dP = 0
        dD = 0
        for p in lines[a]:
            if not ((B >> p) & 1):
                l = loads[p]
                dP += 5 - 2 * l
                dD += 1 if l <= 2 else -1
        for p in lines[b]:
            if not ((A >> p) & 1):
                l = loads[p]
                dP += 2 * l - 3
                dD += -1 if l <= 1 else 1
        if dP <= 0 or rng.random() < math.exp(-dP / T):
            for p in lines[a]:
                if not ((B >> p) & 1):
                    loads[p] -= 1
            for p in lines[b]:
                if not ((A >> p) & 1):
                    loads[p] += 1
            P += dP
            D += dD
            S[ia] = b
            notS[ib] = a
            sel[a] = False
            sel[b] = True
            if P < bestP or (P == bestP and D < bestD):
                bestP, bestD, bestS = P, D, S[:]
                if P == 0:
                    break
    # exact recompute
    ld = [0] * 400
    for l in bestS:
        for p in lines[l]:
            ld[p] += 1
    P2 = sum((ld[p] - 2) ** 2 for p in range(400))
    D2 = sum(abs(ld[p] - 2) for p in range(400))
    assert P2 == bestP and D2 == bestD, (P2, bestP, D2, bestD)
    if P2 == 0 and record is not None:
        rec = dict(kind="repair_ls", idx=record["idx"], seed=seed, step_limit=steps,
                   T0=T0, T1=T1, init_perturb=init_perturb, valid_2cover=True,
                   dist=2 * len(set(bestS) - set(H0)), P=0, D=0, n=len(bestS),
                   H=sorted(bestS), H_hex=hex(sum(1 << l for l in bestS)),
                   overlap_H0=len(set(bestS) & set(H0)))
        with (HERE / "repair_ls_hits.jsonl").open("a") as f:
            f.write(json.dumps(rec) + "\n")
        print("FOUND_2COVER", json.dumps({k: v for k, v in rec.items() if k != "H"}), flush=True)
    return bestP, bestD, bestS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--hint-json", required=True)
    ap.add_argument("--hint-key", default="fixed100")
    ap.add_argument("--restarts", type=int, default=8)
    ap.add_argument("--steps", type=int, default=300000)
    ap.add_argument("--T0", type=float, default=1.2)
    ap.add_argument("--T1", type=float, default=0.02)
    ap.add_argument("--seed", type=int, default=777)
    ap.add_argument("--perturb", type=int, default=0)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    lines = get_lines()
    pmask = []
    for l in range(400):
        m = 0
        for p in lines[l]:
            m |= 1 << p
        pmask.append(m)
    recs = json.loads((HERE / args.hint_json).read_text())
    rec0 = None
    for r in recs:
        if r["idx"] == args.idx:
            rec0 = r
            break
    H0 = set(rec0[args.hint_key]["H"])
    assert len(H0) == 100
    t0 = time.time()
    overall = None
    for r in range(args.restarts):
        P, D, bs = run_sa(lines, pmask, H0, args.seed + 10007 * r, args.steps, args.T0, args.T1,
                          init_perturb=args.perturb if r > 0 else 0, record=rec0)
        if overall is None or P < overall["P"] or (P == overall["P"] and D < overall["D"]):
            overall = dict(P=P, D=D, H=sorted(bs))
        if P == 0:
            break
    print(json.dumps(dict(idx=args.idx, bestP=overall["P"], bestD=overall["D"],
                          H=overall["H"] if overall["P"] == 0 else None,
                          wall_s=round(time.time() - t0, 2))), flush=True)
    if args.out:
        with (HERE / args.out).open("a") as f:
            f.write(json.dumps(dict(kind="repair_ls_summary", idx=args.idx, hint_json=args.hint_json,
                                    hint_key=args.hint_key, restarts=args.restarts, steps=args.steps,
                                    T0=args.T0, T1=args.T1, perturb=args.perturb,
                                    bestP=overall["P"], bestD=overall["D"], wall_s=round(time.time() - t0, 2))) + "\n")


if __name__ == "__main__":
    main()
