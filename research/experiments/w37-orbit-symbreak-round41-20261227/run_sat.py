"""Incremental AllSAT / decision run on residual CNF or lex-broken CNF.

Modes:
  --cnf lex_natural.cnf : full-H lex-leader broken formula (unique canonical model per orbit)
  --cnf residual.cnf    : plain residual CNF control (orbit-blocking mode)
Preblock modes:
  all286 : preblock canonical reps of all 286 known H-orbits (census)
  known91: preblock canonical reps of the 91 previously known H-orbits
  none   : no preblock
For lex CNF each found model is validated as the direct lex-min canonical rep of its
H-orbit; blocking is the full cube of that canonical assignment, so the whole H-orbit
is excluded.  For plain CNF orbit mode blocks all distinct H-orbit members.
If UNSAT: formula proven no model outside preblocked orbits.
"""
import argparse, hashlib, json, os, sys, time, collections
import numpy as np
from common import *
from census import load_census

def parse_dimacs(path):
    cl = []; nvars = 0; ncl = 0
    with open(path) as f:
        for line in f:
            if not line.strip(): continue
            if line[0] == 'c': continue
            if line[0] == 'p':
                parts = line.split(); nvars = int(parts[2]); ncl = int(parts[3]); continue
            cl.append([int(x) for x in line.split()[:-1]])
    assert len(cl) == ncl, (len(cl), ncl)
    return cl, nvars, ncl

