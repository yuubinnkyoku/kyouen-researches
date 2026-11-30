"""Notes / discrepancies / theory cross-check extraction."""
import json

BASE = r"research/experiments/cis-constant-intersection-20261201/"


def load(p):
    return json.load(open(BASE + p, encoding="utf8"))


sd = load("independent_small_designs/result.json")
print("== small_designs notes")
for k, v in sd["notes"].items():
    print(f"-- {k}:")
    print(v)

print("\n== theory_check discrepancies")
tc = load("independent_theory/theory_check.json")
print(json.dumps(tc["discrepancies"], ensure_ascii=False, indent=1)[:4000])

print("\n== theory_check metadata")
print(json.dumps(tc["metadata"], ensure_ascii=False, indent=1)[:2000])

print("\n== theory_check boards keys")
b = tc["boards"]
if isinstance(b, dict):
    for k, v in b.items():
        scal = {a: c for a, c in v.items() if not isinstance(c, (dict, list))}
        print("--", k, json.dumps(scal, ensure_ascii=False)[:500])
else:
    for v in b:
        scal = {a: c for a, c in v.items() if not isinstance(c, (dict, list))}
        print("--", json.dumps(scal, ensure_ascii=False)[:500])
