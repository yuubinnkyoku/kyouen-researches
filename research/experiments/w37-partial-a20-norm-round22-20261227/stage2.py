#!/usr/bin/env python3
"""Conjugate the tracked a24 partial hint into the normalized frame and
extract normalized extra N-fix candidates.  Also reports group order via sympy
if available and checks stabilizer-chain transitivity on the next candidates.
"""
from __future__ import annotations
import json, sys, time
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
import quotient as Q

QMOD = 7
ROOT = HERE.parents[1]
HINT = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"


def build_gens(pts, lines, li):
    def matvec(m, x):
        return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % QMOD for i in range(4))
    basis = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    pindex = {p: i for i, p in enumerate(pts)}

    def transvection_matrix(v):
        jv = [Q.bilin(e, v, QMOD) for e in basis]
        m = [[1 if i == k else 0 for k in range(4)] for i in range(4)]
        for i in range(4):
            for k in range(4):
                m[i][k] = (m[i][k] + v[i] * jv[k]) % QMOD
        return tuple(x for row in m for x in row)

    vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
            (1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 0), (1, 0, 1, 1),
            (1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 0, 1), (0, 1, 1, 0)]
    gens = []
    for v in vecs:
        m = transvection_matrix(v)
        pp = [pindex[Q.canon(tuple(matvec(m, x)), QMOD)] for x in pts]
        lp = [li[frozenset(pp[p] for p in L)] for L in lines]
        gens.append(lp)

    def orbit_pairs(gs):
        seen = {(0, 1)}
        dq = deque([(0, 1)])
        while dq:
            a, b = dq.popleft()
            for g in gs:
                t = (g[a], g[b])
                if t not in seen:
                    seen.add(t)
                    dq.append(t)
        return seen

    use = []
    cur = set()
    for g in gens:
        trial = orbit_pairs(use + [g])
        if len(trial) > len(cur):
            use.append(g)
            cur = trial
        if len(cur) == 22400:
            break
    return use, len(cur)


def perm_word(use, word):
    """word: list of generator indices applied in order left to right."""
    p = list(range(400))
    for wi in word:
        g = use[wi]
        p = [g[x] for x in p]
    return p


def main():
    pts, lines, through, _ = common.get_geom()
    li = {frozenset(L): i for i, L in enumerate(lines)}
    use, opairs = build_gens(pts, lines, li)
    h = json.loads(HINT.read_text())
    A0, R0 = set(h["A"]), set(h["R"])
    assert 0 in A0 and 0 not in R0
    verify0 = common.verify(sorted(A0), sorted(R0), lines, through)
    print("original hint verify ok", verify0["ok"], verify0["incidence_hist"], flush=True)
    crossing0 = []
    for r in sorted(R0):
        inter = sorted(set(lines[r]) & set(lines[0]))
        if inter:
            crossing0.append((r, inter[0]))
    print("hint R lines crossing line0 (r,point):", crossing0, flush=True)
    assert len(crossing0) == 8
    # choose crossing at the first point (any works); BFS in ordered pair orbit
    rh, ph = crossing0[0]
    start = (0, rh)
    target = (0, 1)
    parent = {start: None}
    dq = deque([start])
    while dq:
        s = dq.popleft()
        if s == target:
            break
        a, b = s
        for gi, g in enumerate(use):
            t = (g[a], g[b])
            if t not in parent:
                parent[t] = (s, gi)
                dq.append(t)
    assert target in parent, ("target not reached", len(parent))
    word = []
    s = target
    while parent[s] is not None:
        ps, gi = parent[s]
        word.append(gi)
        s = ps
    word.reverse()
    gperm = perm_word(use, word)
    A1 = sorted(gperm[l] for l in A0)
    R1 = sorted(gperm[l] for l in R0)
    verify1 = common.verify(A1, R1, lines, through)
    print("conjugated hint word", word, "verify ok", verify1["ok"], verify1["incidence_hist"],
          "fixcheck", 0 in A1, 0 not in R1, 1 in R1, 1 not in A1, flush=True)
    # check symplectic g: pair orbit path guarantees generators are symplectic
    crossing1 = []
    for r in R1:
        inter = sorted(set(lines[r]) & set(lines[0]))
        if inter:
            crossing1.append((r, inter[0]))
    crossing1.sort(key=lambda x: x[1])
    print("conjugated R1 crossing line0 (r,point):", crossing1, flush=True)
    assert len(crossing1) == 8
    others = [r for r, p in crossing1 if p != 0]
    Rstar, Rstar2 = others[0], others[1]
    print("extra normalized N-fix candidates Rstar,Rstar2:", Rstar, Rstar2, flush=True)
    out = dict(word=word, A=A1, R=R1, extra_n_lines=[Rstar, Rstar2],
               crossing=crossing1, original_verify_ok=bool(verify0["ok"]),
               conjugated_verify_ok=bool(verify1["ok"]),
               fixcheck=dict(P0=0 in A1, N0=0 not in R1, N1=1 in R1, P1=1 not in A1),
               incidence_hist=verify1["incidence_hist"])
    (HERE / "a24_hint_normalized.json").write_text(json.dumps(out, indent=1) + "\n")

    # sympy group order / stabilizer info
    try:
        from sympy.combinatorics import Permutation, PermutationGroup
        syms = [Permutation(g) for g in use]
        G = PermutationGroup(syms)
        t0 = time.time()
        orderG = G.order()
        print("sympy |G| =", orderG, "time", round(time.time() - t0, 2), flush=True)
        rec = dict(orderG=int(orderG))
        # stabilizer chain orders for base [0,1,Rstar,Rstar2]
        try:
            base = [0, 1, Rstar, Rstar2]
            H = G
            for i, b in enumerate(base):
                # stabilizer via schreier_sims with base prefix
                t1 = time.time()
                H = G.stabilizer(b) if i == 0 else H.stabilizer(b)
                print("stab after fixing", base[:i + 1], "order", H.order(),
                      "time", round(time.time() - t1, 2), flush=True)
                rec[f"stab_order_{i+1}"] = int(H.order())
            # K2=stab(0,1,Rstar) order 252; orbit of Rstar2 under K2
            K2 = G.stabilizer(0).stabilizer(1).stabilizer(Rstar)
            orb = K2.orbit(Rstar2)
            print("K2 order", K2.order(), "orbit of Rstar2", len(orb), "of", len(orb), flush=True)
            rec["K2_order"] = int(K2.order())
            rec["K2_orbit_Rstar2"] = len(orb)
        except Exception as e:
            print("sympy stabilizer error:", repr(e), flush=True)
            rec["error"] = repr(e)
        (HERE / "symmetry_stage2.json").write_text(json.dumps(rec, indent=1) + "\n")
    except Exception as e:
        print("sympy unavailable/failed:", repr(e), flush=True)


if __name__ == "__main__":
    main()
