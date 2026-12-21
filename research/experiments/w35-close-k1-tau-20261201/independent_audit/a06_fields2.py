"""Second pass: cubes/M(3)/M(5), W(3,4) per-m counts, independent_struct."""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def load(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def plabel(label, v, n=500):
    s = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else repr(v)
    print(f"  {label}: {s[:n]}")


print("== independent_misc boards")
d = load("research/experiments/cis-constant-intersection-20261201/independent_misc/result.json")
for b in d["boards"]:
    print(f"  {b.get('name')}: v={b.get('v')} b={b.get('b')} k={b.get('k')} r={b.get('r')} "
          f"rank={b.get('rank_A')} counts={b.get('counts')} spectrum={b.get('spectrum')} "
          f"full_rank={b.get('full_column_rank')}")

print("== independent_w34 per_m")
d = load("research/experiments/w35-2ovoid-20261201/independent_w34/result.json")
print("  board:", {k: d["board"][k] for k in ("n_points", "n_lines") if k in d["board"]})
for m, v in d["per_m"].items():
    if isinstance(v, dict):
        print(f"  m={m}: count={v.get('count')} found={v.get('found')} size={v.get('size')} "
              f"nodes={v.get('nodes')} exact={v.get('exact')} hist={v.get('line_histogram')}")
print("  complement_symmetry:", json.dumps(d.get("complement_symmetry"), ensure_ascii=False)[:400])
print("  all_m_1_to_4_nonempty:", d.get("all_m_1_to_4_nonempty"))

print("== independent_w37")
d = load("research/experiments/w35-2ovoid-20261201/independent_w37/result.json")
for k in ("rank_A", "corank", "found", "m", "size", "line_histogram", "seeds_tried",
          "seeds_solved", "distinct_4_ovoids_found", "all_candidates_verified",
          "tabu_steps_to_first_solution", "best_penalty"):
    if k in d:
        plabel(k, d[k], 300)
print("  rank_certificate:", json.dumps(d.get("rank_certificate"), ensure_ascii=False)[:500])

print("== independent_struct")
d = load("research/experiments/w35-2ovoid-20261201/independent_struct/result.json")
print("  top:", list(d))
for k, v in d.items():
    if k in ("stage_ab", "stage_c", "stage_d", "stage_e", "stage_f", "stage_g", "isomorphism"):
        plabel(k, v, 900)
    elif isinstance(v, (int, float, str, bool)):
        plabel(k, v, 300)
    elif isinstance(v, list):
        plabel(k, v, 300)
    elif isinstance(v, dict):
        print(f"  [{k}] keys={list(v)[:20]}")
