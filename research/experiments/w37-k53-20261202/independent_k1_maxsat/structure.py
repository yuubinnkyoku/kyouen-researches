"""Structure of H' (294 v) and the clique cover bound.

Vertex order of Hprime_q7.txt (written by build.py) is sorted((t,u2,u3)),
t in 1..6, u in F_7^2, i.e. i = (t-1)*49 + u2*7 + u3.
Writes cliques.json: the 48 coset K_7 cliques (8 projective directions x 6 cosets)
which cover the 294 vertices 48 times... (each vertex in exactly one => a partition
into 48 classes of size <= 7 is NOT possible: 6 central vertices are shared);
also emits fibres.json and verifies elementary facts.
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent


def vidx(t, u2, u3):
    return (t - 1) * 49 + u2 * 7 + u3


def load():
    toks = (HERE / "Hprime_q7.txt").read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, {(vals[2 * i], vals[2 * i + 1]) for i in range(m)}


def main():
    n, E = load()
    assert n == 294
    adj = [set() for _ in range(n)]
    for u, v in E:
        adj[u].add(v); adj[v].add(u)
    degs = sorted({len(a) for a in adj})
    print("n", n, "edges", len(E), "degrees", degs)
    # directions of F_7^2 (8 of them), canonical (first nonzero = 1)
    dirs = []
    for a in range(7):
        for b in range(7):
            if (a, b) == (0, 0):
                continue
            if a % 7:
                inv = pow(a, -1, 7)
                d = (1, (b * inv) % 7)
            else:
                d = (0, 1)
            if d not in dirs:
                dirs.append(d)
    assert len(dirs) == 8, dirs
    cliques = []
    for t in range(1, 7):
        for (a, b) in dirs:
            C = {vidx(t, 0, 0)}
            for lam in range(1, 7):
                C.add(vidx(t, (lam * a) % 7, (lam * b) % 7))
            C = sorted(C)
            assert len(C) == 7
            for i in range(7):
                for j in range(i + 1, 7):
                    assert C[j] in adj[C[i]], (C, (a, b))
            cliques.append(C)
    # every non-central vertex in exactly one clique, central vertices in all 8
    cnt = [0] * n
    for C in cliques:
        for v in C:
            cnt[v] += 1
    noncentral = [v for v in range(n) if v % 49 != 0]
    central = [v for v in range(n) if v % 49 == 0]
    assert all(cnt[v] == 1 for v in noncentral), "noncentral multiplicity"
    assert all(cnt[v] == 8 for v in central), "central multiplicity"
    # clique cover value: 48 cliques cover V (central counted 8x); the LP/cover
    # bound for alpha is 48 with these rows
    print(f"cliques={len(cliques)} all K7; central vertices {central} in all 8")
    print(f"clique-cover rows: sum over 48 cliques => alpha <= 48 (LP with these rows)")
    # n/omega(7): any clique cover needs >= 42
    print("any clique cover needs >= ceil(294/7) = 42 cliques")
    # fibres
    fibres = {f"u({u2},{u3})": [vidx(t, u2, u3) for t in range(1, 7)]
              for u2 in range(7) for u3 in range(7)}
    for k, F in fibres.items():
        assert len(F) == 6
        for i in range(6):
            for j in range(i + 1, 6):
                assert F[j] not in adj[F[i]], ("fibre not independent", k)
    print("49 fibres of size 6 are independent sets")
    (HERE / "cliques.json").write_text(json.dumps(
        {"cliques": cliques, "central": central, "n": n,
         "note": "48 coset K7 cliques; LP/cover bound 48; ceil(294/7)=42 hard floor "
                 "for ANY clique cover, so alpha<=31 is unreachable by colouring"}, indent=0))
    (HERE / "fibres.json").write_text(json.dumps(fibres, indent=0))
    # report the exact closed form structural description
    print(json.dumps({"alpha_ub_clique_cover": 48,
                      "alpha_ub_any_clique_cover": 42,
                      "alpha_lb_known": 31}, indent=1))


if __name__ == "__main__":
    main()
