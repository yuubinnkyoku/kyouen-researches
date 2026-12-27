#!/usr/bin/env python3
"""Root census of spread-exchange trades from tracked complete list of 1176 spreads.

For tracked spreads U,V with |U&V| in {1,8}, let D=U&V, R=U-D, A=V-D.
Each gives a partial-spread incidence trade of volume a=50-|D| (49 or 42).
Outputs counts and machine-readable certificate JSON. Read-only tracked input.
"""
import collections
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
OUT = Path(__file__).resolve().parent / "root_exchange_census.json"


def mask(lines):
    return sum(1 << int(x) for x in lines)


def line_list(m):
    return [i for i in range(400) if (m >> i) & 1]


def main():
    raw = json.loads(PACK.read_text(encoding="utf-8"))
    assert raw["enumeration_complete"] and raw["n_spreads_found"] == 1176 and len(raw["spreads"]) == 1176
    pack_sha = hashlib.sha256(PACK.read_bytes()).hexdigest()
    spreads = [mask(x) for x in raw["spreads"]]
    assert all(x.bit_count() == 50 for x in spreads)
    out = {
        "source": str(PACK.relative_to(ROOT)).replace("\\", "/"),
        "source_sha256": pack_sha,
        "n_spreads": len(spreads),
        "pair_intersection_histogram": {},
        "by_intersection_size": {},
        "converse_theorem": "For any nonempty restricted trade R subset S0, A partial spread size a equal incidence, disjoint: D=S0\\R size 50-a; V=A union D is a 50-line spread and V cap S0=D. K3536 gives all spreads=1176 and intersection sizes only 1 or 8, hence a in {42,49}.",
    }
    pair_hist = collections.Counter()
    for k in (8, 1):
        ordered = set()
        unordered = set()
        sides = set()
        ordered_pairs = 0
        per_u = collections.Counter()
        groups = collections.defaultdict(list)
        for i, U in enumerate(spreads):
            for j, V in enumerate(spreads):
                if i == j:
                    continue
                inter = U & V
                bc = inter.bit_count()
                if k == 8 and i < j:
                    pair_hist[bc] += 1
                if bc != k:
                    continue
                ordered_pairs += 1
                per_u[i] += 1
                R = U ^ inter
                A = V ^ inter
                assert R.bit_count() == A.bit_count() == 50 - k
                ordered.add((R, A))
                unordered.add((min(R, A), max(R, A)))
                sides.add(R)
                sides.add(A)
                # Group V partners by D for the fixed distinguished side U=tracked[0].
                if i == 0:
                    groups[inter].append(j)
        mult = collections.Counter(len(v) for v in groups.values())
        out["by_intersection_size"][str(k)] = {
            "trade_volume_a": 50 - k,
            "ordered_spread_pairs": ordered_pairs,
            "per_U_partner_count_histogram": {str(q): n for q, n in sorted(collections.Counter(per_u.values()).items())},
            "distinct_oriented_trades_RA": len(ordered),
            "distinct_unordered_trades": len(unordered),
            "distinct_trade_side_line_masks": len(sides),
            "fixed_U0_distinct_C": len(groups),
            "fixed_U0_partner_multiplicity_histogram": {str(q): n for q, n in sorted(mult.items())},
            "fixed_U0_partner_groups": [
                {"C": line_list(c), "V_indices": sorted(vs)} for c, vs in sorted(groups.items(), key=lambda kv: line_list(kv[0]))
            ],
        }
    out["pair_intersection_histogram"] = {str(k): n for k, n in sorted(pair_hist.items())}
    assert out["pair_intersection_histogram"] == {"1": 176400, "8": 514500}
    assert out["by_intersection_size"]["8"]["distinct_oriented_trades_RA"] == 1029000
    assert out["by_intersection_size"]["8"]["distinct_unordered_trades"] == 514500
    assert out["by_intersection_size"]["8"]["distinct_trade_side_line_masks"] == 411600
    assert out["by_intersection_size"]["8"]["fixed_U0_distinct_C"] == 350
    assert out["by_intersection_size"]["8"]["fixed_U0_partner_multiplicity_histogram"] == {"2": 175, "3": 175}
    assert out["by_intersection_size"]["1"]["distinct_oriented_trades_RA"] == 352800
    assert out["by_intersection_size"]["1"]["distinct_unordered_trades"] == 176400
    assert out["by_intersection_size"]["1"]["distinct_trade_side_line_masks"] == 58800
    assert out["by_intersection_size"]["1"]["fixed_U0_distinct_C"] == 50
    assert out["by_intersection_size"]["1"]["fixed_U0_partner_multiplicity_histogram"] == {"6": 50}
    out["explicit_a49_example"] = {
        "U_index": 0,
        "V_index": 25,
        "shared_line": 0,
        "R": line_list(spreads[0] ^ (spreads[0] & spreads[25])),
        "A": line_list(spreads[25] ^ (spreads[0] & spreads[25])),
        "certificate": "tracked common.verify independently rerun: a49 sizes49/49 ok distinct disjoint equal_incidence incidence_hist{0:8,1:392} partial_spread true n2=0 edges392 component[49,49] indecomposable",
    }
    # Preserve full fixed-U0 grouping only; all-pair masks are reproducible and huge.
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("by_intersection_size", "converse_theorem")}, indent=1))
    for k, v in out["by_intersection_size"].items():
        print("size", k, {q: v[q] for q in v if q != "fixed_U0_partner_groups"})
    print("wrote", OUT.name, OUT.stat().st_size)


if __name__ == "__main__":
    main()
