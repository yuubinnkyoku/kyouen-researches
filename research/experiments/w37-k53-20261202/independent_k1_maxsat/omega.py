"""Exact clique number of H' (must be 7) by bitset branch and bound."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent


def load():
    toks = (HERE / "Hprime_q7.txt").read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    adj = [0] * n
    for i in range(m):
        u, v = vals[2 * i], vals[2 * i + 1]
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return n, adj


def max_clique(n, adj):
    best = [0]
    best_set = [0]

    def color_sort(P):
        order, bounds = [], []
        col = 0
        P = list(P)
        while P:
            col += 1
            Q = []
            for v in P:
                ok = True
                for u in Q:
                    if (adj[v] >> u) & 1:
                        ok = False
                        break
                if ok:
                    Q.append(v)
                    order.append(v)
                    bounds.append(col)
            Qs = set(Q)
            P = [v for v in P if v not in Qs]
        return order, bounds

    def expand(P, R):
        order, bounds = color_sort(P)
        for i in range(len(order) - 1, -1, -1):
            if len(R) + bounds[i] <= best[0]:
                return
            v = order[i]
            newP = [u for u in order[:i] if (adj[v] >> u) & 1]
            if newP:
                expand(newP, R + [v])
            else:
                if len(R) + 1 > best[0]:
                    best[0] = len(R) + 1
                    best_set[0] = R + [v]

    expand(list(range(n)), [])
    return best[0], sorted(best_set[0])


if __name__ == "__main__":
    n, adj = load()
    w, S = max_clique(n, adj)
    Es = set()
    for u in range(n):
        for v in range(u + 1, n):
            if (adj[u] >> v) & 1:
                Es.add((u, v))
    bad = sum(1 for i in range(len(S)) for j in range(i + 1, len(S))
              if (S[i], S[j]) not in Es)
    out = {"n": n, "omega": w, "max_clique": S, "nonedges_inside": bad,
           "verdict": "omega(H') = 7" if w == 7 and bad == 0 else "UNEXPECTED"}
    print(json.dumps(out))
    (HERE / "omega.json").write_text(json.dumps(out, indent=1))
