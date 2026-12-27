#!/usr/bin/env python3
"""Exact Tseitin-CNF encoding of the pointwise elementary-symmetric lift.

For every point p with its 8 incident line bits x_0..x_7:
    e_k(S union {x_i}) = e_k(S) XOR (x_i AND e_{k-1}(S))
is implemented by AND gates (3 clauses) and XOR gates (4 clauses).  The final
e1/e2/e4 at p are constrained according to the selected variant.  Weight 100 is
encoded with PySAT CardEnc (mtotalizer by default).

All literals are positive variable ids for x at input; aux variables are
allocated after variables 1..400.  No pycryptosat / CryptoMiniSat is installed,
so XOR is Tseitin CNF.
"""
from __future__ import annotations
import collections, json, random, sys, time
from pathlib import Path

import numpy as np
from pysat.card import CardEnc, EncType

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
N_PATH = ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy"


def load_geometry():
    N = np.load(N_PATH)
    assert N.shape == (400, 400) and int(N.sum()) == 3200
    pt_lines = [np.flatnonzero(N[p]).astype(int).tolist() for p in range(400)]
    lines = [np.flatnonzero(N[:, l]).astype(int).tolist() for l in range(400)]
    assert all(len(v) == 8 for v in pt_lines) and all(len(v) == 8 for v in lines)
    return N, lines, pt_lines


def load_mask_list(path):
    return [int(s.strip(), 16) for s in Path(path).read_text().splitlines() if s.strip()]


class Builder:
    def __init__(self, pos=None):
        self.nvars = 0
        self.clauses = []
        self.stats = collections.Counter()
        self.gate_defs = []  # (v, op, a, b) for deterministic aux reconstruction
        # pos[orig_line] = new x index in 0..399; x vars are 1..400
        self.pos = list(range(400)) if pos is None else list(pos)
        assert sorted(self.pos) == list(range(400))
        self.nvars = 400

    def new_var(self):
        self.nvars += 1
        return self.nvars

    def clause(self, lits, kind):
        self.clauses.append(list(lits))
        self.stats[kind] += 1
        self.stats["clauses_total"] += 1

    def unit(self, lit, kind="unit"):
        self.clause([lit], kind)

    def and2(self, a, b, kind="and"):
        # v = a AND b: (not a or not b or v),(a or not v),(b or not v)
        if a is None or b is None:
            return None
        v = self.new_var()
        self.gate_defs.append((v, "and", a, b))
        self.clause([-a, -b, v], kind)
        self.clause([a, -v], kind)
        self.clause([b, -v], kind)
        self.stats["aux_AND"] += 1
        return v

    def xor2(self, a, b, kind="xor"):
        # v = a XOR b
        if a is None:
            return b
        if b is None:
            return a
        v = self.new_var()
        self.gate_defs.append((v, "xor", a, b))
        self.clause([a, b, -v], kind)
        self.clause([a, -b, v], kind)
        self.clause([-a, b, v], kind)
        self.clause([-a, -b, -v], kind)
        self.stats["aux_XOR"] += 1
        return v

    def build_point_records(self, pt_lines, max_k=4):
        """Return per-point final elementary-symmetric variables e[1..max_k]."""
        records = []
        for p in range(400):
            inc = pt_lines[p]
            assert len(inc) == 8
            xs = [self.pos[l] + 1 for l in inc]
            e = [None] * (max_k + 1)
            e[1] = xs[0]  # after first bit: e1=x0, others zero (None)
            for i in range(1, 8):
                xi = xs[i]
                prev = list(e)
                new = [None] * (max_k + 1)
                new[1] = self.xor2(prev[1], xi)
                for k in range(2, max_k + 1):
                    if i + 1 >= k:
                        prod = self.and2(xi, prev[k - 1])
                        new[k] = self.xor2(prev[k], prod)
                e = new
            assert all(e[k] is not None for k in range(1, max_k + 1))
            records.append(e)
        return records

    def assignment_from_mask(self, mask):
        """Return {var: 0/1} for x vars (in permuted numbering) and all gates."""
        av = {}
        for orig in range(400):
            av[self.pos[orig] + 1] = (mask >> orig) & 1
        for v, op, a, b in self.gate_defs:
            assert a in av and b in av
            av[v] = (av[a] & av[b]) if op == "and" else (av[a] ^ av[b])
        return av

    def encode(self, pt_lines, variant="full", card_enc=EncType.mtotalizer):
        t0 = time.time()
        if variant in ("full", "full_no_weight", "e2_e4_weight"):
            max_k = 4
        elif variant == "e2_weight":
            max_k = 2
        else:
            raise ValueError(variant)
        recs = self.build_point_records(pt_lines, max_k=max_k)
        for p, e in enumerate(recs):
            if variant in ("full", "full_no_weight"):
                self.unit(-e[1], "unit_e1_eq0")
                self.unit(e[2], "unit_e2_eq1")
                self.unit(-e[4], "unit_e4_eq0")
            elif variant == "e2_weight":
                self.unit(e[2], "unit_e2_eq1")
            elif variant == "e2_e4_weight":
                self.unit(e[2], "unit_e2_eq1")
                self.unit(-e[4], "unit_e4_eq0")
        gate_info = {"nvars_before_card": self.nvars, "clauses_before_card": len(self.clauses),
                     "stats": dict(self.stats)}
        weight_info = None
        if variant != "full_no_weight":
            top = self.nvars
            card = CardEnc.equals(lits=list(range(1, 401)), bound=100, top_id=top,
                                  encoding=card_enc)
            self.clauses.extend(card.clauses)
            self.stats["clauses_card"] = len(card.clauses)
            self.stats["clauses_total"] += len(card.clauses)
            self.stats["aux_card"] = card.nv - top
            self.nvars = max(self.nvars, card.nv)
            weight_info = {"encoding": str(card_enc), "bound": 100,
                           "nvars_after": card.nv, "clauses_added": len(card.clauses),
                           "aux_added": card.nv - top}
        return {
            "variant": variant,
            "nvars": self.nvars,
            "nclauses": len(self.clauses),
            "x_var_of_orig_line": [self.pos[l] + 1 for l in range(400)],
            "gate_info": gate_info,
            "weight": weight_info,
            "build_seconds": round(time.time() - t0, 3),
        }


