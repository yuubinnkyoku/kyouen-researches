"""W74: independent verification of a candidate-B witness against the unit query.

Checks, without trusting the solver's aux assignment:
  1. point set size 1102, contains 0, exactly 1 complete pair, exactly 3 empty pairs
  2. the single complete pair is {d, p-d}  (i.e. B_d holds)
  3. no forbidden quadruple (edges list) is contained in the set
  4. every CNF clause whose variables are all defined by the point set holds
     (a_t = s_t or B_t; cardinality clauses are covered by the pair counts)
Exit 0 only if all pass.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "w64-c4-encoding-independence-omp-20261213"))
import w64_c4_p2207 as W

P, H = W.P, W.H

def check(k, points_path):
    d = H - k
    pts = {int(x) for x in Path(points_path).read_text().split()}
    edges = W.load_edges()
    clauses, nv, kept = W.build(P, edges, *W.CLASS)
    both = [i for i in range(1, H + 1) if i in pts and P - i in pts]
    none = [i for i in range(1, H + 1) if i not in pts and P - i not in pts]
    hits = sum(1 for q in edges if set(q) <= pts)
    # value assignment for B/N/L/H and a_t
    val = {}
    for i in range(1, H + 1):
        bo = i in pts and P - i in pts
        no = i not in pts and P - i not in pts
        for kind, t in (("B", bo), ("N", no),
                        ("L", i in pts and not bo),
                        ("H", (P - i) in pts and not bo)):
            val[W.v(i, kind)] = t
    aux = nv - (P - 1)
    for t in range(1, P):
        pair = t if t <= H else P - t
        s = W.v(pair, "L" if t <= H else "H")
        val[aux + t] = val[s] or val[W.v(pair, "B")]
    bad = [cl for cl in clauses
           if all(abs(l) in val for l in cl)
           and not any(val[abs(l)] == (l > 0) for l in cl)]
    ok = (len(pts) == 1102 and 0 in pts and len(both) == 1 and len(none) == 3
          and both[0] == d and hits == 0 and not bad)
    print(f"k={k} d={d} size={len(pts)} contains_0={int(0 in pts)} "
          f"complete_pairs={both} empty_pairs={none} "
          f"forbidden={hits} clauses_unsatisfied={len(bad)} B_d={both == [d]} "
          f"PASS={ok}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(check(int(sys.argv[1]), sys.argv[2]))
