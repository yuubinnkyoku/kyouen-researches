"""SAT search for W(3,7) line-side m=4 covers (fixed wplane indexing).

Exactly 4 of the 8 lines through every one of the 400 points, plus y_0=1
(lossless: PSp(4,7) is transitive on the 400 isotropic lines).

Encodings:
  direct     : per point the C(8,5)=56 negative 5-clauses + 56 positive 5-clauses
  totalizer  : pysat CardEnc.equals (totalizer), 400 independent small totalizers
  seqcounter : pysat CardEnc.equals (sequential counter)
  mtotalizer / kmtotalizer / cardnetwrk : other pysat cardinality encodings

Diversification: --shuffle-index randomly permutes the 400 line variables and
randomises clause order, --seed is passed to CaDiCaL, --random-phase gives a
random initial phase to every line variable.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import sys
import time

import common as C
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from pysat.solvers import Solver

ENCODINGS = {
    "direct": None,
    "totalizer": EncType.totalizer,
    "seqcounter": EncType.seqcounter,
    "mtotalizer": EncType.mtotalizer,
    "kmtotalizer": EncType.kmtotalizer,
    "cardnetwrk": EncType.cardnetwrk,
}


def build_cnf(G, encoding, rng, shuffle_index=False, perm=None):
    """Return (clauses internal 1..nvars, perm original->internal, nvars)."""
    if perm is None:
        perm = list(range(400))
        if shuffle_index:
            rng.shuffle(perm)
    inv = [0] * 400
    for L, pL in enumerate(perm):
        inv[pL] = L
    clauses = []
    lf = G["lines_through"]
    nv = 400
    top = 400
    if encoding == "direct":
        for p in range(400):
            ls = [perm[L] + 1 for L in lf[p]]
            for sub in itertools.combinations(ls, 5):
                clauses.append([-x for x in sub])
                clauses.append(list(sub))
    else:
        enc = ENCODINGS[encoding]
        for p in range(400):
            lits = sorted(perm[L] + 1 for L in lf[p])
            cnf = CardEnc.equals(lits=lits, bound=4, top_id=top, encoding=enc)
            clauses.extend(cnf.clauses)
            top = cnf.nv
        nv = top
    # y_0 = 1
    clauses.append([perm[0] + 1])
    if rng is not None:
        rng.shuffle(clauses)
    return clauses, perm, inv, nv


def block_cover(clauses, perm, lines, nlines=400):
    s = set(lines)
    clauses.append([-(perm[L] + 1) if L in s else (perm[L] + 1) for L in range(nlines)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--encoding", default="direct", choices=list(ENCODINGS))
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--shuffle-index", action="store_true")
    ap.add_argument("--random-phase", action="store_true")
    ap.add_argument("--block-singer", action="store_true")
    ap.add_argument("--fix", default=None, help="comma list of line indices forced to 1 (original indexing)")
    ap.add_argument("--exclude", default=None, help="comma list of line indices forced to 0")
    ap.add_argument("--phase-density", type=float, default=0.5, help="prob a random phase sets a line true")
    ap.add_argument("--save-cnf", action="store_true")
    ap.add_argument("--stats-every", type=float, default=0.0)
    args = ap.parse_args()

    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    known_keys = {tuple(c["lines"]): c["id"] for c in S["covers"]}
    rng = random.Random(args.seed * 1000003 + 17)
    clauses, perm, inv, nv = build_cnf(G, args.encoding, rng, args.shuffle_index)
    if args.block_singer:
        for cov in S["covers"]:
            block_cover(clauses, perm, cov["lines"])
    for L in (int(x) for x in args.fix.split(",") if x.strip()) if args.fix else []:
        clauses.append([perm[L] + 1])
    for L in (int(x) for x in args.exclude.split(",") if x.strip()) if args.exclude else []:
        clauses.append([-(perm[L] + 1)])
    print(f"[{args.tag}] built: solver={args.solver} encoding={args.encoding} vars={nv} clauses(incl blocks)={len(clauses)} build={time.time()-t0:.2f}s", flush=True)
    if args.save_cnf:
        C.OUT.mkdir(exist_ok=True)
        CNF(from_clauses=clauses).to_file(str(C.OUT / f"cnf_{args.tag}.cnf"))
    solver = Solver(name=args.solver, bootstrap_with=clauses)
    if args.solver == "cadical195":
        try:
            solver.configure({"seed": args.seed})
        except Exception as e:
            print("configure seed failed", e, flush=True)
    if args.random_phase:
        phases = []
        for L in range(400):
            truth = rng.random() < args.phase_density
            phases.append((perm[L] + 1) if truth else -(perm[L] + 1))
        rng.shuffle(phases)
        solver.set_phases(phases)
    ts = time.time()
    result = solver.solve_limited(expect_interrupt=False)
    dur = time.time() - ts
    stats = solver.accum_stats()
    print(f"[{args.tag}] result={result} solve_s={dur:.3f} total_s={time.time()-t0:.3f} stats={stats}", flush=True)
    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "tag": args.tag,
        "engine": args.solver,
        "encoding": args.encoding,
        "params": vars(args),
        "nvars": nv,
        "num_clauses": len(clauses),
        "build_s": round(ts - t0, 3),
        "solve_s": round(dur, 3),
        "result": result,
        "stats": stats,
        "solutions": [],
    }
    if result:
        model = solver.get_model()
        val = {lit: lit > 0 for lit in model}
        lines = sorted(L for L in range(400) if val.get(perm[L] + 1, False))
        ok, info = C.verify_lines_load(G, lines, 4, 200)
        h = C.cover_hash(lines)
        ov = {k: len(set(lines) & set(known[k])) for k in known}
        rec = {"hash": h, "lines": lines, "ok": ok, "load_hist": info["load_hist"], "known_match": known_hashes.get(h),
               "known_key_match": known_keys.get(tuple(lines)), "overlap_known2": ov}
        out["solutions"].append(rec)
        print(f"[{args.tag}] SAT model: {rec['ok']} hash={h} known={rec['known_match'] or rec['known_key_match']} ov={ov}", flush=True)
    solver.delete()
    out["wall_s"] = round(time.time() - t0, 3)
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"sat_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
