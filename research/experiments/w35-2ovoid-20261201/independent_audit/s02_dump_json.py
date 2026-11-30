"""Dump the structure of the audit's artifact JSON files (keys + scalar leaves)."""
import json

FILES = [
    r"research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json",
    r"research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
    r"research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_gq/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_planes/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
    r"research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json",
    r"research/experiments/w33-hemisystem-20261201/independent_q5/result.json",
]


def walk(o, pre="", depth=0):
    pad = "  " * depth
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, dict):
                print(f"{pre}{k}: {{dict {len(v)}}}")
                walk(v, pre, depth + 1)
            elif isinstance(v, list):
                head = repr(v)[:220]
                print(f"{pre}{k}: [list {len(v)}] {head}")
            else:
                print(f"{pre}{k} = {v!r}")
    elif isinstance(o, list):
        print(f"{pre}[list {len(o)}] {repr(o)[:300]}")


for f in FILES:
    print("#" * 90)
    print(f)
    o = json.load(open(f, encoding="utf8"))
    walk(o)
