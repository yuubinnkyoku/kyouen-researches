"""Third pass: second_2ovoid_search completions and disjoint-partner counts."""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def plabel(label, v, n=700):
    s = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else repr(v)
    print(f"  {label}: {s[:n]}")


base = "research/experiments/w35-2ovoid-20261201/independent_struct/"
d = load(base + "result.json")
plabel("second_2ovoid_search", d["second_2ovoid_search"])
ic = d["invariants_compared"]
for k, v in ic.items():
    if k in ("induced_collinearity_graph",):
        continue
    plabel(k, v, 500)
plabel("hypotheses", d["hypotheses"], 1200)

print()
print("== partition partner files")
cls = "research/experiments/w35-2ovoid-class-20261201/"
for name in ("independent_partition/partners.json",
             "independent_partition/complete_count.json",
             "independent_partition/complete_count_from_classB.json",
             "independent_partition/classB_start.json",
             "independent_partition/examples.json"):
    print("-", name)
    try:
        plabel("content", load(cls + name), 1200)
    except Exception as e:
        print("  ERR", e)
