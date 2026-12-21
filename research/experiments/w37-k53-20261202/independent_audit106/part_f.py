"""Audit part F: claim 3 (BLP Thm 4.3 intersection numbers) on the known m-ovoids,
plus the 2-ovoid partition of W(3,7) and a 30-line partial spread."""
import json
import numpy as np
from audit_core2 import W3q

q = 7
w = W3q(q)
rng = np.random.default_rng(4242)


def best_ps(k, tries=3000, seed=0):
    r = np.random.default_rng(seed)
    best = []
    for t in range(tries):
        order = r.permutation(w.nlines)
        used = set()
        chosen = []
        for kk in order:
            L = w.lines[kk]
            if used.isdisjoint(L):
                chosen.append(int(kk))
                used.update(L)
                if len(chosen) == k:
                    return chosen
        if len(chosen) > len(best):
            best = chosen
    return best


out = {}
out["ps_max"] = {k: len(best_ps(k, tries=1500, seed=k)) for k in (30, 40, 50)}

tight = {}
tight["line (i=1)"] = (set(w.lines[0]), 1)
for k, name in [(5, "5-line partial spread (i=5)"), (15, "15-line partial spread (i=15)"),
                (30, "30-line partial spread (i=30)")]:
    ks = best_ps(k, tries=3000, seed=100 + k)
    if len(ks) == k:
        tight[name] = ({p for kk in ks for p in w.lines[kk]}, k)
    else:
        out.setdefault("failed_ps", {})[name] = len(ks)
if "15-line partial spread (i=15)" in tight:
    T15 = tight["15-line partial spread (i=15)"][0]
    tight["complement of 15-line ps (i=35)"] = (set(range(w.n)) - T15, 35)
out["tight_sets"] = {name: {"size": len(T), "i": i, "tight_index": w.tight_index(T),
                            "PASS_definition": w.tight_index(T) == i}
                     for name, (T, i) in tight.items()}

# ---- witnesses
d = json.load(open("../independent_ladder37/witnesses.json"))
m2 = set(d["witnesses"]["m2_run_csp"]["points"])
d4 = json.load(open("../independent_m4_construct/four_ovoids.json"))
ov = {k: set(v["points"]) for k, v in d4["ovoids"].items()}
# recover the four 2-ovoids P1..P4 of the partition
P = {}
P["P1"] = ov["P1+P2"] & ov["P1+P3"]
P["P2"] = ov["P1+P2"] & ov["P2+P3"]
P["P3"] = ov["P1+P3"] & ov["P2+P3"]
P["P4"] = set(range(w.n)) - (P["P1"] | P["P2"] | P["P3"])
out["partition"] = {k: {"size": len(v), "is_2ovoid": bool(np.all(w.trace(v) == 2))} for k, v in P.items()}
out["partition"]["disjoint_and_covers"] = (len(P["P1"] | P["P2"] | P["P3"] | P["P4"]) == 400 and
                                           sum(len(v) for v in P.values()) == 400)
out["partition"]["m2_run_csp_is_one_of_them"] = [k for k, v in P.items() if v == m2]

rows = []
for oname, O, m in [("2-ovoid m2_run_csp", m2, 2)] + [(f"4-ovoid {k}", v, 4) for k, v in ov.items()]:
    row = {"ovoid": oname, "m": m, "is_m_ovoid": bool(np.all(w.trace(O) == m)), "hits": {}}
    for tname, (T, i) in tight.items():
        inter = len(O & T)
        row["hits"][tname] = {"|O cap T|": inter, "expected m*i": m * i, "PASS": inter == m * i}
    rows.append(row)
out["claim3"] = rows
out["claim3_forced_for_m3"] = {f"i={i}": {"m*i": 3 * i} for i in (1, 5, 15, 30, 35)}
# also: every line trace is exactly m (Thm 4.3 with i=1, all 400 lines)
out["thm43_i1_all_lines"] = all(len(O & set(L)) == m
                                for oname, O, m in [("2", m2, 2)] + [(k, v, 4) for k, v in ov.items()]
                                for L in w.lines)
json.dump(out, open("part_f.json", "w"), indent=1, default=str)
print(json.dumps(out["ps_max"]))
print(json.dumps(out["tight_sets"], indent=1))
for r in rows:
    print("==", r["ovoid"], "m", r["m"], "movoid", r["is_m_ovoid"])
    for tname, h in r["hits"].items():
        print("   ", tname, h)
print(json.dumps(out["partition"], default=str))
print("i=1 all lines ok:", out["thm43_i1_all_lines"])
