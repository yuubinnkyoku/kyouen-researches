#!/usr/bin/env python3
"""Independent PySAT CNF encoding of the normalized direct a=17 trade problem.

Deliberately independent of pattern_model.py / structure17.py and of the lead's
CP-SAT script.  Only the definition of a normalized trade is encoded:
  * P_l,N_l for the 392 lines not through p0; P0=P1=1, Nr1=Nr2=1 fixed;
  * P_l+N_l<=1, sum P = sum N = 15 (plus 2 fixed lines each => 17);
  * at every point p, threshold variables T1,T2 for k_p >= 1 and k_p >= 2 on
    each side, equated between A and N, with k_p <= 2 enforced;
  * T2(p) is the double-point indicator; sum_{p != p0} T2(p) = n2-1.
Threshold encodings are direct CNF:
  c=1: at-most-one vars + T2 <-> OR(vars);
  c=0: T1 <-> OR(vars); T2 <-> OR_{i<j}(v_i & v_j) via pair auxiliaries;
       at-most-two via all triple clauses;
  c=2: constants (only p0, which has no candidate variables).
Cardinalities use PySAT CardEnc.seqcounter.
"""
from __future__ import annotations
import argparse, itertools, json, sys, time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom, verify
from pysat.card import CardEnc, EncType, IDPool
from pysat.solvers import Cadical153, Cadical195, Glucose4, MapleChrono

REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
SOLVERS = dict(cadical153=Cadical153, cadical195=Cadical195, glucose4=Glucose4, maplechrono=MapleChrono)


class IDS:
    def __init__(self, start=1):
        self.n = start

    def new(self):
        i = self.n
        self.n += 1
        return i


def encode(rep, n2):
    pts, lines, through, _ = get_geom()
    p0 = 0
    r1, r2 = rep
    assert p0 in lines[0] and p0 in lines[1]
    assert p0 in lines[r1] and p0 in lines[r2]
    assert {0, 1, r1, r2} <= set(through[p0])
    through0 = set(through[p0])
    # all lines not through p0 are candidates on both sides
    Lcand = [l for l in range(400) if l not in through0]
    assert len(Lcand) == 392
    # map line -> datum (index of line)
    ids = IDS(1)
    Pid = {l: ids.new() for l in Lcand}
    Nid = {l: ids.new() for l in Lcand}
    cnf = []
    for l in Lcand:
        cnf.append([-Pid[l], -Nid[l]])
    fixedA = defaultdict(int)
    fixedR = defaultdict(int)
    for l in (0, 1):
        for q in lines[l]:
            fixedA[q] += 1
    for m in (r1, r2):
        for q in lines[m]:
            fixedR[q] += 1
    PA = defaultdict(list)
    NA = defaultdict(list)
    for l in Lcand:
        for q in lines[l]:
            PA[q].append(Pid[l])
            NA[q].append(Nid[l])

    def threshold(c, vs):
        """Return (T1,T2) each BoolVar/int for c+sum(vs), enforcing <=2."""
        a = len(vs)
        if c == 2:
            assert a == 0
            return 1, 1
        if c == 1:
            # sum vs <=1
            for x, y in itertools.combinations(vs, 2):
                cnf.append([-x, -y])
            t1 = 1
            if a == 0:
                t2 = 0
            else:
                t2 = ids.new()
                for v in vs:
                    cnf.append([-v, t2])
                cnf.append([-t2] + list(vs))
            return t1, t2
        assert c == 0
        # at most two
        for x, y, z in itertools.combinations(vs, 3):
            cnf.append([-x, -y, -z])
        t1 = ids.new()
        for v in vs:
            cnf.append([-v, t1])
        cnf.append([-t1] + list(vs))
        if a < 2:
            t2 = 0
        else:
            t2 = ids.new()
            qs = []
            for x, y in itertools.combinations(vs, 2):
                q = ids.new()
                qs.append(q)
                cnf.append([-q, x])
                cnf.append([-q, y])
                cnf.append([q, -x, -y])
                cnf.append([-q, t2])
            cnf.append([-t2] + qs)
        return t1, t2

    zlist = []
    for q in range(400):
        t1a, t2a = threshold(fixedA[q], PA[q])
        t1r, t2r = threshold(fixedR[q], NA[q])
        for u, v in ((t1a, t1r), (t2a, t2r)):
            if u in (0, 1) and v in (0, 1):
                assert u == v, (q, u, v)
            elif u in (0, 1):
                cnf.append([v] if u == 1 else [-v])
            elif v in (0, 1):
                cnf.append([u] if v == 1 else [-u])
            else:
                cnf.append([-u, v])
                cnf.append([u, -v])
        if q == p0:
            assert t2a == 1 and t2r == 1
        else:
            assert t2a not in (0, 1)
            zlist.append(t2a)
    assert len(zlist) == 399
    Pvars = [Pid[l] for l in Lcand]
    Nvars = [Nid[l] for l in Lcand]
    pool = IDPool(start_from=ids.n)
    for lits, bound in ((Pvars, 15), (Nvars, 15), (zlist, n2 - 1)):
        card = CardEnc.equals(lits=lits, bound=bound, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(card.clauses)
    top = pool.top
    return cnf, top, Pid, Nid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n2", type=int, required=True, choices=[1, 2, 3, 4, 5])
    ap.add_argument("--rep", required=True)
    ap.add_argument("--solver", default="cadical153", choices=list(SOLVERS))
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rep = tuple(int(x) for x in args.rep.split(","))
    assert rep in REPS
    t0 = time.time()
    cnf, top, Pid, Nid = encode(rep, args.n2)
    t_enc = time.time()
    cls = SOLVERS[args.solver]
    t_s = time.time()
    with cls(bootstrap_with=cnf, use_timer=True) as s:
        sat = s.solve()
        stats = s.accum_stats() if hasattr(s, "accum_stats") else {}
        model = set(l for l in s.get_model() if l > 0) if sat else None
    rec = dict(model="direct_normalized_cnf_v1", a=17, n2=args.n2, rep=list(rep),
               solver=args.solver, status="SAT" if sat else "UNSAT",
               encode_s=round(t_enc - t0, 3), solve_s=round(time.time() - t_s, 3),
               wall_s=round(time.time() - t0, 3), cnf_vars=top, cnf_clauses=len(cnf),
               solver_stats=stats, timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if sat:
        pts, lines, through, _ = get_geom()
        A = [0, 1] + [l for l in range(400) if l in Pid and Pid[l] in model]
        R = list(rep) + [l for l in range(400) if l in Nid and Nid[l] in model]
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec["FOUND"] = bool(v["ok"] and v["a"] == 17 and v["n2"] == args.n2)
        assert rec["FOUND"], "SAT model failed independent verification"
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: val for k, val in rec.items() if k != "verification"}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
