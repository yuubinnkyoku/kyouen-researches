"""Search PSp(4,7) for g with g(Y0) disjoint from Y0.

If g(Y0) is disjoint from Y0, then Y0 u g(Y0) is a 4-cover (both are
2-covers).  Generate random elements of Sp(4,7) as products of random
symplectic transvections and random diagonal torus elements; act on the
100 lines of Y0; test disjointness.
"""
import argparse, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); n = geo["n"]
pts = geo["pts"]; idx = {p: i for i, p in enumerate(pts)}
lines = geo["iso_lines"]
line_of_fs = {frozenset(L): li for li, L in enumerate(lines)}
pl = plane_lines_cache(geo)

# symplectic form <x,y> = x0 y2 - x2 y0 + x1 y3 - x3 y1
def form(x, y):
    return (x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]) % q

def apply(M, v):
    out = [sum(M[i][j]*v[j] for j in range(4)) % q for i in range(4)]
    return wplane.canon(out, q)

def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]

def rand_transvection(rng):
    v = [rng.randrange(q) for _ in range(4)]
    if all(x == 0 for x in v):
        v[0] = 1
    # T(x) = x + <x,v> v ; matrix M = I + v (J v)^T ? compute directly
    # <x,v> = x^T J v (J antisym). Let c = J v (column). Then M x = x + (c^T x) v = (I + v c^T) x.
    c = [ (v[2]) % q, (v[3]) % q, (-v[0]) % q, (-v[1]) % q ]  # J v
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            M[i][j] = (M[i][j] + v[i]*c[j]) % q
    return M

def rand_torus(rng):
    a = rng.randrange(1, q); b = rng.randrange(1, q)
    ai = pow(a, -1, q); bi = pow(b, -1, q)
    return [[a,0,0,0],[0,b,0,0],[0,0,ai,0],[0,0,0,bi]]

def rand_symplectic(rng, length=12):
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(length):
        if rng.random() < 0.7:
            T = rand_transvection(rng)
        else:
            T = rand_torus(rng)
        M = matmul(T, M)
    return M

def perm_of(M):
    perm = [0]*n
    for i, p in enumerate(pts):
        qv = apply(M, list(p))
        if qv not in idx:
            return None
        perm[i] = idx[qv]
    return perm

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="output/random_automorphism_search.json")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    t0 = time.time()
    found = None
    best_overlap = 100
    for t in range(a.trials):
        M = rand_symplectic(rng)
        perm = perm_of(M)
        if perm is None:
            continue
        # map Y lines
        mapped = set()
        ok = True
        for li in Y:
            L = lines[li]
            fs = frozenset(perm[p] for p in L)
            mli = line_of_fs.get(fs)
            if mli is None:
                ok = False; break
            mapped.add(mli)
        if not ok or len(mapped) != len(Y):
            continue
        inter = len(mapped & Y)
        if inter < best_overlap:
            best_overlap = inter
        if inter == 0:
            found = (M, mapped)
            break
        if t % 100 == 0:
            print("trial", t, "best_overlap", best_overlap, flush=True)
    wall = round(time.time() - t0, 2)
    rec = {"method": "random PSp(4,7) images of Y0", "trials": a.trials, "seed": a.seed,
           "best_overlap": best_overlap, "wall_s": wall, "found_disjoint": found is not None}
    if found is not None:
        M, mapped = found
        full = sorted(list(Y | mapped))
        pt = [0]*n; plc = [0]*n
        for L in full:
            for p in geo["iso_lines"][L]:
                pt[p] += 1
            for pi in range(n):
                if L in pl[pi]:
                    plc[pi] += 1
        ok_pt = all(v == 4 for v in pt); ok_pl = all(v == 4 for v in plc)
        rec.update({"M": M, "mapped_Y": sorted(mapped), "solution": full,
                    "free_selected": sorted(mapped), "total_lines": len(full),
                    "point_ok": ok_pt, "plane_ok": ok_pl,
                    "validated_4cover": bool(ok_pt and ok_pl and len(full) == 200)})
        if rec["validated_4cover"]:
            json.dump({"q": q, "m": 4, "method": "Y0 + disjoint PSp(4,7) image",
                       "fix": "output/dual_q7_m2.json", "solution": full,
                       "free_selected": sorted(mapped), "matrix": M,
                       "validated_4cover": True},
                      open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
        print("FOUND disjoint image; validated:", rec["validated_4cover"], flush=True)
    json.dump(rec, open(os.path.join(HERE, a.out), "w"), indent=1)
    print("trials", a.trials, "best_overlap", best_overlap, "wall", wall, flush=True)

if __name__ == "__main__":
    main()
