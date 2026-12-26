"""Fast SA / hill-climb heuristic for split defect of a 200-line cover C.

fixed100 mode: selected H subset C, |H|=100; energy E=sum_p max(load_p-2,0),
D=2E (since total deviation is 0).  Swap move: remove selected line a, add
unselected line b.  unconstrained mode: flip any line, D=sum_p |load_p-2|.
All energy values are recomputed exactly at the end. Returns best found only
(heuristic upper bound unless proven elsewhere).
"""
from __future__ import annotations
import argparse, gzip, json, math, random, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/output"
ALL400 = (1 << 400) - 1


def get_lines():
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    return [tuple(L) for L in wplane.build(7)["iso_lines"]]


def load_covers(which):
    masks = []
    if which in ("canonical835", "canonical835-complements"):
        with gzip.open(R9 / "new_covers_canonical835.jsonl.gz", "rt") as f:
            for line in f:
                if not line.strip():
                    continue
                r = json.loads(line)
                m = int(r["canonical_hex"], 16)
                if which == "canonical835-complements":
                    m = ALL400 ^ m
                masks.append(m)
    elif which == "all1670":
        with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
            masks = sorted({int(x.strip(), 16) for x in f if x.strip()})
    elif which == "all1670-unsorted":
        with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
            masks = [int(x.strip(), 16) for x in f if x.strip()]
    else:
        raise SystemExit(which)
    return masks


def anneal_fixed100(C, lines, pmask, seed=1, steps=100000, T0=1.5, T1=0.03):
    rng = random.Random(seed)
    S = rng.sample(C, 100)
    inS = [False] * 400
    for l in S:
        inS[l] = True
    loads = [0] * 400
    for l in S:
        for p in lines[l]:
            loads[p] += 1
    ge2 = 0
    ge3 = 0
    for p in range(400):
        if loads[p] >= 2:
            ge2 |= 1 << p
        if loads[p] >= 3:
            ge3 |= 1 << p
    E = sum(max(loads[p] - 2, 0) for p in range(400))
    bestE, bestS = E, S[:]
    notS = [l for l in C if not inS[l]]
    posS = {l: i for i, l in enumerate(S)}
    posN = {l: i for i, l in enumerate(notS)}
    ratio = T1 / T0
    for it in range(steps):
        T = T0 * (ratio ** (it / steps))
        ia = rng.randrange(100)
        ib = rng.randrange(100)
        a = S[ia]
        b = notS[ib]
        A = pmask[a]
        B = pmask[b]
        delta = (B & ~A & ge2).bit_count() - (A & ~B & ge3).bit_count()
        if delta <= 0 or rng.random() < math.exp(-delta / T):
            # apply swap
            for p in lines[a]:
                if not ((B >> p) & 1):
                    loads[p] -= 1
                    bit = 1 << p
                    if loads[p] < 2:
                        ge2 &= ~bit
                    if loads[p] < 3:
                        ge3 &= ~bit
            for p in lines[b]:
                if not ((A >> p) & 1):
                    loads[p] += 1
                    bit = 1 << p
                    if loads[p] >= 2:
                        ge2 |= bit
                    if loads[p] >= 3:
                        ge3 |= bit
            E += delta
            S[ia] = b
            notS[ib] = a
            inS[a] = False
            inS[b] = True
            if E < bestE:
                bestE = E
                bestS = S[:]
    # exact recompute
    loads2 = [0] * 400
    for l in bestS:
        for p in lines[l]:
            loads2[p] += 1
    D = sum(abs(loads2[p] - 2) for p in range(400))
    Eexact = sum(max(loads2[p] - 2, 0) for p in range(400))
    assert D == 2 * Eexact and Eexact == bestE, (D, Eexact, bestE)
    return dict(D=D, E=Eexact, n=len(bestS), loads=dict(sorted(Counter(loads2[p] for p in range(400)).items())),
                H=sorted(bestS))


def anneal_free(C, lines, pmask, seed=1, steps=100000, T0=1.5, T1=0.03):
    rng = random.Random(seed)
    S = rng.sample(C, 100)
    sel = [False] * 400
    for l in S:
        sel[l] = True
    loads = [0] * 400
    for l in S:
        for p in lines[l]:
            loads[p] += 1
    # bitsets by load class for fast delta
    # maintain as needed via counts over 8 pts (cheap)
    D = sum(abs(loads[p] - 2) for p in range(400))
    bestD, bestS = D, S[:]
    ratio = T1 / T0
    Cset = set(C)
    for it in range(steps):
        T = T0 * (ratio ** (it / steps))
        # choose random line from C; flip
        l = C[rng.randrange(200)]
        pts = lines[l]
        if sel[l]:
            # remove: delta=f(l-1)-f(l): +1 for old1,2; -1 for old3,4
            delta = 0
            for p in pts:
                lp = loads[p]
                delta += 1 if lp <= 2 else -1
        else:
            # add: delta +1 for old>=2, -1 for old<=1
            delta = 0
            for p in pts:
                lp = loads[p]
                delta += 1 if lp >= 2 else -1
        if delta <= 0 or rng.random() < math.exp(-delta / T):
            if sel[l]:
                sel[l] = False
                S.remove(l)
                for p in pts:
                    loads[p] -= 1
            else:
                sel[l] = True
                S.append(l)
                for p in pts:
                    loads[p] += 1
            D += delta
            if D < bestD:
                bestD = D
                bestS = S[:]
    loads2 = [0] * 400
    for l in bestS:
        for p in lines[l]:
            loads2[p] += 1
    D2 = sum(abs(loads2[p] - 2) for p in range(400))
    assert D2 == bestD, (D2, bestD)
    return dict(D=D2, E=None, n=len(bestS), loads=dict(sorted(Counter(loads2[p] for p in range(400)).items())), H=sorted(bestS))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--which", default="canonical835")
    ap.add_argument("--idxs", default="")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--mode", choices=["fixed100", "free", "both"], default="fixed100")
    ap.add_argument("--restarts", type=int, default=4)
    ap.add_argument("--steps", type=int, default=100000)
    ap.add_argument("--T0", type=float, default=1.5)
    ap.add_argument("--T1", type=float, default=0.03)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    t0 = time.time()
    lines = get_lines()
    pmask = []
    for l in range(400):
        m = 0
        for p in lines[l]:
            m |= 1 << p
        pmask.append(m)
    masks = load_covers(args.which)
    idxs = [int(x) for x in args.idxs.split(",") if x] if args.idxs else list(range(min(args.limit, len(masks))))
    out = []
    for idx in idxs:
        mask = masks[idx]
        C = [l for l in range(400) if (mask >> l) & 1]
        rec = dict(idx=idx, mask_hex=hex(mask))
        if args.mode in ("fixed100", "both"):
            best = None
            for r in range(args.restarts):
                res = anneal_fixed100(C, lines, pmask, seed=args.seed + 1000 * idx + r, steps=args.steps, T0=args.T0, T1=args.T1)
                if best is None or res["E"] < best["E"]:
                    best = res
            rec["fixed100"] = best
        if args.mode in ("free", "both"):
            best = None
            for r in range(args.restarts):
                res = anneal_free(C, lines, pmask, seed=args.seed + 1000 * idx + r, steps=args.steps, T0=args.T0, T1=args.T1)
                if best is None or res["D"] < best["D"]:
                    best = res
            rec["free"] = best
        out.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "mask_hex"}), flush=True)
    if args.out:
        (HERE / args.out).write_text(json.dumps(out, indent=1))
    print(f"elapsed={time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
