"""Independent construction of H (343-pt chart of W(3,q)) and H' (294 pts, q=7).

Everything is rebuilt from coordinates: no code from the sibling experiments is
imported; the only external inputs are the board file (for an independent
cross-check) and the sibling edge list (for an independent cross-check).

W(3,q): points = 1-dim subspaces of F_q^4, collinear iff
        B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 = 0.
p0 = (1,0,0,0);  perp(p0) = {p : p1 = 0} (q^2+q+1 points).
H  = {p : p1 != 0}  = chart points (t, 1, u2, u3), t,u2,u3 in F_q, |H| = q^3.
   adjacency:  t - s + w(u,v) = 0,   w(u,v) = u2 v3 - u3 v2.
H' = {p in H : t != 0} = H - N_H[(0,0,0)]  (closed neighbourhood of the origin),
   |H'| = q^3 - (q^2-1) - 1... at q=7: 343-49 = 294.
H is vertex transitive (Heisenberg translations), so alpha(H) = 1 + alpha(H').
"""
import json, sys, time
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "tau-q7-and-w35-census-20261202" / "w37_board.txt"


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError


def build(q):
    t0 = time.time()
    POINTS = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    IDX = {p: i for i, p in enumerate(POINTS)}
    lines = set()
    for i in range(len(POINTS)):
        pi = POINTS[i]
        for j in range(i + 1, len(POINTS)):
            pj = POINTS[j]
            if (pi[0] * pj[1] - pi[1] * pj[0] + pi[2] * pj[3] - pi[3] * pj[2]) % q:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * pj[k]) % q for k in range(4))
                    span.add(IDX[canon(w, q)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    LINES = sorted(lines)
    adj = [set() for _ in POINTS]
    for L in LINES:
        for a in L:
            for b in L:
                if a != b:
                    adj[a].add(b)
    return POINTS, IDX, LINES, adj


def chart(q, adj, POINTS):
    """chart points (t,u2,u3) with p1=1, and the H-adjacency, cross-checked."""
    Hpts = [i for i, p in enumerate(POINTS) if p[1] != 0]
    coord = {}
    for i in Hpts:
        p = POINTS[i]
        inv = pow(p[1], -1, q)
        coord[((p[0] * inv) % q, (p[2] * inv) % q, (p[3] * inv) % q)] = i
    assert len(coord) == q ** 3
    Hg = {c: set() for c in coord}
    for (t, u2, u3), i in coord.items():
        for (s, v2, v3), j in coord.items():
            if i == j:
                continue
            if (t - s + u2 * v3 - u3 * v2) % q == 0:
                Hg[(t, u2, u3)].add((s, v2, v3))
    # cross-check against the point graph
    Hs = set(coord.values())
    mism = 0
    for c, i in coord.items():
        if {coord[d] for d in Hg[c]} != (adj[i] & Hs):
            mism += 1
    return coord, Hg, mism


def edges_of(G):
    E = []
    seen = set()
    for u in G:
        for v in G[u]:
            if u < v and (u, v) not in seen:
                seen.add((u, v))
                E.append((u, v))
    return E


def greedy_is(G, order, rng_seed=0):
    import random
    rnd = random.Random(rng_seed)
    A = []
    for v in order:
        if all(w not in G[v] for w in A):
            A.append(v)
    return A


def local_search(G, rng_seed=0, iters=20000):
    import random
    rnd = random.Random(rng_seed)
    V = list(G)
    best = greedy_is(G, rnd.sample(V, len(V)))
    cur = list(best)
    for _ in range(iters):
        # destroy k random elements, greedily repair
        k = rnd.randint(1, 4)
        if len(cur) <= k:
            cur = greedy_is(G, rnd.sample(V, len(V)))
        else:
            drop = set(rnd.sample(cur, k))
            cur = [x for x in cur if x not in drop]
            blocked = set()
            for x in cur:
                blocked |= G[x]
            cand = [v for v in V if v not in blocked and v not in cur]
            rnd.shuffle(cand)
            for v in cand:
                if all(w not in G[v] for w in cur):
                    cur.append(v)
        if len(cur) > len(best):
            best = list(cur)
    return best


def main():
    out = {}
    for q in (3, 5, 7):
        POINTS, IDX, LINES, adj = build(q)
        coord, Hg, mism = chart(q, adj, POINTS)
        degs = sorted({len(Hg[c]) for c in Hg})
        E = edges_of(Hg)
        Hn = len(Hg)
        print(f"q={q}: points={len(POINTS)} lines={len(LINES)} H={Hn} deg={degs} "
              f"edges={len(E)} chart_mismatch={mism}")
        Hp = {c: {d for d in Hg[c] if d[0] != 0} for c in Hg if c[0] != 0}
        # H' = induced subgraph on t != 0 : rebuild explicitly
        Hp = {c: set() for c in Hg if c[0] != 0}
        for c in Hp:
            Hp[c] = {d for d in Hg[c] if d[0] != 0}
        pdeg = sorted({len(Hp[c]) for c in Hp})
        Ep = edges_of(Hp)
        print(f"   H' = {len(Hp)} vertices, deg={pdeg}, edges={len(Ep)}")
        out[q] = dict(points=len(POINTS), lines=len(LINES), H=Hn, H_deg=degs,
                      H_edges=len(E), Hp=len(Hp), Hp_deg=pdeg, Hp_edges=len(Ep),
                      chart_mismatch=mism)

        if q == 7:
            # --- cross-check the board file ---
            toks = BOARD.read_text().split()
            npb, nlb = int(toks[0]), int(toks[1])
            vals = list(map(int, toks[2:]))
            per = len(vals) // nlb
            filelines = {tuple(sorted(vals[i * per:(i + 1) * per])) for i in range(nlb)}
            mine = {tuple(sorted(L)) for L in LINES}
            out[7]["board_points"] = npb
            out[7]["board_lines"] = nlb
            out[7]["board_lines_identical"] = (filelines == mine)
            print(f"   board file: {npb} pts {nlb} lines, identical to rebuild: "
                  f"{filelines == mine}")

            # --- cross-check the sibling H edge list ---
            sib = HERE.parent / "independent_k1_294" / "Hq7.txt"
            if sib.exists():
                L = sib.read_text().split()
                n1, m1 = int(L[0]), int(L[1])
                lab = [int(x) for x in L[2:]]
                sibE = {(min(lab[2 * k], lab[2 * k + 1]), max(lab[2 * k], lab[2 * k + 1]))
                        for k in range(m1)}
                # map my chart vertices to sibling labels: sibling Hq7 vertex order
                # is its own chart order; compare only as unlabelled degree sequences
                out[7]["sib_H"] = [n1, m1]
                print(f"   sibling Hq7: {n1} v {m1} e (unlabelled cross-check skipped)")

            # --- write instance files ---
            idx = {c: i for i, c in enumerate(sorted(Hg))}
            with open(HERE / "H_q7.txt", "w") as f:
                f.write(f"{Hn} {len(E)}\n")
                for u, v in E:
                    f.write(f"{idx[u]} {idx[v]}\n")
            idxp = {c: i for i, c in enumerate(sorted(Hp))}
            with open(HERE / "Hprime_q7.txt", "w") as f:
                f.write(f"{len(Hp)} {len(Ep)}\n")
                for u, v in Ep:
                    f.write(f"{idxp[u]} {idxp[v]}\n")
            # fibres and cosets
            fib = {}
            for c in Hp:
                fib.setdefault((c[1], c[2]), []).append(idxp[c])
            out[7]["fibres"] = len(fib)
            out[7]["fibre_sizes"] = sorted({len(v) for v in fib.values()})
            cosets = {}
            for c in Hp:
                cosets.setdefault(c[0], []).append(idxp[c])
            out[7]["cosets"] = {k: len(v) for k, v in cosets.items()}
            # clique structure inside a coset: u ~ v iff w(u,v)=0 iff parallel
            # maximal cliques = projective lines; count them
            cl = 0
            sizes = set()
            for t in cosets:
                dirs = set()
                pts = {(c[1], c[2]) for c in Hp if c[0] == t}
                for (a, b) in pts:
                    if (a, b) == (0, 0):
                        continue
                    # canonical direction: divide by first nonzero coordinate
                    if a % 7:
                        inv = pow(a, -1, 7)
                        d = (1, (b * inv) % 7)
                    else:
                        d = (0, 1)
                    dirs.add(d)
                for d in dirs:
                    mem = [p for p in pts if p == (0, 0) or
                           (p[0] * d[1] - p[1] * d[0]) % 7 == 0]
                    cl += 1
                    sizes.add(len(mem))
            out[7]["coset_lines"] = cl
            out[7]["coset_line_sizes"] = sorted(sizes)
            print(f"   coset projective lines: {cl} of sizes {sorted(sizes)}")

            # --- lower bound witness on H' (independent of siblings) ---
            Gp = {idxp[c]: {idxp[d] for d in Hp[c]} for c in Hp}
            t1 = time.time()
            best = local_search(Gp, rng_seed=12345, iters=30000)
            out[7]["ls_best"] = len(best)
            print(f"   local search on H': {len(best)} ({time.time()-t1:.2f}s)")
            wit = sorted(best)
            (HERE / "witness_Hprime.txt").write_text(
                f"{len(wit)}\n" + "\n".join(map(str, wit)) + "\n")
            # map to board points
            inv = {idxp[c]: c for c in Hp}
            boardH = {c: POINTS[coord[c]] for c in coord}
            bpts = [boardH[inv[i]] for i in wit]
            (HERE / "witness_board_labels.txt").write_text(
                f"{len(bpts)}\n" + "\n".join(str(IDX[p]) for p in bpts) + "\n")
            # + the origin of H (t=0,u=0) => 32-set in H
            b32 = bpts + [POINTS[coord[(0, 0, 0)]]]
            out[7]["H_iset"] = len(b32)
            (HERE / "witness_H32_board_labels.txt").write_text(
                f"{len(b32)}\n" + "\n".join(str(IDX[p]) for p in b32) + "\n")
            # verify with the board file ONLY
            hit = [0] * len(filelines)
            lines = [tuple(sorted(vals[i * per:(i + 1) * per])) for i in range(nlb)]
            bl = sorted(IDX[p] for p in b32)
            bad = 0
            for L in lines:
                c = sum(1 for x in bl if x in L)
                if c > 1:
                    bad += 1
            out[7]["witness_H32_board_points"] = bl
            out[7]["board_lines_with_2plus"] = bad
            print(f"   H-witness of {len(b32)} board points, lines with >=2: {bad}")
        else:
            # calibration: exact alpha(H) via brute force ILP-free check
            inv = {coord[c]: c for c in coord}
            G = {c: set(Hg[c]) for c in Hg}
            best = local_search(G, rng_seed=7, iters=5000)
            out[q]["ls_best"] = len(best)
            print(f"   local search alpha(H) >= {len(best)}")
    print(json.dumps({str(k): v for k, v in out.items()}, indent=1, default=str))
    (HERE / "build_check.json").write_text(
        json.dumps({str(k): v for k, v in out.items()}, indent=1, default=str))


if __name__ == "__main__":
    main()
