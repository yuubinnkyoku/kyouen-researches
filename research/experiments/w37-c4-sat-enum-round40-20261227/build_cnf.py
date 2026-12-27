"""Build and verify the pure residual exact-cover CNF for the anchored-C4 completion problem.

Variables: 1..372 correspond to anchor_stats.json 'cand'[0..371] (line indices in W(3,7)).
No C4-free clauses, no symmetry breaking: purely the residual point-demand constraints.
"""
import json, hashlib, os, sys

ROOT = r"research/experiments/w37-c4-anchor-round37-20261227"
OUT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(ROOT + "/anchor_stats.json"))
lines = d["lines"]
cand = d["cand"]
dem = d["d"]
sat = set(d["sat"])
NV = len(cand)
assert NV == 372

inc = [[] for _ in range(400)]
for vi, L in enumerate(cand):
    pts = lines[L]
    assert len(pts) == 8
    for p in pts:
        inc[p].append(vi + 1)

clauses = []
kinds = {}
def add(cl, kind):
    clauses.append(cl)
    kinds[kind] = kinds.get(kind, 0) + 1

for p in range(400):
    dp = dem[p]
    if dp == 0:
        assert inc[p] == [], (p, inc[p])
        continue
    av = sorted(inc[p])
    k = len(av)
    if dp == 1:
        assert k == 7, (p, k)
        for i in range(k):
            for j in range(i + 1, k):
                add([-av[i], -av[j]], "d1_amo_pair")
        add(list(av), "d1_alo")
    elif dp == 2:
        assert k in (6, 7, 8), (p, k)
        for i in range(k):
            for j in range(i + 1, k):
                for l in range(j + 1, k):
                    add([-av[i], -av[j], -av[l]], "d2_amo_triple")
        for i in range(k):
            add([av[j] for j in range(k) if j != i], "d2_alo2_omit")
    else:
        raise AssertionError((p, dp))

assert len(clauses) == 20712, len(clauses)
assert max(abs(x) for cl in clauses for x in cl) == NV
assert all(len(set(cl)) == len(cl) for cl in clauses)

# independent semantic check: assignment from Y0 satisfies all clauses
ymask = int(d["Y0"], 16)
y0_vars = sorted(vi + 1 for vi, L in enumerate(cand) if (ymask >> L) & 1)
assert len(y0_vars) == 96, len(y0_vars)
assert all(any((lit > 0) == (lit in set(y0_vars)) for lit in cl) for cl in clauses), "Y0 violates CNF"

# X0 is a list of residual line indices (not candidate indices); check it equals Y0 residual lines
x0_lines = sorted(d["X0"])
assert x0_lines == sorted(cand[v - 1] for v in y0_vars), "X0 != Y0 residual lines"

cnf_path = os.path.join(OUT, "residual.cnf")
with open(cnf_path, "w") as f:
    f.write(f"p cnf {NV} {len(clauses)}\n")
    for cl in clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")
sha = hashlib.sha256(open(cnf_path, "rb").read()).hexdigest()

meta = {
    "nvars": NV,
    "nclauses": len(clauses),
    "clause_kinds": kinds,
    "cnf_sha256": sha,
    "y0_vars": y0_vars,
    "y0_full_mask_hex": d["Y0"],
    "anchor_lines": d["C4"],
    "demand_hist": {str(k): sum(1 for x in dem if x == k) for k in sorted(set(dem))},
    "cand": cand,
    "lines": lines,
    "dem": dem,
}
json.dump(meta, open(os.path.join(OUT, "cnf_meta.json"), "w"))
print(json.dumps({k: meta[k] for k in ("nvars", "nclauses", "clause_kinds", "cnf_sha256")}, indent=1))
print("Y0 vars count", len(y0_vars), "all clauses satisfied: OK")
