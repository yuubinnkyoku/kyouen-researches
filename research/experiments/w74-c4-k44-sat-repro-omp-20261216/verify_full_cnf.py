"""W74: full-CNF verification of a candidate-B witness, unit clause included.

Rebuilds the class CNF from the W64 encoder (base CNF sha256 asserted) and the
unit clause B_d = v(d,"B").  The witness point set fixes the semantic variables
(B/N/L/H per pair, and a_t = s_t AND NOT B_t).  The cardinality-encoder
auxiliaries are not semantic, so they are left to a solver: we solve

    CNF + [B_d] + [x 0 for every fixed semantic literal]

and require SAT.  SAT means an auxiliary assignment exists that satisfies every
clause, i.e. the point set satisfies the whole CNF; UNSAT would refute it.

Also reports invariants (size, 0, complete/empty pairs) and forbidden
quadruples against the edges list.

Exit 0 only when all of: size == 1102, 0 present, exactly one complete pair and
it is {d, p-d}, residual solve SAT, forbidden quadruples == 0.

Usage:
  .venv/bin/python verify_full_cnf.py <k> <witness_points.txt>
"""
from __future__ import annotations
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"
EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"


def main() -> int:
    k = int(sys.argv[1])
    chosen = {int(t) for t in Path(sys.argv[2]).read_text().split()}

    assert hashlib.sha256(W.EDGES.read_bytes()).hexdigest() == EDGES_SHA
    edges = W.load_edges()
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    assert hashlib.sha256(W.dimacs(clauses, nv)).hexdigest() == CNF_SHA

    d = W.H - k
    b = W.v(d, "B")
    cs = frozenset(chosen)
    both = [i for i in range(1, W.H + 1) if i in cs and (W.P - i) in cs]
    neither = [i for i in range(1, W.H + 1) if i not in cs and (W.P - i) not in cs]
    hits = sum(1 for q in edges if set(q) <= cs)

    # semantic literals induced by the point set
    fixed = [b]
    for i in range(1, W.H + 1):
        bo = i in cs and (W.P - i) in cs
        no = i not in cs and (W.P - i) not in cs
        lo = i in cs and not bo
        hi = (W.P - i) in cs and not bo
        for kind, t in (("B", bo), ("N", no), ("L", lo), ("H", hi)):
            fixed.append(W.v(i, kind) if t else -W.v(i, kind))
    # a_t = s_t OR B_pair.  The encoder emits a->s, b->a, s->a, a->(s OR b),
    # i.e. a_t is true exactly when the point t (either side) is selected.
    aux = nv - (W.P - 1)
    pos = {x for x in fixed if x > 0}
    for t in range(1, W.P):
        pair = t if t <= W.H else W.P - t
        sv = W.v(pair, "L" if t <= W.H else "H")
        at = (sv in pos) or (W.v(pair, "B") in pos)
        fixed.append((aux + t) if at else -(aux + t))
    fixed = sorted(set(fixed))

    from pysat.solvers import Cadical195
    s = Cadical195(bootstrap_with=clauses + [[lit] for lit in fixed],
                   with_proof=False)
    res = s.solve()
    s.delete()

    ok = (len(chosen) == 1102 and 0 in chosen and both == [d]
          and len(neither) == 3 and res and hits == 0)
    print(f"k={k} d={d} witness_size={len(chosen)} contains_0={int(0 in chosen)} "
          f"complete_pairs={both} empty_pairs={neither} "
          f"residual_cnf_sat={int(bool(res))} forbidden_quadruples={hits} ok={int(ok)}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
