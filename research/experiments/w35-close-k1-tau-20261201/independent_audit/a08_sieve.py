"""Digest moment_sieve, LP/GF(2) artifacts and the W(3,5) python cross-check."""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def plabel(label, v, n=700):
    s = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else repr(v)
    print(f"  {label}: {s[:n]}")


print("== output/moment_sieve.json")
d = load("research/experiments/m-ovoid-moment-sieve-20261201/output/moment_sieve.json")
print("  top:", list(d))
for k, v in d.items():
    if isinstance(v, list):
        print(f"  {k}: list[{len(v)}] sample={json.dumps(v[:2], ensure_ascii=False)[:500]}")
    elif isinstance(v, dict):
        print(f"  [{k}] keys={list(v)[:20]}")
        if len(v) <= 8:
            for kk, vv in v.items():
                plabel(f"{k}.{kk}", vv, 500)
    else:
        plabel(k, v, 300)

print()
print("== independent_w35_m3/py_crosscheck.json")
d = load("research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/py_crosscheck.json")
plabel("content", d, 1500)

print()
print("== independent_lp/result.json")
d = load("research/experiments/m-ovoid-moment-sieve-20261201/independent_lp/result.json")
print("  top:", list(d))
for k, v in d.items():
    plabel(k, v, 600)

print()
print("== independent_lp/certificate.json")
d = load("research/experiments/m-ovoid-moment-sieve-20261201/independent_lp/certificate.json")
print("  top:", list(d))
for k, v in d.items():
    plabel(k, v, 600)
