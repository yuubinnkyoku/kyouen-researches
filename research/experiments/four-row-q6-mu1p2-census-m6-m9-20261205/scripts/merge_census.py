#!/usr/bin/env python3
# merge_census.py — deterministically merge per-perm partial census JSONs
# (output of `node search_mu6_census.js census <m> <s>` with PERM_FROM/PERM_TO)
# into a single census JSON in the same schema as a single full run.
# Usage: merge_census.py <m> <sigma> <out.json> <part0.json> <part1.json> [...]
import json, sys

m, sigma = int(sys.argv[1]), int(sys.argv[2])
out_fn = sys.argv[3]
parts = [json.load(open(fn)) for fn in sys.argv[4:]]
parts.sort(key=lambda d: d["permRange"][0])
assert [p["permRange"][0] for p in parts] == list(range(len(parts))), "perm ranges must tile 0..n-1"
for p in parts:
    assert p["m"] == m and p["sigma"] == sigma and p["q"] == 6
    assert p["total"]["unknown"] == 0
arrangements = []
for p in parts:
    arrangements.extend(p["arrangements"])
assert [a["perm"] for a in arrangements] == list(range(len(arrangements))), "perm indices must be 0..n-1"
total = {}
for key in ("pairs", "quickfail", "searched", "unknown", "witnessPairs", "solutions"):
    total[key] = sum(p["total"][key] for p in parts)
merged = {
    "summary": parts[0]["summary"], "q": 6, "m": m, "sigma": sigma,
    "perms": parts[0]["perms"], "permRange": [0, parts[0]["perms"]],
    "total": total, "arrangements": arrangements,
    "ms": sum(p["ms"] for p in parts),
    "merge": {"parts": len(parts),
              "files": [sys.argv[4 + i] for i in range(len(parts))],
              "note": "merged from per-perm runs (PERM_FROM/PERM_TO); schema identical to a single full run except this merge block and summed ms"},
}
with open(out_fn, "w") as f:
    json.dump(merged, f, indent=1)
    f.write("\n")
print(json.dumps({"merged": out_fn, "m": m, "sigma": sigma, "perms": merged["perms"],
                  "total": total}))
