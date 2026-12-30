#!/usr/bin/env python3
"""Build exact binomial cache A(t) = C(2t-2, t-2) for the decisive points
(q*_16/cross(18) kit). Pure accelerator; verifier falls back to math.comb."""
import json, os, sys, time
sys.set_int_max_str_digits(0)
from math import comb

T_VALUES = [2293819, 2293818, 2162747, 2162746,
            1081395, 1081394, 1015859, 1015858,
            507948, 507947, 237606, 237605, 110624, 110623]
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "comb_cache.json")
cache = {}
if os.path.exists(CACHE):
    with open(CACHE) as f:
        cache = {tuple(map(int, k.split(","))): int(v) for k, v in json.load(f).items()}
print("inherited:", len(cache))
for tv in T_VALUES:
    n, k = 2*tv - 2, tv - 2
    if (n, k) in cache:
        continue
    t0 = time.time()
    cache[(n, k)] = comb(n, k)
    print(f"built t={tv} C({n},{k}) in {time.time()-t0:.1f}s, digits={len(str(cache[(n,k)]))}", flush=True)
with open(CACHE, "w") as f:
    json.dump({f"{n},{k}": str(v) for (n, k), v in cache.items()}, f)
print("cache size:", os.path.getsize(CACHE))
