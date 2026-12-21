"""Extract compact digests from the artifact JSONs referenced by K1472..K1476.

Read-only. Prints a digest to stdout; no files are written by this script.
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    p = os.path.join(ROOT, rel)
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def show(label, obj, keys=None, depth=0):
    if isinstance(obj, dict):
        keys = list(obj.keys()) if keys is None else keys
        print(f"{'  '*depth}{label}: dict[{len(obj)}]")
        for k in keys:
            if k not in obj:
                print(f"{'  '*(depth+1)}MISSING {k}")
                continue
            v = obj[k]
            if isinstance(v, (dict, list)):
                n = len(v)
                head = list(v)[:12] if isinstance(v, list) else list(v)[:8]
                print(f"{'  '*(depth+1)}{k}: {type(v).__name__}[{n}] {head}")
            else:
                print(f"{'  '*(depth+1)}{k}: {v!r}")
    else:
        print(f"{label}: {obj!r}")


print("=" * 70)
print("cis independent_gq/result.json")
gq = load("research/experiments/cis-constant-intersection-20261201/independent_gq/result.json")
for name, d in gq.items():
    print(f"-- {name}: v={d.get('v')} b={d.get('b')} k={d.get('k')} r={d.get('r')} "
          f"rank={d.get('rank_A')} corank={d.get('corank')} counts={d.get('counts')}")
    for t, rec in d.get("per_t", {}).items():
        print(f"   t={t}: n={rec.get('n_solutions_01')} exact={rec.get('exact')} "
              f"nodes={rec.get('nodes')} sec={rec.get('seconds')} status={rec.get('count_status')}")

print("=" * 70)
print("cis output/cis_ranks.json")
try:
    cr = load("research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json")
    show("cis_ranks", cr, depth=0)
except Exception as e:
    print("ERR", e)

print("=" * 70)
print("cis output/cis_small_boards.json")
try:
    cs = load("research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json")
    show("cis_small_boards", cs, depth=0)
    for name, d in cs.items():
        if isinstance(d, dict):
            print(f"-- {name}: {json.dumps(d, ensure_ascii=False)[:400]}")
except Exception as e:
    print("ERR", e)

print("=" * 70)
print("cis output/w35_ovoid.json")
try:
    w = load("research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json")
    show("w35_ovoid", w, depth=0)
except Exception as e:
    print("ERR", e)

print("=" * 70)
print("cis independent_misc/result.json")
try:
    misc = load("research/experiments/cis-constant-intersection-20261201/independent_misc/result.json")
    for name, d in misc.items():
        if isinstance(d, dict):
            print(f"-- {name}: {json.dumps(d, ensure_ascii=False)[:600]}")
except Exception as e:
    print("ERR", e)