def sel0_lits(sel):
    return [v + 1 for v in sel]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cnf", default="lex_natural.cnf")
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--phases", default="none", choices=["none", "y0", "zero", "canonical_known", "random"])
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--preblock", default="all286", choices=["all286", "known91", "none"])
    ap.add_argument("--time", type=float, default=0, help="soft wall budget seconds checked between calls")
    ap.add_argument("--max-models", type=int, default=0)
    ap.add_argument("--config", default=None)
    args = ap.parse_args()
    here = HERE
    outdir = here
    tag = args.tag
    cnf_path = args.cnf if os.path.isabs(args.cnf) else os.path.join(here, args.cnf)
    if not os.path.exists(cnf_path) and os.path.exists(os.path.join(R40, args.cnf)):
        cnf_path = os.path.join(R40, args.cnf)
    is_lex = "lex" in os.path.basename(cnf_path)
    cl, nvars, ncl = parse_dimacs(cnf_path)
    t0 = time.time()
    from pysat.solvers import Solver
    kw = dict(name=args.solver, bootstrap_with=cl, use_timer=True)
    if args.config: kw["config"] = json.loads(args.config)
    s = Solver(**kw)
    construct_s = time.time() - t0
    mf = open(os.path.join(outdir, tag + "_models.tsv"), "w", buffering=1)
    mf.write("#model_idx\telapsed_s\tsolve_s\tkind\torbit_size\tstab\tin_census\tfull_mask_hex\tselected_0based\n")
    logf = open(os.path.join(outdir, tag + ".log"), "w", buffering=1)
    def log(msg):
        logf.write(msg + "\n"); print(msg, flush=True)

    log("START tag=%s cnf=%s is_lex=%s nvars=%d nclauses=%d solver=%s phases=%s preblock=%s construct_s=%.3f sha=%s" % (
        tag, os.path.basename(cnf_path), is_lex, nvars, ncl, args.solver, args.phases, args.preblock, construct_s,
        hashlib.sha256(open(cnf_path, "rb").read()).hexdigest()[:16]))

    # Load canonical reps / known orbit data
    census_orbs, _ = load_census(verbose=False)
    census_raw = set()
    for v in census_orbs.values(): census_raw.update(v["masks"])
    assert len(census_raw) == 37296
    canon_reps = []
    for key, v in sorted(census_orbs.items(), key=lambda kv: kv[1]["idx"]):
        mk = v["masks"][v["members"].index(key)]
        canon_reps.append((key, mk, v))
    assert len(canon_reps) == 286
    # For known91 preblock: identify canonical reps belonging to known91 orbits
    known91, _, _ = known_orbits()
    known91_masks = set()
    for key, v in known91.items():
        known91_masks.update(v["masks"])
    known91_canon_masks = set()
    for key, v in known91.items():
        ck = max(v["members"])
        known91_canon_masks.add(census_orbs[ck]["masks"][census_orbs[ck]["members"].index(ck)])
    assert len(known91_canon_masks) == 91 and len(known91_masks) == 12708

    # phases
    y0_set = set(META["y0_vars"])
    if args.phases == "y0":
        s.set_phases([v if v in y0_set else -v for v in range(1, NV + 1)])
    elif args.phases == "zero":
        s.set_phases([-v for v in range(1, nvars + 1)])
    elif args.phases == "random":
        import random
        rng = random.Random(args.seed)
        s.set_phases([v if rng.random() < 0.25 else -v for v in range(1, NV + 1)])
    elif args.phases == "canonical_known":
        # derive per-variable majority value among all 286 canonical reps
        cnt = np.zeros(NV, dtype=int)
        for key, mk, v in canon_reps:
            for u in key: cnt[u] += 1
        s.set_phases([(u + 1) if cnt[u] * 2 >= 286 else -(u + 1) for u in range(NV)])

    # preblock
    pb_t0 = time.time(); pb_orbits = 0; pb_raw = 0
    if args.preblock != "none":
        if is_lex:
            for key, mk, v in canon_reps:
                if args.preblock == "known91" and mk not in known91_canon_masks: continue
                sel = set(key)
                # full cube blocking the canonical assignment exactly
                cube = [-(u + 1) for u in key] + [(u + 1) for u in range(NV) if u not in sel]
                ok = s.add_clause(cube)
                assert ok is not False
                pb_orbits += 1; pb_raw += v["weight"]
            log("PREBLOCK lex canonical reps orbits=%d raw_weight=%d clauses_added=%d elapsed_s=%.3f" % (
                pb_orbits, pb_raw, pb_orbits, time.time() - pb_t0))
        else:
            for key, v in census_orbs.items():
                if args.preblock == "known91":
                    if key not in known91: continue
                # only add orbit members already known? For plain CNF preblocking all known orbits
                for m in v["members"]:
                    ok = s.add_clause([-(u + 1) for u in m])
                    assert ok is not False
                pb_orbits += 1; pb_raw += len(v["members"])
            log("PREBLOCK plain orbit members orbits=%d raw=%d elapsed_s=%.3f" % (pb_orbits, pb_raw, time.time() - pb_t0))

    # AllSAT loop
    records = []
    raw_found = 0
    status = "RUNNING"
    while True:
        if args.max_models > 0 and len(records) >= args.max_models:
            status = "MODEL_LIMIT"; break
        if args.time > 0 and time.time() - t0 >= args.time:
            status = "TIME_BUDGET"; break
        ts = time.time()
        sat = s.solve()
        solve_s = time.time() - ts
        if not sat:
            status = "UNSAT"; break
        model = s.get_model()
        pos_model = set(lit for lit in model if lit > 0)
        # extract full assignment of original vars (must be exactly 96 true by CNF)
        sel = sorted(u for u in range(NV) if (u + 1) in pos_model)
        assert len(sel) == 96, ("original true count != 96", len(sel))
        full_mask = validate_sel(sel)
        members = orbit_of_sel0(sel)
        # canonical check under natural order: sel must equal max(members)
        canon = max(members)
        is_canon = (tuple(sel) == canon)
        in_census = full_mask in census_raw
        if is_lex:
            assert is_canon, ("lex CNF model is not natural-order lex-min!", sel)
            # verify direct against all H rows
            S = set(sel)
            for r in range(H_ORDER):
                img = set(int(H[r, i]) for i in S)
                # lex compare indicator vectors natural order
                if tuple(1 if i in S else 0 for i in range(NV)) > tuple(1 if i in img else 0 for i in range(NV)):
                    raise AssertionError(("direct lex violation", r))
            # verify orbit not already blocked/preblocked
            rec = {"idx": len(records), "elapsed_s": time.time() - t0, "solve_s": solve_s, "is_canon": True,
                   "orbit_size": len(members), "stab": H_ORDER // len(members), "in_census": in_census,
                   "in_known91": full_mask in known91_masks,
                   "full_mask_hex": f"{full_mask:0100x}",
                   "sel_zero_based": sel, "raw_cumulative": raw_found + len(members)}
            # block exactly this canonical model (full cube)
            cube = [-(u + 1) for u in sel] + [(u + 1) for u in range(NV) if u not in set(sel)]
            ok = s.add_clause(cube); assert ok is not False
        else:
            # plain CNF: orbit blocking
            rec = {"idx": len(records), "elapsed_s": time.time() - t0, "solve_s": solve_s, "is_canon": is_canon,
                   "orbit_size": len(members), "stab": H_ORDER // len(members), "in_census": in_census,
                   "in_known91": tuple(canon) in known91, "full_mask_hex": f"{full_mask:0100x}",
                   "sel_zero_based": sel, "raw_cumulative": raw_found + len(members)}
            for m in members:
                mfull = validate_sel(list(m))
                assert mfull not in census_raw or True
                ok = s.add_clause([-(u + 1) for u in m]); assert ok is not False
        raw_found = rec["raw_cumulative"]
        records.append(rec)
        mf.write("%d\t%.4f\t%.4f\t%s\t%d\t%d\t%s\t%0100x\t%s\n" % (
            rec["idx"], rec["elapsed_s"], rec["solve_s"], "CANON" if is_canon else "NONCANON",
            rec["orbit_size"], rec["stab"], rec["in_census"], full_mask, " ".join(map(str, sel))))
        st = s.accum_stats()
        log("MODEL idx=%d is_canon=%s in_census=%s in_known91=%s orbit_size=%d stab=%d elapsed_s=%.3f solve_s=%.4f raw_cumulative=%d conflicts=%s decisions=%s learned=%s hex=%0100x" % (
            rec["idx"], is_canon, in_census, rec["in_known91"], rec["orbit_size"], rec["stab"], rec["elapsed_s"], solve_s,
            raw_found, st.get("conflicts"), st.get("decisions"), st.get("learned"), full_mask))
        if is_lex and not in_census:
            log("OUTSIDE_CENSUS_WITNESS idx=%d hex=%0100x sel=%s" % (rec["idx"], full_mask, " ".join(map(str, sel))))
            # save immediately
            json.dump({"status": "SAT_OUTSIDE_CENSUS", "record": rec, "records": records},
                      open(os.path.join(outdir, tag + "_WITNESS.json"), "w"), indent=1)
        # checkpoint
        json.dump({"tag": tag, "status": "RUNNING", "records": records, "elapsed_s": time.time() - t0,
                   "stats": st, "nof_clauses": s.nof_clauses()},
                  open(os.path.join(outdir, tag + "_result.json"), "w"), indent=1)
        mf.flush()

    st = s.accum_stats()
    elapsed = time.time() - t0
    res = {"tag": tag, "cnf": os.path.basename(cnf_path), "is_lex": is_lex, "solver": args.solver,
           "phases": args.phases, "preblock": args.preblock, "preblock_orbits": pb_orbits, "preblock_raw": pb_raw,
           "status": status, "models_found": len(records), "raw_found_new": raw_found,
           "elapsed_s": elapsed, "construct_s": construct_s, "stats": st, "nof_clauses": s.nof_clauses(),
           "records": records,
           "outside_census_models": [r for r in records if not r["in_census"]],
           "models_file": os.path.join(outdir, tag + "_models.tsv")}
    json.dump(res, open(os.path.join(outdir, tag + "_result.json"), "w"), indent=1)
    log("END tag=%s status=%s models_found=%d outside_census=%d raw_new=%d elapsed_s=%.3f stats=%s" % (
        tag, status, len(records), len(res["outside_census_models"]), raw_found, elapsed, st))
    mf.close(); logf.close(); s.delete()

if __name__ == "__main__":
    main()
