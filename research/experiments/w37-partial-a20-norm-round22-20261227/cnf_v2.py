#!/usr/bin/env python3
"""Round22 partial-spread trade: PySAT/CaDiCaL CNF encoding with rigorous
flag normalization P0=line0, N contains line1 and optional extra N-lines.

Variables: P_l (1..400), N_l (401..800), c_p (801..1200).
Clauses:
  * AMO per point pencil per side (pairwise): lines selected on one side are
    pairwise skew.
  * c_p <-> (some P line through p) and c_p <-> (some N line through p).
  * exactly a P lines and exactly a N lines (PySAT CardEnc totalizer).
  * P_l + N_l <= 1 via AMO per pencil (since P_l,N_l share all 8 points,
    both selected would violate AMO through every p in l).
  * normalization unit clauses; crossing clauses for points of line0;
    extra-N fixes.
Any SAT model is decoded and independently verified with common.verify.
"""
from __future__ import annotations
import argparse, json, sys, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195, Glucose42, MapleChrono, Minisat22


def hexmask(ls):
    v = 0
    for l in ls:
        v |= 1 << l
    return f"{v:0100x}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=20)
    ap.add_argument("--seconds", type=float, default=420.0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--extra-n-lines", default="")
    ap.add_argument("--no-flag-fix", action="store_true")
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--encoding", default="totalizer")
    ap.add_argument("--save-cnf", action="store_true")
    args = ap.parse_args()
    a = args.a
    pts, lines, through, _ = common.get_geom()
    p0 = sorted(set(lines[0]) & set(lines[1]))[0]
    extra_n = [int(x) for x in args.extra_n_lines.split(",") if x.strip()]
    for r in extra_n:
        inter = set(lines[r]) & set(lines[0])
        assert len(inter) == 1 and r != 0 and r != 1

    def Pv(l): return 1 + l
    def Nv(l): return 401 + l
    def Cv(p): return 801 + p

    clauses = []
    units = []
    if not args.no_flag_fix:
        units += [Pv(0), -Nv(0), Nv(1), -Pv(1)]
        for l in through[p0]:
            if l != 0:
                units.append(-Pv(l))
            if l != 1:
                units.append(-Nv(l))
        # each point of line0 lies on exactly one N line (P side already P0)
        for p in lines[0]:
            clauses.append([Nv(l) for l in through[p]])
            # at least one P through p: satisfied by P0=1 for p in line0; add anyway
            clauses.append([Pv(l) for l in through[p]])
        for r in extra_n:
            pr = sorted(set(lines[r]) & set(lines[0]))[0]
            units += [Nv(r), -Pv(r)]
            for l in through[pr]:
                if l != r:
                    units.append(-Nv(l))
                if l != 0:
                    units.append(-Pv(l))
        # all lines through p0 or extra points handled above
    else:
        units += [Pv(0), -Nv(0)]

    # AMO per point pencil per side + channel clauses
    for p in range(400):
        ls = through[p]
        for i in range(len(ls)):
            for j in range(i + 1, len(ls)):
                clauses.append([-Pv(ls[i]), -Pv(ls[j])])
                clauses.append([-Nv(ls[i]), -Nv(ls[j])])
        for l in ls:
            clauses.append([-Pv(l), Cv(p)])
            clauses.append([-Nv(l), Cv(p)])
        # c_p -> some P and some N through p
        clauses.append([-Cv(p)] + [Pv(l) for l in ls])
        clauses.append([-Cv(p)] + [Nv(l) for l in ls])

    # P,N disjoint: no line belongs to both sides (P_l+N_l<=1)
    for l in range(400):
        clauses.append([-Pv(l), -Nv(l)])

    # cardinality exactly a for P and N
    top = 1200
    encmap = {"totalizer": EncType.totalizer, "seqcounter": EncType.seqcounter,
              "cardnetwrk": EncType.cardnetwrk, "sortnetwrk": EncType.sortnetwrk}
    enc = encmap[args.encoding]
    ccP = CardEnc.equals(lits=[Pv(l) for l in range(400)], bound=a, top_id=top, encoding=enc)
    top = max(top, ccP.nv)
    ccN = CardEnc.equals(lits=[Nv(l) for l in range(400)], bound=a, top_id=top, encoding=enc)
    top = max(top, ccN.nv)
    clauses += ccP.clauses + ccN.clauses
    clauses += [[u] for u in units]

    # deduplicate clauses lightly
    seen = set()
    ded = []
    for cl in clauses:
        t = tuple(cl)
        if t not in seen:
            seen.add(t)
            ded.append(cl)
    clauses = ded
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.save_cnf:
        with open(str(out) + ".cnf", "w") as f:
            f.write(f"p cnf {top} {len(clauses)}\n")
            for cl in clauses:
                f.write(" ".join(map(str, cl)) + " 0\n")
    rec = dict(model="partial_a20_round22_cnf_v2", a=a, partial=True, solver=args.solver,
               encoding=args.encoding, nvars=top, nclauses=len(clauses),
               seconds=args.seconds, extra_n_lines=extra_n,
               no_flag_fix=args.no_flag_fix, tag=args.tag,
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    t0 = time.time()
    if args.solver == "cadical195":
        sv = Cadical195(bootstrap_with=clauses)
    elif args.solver == "glucose42":
        sv = Glucose42(bootstrap_with=clauses)
    elif args.solver == "maplechrono":
        sv = MapleChrono(bootstrap_with=clauses)
    elif args.solver == "minisat22":
        sv = Minisat22(bootstrap_with=clauses)
    else:
        raise SystemExit("unknown solver")
    timer = threading.Timer(args.seconds, sv.interrupt)
    timer.start()
    try:
        res = sv.solve_limited(expect_interrupt=True)
    finally:
        timer.cancel()
    wall = time.time() - t0
    rec["wall"] = round(wall, 3)
    if res is True:
        model = sv.get_model()
        pos = {x for x in model if x > 0}
        A = [l for l in range(400) if Pv(l) in pos]
        R = [l for l in range(400) if Nv(l) in pos]
        c = [p for p in range(400) if Cv(p) in pos]
        ok = common.verify(A, R, lines, through)
        rec.update(status="SAT", A=A, R=R, hex_A=hexmask(A), hex_R=hexmask(R), c=c,
                   verify={k: v for k, v in ok.items() if k not in ("A", "R")})
        good = bool(ok["ok"] and ok["a"] == a and ok["partial_spread"]
                    and sorted(ok["incidence_hist"]) == ["0", "1"])
        if not args.no_flag_fix:
            good = good and (0 in A) and (0 not in R) and (1 in R) and (1 not in A)
            for r in extra_n:
                good = good and (r in R) and (r not in A)
        rec["certificate_valid"] = good
        rec["FOUND"] = bool(good and a < 24)
        if rec["FOUND"]:
            out.with_name(out.stem + "_FOUND.json").write_text(json.dumps(rec, indent=1) + "\n")
            (HERE / "output" / f"FOUND_partial_a{a}_{args.tag}.json").write_text(json.dumps(rec, indent=1) + "\n")
    elif res is False:
        rec["status"] = "UNSAT"
        rec["FOUND"] = False
    else:
        rec["status"] = "UNKNOWN"
        rec["FOUND"] = False
    try:
        rec["stats"] = sv.accum_stats()
    except Exception:
        pass
    sv.delete()
    out.write_text(json.dumps(rec, indent=1) + "\n")
    print("RESULT", json.dumps({k: rec.get(k) for k in
          ("model", "a", "solver", "encoding", "status", "wall", "nvars", "nclauses",
           "certificate_valid", "FOUND", "hex_A", "hex_R", "tag")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
