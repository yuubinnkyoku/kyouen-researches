#!/usr/bin/env python3
"""Double counting + integrality battery for the AG(2,13) cone result.
Reads out/cone_ag2q13_c192.json (+F2/F3) and emits out/final13.json.
Cone invariance (F vs F2 vs F3), per-class exact integrality (fail-closed),
board spectrum via N3/C(k,3), G totals. Convention as K1389 (triangle-containing
positions only)."""
import json, os
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    q = 13
    N3 = q * q * (q * q - 1) * (q * q - q) // 6
    a = json.load(open(os.path.join(HERE, "..", "out", "cone_ag2q13_c192.json")))
    b = json.load(open(os.path.join(HERE, "..", "out", "cone_ag2q13_c192_F2.json")))
    c = json.load(open(os.path.join(HERE, "..", "out", "cone_ag2q13_c192_F3.json")))
    strip = lambda d: {k: v for k, v in d.items() if k not in ("impl", "F")}
    inv = strip(a) == strip(b) and strip(a) == strip(c)
    def scale(cnt, k):
        num = cnt * N3
        d = comb(k, 3)
        assert num % d == 0, f"non-integer class k={k} cnt={cnt}"
        return num // d
    board_kg = {}
    for k, h in a["positions_by_k_g"].items():
        k = int(k)
        board_kg[k] = {g: scale(c, k) for g, c in h.items()}
    board_sig = {}
    for k2, h in a["signature_g"].items():
        k = int(k2.split("|")[0])
        board_sig[k2] = {g: scale(c, k) for g, c in h.items()}
    board_max = {t: scale(c, int(t)) for t, c in a["cone_maximal_counts"].items()}
    gtot = {}
    for h in board_kg.values():
        for g, c in h.items():
            gtot[int(g)] = gtot.get(int(g), 0) + c
    total = sum(gtot.values())
    out = {
        "q": q, "N3": N3, "cone_size": a["cone_size"], "max_g": a["max_g"],
        "uniform_parity_violations": a["uniform_parity_violations"],
        "cone_invariance_F2_F3": inv,
        "board_positions_by_k_g": board_kg, "board_signature_g": board_sig,
        "board_maximal_cap_counts": board_max,
        "board_G_totals": {str(g): c for g, c in sorted(gtot.items())},
        "board_total_triangle_positions": total,
        "mixed_signature_count": len(a["mixed_signatures"]),
        "signature_count": len(a["signature_g"]),
        "integrality_all_classes": True,
    }
    with open(os.path.join(HERE, "..", "out", "final13.json"), "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(json.dumps({k: out[k] for k in (
        "N3", "cone_size", "max_g", "uniform_parity_violations",
        "cone_invariance_F2_F3", "board_G_totals",
        "board_total_triangle_positions", "mixed_signature_count",
        "signature_count", "board_maximal_cap_counts")}, sort_keys=True))

if __name__ == "__main__":
    main()
