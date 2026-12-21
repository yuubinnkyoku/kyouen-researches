"""Invariant analysis of the collected m-ovoids of W(3,7).

Invariants computed for every set S (mask over the 400 points):
  (I0) |S| and the histogram of |S cap L| over the 400 isotropic lines;
  (I1) the n_j vector over the 2450 NON-isotropic lines of PG(3,7)
       (n_j = number of such lines meeting S in exactly j points) and
       K_t = sum_j C(j,t) n_j for t = 3,4,5;
  (I2) the "perp profile": for each point p, v(p) = sum over the 49
       non-isotropic lines through p of |S cap L|; reported as the sorted
       multiset of the 400 values;
  (I3) the intersection vector with the four known disjoint 2-ovoids
       P1..P4 (sorted, because the labelling is arbitrary);
  (I4) induced collinearity graph: order, degree, edge count, triangle count,
       1-WL stable colour histogram, and the power sums tr(A^k) (k <= 6).
Distinct (I1) (or any combined key) for two sets PROVES they are in different
Sp(4,7)-orbits.  Equal keys prove nothing.
"""
from __future__ import annotations

import json
import time
from collections import Counter
from pathlib import Path

import mlib

HERE = Path(__file__).resolve().parent
NONISO_CACHE = HERE / "noniso_lines.json"


def load_partition():
    parts, name = [], None
    for raw in mlib.PARTITION_PATH.read_text().splitlines():
        raw = raw.strip()
        if raw.startswith("#"):
            name = raw.strip("# ").split()[0]
        elif raw:
            parts.append((name, sorted(int(x) for x in raw.split())))
    return parts


def popcount(x):
    return bin(x).count("1")


class Analyzer:
    def __init__(self):
        self.points = mlib.build_points()
        self.lines = mlib.load_board_lines()
        self.pl = mlib.point_lines(mlib.NPOINTS, self.lines)
        self.iso_masks = [sum(1 << p for p in L) for L in self.lines]
        iso_set = {tuple(sorted(L)) for L in self.lines}
        t0 = time.time()
        self.noniso = mlib.non_isotropic_lines(self.points, iso_set, cache=NONISO_CACHE)
        self.noniso_masks = [sum(1 << p for p in L) for L in self.noniso]
        assert len(self.noniso) == 2450, len(self.noniso)
        # non-isotropic lines through each point
        self.noniso_pl = [[] for _ in range(400)]
        for li, L in enumerate(self.noniso):
            for p in L:
                self.noniso_pl[p].append(li)
        assert all(len(x) == 49 for x in self.noniso_pl)
        # collinearity by the form (verified against the board in verify.py)
        self.coll = [
            [j for j in range(400) if j != i and mlib.bform(self.points[i], self.points[j]) == 0]
            for i in range(400)
        ]
        self.build_t = time.time() - t0

    # ---- cheap invariants -------------------------------------------------
    def line_hist(self, S):
        return tuple(
            sum(1 for M in self.iso_masks if popcount(S & M) == j) for j in range(9)
        )

    def noniso_profile(self, S):
        n = [0] * 9
        for M in self.noniso_masks:
            n[popcount(S & M)] += 1
        return tuple(n)

    def K(self, nj, t):
        tot = 0
        for j in range(9):
            if j >= t:
                c = 1
                for i in range(t):
                    c = c * (j - i) // (i + 1)
                tot += c * nj[j]
        return tot

    def perp_profile(self, S):
        val = []
        for p in range(400):
            v = 0
            for li in self.noniso_pl[p]:
                v += popcount(S & self.noniso_masks[li])
            val.append(v)
        return tuple(sorted(Counter(val).items()))

    def partition_vector(self, S, partmasks):
        return tuple(sorted(popcount(S & T) for T in partmasks))

    # ---- induced graph invariants ----------------------------------------
    def induced_graph(self, S):
        verts = [p for p in range(400) if (S >> p) & 1]
        idx = {p: i for i, p in enumerate(verts)}
        adj = []
        for p in verts:
            adj.append([idx[q] for q in self.coll[p] if (S >> q) & 1])
        return verts, adj

    def graph_invariants(self, S, kmax=6):
        verts, adj = self.induced_graph(S)
        n = len(verts)
        deg = sorted({len(a) for a in adj})
        edges = sum(len(a) for a in adj) // 2
        # triangles
        tri = 0
        adjset = [set(a) for a in adj]
        for v in range(n):
            for u in adj[v]:
                if u > v:
                    tri += len(adjset[v] & adjset[u])
        # 1-WL
        colors = [0] * n
        hist = None
        for _ in range(20):
            sig = [(colors[v], tuple(sorted(colors[u] for u in adj[v]))) for v in range(n)]
            uniq = {s: i for i, s in enumerate(sorted(set(sig)))}
            new = [uniq[s] for s in sig]
            newhist = tuple(sorted(Counter(new).values()))
            if newhist == hist:
                break
            hist = newhist
            colors = new
        # power sums of the adjacency matrix: tr(A^k)
        M = [[0] * n for _ in range(n)]
        for v in range(n):
            for u in adj[v]:
                M[v][u] = 1
        powers = []
        cur = [row[:] for row in M]
        for k in range(2, kmax + 1):
            nxt = [[0] * n for _ in range(n)]
            for i in range(n):
                ri = cur[i]
                row = nxt[i]
                for j in range(n):
                    if ri[j]:
                        rj = ri[j]
                        for l in adj[j]:
                            row[l] += rj
            cur = nxt
            powers.append(sum(cur[i][i] for i in range(n)))
        return {
            "order": n,
            "degree_set": deg,
            "edges": edges,
            "triangles": tri,
            "wl_hist": hist,
            "traceA": powers,
        }


