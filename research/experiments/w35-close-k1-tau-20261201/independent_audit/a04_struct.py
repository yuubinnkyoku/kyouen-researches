"""Digest the remaining structural artifacts referenced by K1472 and K1473.

Read-only.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def brief(o, depth=0, maxdepth=3):
    pad = "  " * depth
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, dict):
                print(f"{pad}{k}: dict[{len(v)}]")
                if depth < maxdepth:
                    brief(v, depth + 1, maxdepth)
            elif isinstance(v, list):
                print(f"{pad}{k}: list[{len(v)}] sample={v[:6]}")
            else:
                print(f"{pad}{k}: {repr(v)[:260]}")
    else:
        print(pad, repr(o)[:260])


files = [
    "research/experiments/w35-2ovoid-20261201/independent_w34/result.json",
    "research/experiments/w35-2ovoid-20261201/independent_w37/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
    "research/experiments/w35-2ovoid-class-20261201/independent_partition/result.json",
    "research/experiments/w35-2ovoid-class-20261201/independent_struct/result.json",
    "research/experiments/w35-2ovoid-class-20261201/independent_orbits/result.json",
    "research/experiments/w35-2ovoid-class-20261201/output/w35_spreads.json",
]
for rel in files:
    print("=" * 74)
    print(rel)
    try:
        brief(load(rel))
    except Exception as e:
        print("ERR", type(e).__name__, e)
