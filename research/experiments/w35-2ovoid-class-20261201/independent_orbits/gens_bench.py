"""Symplectic generators for W(3,5) and an orbit-BFS benchmark."""
import itertools
import time
import orbits_core as C


# transvections tau_a: x -> x + B(x,a) a  (symplectic for every a)
def transvection(a):
    """tau_a: x -> x + B(x,a) a ; matrix entries delta_ij + a_i * B(e_j,a)."""
    coef = []
    for k in range(4):
        e = [0, 0, 0, 0]
        e[k] = 1
        coef.append(C.Bform(e, a))
    M = [[((1 if i == j else 0) + a[i] * coef[j]) % C.Q for j in range(4)]
         for i in range(4)]
    return M


def diag(*d):
    return [[(d[i] if i == j else 0) % C.Q for j in range(4)] for i in range(4)]


def swap_planes():
    # (x0,x1,x2,x3) -> (x2,x3,x0,x1): swaps the two hyperbolic planes
    M = [[0] * 4 for _ in range(4)]
    M[0][2] = M[1][3] = M[2][0] = M[3][1] = 1
    return M


def generators():
    e = [tuple(1 if j == i else 0 for j in range(4)) for i in range(4)]
    gs = [transvection(e[i]) for i in range(4)]
    gs.append(transvection(tuple((e[0][i] + e[2][i]) % C.Q for i in range(4))))
    gs.append(transvection(tuple((e[1][i] + e[3][i]) % C.Q for i in range(4))))
    gs.append(diag(2, 3, 1, 1))
    gs.append(diag(1, 1, 2, 3))
    gs.append(swap_planes())
    return gs


def perms(gs):
    out = []
    for M in gs:
        p = C.perm_on_points(M)
        assert sorted(p) == list(range(C.NPTS))
        out.append(p)
    return out


if __name__ == "__main__":
    gs = generators()
    print("n generators", len(gs))
    for M in gs:
        assert C.is_symplectic(M), "not symplectic"
        p = C.perm_on_points(M)
        # preserve the line set
        line_set = {frozenset(L) for L in C.LINES}
        images = {frozenset(p[x] for x in L) for L in C.LINES}
        assert images == line_set, "does not preserve lines"
    print("all symplectic and line-preserving")
    per = perms(gs)

    # transitivity on points
    seen = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for v in frontier:
            for p in per:
                w = p[v]
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        frontier = nxt
    print("point orbit size", len(seen))

    stored, stored_pts, news, stage = C.load_examples()
    for name, S in [("stored", stored_pts), ("new2", news[1])]:
        start = bytes(sorted(S))
        seen_s = {start}
        frontier = [start]
        t0 = time.time()
        cap = 40000
        while frontier and len(seen_s) < cap:
            nxt = []
            for s in frontier:
                for p in per:
                    img = bytes(sorted(p[x] for x in s))
                    if img not in seen_s:
                        seen_s.add(img)
                        nxt.append(img)
            frontier = nxt
        dt = time.time() - t0
        rate = len(seen_s) / dt if dt else float("inf")
        print(f"{name}: {len(seen_s)} sets in {dt:.2f}s -> {rate:.0f}/s; "
              f"mem {0:.0f} MB")
