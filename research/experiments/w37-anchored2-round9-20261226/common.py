#!/usr/bin/env python3
"""Round9 anchored 2-cover manifold: geometry, verification, profile helpers.

Everything here is reconstructed from tracked sources only:
  * W(3,7) geometry: research/experiments/w37-3ovoid-plane-20261205/wplane.py
  * Y0: research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json
  * a24 trade sides: research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json

The scratch/lead-anchored2 JSON files are only read as an optional source of
previously found witness masks for the block-known trials; no computation
depends on their existence.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
HINT_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
LEAD_DIR = ROOT / "scratch/lead-anchored2"

KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}

_GEO = None


class Geo:
    def __init__(self):
        global _GEO
        if _GEO is None:
            _GEO = wplane.build(7)
        g = _GEO
        self.pts = g["pts"]
        self.lines = [tuple(sorted(L)) for L in g["iso_lines"]]
        self.n = len(self.lines)
        assert self.n == 400
        self.through = g["lines_through"]
        self.point_lines = [list(x) for x in self.through]
        self.adj = [0] * self.n
        for li, L in enumerate(self.lines):
            bits = 0
            for p in L:
                for lj in self.point_lines[p]:
                    bits |= 1 << lj
            self.adj[li] = bits & ~(1 << li)
        y0 = json.loads(Y0_PATH.read_text())
        assert y0["side"] == "line" and y0["m"] == 2 and y0["size"] == 100
        self.Y0 = sorted(y0["solution"])
        assert len(set(self.Y0)) == 100
        self.Y0mask = sum(1 << li for li in self.Y0)
        hint = json.loads(HINT_PATH.read_text())
        self.A = sorted(hint["A"])
        self.R = sorted(hint["R"])
        assert len(self.A) == len(self.R) == 24
        assert not (set(self.A) & set(self.R))
        self.Amask = sum(1 << li for li in self.A)
        self.Rmask = sum(1 << li for li in self.R)

    # ---- anchored model data ----
    def anchored(self, target_name):
        """target_name 'R' => D contains R, avoids A.  'A' => D contains A, avoids R."""
        if target_name == "R":
            target, forbid = self.R, self.A
        elif target_name == "A":
            target, forbid = self.A, self.R
        else:
            raise ValueError(target_name)
        tset, fset = set(target), set(forbid)
        free = [li for li in range(self.n) if li not in tset and li not in fset]
        assert len(free) == 352
        demand = [2] * 400
        for li in target:
            for p in self.lines[li]:
                demand[p] -= 1
        assert min(demand) == 1 and max(demand) == 2
        # rows: for each point, list of free-variable indices through it
        trust = self.point_lines
        idx = {li: k for k, li in enumerate(free)}
        rows = []
        for p in range(400):
            coef = []
            for li in trust[p]:
                k = idx.get(li)
                if k is not None:
                    coef.append(k)
            rows.append((coef, demand[p]))
        return dict(target=target, forbid=forbid, target_name=target_name,
                    free=free, rows=rows, demand=demand)

    # ---- verification ----
    def loads(self, S):
        loads = [0] * 400
        for li in S:
            assert 0 <= li < self.n
            for p in self.lines[li]:
                loads[p] += 1
        return loads

    def verify(self, S):
        S = sorted(int(x) for x in S)
        distinct = len(set(S)) == len(S)
        loads = self.loads(S)
        lc = Counter(loads)
        ok = distinct and len(S) == 100 and lc == {2: 400}
        return dict(ok=bool(ok), size=len(S), distinct=bool(distinct),
                    load_profile={str(k): v for k, v in sorted(lc.items())})

    def profile(self, S):
        S = sorted(S)
        adj = self.adj
        maskS = 0
        for u in S:
            maskS |= 1 << u
        h_non = Counter()
        h_adj = Counter()
        degs = Counter()
        for i, u in enumerate(S):
            nu = adj[u]
            nuS = nu & maskS
            # degree inside S
            degs[(nuS & ~((1 << u) - 1)).bit_count()] += 1
            for v in S[i + 1:]:
                c = (nu & adj[v] & maskS).bit_count()
                if (nu >> v) & 1:
                    h_adj[c] += 1
                else:
                    h_non[c] += 1
        compact = {int(k): int(v) for k, v in sorted(h_non.items()) if v}
        label = "NEW_profile"
        for name, prof in KNOWN_PROFILES.items():
            if compact == prof:
                label = name
                break
        return dict(compact=compact,
                    compact_str={str(k): v for k, v in compact.items()},
                    nonadjacent_common_neighbor_hist={str(k): h_non.get(k, 0) for k in range(0, 10)},
                    adjacent_common_neighbor_hist={str(k): v for k, v in sorted(h_adj.items())},
                    degree_histogram={str(k): v for k, v in sorted(degs.items())},
                    adjacent_pair_count=int(sum(h_adj.values())),
                    nonadjacent_pair_count=int(sum(h_non.values())),
                    profile_label=label)

    def overlap_y0(self, S):
        m = 0
        for li in S:
            m |= 1 << li
        return (m & self.Y0mask).bit_count()

    def mask_hex(self, S):
        m = 0
        for li in S:
            m |= 1 << li
        return format(m, "0100x")

    def twin(self, S, target_name):
        """Trade switch of an anchored cover: remove target side, add forbid side."""
        if target_name == "R":
            target, forbid = self.R, self.A
        else:
            target, forbid = self.A, self.R
        Sset = set(S)
        assert set(target) <= Sset and not (set(forbid) & Sset)
        return sorted((Sset - set(target)) | set(forbid))

    def anchor_ok(self, S, target_name):
        Sset = set(S)
        if target_name == "R":
            return set(self.R) <= Sset and not (set(self.A) & Sset)
        return set(self.A) <= Sset and not (set(self.R) & Sset)


def load_root_snapshot():
    """Return all anchored witness covers present in scratch/lead-anchored2 now.

    Does not modify that directory.  Records filename -> metadata.
    """
    out = []
    if not LEAD_DIR.exists():
        return out
    for path in sorted(LEAD_DIR.glob("*.json")):
        try:
            d = json.loads(path.read_text())
        except Exception:
            continue
        if not isinstance(d, dict) or "D" not in d or "target" not in d:
            continue
        S = sorted(d["D"])
        target = sorted(d["target"])
        if target == sorted(json.loads(HINT_PATH.read_text())["R"]):
            tn = "R"
        elif target == sorted(json.loads(HINT_PATH.read_text())["A"]):
            tn = "A"
        else:
            tn = "?"
        out.append(dict(file=path.name, kind="D", target_name=tn, lines=S))
        if "twin_switch" in d and len(d["twin_switch"]) == 100:
            out.append(dict(file=path.name, kind="twin_switch", target_name=(("A" if tn == "R" else "R") if tn != "?" else "?"),
                            lines=sorted(d["twin_switch"])))
    return out


if __name__ == "__main__":
    geo = Geo()
    print("lines", geo.n, "Y0", len(geo.Y0), "A/R", len(geo.A), len(geo.R))
    print("Y0∩A", len(set(geo.Y0) & set(geo.A)), "Y0∩R", len(set(geo.Y0) & set(geo.R)))
    # sanity: Y0 profile and loads
    print("Y0 verify", geo.verify(geo.Y0))
    print("Y0 profile", geo.profile(geo.Y0)["compact"], geo.profile(geo.Y0)["profile_label"])
    snap = load_root_snapshot()
    print("root snapshot witnesses", len(snap))
    for rec in snap:
        S = rec["lines"]
        v = geo.verify(S)
        pr = geo.profile(S) if v["ok"] else {}
        print(rec["file"], rec["kind"], rec["target_name"], "ok", v["ok"], "ov", geo.overlap_y0(S),
              "profile", pr.get("compact") if pr else None, "label", pr.get("profile_label") if pr else None)
