"""Shared, read-only geometry helpers for the sym2-round7 scratch study.

The geometry and orbit model come only from the tracked
w37-quotient-exact-20261206/quotient.py; the matrix representatives come from
the tracked w37-invariant-m4-census-20261226/reps.py.
"""
from __future__ import annotations
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
QDIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
RDIR = ROOT / "research/experiments/w37-invariant-m4-census-20261226"
for _p in (str(QDIR), str(RDIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import quotient as Q  # noqa: E402
from reps import BY_NAME  # noqa: E402

KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def label_profile(hist):
    compact = {int(k): v for k, v in hist.items() if v}
    for name, prof in KNOWN_PROFILES.items():
        if compact == prof:
            return name
    return "NEW_profile"


class Geo:
    def __init__(self, name, m=2):
        self.name = name
        self.m = m
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, BY_NAME[name], q=7, m=m, verbose=False, side="lines")
        assert side == "lines"
        self.mod, self.info, self.pts, self.lines = mod, info, pts, lines
        self.variables, self.side = variables, side
        self.adj = [0] * len(lines)
        point_lines = [[] for _ in pts]
        for li, L in enumerate(lines):
            for p in L:
                point_lines[p].append(li)
        self.point_lines = point_lines
        for li, L in enumerate(lines):
            bits = 0
            for p in L:
                for lj in point_lines[p]:
                    bits |= 1 << lj
            self.adj[li] = bits & ~(1 << li)
        self.lsets = [frozenset(L) for L in lines]
        # line permutation lp under the rep
        pos = {p: i for i, p in enumerate(pts)}
        lindex = {s: i for i, s in enumerate(lines)}
        pp, lp = Q.action(BY_NAME[name], pts, lines, pos, lindex, 7)
        self.pp, self.lp = pp, lp
        # independent permutation from restriction: for each line i, map points
        # to their image point, find unique line containing them
        lp2 = [lindex[frozenset(pp[p] for p in lines[i])] for i in range(len(lines))]
        assert lp == lp2

    def expand(self, bits):
        assert len(bits) == len(self.variables)
        return sorted(li for k, c in enumerate(bits) if c == "1" for li in self.variables[k])

    def verify(self, S):
        S = sorted(S)
        distinct = len(set(S)) == len(S)
        loads = [0] * len(self.pts)
        for li in S:
            assert 0 <= li < len(self.lines)
            for p in self.lines[li]:
                loads[p] += 1
        prof = Counter(loads)
        bad = sum(1 for x in loads if x != self.m)
        invariant = all(self.lp[li] in set(S) for li in S)
        return dict(size=len(S), distinct=distinct, load_profile={str(k): v for k, v in sorted(prof.items())},
                    bad_points=bad, invariant=bool(invariant), ok=bool(distinct and bad == 0 and len(S) == 100 and invariant))

    def profile(self, S):
        """Nonadjacent / adjacent common-neighbour histograms of the line graph
        induced on S, using exact bitmask adjacency in W(3,7)."""
        S = sorted(S)
        adj = self.adj
        h_adj, h_non = Counter(), Counter()
        degs = Counter()
        maskS = 0
        for u in S:
            maskS |= 1 << u
        for i, u in enumerate(S):
            nu = adj[u]
            # degree inside S
            d = 0
            for v in S:
                if (nu >> v) & 1:
                    d += 1
            degs[d] += 1
            for v in S[i + 1:]:
                # common neighbours WITHIN the selected 100-line subset
                c = (nu & adj[v] & maskS).bit_count()
                if (nu >> v) & 1:
                    h_adj[c] += 1
                else:
                    h_non[c] += 1
        hist = {str(k): h_non.get(k, 0) for k in range(0, 9)}
        compact = {k: v for k, v in sorted(h_non.items()) if v}
        return dict(nonadjacent_common_neighbor_hist=hist,
                    compact={str(k): v for k, v in compact.items()},
                    adjacent_common_neighbor_hist={str(k): v for k, v in sorted(h_adj.items())},
                    degree_histogram={str(k): v for k, v in sorted(degs.items())},
                    profile_label=label_profile(compact))


def sha_sorted(S):
    return hashlib.sha256(",".join(map(str, sorted(S))).encode()).hexdigest()


def parse_sol_file(path, nvars=204):
    bits = []
    for line in Path(path).read_text(errors="replace").splitlines():
        if line.startswith("sol "):
            b = line.split(None, 1)[1].strip()
            assert len(b) == nvars, (len(b), nvars, path)
            bits.append(b)
    return bits


def parse_stats(path):
    st = {}
    for line in Path(path).read_text(errors="replace").splitlines():
        p = line.split()
        if len(p) == 2 and p[0] in ("status", "solutions", "nodes", "entries", "conflicts", "forced",
                                    "dp_calls", "max_depth", "capped", "limited", "timeout",
                                    "elapsed_s", "nodes_per_s", "nvars", "ncons", "terms"):
            try:
                st[p[0]] = float(p[1]) if p[0] in ("elapsed_s", "nodes_per_s") else int(p[1])
            except ValueError:
                st[p[0]] = p[1]
    return st
