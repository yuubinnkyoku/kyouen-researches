#!/usr/bin/env python3
"""Cheap structural analysis and explicit non-cover witnesses for the lift."""
from __future__ import annotations
import collections, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import lift36  # noqa: E402
import numpy as np  # noqa: E402


def f2_rank(rows):
    basis = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def main():
    N, lines, pt_lines = lift36.load_geometry()
    # e1=0 is N x = 0 over F2.  Rows are point incidence rows as 400-bit ints.
    rows = []
    for p in range(400):
        r = 0
        for l in pt_lines[p]:
            r |= 1 << l
        rows.append(r)
    rank = f2_rank(rows)
    rank_t = f2_rank([sum(1 << p for p in lines[l]) for l in range(400)])
    assert rank == rank_t == 225
    # Explicit witnesses.
    k1428 = lift36.load_mask_list(ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt")
    m0 = k1428[0]
    comp = ((1 << 400) - 1) ^ m0
    comp_direct = lift36.validate_mask(comp, pt_lines)
    m0_direct = lift36.validate_mask(m0, pt_lines)
    # Encoding sizes for all variants.
    enc_stats = {}
    for variant, card in [("full", "mtotalizer"), ("full_no_weight", "none"),
                          ("e2_weight", "mtotalizer"), ("e2_e4_weight", "mtotalizer")]:
        from pysat.card import EncType
        b = lift36.Builder(pos=list(range(400)))
        if card == "none":
            # encode() skips cardinality for variant full_no_weight only
            info = b.encode(pt_lines, variant=variant, card_enc=EncType.mtotalizer)
        else:
            info = b.encode(pt_lines, variant=variant, card_enc=EncType.mtotalizer)
        enc_stats[variant] = {"nvars": info["nvars"], "nclauses": info["nclauses"],
                              "before_card": info["gate_info"], "weight": info["weight"]}
    out = {
        "rank_N_mod2": rank, "rank_NT_mod2": rank_t, "ker_N_mod2_dim": 400 - rank,
        "e1_equation": "N x = 0 over F2; linear, rank225, nullity175",
        "e2_degree": "quadratic Boolean ANF (C(d,2) mod2); restricted to ker e1, equals d/2 mod2",
        "e4_degree": "quartic Boolean ANF (C(d,4) mod2)",
        "all_quartic_monomials_per_point": 70,
        "all_quadratic_monomials_per_point": 28,
        "recurrence_aux_gates_full_per_point": {"AND": 18, "XOR": 22,
            "check": "7+13+11+9=40 aux vars/point (e1,e2,e3,e4 partial chains)"},
        "encoding_stats": enc_stats,
        "witnesses": {
            "known1428_0": m0_direct,
            "complement_of_known1428_0": comp_direct,
            "complement_hex": format(comp, "0100x"),
            "comment": "Complement has degree6 every point: e1=0,e2=1,e4=1, weight300. "
                       "It satisfies e2=1 and e1=0&e2=1 but is not a 2-cover; with weight100 "
                       "such degree6 points cannot occur because mean degree is 800/400=2."
        },
    }
    (HERE / "results" / "structure.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
