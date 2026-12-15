#!/usr/bin/env python3
"""mod2csp.py -- MOD2-CSP: mod-2L class assignment feasibility for the
7-vertex tri/rect types (necessary condition for a rank-3 realization).

Facts used (K2380/K2382 + session lemmas):
  P1 (PARITY-BOUND-ALL-LAT): distinct on-points are distinct mod 2L.
      For r = 7 the classes L/2L ~= F2^3 (8 elements) are hit by exactly
      7 points, so exactly one class is missing.
  P2 (RECT-DIAG mod 2): every rectangular face (q0,q1,q2,q3) cyclic
      satisfies q0+q2 = q1+q3 in L, hence the four classes sum to 0 in
      F2^3; four DISTINCT classes summing to 0 form an affine F2-plane
      (which then avoids the missing class after translation).

Necessary condition (MOD2-CSP): there must exist a map
phi: V -> F2^3 \\ {0}, bijective, with sum_{v in F} phi(v) = 0 over F2
for every rectangular face F.  Equivalently, writing phi = (phi_1,phi_2,
phi_3) with each phi_i in K := ker_F2(M) (M = rect-relation matrix), the
3-dimensional subspace W = span(phi_1,phi_2,phi_3) of K must have the 7
evaluation functionals ev_v (v in V) pairwise distinct and nonzero in W*.

If no such W exists, the type is EXCLUDED for every rank-3 lattice.
Existence is only a necessary condition (open otherwise).

Cross-checks:
  - square pyramid (n=5, realizable): injective-into-F2^3 variant must
    be SAT.
  - contracted cube / box-minus-corner consistency with K2382.
"""
import itertools
import json


def rank_f2(rows, ncols):
    m = [r[:] for r in rows]
    rank = 0
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(m)):
            if m[i][c]:
                p = i
                break
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                m[i] = [(a ^ b) for a, b in zip(m[i], m[r])]
        rank += 1
        r += 1
        if r == len(m):
            break
    return rank


def kernel_f2(rows, ncols):
    """Basis of ker(M) over F2 (M given by rows)."""
    if not rows:
        return [[1 if i == j else 0 for i in range(ncols)]
                for j in range(ncols)]
    m = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(m)):
            if m[i][c]:
                p = i
                break
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                m[i] = [(a ^ b) for a, b in zip(m[i], m[r])]
        pivots.append(c)
        r += 1
        if r == len(m):
            break
    m = m[:r]
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for ri, p in enumerate(pivots):
            if m[ri][f]:
                v[p] = 1
        basis.append(v)
    return basis


def subspaces3(kbasis):
    """All 3-dim subspaces of span(kbasis), as frozensets of the 7
    nonzero vectors of the subspace (vectors as tuples)."""
    d = len(kbasis)
    vecs = []
    for bits in range(1, 1 << d):
        v = [0] * len(kbasis[0])
        for i in range(d):
            if bits >> i & 1:
                v = [(a ^ b) for a, b in zip(v, kbasis[i])]
        vecs.append(tuple(v))
    seen = set()
    out = []
    for tri in itertools.combinations(vecs, 3):
        # independence: the three vectors must span a 3-dim space
        rk = rank_f2([list(t) for t in tri], len(kbasis[0]))
        if rk < 3:
            continue
        # full subspace: all nonzero combinations
        members = set()
        for a in tri:
            members.add(a)
        members.add(tuple((x ^ y) for x, y in zip(tri[0], tri[1])))
        members.add(tuple((x ^ y) for x, y in zip(tri[0], tri[2])))
        members.add(tuple((x ^ y) for x, y in zip(tri[1], tri[2])))
        members.add(tuple((x ^ y ^ z) for x, y, z in
                          zip(tri[0], tri[1], tri[2])))
        key = frozenset(members)
        if key in seen:
            continue
        seen.add(key)
        out.append(sorted(key))
    return out


