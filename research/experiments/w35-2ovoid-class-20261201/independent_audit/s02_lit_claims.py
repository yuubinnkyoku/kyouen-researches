"""Dump the literature claim lists from both independent_lit/lit.json files."""
from __future__ import annotations

import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))

PATHS = [
    "research/experiments/w35-2ovoid-20261201/independent_lit/lit.json",
    "research/experiments/cis-constant-intersection-20261201/independent_lit/lit.json",
]


def show(obj, indent=0):
    pad = " " * indent
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)):
                print(f"{pad}{k}:")
                show(v, indent + 2)
            else:
                print(f"{pad}{k}: {v}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            print(f"{pad}[{i}]")
            show(v, indent + 2)
    else:
        print(f"{pad}{obj}")


for rel in PATHS:
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    print("#" * 110)
    print("FILE", rel)
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    print("TOP-LEVEL KEYS:", list(data.keys()))
    for key in ("claims", "answers", "sources"):
        if key in data:
            print("=" * 100)
            print(f"KEY {key} (n={len(data[key]) if hasattr(data[key], '__len__') else '?'})")
            show(data[key])