def validate_mask(mask, pt_lines=None):
    """Direct integer validation from N incidence: size, loads, counts {0,1,2,6}."""
    if pt_lines is None:
        _, _, pt_lines = load_geometry()
    lines = [np.flatnonzero(np.load(N_PATH)[:, l]).astype(int).tolist() for l in range(0)]  # unused
    N = np.load(N_PATH)
    x = np.array([(mask >> l) & 1 for l in range(400)], dtype=np.int64)
    loads = (N @ x).astype(int).tolist()
    e = {int(d): (d % 2, (1 if d in (2, 3, 6, 7) else 0), (1 if d in (4, 5, 6, 7) else 0)) for d in range(9)}
    hist = collections.Counter(loads)
    return {
        "bitcount": mask.bit_count(),
        "loads_hist": dict(sorted(hist.items())),
        "valid_2cover": mask.bit_count() == 100 and all(d == 2 for d in loads),
        "all_e1_zero": all(e[d][0] == 0 for d in loads),
        "all_e2_one": all(d in (2, 3, 6, 7) for d in loads),
        "all_e4_zero": all(d not in (4, 5, 6, 7) for d in loads),
    }


if __name__ == "__main__":
    # Self-test: build full encoding and check known SAT / non-SAT witnesses.
    import json as _json
    from pysat.solvers import Solver
    N, lines, pt_lines = load_geometry()
    print("geometry loaded")
    b = Builder()
    info = b.encode(pt_lines, variant="full")
    print("BUILD", _json.dumps(info, separators=(",", ":")))
    K1428 = load_mask_list(ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt")
    Y0 = sum(1 << int(l) for l in _json.load(open(ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))["solution"])
    tests = [("known1428_0", K1428[0], True), ("Y0", Y0, True),
             ("known1428_0_minus_line0", K1428[0] & ~1, False),
             ("zero", 0, False),
             ("one_line", 1, False)]
    # a concrete non-cover of weight100: toggle one selected line off and an unselected on
    m0 = K1428[0]
    on = next(l for l in range(400) if not ((m0 >> l) & 1) and l)
    toggle = (m0 & ~(1 << 0)) | (1 << on)
    tests.append(("known1428_0_toggle_two_lines", toggle, False))
    checks = []
    for name, m, expect in tests:
        assump = [(i + 1) if ((m >> i) & 1) else -(i + 1) for i in range(400)]
        with Solver(name="cadical195", bootstrap_with=b.clauses) as s:
            sat = s.solve(assumptions=assump)
        ok = (sat == expect)
        checks.append({"name": name, "sat": bool(sat), "expected": expect, "ok": ok,
                       "direct": validate_mask(m, pt_lines)})
        print("CHECK", name, "sat", sat, "expect", expect, "OK" if ok else "FAIL", checks[-1]["direct"])
        assert ok
    (_json.dumps({"encoding": info, "satisfaction_controls": checks}, indent=1) +
     "\n")
    (HERE / "results" / "encoding_selftest.json").write_text(
        _json.dumps({"encoding": info, "satisfaction_controls": checks}, indent=1))
    print("SELFTEST_OK")
