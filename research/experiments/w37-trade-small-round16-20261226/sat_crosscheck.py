#!/usr/bin/env python3
"""Independent PySAT/CNF re-encoding of the compact a=16 reduced problem.

Deliberately does NOT import compact_model.py.  Candidate geometry is rebuilt
independently from common.get_geom(); constraints are encoded directly as CNF:
  * exactly-one on each of the 14 r-point 7-sets of Pc candidates and each of
    the 14 a-point 7-sets of Nc candidates (pairwise AMO + ALO);
  * at each of 343 nonfixed points: explicit truth-table clauses for
    p1+p2 == n1+n2 (10 forbidden 4-bit assignments);
  * n2=1: explicit clauses forbidding p1=p2=1 and n1=n2=1 at every point;
  * n2=2,3: x_q <-> p1 AND p2, CardEnc.equals(sum x, n2-1), and pairwise AMO
    for x-variables lying on each Pc and each Nc line (matching condition).
No redundant total-cardinality constraints are posted.
"""
from __future__ import annotations
import argparse
import itertools
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom, verify  # noqa: E402
from pysat.card import CardEnc, EncType, IDPool  # noqa: E402
from pysat.solvers import Cadical153, Cadical195, Kissat404, Glucose4, MapleChrono, Lingeling  # noqa: E402

OUT = HERE / "output"
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
SOLVERS = dict(cadical153=Cadical153, cadical195=Cadical195, kissat404=Kissat404,
               glucose4=Glucose4, maplechrono=MapleChrono, lingeling=Lingeling)


def derive(rep):
    pts, lines, through, _ = get_geom()
    r1, r2 = rep
    lsets = [set(L) for L in lines]
    meet = {}
    for l in range(400):
        for m in range(l + 1, 400):
            s = lsets[l] & lsets[m]
            if s:
                assert len(s) == 1
                q = next(iter(s))
                meet[l, m] = meet[m, l] = q

    def q_meet(l, m):
        return meet.get((l, m))

    Pc, r_at = [], {}
    for l in range(400):
        if l in (0, 1):
            continue
        q1, q2 = q_meet(l, r1), q_meet(l, r2)
        meets_r = [q for q in (q1, q2) if q is not None and q != 0]
        if not meets_r:
            continue
        assert len(meets_r) == 1
        if q_meet(l, 0) is None and q_meet(l, 1) is None:
            r_at[l] = meets_r[0]
            Pc.append(l)
    Nc, a_at = [], {}
    for l in range(400):
        if l in (0, 1) or l in (r1, r2):
            continue
        q1, q2 = q_meet(l, 0), q_meet(l, 1)
        meets_a = [q for q in (q1, q2) if q is not None and q != 0]
        if not meets_a:
            continue
        assert len(meets_a) == 1
        if q_meet(l, r1) is None and q_meet(l, r2) is None:
            a_at[l] = meets_a[0]
            Nc.append(l)
    assert len(Pc) == 98 and len(Nc) == 98
    p_at = defaultdict(list)
    n_at = defaultdict(list)
    for i, l in enumerate(Pc):
        for q in lines[l]:
            p_at[q].append(i)
    for j, l in enumerate(Nc):
        for q in lines[l]:
            n_at[q].append(j)
    fixed = set()
    for l in (0, 1, r1, r2):
        fixed |= lsets[l]
    rpts = sorted(set(r_at.values()))
    apts = sorted(set(a_at.values()))
    assert len(rpts) == 14 and len(apts) == 14
    rg = {p: [] for p in rpts}
    for i, l in enumerate(Pc):
        rg[r_at[l]].append(i)
    ag = {p: [] for p in apts}
    for j, l in enumerate(Nc):
        ag[a_at[l]].append(j)
    assert all(len(v) == 7 for v in rg.values()) and all(len(v) == 7 for v in ag.values())
    for p in rpts:
        assert sorted(p_at[p]) == sorted(rg[p]) and len(n_at[p]) == 0
    for p in apts:
        assert sorted(n_at[p]) == sorted(ag[p]) and len(p_at[p]) == 0
    nonfixed = []
    for q in range(400):
        if q == 0:
            assert len(p_at[q]) == 0 and len(n_at[q]) == 0
            continue
        if q in rpts:
            assert sorted(p_at[q]) == sorted(rg[q]) and len(n_at[q]) == 0
            continue
        if q in apts:
            assert sorted(n_at[q]) == sorted(ag[q]) and len(p_at[q]) == 0
            continue
        assert q not in fixed
        if len(p_at[q]) == 0:
            assert len(n_at[q]) == 0
            continue
        assert len(p_at[q]) == 2 and len(n_at[q]) == 2
        nonfixed.append(q)
    assert len(nonfixed) == 343
    p_line_qs = [[i for i, q in enumerate(nonfixed) if q in lsets[l]] for l in Pc]
    n_line_qs = [[i for i, q in enumerate(nonfixed) if q in lsets[l]] for l in Nc]
    assert all(len(v) == 7 for v in p_line_qs) and all(len(v) == 7 for v in n_line_qs)
    return dict(rep=rep, r1=r1, r2=r2, Pc=Pc, Nc=Nc, rg=rg, ag=ag, p_at=dict(p_at),
                n_at=dict(n_at), nonfixed=nonfixed, p_line_qs=p_line_qs, n_line_qs=n_line_qs)


