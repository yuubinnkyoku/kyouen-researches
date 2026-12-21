"""W74 independent check: parse a DIMACS CNF (class CNF + unit B_d) and a
point-set witness, derive the B/N/L/H and a_t literals directly from the
point set, verify the unit clause and every clause, and solve the residual
(auxiliary cardinality) clauses.  Does not import the encoder."""
import sys, hashlib
from pathlib import Path

P, H = 2207, 1103
AUX_BASE = 14320 - (P - 1)  # 12114, matches nv in DIMACS

def v(pair, kind):
    return 4 * pair - 4 + {"B": 1, "N": 2, "L": 3, "H": 4}[kind]

def parse_cnf(path):
    nv = nc = None
    clauses = []
    cur = []
    for line in Path(path).read_text().splitlines():
        if line.startswith("p "):
            _, _, a, b = line.split()
            nv, nc = int(a), int(b)
        elif line.startswith("c") or not line.strip():
            continue
        else:
            for t in line.split():
                x = int(t)
                if x == 0:
                    clauses.append(cur); cur = []
                else:
                    cur.append(x)
    assert nv is not None and len(clauses) == nc, (nv, nc, len(clauses))
    return nv, clauses

def main():
    k = int(sys.argv[1]); cnf_path = sys.argv[2]; pts_path = sys.argv[3]
    d = H - k
    pts = {int(x) for x in Path(pts_path).read_text().split()}
    nv, clauses = parse_cnf(cnf_path)
    assert nv == 14320
    # semantic variable assignment from point set
    val = {}
    for i in range(1, H + 1):
        lo, hi = i in pts, (P - i) in pts
        bo, no = lo and hi, (not lo) and (not hi)
        val[v(i, "B")] = bo; val[v(i, "N")] = no
        val[v(i, "L")] = lo and not bo; val[v(i, "H")] = hi and not bo
    for t in range(1, P):
        pair = t if t <= H else P - t
        s = val[v(pair, "L" if t <= H else "H")]
        val[AUX_BASE + t] = s or val[v(pair, "B")]
    # unit clause check on B_d = v(d,"B")
    bd = v(d, "B")
    unit_ok = any(c == [bd] for c in clauses)
    bd_val = val[bd]
    # classify clauses
    bad = 0; residual = []
    for c in clauses:
        sats = False; unknown = False
        for l in c:
            if abs(l) in val:
                if val[abs(l)] == (l > 0):
                    sats = True; break
            else:
                unknown = True
        if sats:
            continue
        if not unknown:
            bad += 1
        else:
            residual.append(c)
    # solve residual with pysat (aux vars only)
    from pysat.solvers import Cadical195
    s = Cadical195(bootstrap_with=residual)
    res = s.solve(); s.delete()
    # mod-2 checks against point set
    both = [i for i in range(1, H + 1) if i in pts and P - i in pts]
    none = [i for i in range(1, H + 1) if i not in pts and P - i not in pts]
    # forbidden quadruples from edges file
    edges = Path("../w64-c4-encoding-independence-omp-20261213/edges_2207.txt").read_text().splitlines()
    hits = 0
    for line in edges:
        q = [int(x) for x in line.split()]
        if all(x in pts for x in q):
            hits += 1
    ok = (len(pts) == 1102 and 0 in pts and both == [d] and len(none) == 3
          and unit_ok and bd_val and bad == 0 and res and hits == 0)
    print(f"k={k} d={d} size={len(pts)} 0_in={int(0 in pts)} complete={both} "
          f"empty={none} unit_B_d_clause={int(unit_ok)} B_d_semantic={int(bd_val)} "
          f"clauses_total={len(clauses)} semantic_bad={bad} residual={len(residual)} "
          f"residual_sat={int(bool(res))} forbidden_in_edges={hits} OK={int(ok)}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
