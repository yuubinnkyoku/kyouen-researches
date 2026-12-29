#!/usr/bin/env python3
"""Build comb_cache.json for verify_qstar14_cross16.py (fast lane kit
caps-qstar14-cross16-20261229).

Pure accelerator: precomputes the exact big binomials the verifier
needs at t in {110624, 110625, 237605, 237606, 475179, 475180,
507947, 507948} so the verifier itself runs in ~3-4 min instead of
~10-12 min. The verifier falls back to math.comb on any miss, so it
remains correct and standalone without this cache.

Engine convention (identical to the verifier):
  raw_S(p, q): t = q-1, k = sum(p), D = [r <= t-1], h = #{r = t},
               S = sum_{r in D} [2C(k-r,t) + r*C(k-r,t-1) - 2h] + sum(D)
  Phi3(t) = 2C(2t-2,t) + (t-1)C(2t-2,t-1) + (t-1)
  defic_profile(x, y, q, w=3) = sorted(t-x, t-y, t, ..., t)  (w-2 copies)
Rungs needed: (16,1) at t=507947,507948,475179,475180,237606;
(15,1) at t=237605,237606; (14,1) at t=110624,110625; (2,2) at the
delta_16 decisive points; Phi3 at all V4 t values; magnitude combs
C(2t0-2, t0-2) for t0 in {110624, 237606, 507948} and
A(475180) = C(950358, 475178).
"""
import json
import os
import sys
sys.set_int_max_str_digits(0)  # exact big binomials exceed the 4300-digit default
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(HERE, "comb_cache.json")

def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv - x, tv - y] + [tv] * (w - 2)))

def comb_args_rawS(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    args = set()
    for ri in D:
        args.add((k - ri, tv))
        args.add((k - ri, tv - 1))
    return args

def comb_args_phi3(tv):
    return {(2 * tv - 2, tv), (2 * tv - 2, tv - 1)}

pairs = set()

# V4 engine threshold: rung(j+2, 1) vs Phi(3) at t = t*_j - 1, t*_j
for j, tstar in ((12, 110625 - 1), (13, 237607 - 1), (14, 507949 - 1)):
    for tv in (tstar - 1, tstar):
        q = tv + 1
        pairs |= comb_args_rawS(defic_profile(j + 2, 1, q, 3), q)
        pairs |= comb_args_phi3(tv)

# V5/V8 delta_16 decisive points
for tv in (237606, 475179, 475180, 507947, 507948):
    q = tv + 1
    pairs |= comb_args_rawS(defic_profile(16, 1, q, 3), q)
    pairs |= comb_args_rawS(defic_profile(2, 2, q, 3), q)

# V3 magnitude combs C(2t0-2, t0-2)
for t0 in (110624, 237606, 507948):
    pairs.add((2 * t0 - 2, t0 - 2))

# V7 magnitude A(475180) = C(2*475180-2, 475180-2)
pairs.add((2 * 475180 - 2, 475180 - 2))

pairs = sorted(pairs)
print(f"{len(pairs)} binomials to precompute")
cache = {}
t_start = time.time()
for i, (n, k) in enumerate(pairs):
    t0 = time.time()
    cache[f"{n},{k}"] = str(comb(n, k))
    print(f"  [{i+1}/{len(pairs)}] C({n},{k}) {time.time()-t0:.1f}s "
          f"(elapsed {time.time()-t_start:.0f}s)", flush=True)

with open(CACHE_PATH, "w") as f:
    json.dump(cache, f)
print(f"wrote {CACHE_PATH} ({len(cache)} entries, "
      f"{os.path.getsize(CACHE_PATH)} bytes), "
      f"total {time.time()-t_start:.0f}s")
