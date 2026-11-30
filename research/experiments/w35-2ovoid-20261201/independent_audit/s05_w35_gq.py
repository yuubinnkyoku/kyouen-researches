"""W(3,5) block of independent_gq: per_t details and spectrum."""
import json

P = r"research/experiments/cis-constant-intersection-20261201/independent_gq/result.json"
o = json.load(open(P, encoding="utf8"))
w = o["W(3,5)_GQ(5,5)"]
print("spectrum:", w["spectrum"])
print("counts:", w["counts"])
pt = w["per_t"]
print("per_t type:", type(pt), list(pt.keys()) if isinstance(pt, dict) else len(pt))
items = pt.items() if isinstance(pt, dict) else enumerate(pt)
for k, v in items:
    print("=" * 60, "t =", k)
    if isinstance(v, dict):
        for a, b in v.items():
            if isinstance(b, list) and len(b) > 8:
                print(f"   {a}: [list {len(b)}] {b[:8]}...")
            else:
                print(f"   {a} = {b!r}")
    else:
        print("  ", v)
