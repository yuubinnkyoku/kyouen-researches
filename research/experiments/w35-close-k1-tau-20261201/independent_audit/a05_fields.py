"""Targeted field extraction for the remaining claims.

Read-only.  Prints only the fields the knowledge items cite.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def get(d, path, default="<missing>"):
    cur = d
    for k in path.split("."):
        if isinstance(cur, dict) and k in cur:
            cur = cur[k]
        else:
            return default
    return cur


def plabel(label, v, n=400):
    s = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else repr(v)
    print(f"  {label}: {s[:n]}")


print("== independent_w34/result.json")
d = load("research/experiments/w35-2ovoid-20261201/independent_w34/result.json")
print(" top:", list(d))
for k in ("v", "b", "k", "rank_A", "corank", "rank_deficiency", "counts", "cis", "spectrum"):
    if k in d:
        plabel(k, d[k])
for k, v in d.items():
    if isinstance(v, dict) and ("rank" in k.lower() or "board" in k.lower() or "cis" in k.lower()):
        print(f"  [{k}] keys={list(v)[:12]}")
        for kk in ("v", "b", "k", "rank_A", "corank", "counts", "spectrum"):
            if kk in v:
                plabel(f"{k}.{kk}", v[kk])

print("== independent_w37/result.json")
d = load("research/experiments/w35-2ovoid-20261201/independent_w37/result.json")
print(" top:", list(d))
for k in ("v", "b", "k", "rank_A", "corank", "counts", "size", "line_histogram", "verified"):
    if k in d:
        plabel(k, d[k])

print("== independent_misc/result.json")
d = load("research/experiments/cis-constant-intersection-20261201/independent_misc/result.json")
print(" top:", list(d))
for k, v in d.items():
    if isinstance(v, dict):
        print(f"  [{k}] keys={list(v)[:12]}")
        for kk in ("v", "b", "k", "rank_A", "rank", "corank", "counts", "spectrum", "per_t"):
            if kk in v:
                plabel(f"{k}.{kk}", v[kk], 300)

print("== independent_small_designs/result.json")
d = load("research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json")
for b in d.get("boards", []):
    print(f"  {b.get('name')}: v={b.get('v')} b={b.get('b')} k={b.get('k')} rank={b.get('rank_A')} counts={b.get('counts')}")

print("== independent_w2223/result.json")
d = load("research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json")
for name, b in d.get("boards", {}).items():
    print(f"  {name}: v={b.get('v')} b={b.get('b')} k={b.get('k')} rank={b.get('rank_A')} "
          f"counts={b.get('counts')} spectrum={b.get('spectrum')}")

print("== independent_w24/result.json")
d = load("research/experiments/cis-constant-intersection-20261201/independent_w24/result.json")
print(" top:", list(d))
for k in ("v", "b", "k", "rank_A", "corank", "counts", "spectrum", "p_t", "moment_exclusions"):
    if k in d:
        plabel(k, d[k], 500)

print("== independent_partition/result.json")
d = load("research/experiments/w35-2ovoid-class-20261201/independent_partition/result.json")
print(" top:", list(d))
for k, v in d.items():
    plabel(k, v, 700)

print("== independent_struct/result.json")
d = load("research/experiments/w35-2ovoid-class-20261201/independent_struct/result.json")
print(" top:", list(d))
for k, v in d.items():
    plabel(k, v, 700)