def main():
    A = Analyzer()
    print("analyzer built in %.1fs (noniso lines %d)" % (A.build_t, len(A.noniso)))
    parts = load_partition()
    partmasks = [sum(1 << p for p in S) for _, S in parts]

    sets = []  # (label, mask, m, source)
    for name, S in parts:
        sets.append(("2ov_" + name, sum(1 << p for p in S), 2, "partition_m3_partitions"))
    for i in range(4):
        for j in range(i + 1, 4):
            sets.append(("4ov_%s+%s" % (parts[i][0], parts[j][0]),
                         partmasks[i] | partmasks[j], 4, "union of two partition 2-ovoids"))

    raw_path = HERE / "search_raw.json"
    if raw_path.exists():
        raw = json.loads(raw_path.read_text())
        for m in ("2", "4"):
            for k, S in enumerate(raw.get(m, [])):
                sets.append(("%sov_search_%03d" % (m, k), int(S), int(m), "tabu search"))

    # dedupe by point set: the tabu search returned its own seeds
    seen_masks = {}
    uniq = []
    for label, S, m, src in sets:
        if S in seen_masks:
            seen_masks[S].append(label)
            continue
        seen_masks[S] = [label]
        uniq.append((label, S, m, src))
    dup_info = {k: v for k, v in seen_masks.items() if len(v) > 1}
    labels = {k: v[0] for k, v in seen_masks.items()}
    sets = uniq

    rows = []
    t0 = time.time()
    for label, S, m, src in sets:
        h = A.line_hist(S)
        nj = A.noniso_profile(S)
        row = {
            "id": label,
            "m": m,
            "size": popcount(S),
            "source": src,
            "iso_hist": {j: v for j, v in enumerate(h) if v},
            "valid": bool(h[m] == 400),
            "nj": nj,
            "K3": A.K(nj, 3),
            "K4": A.K(nj, 4),
            "K5": A.K(nj, 5),
            "perp": A.perp_profile(S),
            "partvec": A.partition_vector(S, partmasks),
        }
        rows.append(row)
    print("cheap invariants in %.1fs" % (time.time() - t0))

    # group by the *cheap* key, then add graph invariants per group rep
    def key(r):
        return (r["m"], r["size"], r["nj"], r["perp"], r["partvec"])

    groups = {}
    for r in rows:
        groups.setdefault(key(r), []).append(r)
    print("distinct cheap-invariant keys:", len(groups))
    t1 = time.time()
    mask_of = {label: S for label, S, m, src in sets}
    per_group = []
    for gi, (k, members) in enumerate(groups.items()):
        rep = members[0]
        kmax = 8 if rep["m"] == 2 else 4
        g = A.graph_invariants(mask_of[rep["id"]], kmax=kmax)
        for r in members:
            r["graph"] = g
        per_group.append({
            "key_id": "G%02d" % gi,
            "m": rep["m"],
            "members": [r["id"] for r in members],
            "K3": rep["K3"], "K4": rep["K4"], "K5": rep["K5"],
            "nj": rep["nj"], "perp": rep["perp"], "partvec": rep["partvec"],
            "graph": g,
        })
    print("graph invariants for %d groups in %.1fs" % (len(groups), time.time() - t1))

    out = {
        "n_sets": len(rows),
        "n_groups": len(groups),
        "groups": per_group,
        "rows": [{kk: vv for kk, vv in r.items() if kk != "graph"} for r in rows],
    }
    (HERE / "invariants.json").write_text(json.dumps(out, indent=1))

    # witness files
    for m in (2, 4):
        with open(HERE / ("witnesses_%dovoids.jsonl" % m), "w") as f:
            for label, S, mm, src in sets:
                if mm != m:
                    continue
                pts = [p for p in range(400) if (S >> p) & 1]
                f.write(json.dumps({"id": label, "m": m, "size": len(pts),
                                    "source": src, "points": pts}) + "\n")
    print("groups:")
    for g in per_group:
        print(" ", g["key_id"], "m=%d" % g["m"], "n=%d" % len(g["members"]),
              "K3=%d K4=%d K5=%d" % (g["K3"], g["K4"], g["K5"]),
              "partvec=%s" % (g["partvec"],), "tri=%d" % g["graph"]["triangles"],
              "members=%s" % (",".join(g["members"][:4]) + ("..." if len(g["members"]) > 4 else "")))


if __name__ == "__main__":
    main()
