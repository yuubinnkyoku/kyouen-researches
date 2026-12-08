#!/usr/bin/env python3
# family_r30.py — transpose (K1858 tau(x,y,z)=(x,z,y)) and cross-b embedding
# witnesses from a decided-cell witness. Pure id re-encoding; safety is
# re-verified offline by witness_check.py (catalog-free) on every output.
# Usage: python3 family_r30.py <witness.json> <mode> <param>
#   mode=transpose : B(2,b,m) -> B(2,m,b)
#   mode=embed     : B(2,b,m) -> B(2,param,m)  (param >= b)
import json, sys
src = json.load(open(sys.argv[1]))
mode, param = sys.argv[2], int(sys.argv[3])
a, b, m = src["box"]
assert a == 2
dec = lambda p: (p % 2, (p // 2) % b, (p // 2) // b)
enc = lambda x, y, z, B, M: x + 2 * (y + B * z)
if mode == "transpose":
    out_box = [2, m, b]
    ids = [enc(x, z, y, m, b) for (x, y, z) in (dec(p) for p in src["witness"])]
    tag = f"transpose_{m}_{b}"
elif mode == "embed":
    assert param >= b
    out_box = [2, param, m]
    ids = [enc(x, y, z, param, m) for (x, y, z) in (dec(p) for p in src["witness"])]
    tag = f"embed_{param}_{m}"
else:
    raise SystemExit("mode?")
out = {"box": out_box, "target": len(ids), "anneal_size": len(ids),
       "witness": sorted(ids), "source": sys.argv[1], "mode": mode}
name = sys.argv[4]
json.dump(out, open(name, "w"), indent=1)
print(name, out_box, len(ids), "src_pts", len(set(ids)))
