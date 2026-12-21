"""Digest the search/count artifacts used by K1473, K1474, K1476.

Read-only.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def walk(o, prefix="", depth=0, maxdepth=2):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, dict):
                print(f"{prefix}{k}: dict[{len(v)}]")
                if depth < maxdepth:
                    walk(v, prefix + "  ", depth + 1)
            elif isinstance(v, list):
                print(f"{prefix}{k}: list[{len(v)}] sample={v[:3]}")
            else:
                s = repr(v)
                print(f"{prefix}{k}: {s[:300]}")
    else:
        print(prefix, repr(o)[:300])


rels = [
    "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/result.json",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json",
    "research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json",
    "research/experiments/w35-2ovoid-class-20261201/independent_count/result.json",
    "research/experiments/w35-2ovoid-class-20261201/independent_count2/result.json",
]
for rel in rels:
    print("=" * 72)
    print(rel)
    try:
        walk(load(rel))
    except Exception as e:
        print("ERR", type(e).__name__, e)