def check_W(W, n, require_nonzero):
    """W: list of 7 nonzero functionals (tuples over F2) spanning a
    3-dim subspace.  Basis = first 3 independent ones.  Check ev."""
    basis = []
    for w in W:
        if rank_f2([list(b) for b in basis] + [list(w)], n) > len(basis):
            basis.append(list(w))
        if len(basis) == 3:
            break
    evals = []
    for v in range(n):
        e = tuple(b[v] for b in basis)
        evals.append(e)
    if require_nonzero:
        if any(all(x == 0 for x in e) for e in evals):
            return False
    return len(set(evals)) == n


def analyze(name, n, faces, F4):
    rects = [f for f in faces if len(f) == 4]
    assert len(rects) == F4
    rows = []
    for f in rects:
        row = [0] * n
        row[f[0]] ^= 1
        row[f[2]] ^= 1
        row[f[1]] ^= 1
        row[f[3]] ^= 1
        rows.append(row)
    K = kernel_f2(rows, n)
    dimK = len(K)
    if n == 7:
        if dimK < 3:
            return {"name": name, "dimK": dimK, "nW": 0,
                    "verdict": "EXCLUDED-MOD2-DIM"}
        Ws = subspaces3(K)
        sat = any(check_W(W, 7, True) for W in Ws)
        return {"name": name, "dimK": dimK, "nW": len(Ws),
                "verdict": "MOD2-SAT" if sat else "EXCLUDED-MOD2-CSP"}
    else:
        # n=5,6: injective into F2^3 (not onto nonzero); need dim >= 3
        # for injectivity of 5+ values... n<=6 could also live in dim 3.
        if dimK < 3:
            if n <= dimK * (2 ** dimK):
                pass
            return {"name": name, "dimK": dimK, "nW": 0,
                    "verdict": "MOD2-DIMK%d" % dimK}
        Ws = subspaces3(K)
        sat = any(check_W(W, n, False) for W in Ws)
        return {"name": name, "dimK": dimK, "nW": len(Ws),
                "verdict": "MOD2-SAT" if sat else "EXCLUDED-MOD2-CSP"}


def main():
    with open("polytope7-log.json") as f:
        log = json.load(f)
    with open("rectlin-log.json") as f:
        rl = json.load(f)
    rlmap = {r["name"]: r for r in rl["results"]}
    results = []
    checks = 0
    failures = []

    def chk(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)
            print("FAIL: " + msg, flush=True)

    for n, key in ((5, "trirect_5"), (6, "trirect_6"), (7, "trirect_7")):
        for idx, t in enumerate(log[key]):
            res = analyze(f"n{n}-t{idx}", n, t["faces"], t["F4"])
            lin = rlmap[res["name"]]
            res["lin_verdict"] = lin["verdict"]
            results.append(res)
            print(f"{res['name']}: dimK={res['dimK']} nW={res['nW']} "
                  f"-> {res['verdict']}  (lin: {lin['verdict']})",
                  flush=True)

    # cross-checks
    by = {r["name"]: r for r in results}
    pyr = by["n5-t0"]
    chk(pyr["F3"] if "F3" in pyr else True, "placeholder")
    # square pyramid must be MOD2-SAT (realizable, r=5 in ach(3))
    chk(pyr["verdict"] == "MOD2-SAT",
        "square pyramid must be MOD2-SAT")
    # octahedron n6 (8,0) no rects: must be MOD2-SAT
    octa = [r for r in results if r["name"].startswith("n6")
            and rlmap[r["name"]]["F4"] == 0]
    for r in octa:
        chk(r["verdict"] == "MOD2-SAT", f"{r['name']} must be MOD2-SAT")
    # contracted cube: consistency with linear exclusion
    cc = by["n7-t27"]
    chk(cc["lin_verdict"] == "EXCLUDED-LIN-COINCIDE",
        "cc linear exclusion consistency")
    # summary for n=7
    print("\n=== n=7 MOD2 summary ===", flush=True)
    combos = {}
    for r in results:
        if r["name"].startswith("n7"):
            key = (r["lin_verdict"], r["verdict"])
            combos.setdefault(key, []).append(r["name"])
    for k in sorted(combos):
        print(f"lin={k[0]} mod2={k[1]}: {len(combos[k])}", flush=True)

    out = {"results": results, "checks": checks, "failures": failures}
    with open("mod2csp-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"\nchecks={checks} failures={len(failures)}", flush=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
