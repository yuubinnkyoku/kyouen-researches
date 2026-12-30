#!/usr/bin/env python3
"""Multi-target two-edit surgery engine for the (6,6) frontier (fast lane).

Extends the published/calibrated single-target two-edit surgery method
(six-row-q6-m26-two-edit-surgery-20261127, itself the q=6 generalization of
seven-row-q6-m32-two-edit-surgery-20261127) to TRANSPLANTED SEEDS with an
arbitrary number of uncovered cells: no target cell T is fixed. The
candidate set is the COMPLETE two-edit neighborhood

    S' = seed - R + A,  1 <= |R| <= 2,  0 <= |A| <= |R| (size bound 29),
    A on empty cells (disjoint from seed - R),

i.e. every row-deficient configuration at edit distance <= 2 (a <= r) from
the seed on the BX x BY board. Safety (no 6 stones on a curve) and maximality
(every cell occupied or blocked by a >=5-stone curve) are checked exactly.

Complete blocking case split per cell u (c = seed stones on the curve,
t = |R n st_on|, k = (q-1) - (c - t) additions needed ON the curve):
    c=5: t=0 -> free (k=0); t=1 -> k=1; t=2 -> k=2
    c=4: t=0 -> k=1;      t=1 -> k=2
    c=3: t=0 -> k=2
    c-t <= 2 needs k >= 3 > 2 additions: impossible; c<=2 curves never block.
Any blocking curve of S' through u carries >= 3 seed stones (<= 2 additions),
so enumerating seed curves through u is complete. Removals never create new
blocking curves. A cell u in U is satisfied in S' iff u in A, or some option
(free / k=1 / k=2) is satisfied by A.

Per-R preprocessing turns the u-check into O(1) bitmask tests (k=1 union
masks over empty-cell indices) plus rare k=2 pair tests; the full original
safe_and_max check runs only on pre-filter survivors. Exact Fraction
arithmetic for curve construction; integer bitmasks for the fast path
(indices only, no geometry). Candidate counting is formula-exact: every
(R, A) pair of the complete neighborhood is counted, including ones
discarded by the sound must-occupy pre-filter.
"""
import json, itertools, time, argparse, random
from surgery_engine import build_curves, Q  # calibrated core


def cnt_on(st_on, full, Rs, Aset):
    # unified curve bookkeeping (published engine semantics, verbatim)
    return len(st_on - Rs) + len(Aset & full)


def selftest():
    assert (Q - 1) - (5 - 0) == 0 and (Q - 1) - (5 - 1) == 1 and (Q - 1) - (5 - 2) == 2
    assert (Q - 1) - (4 - 0) == 1 and (Q - 1) - (4 - 1) == 2
    assert (Q - 1) - (3 - 0) == 2 and (Q - 1) - (3 - 1) == 3  # > |A|: impossible
    print("multi selftest PASS")