def encode(st, n2):
    cnf = []
    pid = {i: i + 1 for i in range(98)}
    nid = {j: 98 + j + 1 for j in range(98)}
    q_index = {q: i for i, q in enumerate(st["nonfixed"])}
    xid = {q: 197 + q_index[q] for q in st["nonfixed"]}

    def exactly_one(lits):
        cnf.append(list(lits))
        for a, b in itertools.combinations(lits, 2):
            cnf.append([-a, -b])

    for ls in st["rg"].values():
        exactly_one([pid[i] for i in ls])
    for ls in st["ag"].values():
        exactly_one([nid[j] for j in ls])
    for q in st["nonfixed"]:
        i1, i2 = st["p_at"][q]
        j1, j2 = st["n_at"][q]
        p1, p2, n1, n2v = pid[i1], pid[i2], nid[j1], nid[j2]
        for bits in itertools.product((0, 1), repeat=4):
            if bits[0] + bits[1] == bits[2] + bits[3]:
                continue
            # clause forbidding this exact 4-bit assignment
            clause = []
            for var, bit in zip((p1, p2, n1, n2v), bits):
                clause.append(-var if bit else var)
            cnf.append(clause)
        if n2 == 1:
            cnf.append([-p1, -p2])
            cnf.append([-n1, -n2v])
        else:
            x = xid[q]
            cnf += [[-x, p1], [-x, p2], [x, -p1, -p2]]
    if n2 >= 2:
        xs = [xid[q] for q in st["nonfixed"]]
        # matching caps (pairwise AMO on each candidate line's 7 points)
        for qs in st["p_line_qs"] + st["n_line_qs"]:
            for a, b in itertools.combinations(qs, 2):
                cnf.append([-xid[st["nonfixed"][a]], -xid[st["nonfixed"][b]]])
        vpool = IDPool(start_from=540)
        card = CardEnc.equals(lits=xs, bound=n2 - 1, vpool=vpool, encoding=EncType.seqcounter)
        cnf.extend(card.clauses)
        top = vpool.top
    else:
        top = 539
    return cnf, top, pid, nid, xid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n2", type=int, required=True)
    ap.add_argument("--rep", default="2,3")
    ap.add_argument("--solver", default="cadical153", choices=list(SOLVERS))
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--proof-dir", default=str(HERE / "proofs"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--serving", action="store_true")
    args = ap.parse_args()
    rep = tuple(int(x) for x in args.rep.split(","))
    pts, lines, through, _ = get_geom()
    st = derive(rep)
    t0 = time.time()
    cnf, top, pid, nid, xid = encode(st, args.n2)
    t_enc = time.time()
    cls = SOLVERS[args.solver]
    kwargs = dict(bootstrap_with=cnf, use_timer=True)
    if args.proof:
        assert args.solver == "cadical153"
        kwargs["with_proof"] = True
    with cls(**kwargs) as s:
        sat = s.solve()
        stats = s.accum_stats() if hasattr(s, "accum_stats") else {}
        if sat:
            model = set(l for l in s.get_model() if l > 0)
            Psel = [st["Pc"][i] for i in range(98) if pid[i] in model]
            Nsel = [st["Nc"][j] for j in range(98) if nid[j] in model]
            A = [0, 1] + Psel
            R = list(rep) + Nsel
        proof_text = None
        if args.proof and not sat:
            proof_text = s.get_proof()
            if isinstance(proof_text, (list, tuple)):
                proof_text = "\n".join(str(x) for x in proof_text)
            elif isinstance(proof_text, (bytes, bytearray)):
                proof_text = bytes(proof_text).decode("utf-8", "replace")
            elif proof_text is None:
                proof_text = ""
            assert isinstance(proof_text, str)
    wall = time.time() - t0
    rec = dict(model="independent_cnf_v1", a=16, n2=args.n2, rep=list(rep), solver=args.solver,
               status="SAT" if sat else "UNSAT", wall_s=round(wall, 3),
               encode_s=round(t_enc - t0, 3), solve_s=round(time.time() - t_enc, 3),
               cnf_vars=top, cnf_clauses=len(cnf), solver_stats=stats,
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    if sat:
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec["FOUND"] = bool(v["ok"] and v["a"] == 16 and v["n2"] == args.n2)
        assert rec["FOUND"]
    if args.proof:
        Path(args.proof_dir).mkdir(parents=True, exist_ok=True)
        pf = Path(args.proof_dir) / f"a16_n{args.n2}_rep{rep[0]}{rep[1]}_{args.solver}.drat"
        pf.write_text(proof_text if proof_text is not None else "")
        rec["proof_path"] = str(pf)
        rec["proof_bytes"] = pf.stat().st_size
        rec["proof_lines"] = len(proof_text.splitlines()) if proof_text else 0
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "verification"}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
