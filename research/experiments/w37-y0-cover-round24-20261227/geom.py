#!/usr/bin/env python3
"""Round21 fixed-Y0 residual geometry loader + independent validators.

Read-only on tracked inputs. Geometry is rebuilt from the tracked frame file:
  research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt
and cross-checked against round19's problem.txt / free_to_orig.txt.
"""
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"
R18 = ROOT / "research/experiments/w37-y0-local-round18-20261226"
R19 = ROOT / "research/experiments/w37-y0-escape-round19-20261226"

NP = 400
NL = 400
NY0 = 100
NFREE = 300


class Geom:
    def __init__(self):
        raw = FRAME.read_text().splitlines()
        assert list(map(int, raw[0].split())) == [400, 400, 100]
        self.orig_lines = [tuple(map(int, raw[401 + i].split())) for i in range(NL)]
        self.y0 = sorted(set(map(int, raw[801].split())))
        assert len(self.y0) == NY0 and len(set(self.y0)) == NY0
        y0set = set(self.y0)
        self.free_to_orig = [i for i in range(NL) if i not in y0set]
        assert len(self.free_to_orig) == NFREE
        # cross-check with round19 audited scratch files
        assert self.free_to_orig == list(map(int, (R19 / "free_to_orig.txt").read_text().split()))
        self.lines = [self.orig_lines[o] for o in self.free_to_orig]  # free-local lines, 300 x 8 points
        assert all(len(L) == 8 and len(set(L)) == 8 for L in self.lines)
        self.line_sets = [frozenset(L) for L in self.lines]
        inc = [[] for _ in range(NP)]
        for i, L in enumerate(self.lines):
            for p in L:
                inc[p].append(i)
        assert all(len(a) == 6 for a in inc)
        self.inc = [tuple(a) for a in inc]
        # problem.txt from round19 must equal the rebuilt free incidence
        ptxt = (R19 / "problem.txt").read_text().splitlines()
        assert ptxt[0] == "300 400"
        for i in range(NFREE):
            assert tuple(map(int, ptxt[1 + i].split())) == self.lines[i]
        for p in range(NP):
            assert tuple(map(int, ptxt[1 + NFREE + p].split())) == self.inc[p]
        self.y0_loads = [0] * NP
        for li in self.y0:
            for p in self.orig_lines[li]:
                self.y0_loads[p] += 1
        assert set(self.y0_loads) == {2}
        # pair incidence: any two distinct free lines share at most one point
        pair_pt = {}
        for p in range(NP):
            a = self.inc[p]
            for x in range(6):
                for y in range(x + 1, 6):
                    k = (a[x], a[y])
                    assert k not in pair_pt
                    pair_pt[k] = p
        assert len(pair_pt) == 6000
        assert all(len({i: None for i in a}) == 6 for a in self.inc)
        assert len(set(self.lines)) == NFREE
        # s = selected local free ids -> masks/loads/energy
        self._cache = {}

    def eval_mask(self, chosen):
        key = tuple(sorted(chosen))
        if key in self._cache:
            return self._cache[key]
        assert len(key) == 100 and len(set(key)) == 100
        assert all(0 <= i < NFREE for i in key)
        load = [0] * NP
        for i in key:
            for p in self.lines[i]:
                load[p] += 1
        E = sum((x - 2) ** 2 for x in load)
        rec = {
            "key": key,
            "load": load,
            "E": E,
            "hist": dict(sorted(Counter(load).items())),
            "low": [p for p in range(NP) if load[p] == 1],
            "high": [p for p in range(NP) if load[p] == 3],
            "other": [p for p in range(NP) if load[p] not in (1, 2, 3)],
            "I": sum(x * (x - 1) // 2 for x in load),
        }
        assert E == 2 * rec["I"] - 800
        self._cache[key] = rec
        return rec

    def eval_hex(self, h):
        assert len(h) == 100, ("hex len", len(h))
        v = int(h, 16)
        assert 0 <= v < (1 << 400)
        chosen = [i for i in range(NL) if (v >> i) & 1]
        assert len(chosen) == 100, ("not 100 lines", len(chosen))
        assert not (set(chosen) & set(self.y0)), ("Y0 bit", h[:16])
        f2o = {o: fi for fi, o in enumerate(self.free_to_orig)}
        local = [f2o[o] for o in chosen]
        return self.eval_mask(local)

    def mask_hex(self, chosen):
        """local free ids -> 400-char big-endian hex like escape.c (bit orig line id)."""
        v = 0
        for fi in chosen:
            v |= 1 << self.free_to_orig[fi]
        return format(v, "0100x")


if __name__ == "__main__":
    g = Geom()
    print("GEOM OK", NP, "points", NFREE, "free lines; each point on", len(g.inc[0]), "free lines")