def run_multi(BX, BY, seed, SIZE, outpath, label, sample_rejects=0.0,
              rmax=2, naive=False):
    t0 = time.time()
    S = set(seed)
    assert len(S) == len(seed), "duplicate stones in seed"
    assert len(S) <= SIZE
    curves = build_curves(seed, BX, BY)
    by_c = {}
    for key, st_on, full in curves:
        by_c.setdefault(len(st_on), []).append((key, st_on, full))
    assert max(by_c) <= Q - 1, "seed unsafe"
    board = [(x, y) for x in range(BX) for y in range(BY)]
    empty = sorted(p for p in board if p not in S)
    eidx = {p: i for i, p in enumerate(empty)}
    n_empty = len(empty)
    assert n_empty == BX * BY - len(S)

    # per-curve empty-cell bitmask (R-independent, precomputed once)
    emask = {}
    for c in (3, 4, 5):
        for key, st_on, full in by_c.get(c, []):
            m = 0
            for z in full:
                i = eidx.get(z)
                if i is not None:
                    m |= (1 << i)
            emask[id(full)] = m

    # tables per cell
    tab3 = {}   # (st_on, full, emask) for c>=3 (blocking candidates)
    tab4 = {}   # (st_on, full) for c>=4 (safety candidates)
    block5 = {}  # st_on for c==5
    for c in (3, 4, 5):
        for key, st_on, full in by_c.get(c, []):
            em = emask[id(full)]
            for p in full:
                tab3.setdefault(p, []).append((st_on, full, em))
                if c >= 4:
                    tab4.setdefault(p, []).append((st_on, full))
                if c == 5:
                    block5.setdefault(p, []).append(st_on)

    # seed uncovered-cell census U (seed blocking = c5 curve through the cell)
    U = [e for e in empty if not block5.get(e)]
    print(f"[{label}] board {BX}x{BY} seed {len(S)} stones, curves "
          f"c3={len(by_c.get(3, []))} c4={len(by_c.get(4, []))} "
          f"c5={len(by_c.get(5, []))}, |U|={len(U)}")
    if U:
        print(f"[{label}] U = {U}")

    # full check (original published-engine semantics, verbatim)
    def safe_and_max(R, A):
        Rs = set(R)
        Aset = frozenset(A)
        for z in A:
            for st_on, full in tab4.get(z, ()):
                if cnt_on(st_on, full, Rs, Aset) >= Q:
                    return None
        Sp = (S - Rs) | Aset
        for e in board:
            if e in Sp:
                continue
            blocked = False
            for st_on in block5.get(e, ()):
                if not (st_on & Rs):
                    blocked = True
                    break
            if blocked:
                continue
            for st_on, full, _em in tab3.get(e, ()):
                if cnt_on(st_on, full, Rs, Aset) >= Q - 1:
                    blocked = True
                    break
            if not blocked:
                return None
        return Sp

    seed_sorted = sorted(seed)
    Rsets = ([(s,) for s in seed_sorted] +
             [tuple(p) for p in itertools.combinations(seed_sorted, 2)])
    if rmax < 2:
        Rsets = [R for R in Rsets if len(R) <= rmax]
    assert len(Rsets) == len(seed) + (len(seed) * (len(seed) - 1) // 2 if rmax >= 2 else 0)
    cands = 0; safe = 0; witnesses = []
    reject_sample = []
    rng = random.Random(20261230)
    n2 = n_empty * (n_empty - 1) // 2
    for R in Rsets:
        r = len(R)
        Rs = set(R)
        # per-(R,u) options
        ufree = []; ucover1 = []; upairs2 = []
        for u in U:
            free = False; cover1 = 0; pairs2 = []
            for st_on, full, em in tab3.get(u, ()):
                c = len(st_on); t = len(st_on & Rs)
                k = (Q - 1) - (c - t)
                if k <= 0:
                    free = True
                elif k == 1:
                    cover1 |= em
                elif k == 2:
                    pairs2.append(full)
            ufree.append(free); ucover1.append(cover1); upairs2.append(pairs2)
        # must-occupy cells: no option at all -> must be in A
        must = [] if naive else [j for j in range(len(U))
                                 if not ufree[j] and ucover1[j] == 0 and not upairs2[j]]
        must_mask = 0
        for j in must:
            must_mask |= (1 << eidx[U[j]])
        # early R rejection still counts its full candidate share
        share = 1 + n_empty + (n2 if r == 2 else 0)
        if len(must) > r:
            cands += share
            continue
        # order u's for early exit: fewest options first
        order = sorted(range(len(U)),
                       key=lambda j: (ufree[j], ucover1[j] == 0 and not upairs2[j],
                                      bin(ucover1[j]).count("1"), len(upairs2[j])))
        # --- a = 0
        cands += 1
        if naive or all(ufree[j] for j in range(len(U))):
            Sp = safe_and_max(R, [])
            if Sp is not None:
                safe += 1
                witnesses.append({"R": [list(p) for p in R], "A": [],
                                  "stones": sorted([list(p) for p in Sp])})
        # --- a = 1
        for i1 in range(n_empty):
            cands += 1
            if must_mask & ~(1 << i1):
                continue
            a1 = empty[i1]; m1 = 1 << i1
            good = True
            if not naive:
                for j in order:
                    if U[j] == a1 or ufree[j] or (ucover1[j] & m1):
                        continue
                    good = False
                    break
            if not good:
                if sample_rejects and rng.random() < sample_rejects:
                    reject_sample.append({"R": [list(p) for p in R], "A": [list(a1)]})
                continue
            Sp = safe_and_max(R, [a1])
            if Sp is not None:
                safe += 1
                witnesses.append({"R": [list(p) for p in R], "A": [list(a1)],
                                  "stones": sorted([list(p) for p in Sp])})
        # --- a = 2 (r == 2 only); A must contain ALL must cells: m2 | must_mask == m2
        if r == 2:
            for i1 in range(n_empty):
                a1 = empty[i1]; m1 = 1 << i1
                for i2 in range(i1 + 1, n_empty):
                    cands += 1
                    a2 = empty[i2]; m2 = m1 | (1 << i2)
                    if must_mask & ~m2:
                        continue
                    good = True
                    if not naive:
                        for j in order:
                            u = U[j]
                            if u == a1 or u == a2 or ufree[j] or (ucover1[j] & m2):
                                continue
                            hit = any((a1 in full) and (a2 in full)
                                      for full in upairs2[j])
                            if not hit:
                                good = False
                                break
                    if not good:
                        if sample_rejects and rng.random() < sample_rejects:
                            reject_sample.append({"R": [list(p) for p in R],
                                                  "A": [list(a1), list(a2)]})
                        continue
                    Sp = safe_and_max(R, [a1, a2])
                    if Sp is not None:
                        safe += 1
                        witnesses.append({"R": [list(p) for p in R],
                                          "A": [list(a1), list(a2)],
                                          "stones": sorted([list(p) for p in Sp])})
    expected = len(seed) * (1 + n_empty) + \
        (len(seed) * (len(seed) - 1) // 2 * (1 + n_empty + n2) if rmax >= 2 else 0)
    assert cands == expected, (cands, expected)
    print(f"[{label}] candidates={cands} (formula-exact) safe={safe} "
          f"witnesses={len(witnesses)} [{time.time()-t0:.0f}s]")
    out = {"label": label, "board": [BX, BY], "q": Q, "sizeBound": SIZE,
           "seed": sorted([list(p) for p in seed]),
           "uncovered": [list(p) for p in U],
           "curves": {"c3": len(by_c.get(3, [])), "c4": len(by_c.get(4, [])),
                      "c5": len(by_c.get(5, []))},
           "rmax": rmax, "naive": naive,
           "candidates": cands, "safe": safe, "witnesses": witnesses}
    json.dump(out, open(outpath, "w"), indent=1, sort_keys=True)
    if reject_sample:
        with open(outpath.replace(".json", ".rejects.jsonl"), "w") as f:
            for rec in reject_sample:
                f.write(json.dumps(rec, sort_keys=True) + "\n")
        print("wrote", outpath.replace(".json", ".rejects.jsonl"),
              f"({len(reject_sample)} sampled rejects)")
    print("wrote", outpath)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bx", type=int, required=True)
    ap.add_argument("--by", type=int, required=True)
    ap.add_argument("--seed", required=True)
    ap.add_argument("--size", type=int, default=29)
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", default="multi")
    ap.add_argument("--sample-rejects", type=float, default=0.0)
    ap.add_argument("--rmax", type=int, default=2)
    ap.add_argument("--naive", action="store_true")
    args = ap.parse_args()
    selftest()
    d = json.load(open(args.seed))
    if isinstance(d, dict):
        d = d["stones"]
    seed = [tuple(p) for p in d]
    run_multi(args.bx, args.by, seed, args.size, args.out, args.label,
              sample_rejects=args.sample_rejects, rmax=args.rmax,
              naive=args.naive)


if __name__ == "__main__":
    main()
