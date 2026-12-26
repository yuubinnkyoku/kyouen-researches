#!/usr/bin/env python3
"""Non-incremental (rebuild-per-iteration) CEGAR worker for Maple* backends.

Adapted from tracked round19 cegar_worker.py (read-only): exact2of8 + blocker
pools + stabilizer-avoidance NAE clauses h recovered by transvection transport.
Each iteration rebuilds the SAT solver from accumulated clauses because these
backends are non-incremental in PySAT. Scratch-only.
"""
from __future__ import annotations
import argparse, json, random, sys, time
from collections import Counter
from common import HERE, load_geometry, load_pools, base_clauses, block_clauses, profile_of, profile_label
import transport
from cegar_worker import stabilizer_clauses, configure_solver, log

ROOT = HERE.parents[1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--perm", type=int, default=1)
    ap.add_argument("--rndphase", type=int, default=0)
    ap.add_argument("--shuffle", type=int, default=1)
    ap.add_argument("--pool", default="1621")
    ap.add_argument("--maxtime", type=float, default=1200.0)
    ap.add_argument("--walksteps", type=int, default=3000000)
    ap.add_argument("--init-round18-h", type=int, default=1)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    outdir = HERE / "models"; outdir.mkdir(exist_ok=True)
    logdir = HERE / "logs"; logdir.mkdir(exist_ok=True)
    jsonpath = outdir / f"{a.tag}.models.jsonl"
    lf = open(logdir / f"{a.tag}.log", "a", encoding="utf-8", buffering=1)
    t0 = time.time()
    lines, pt_lines = load_geometry()
    pools = load_pools()
    rng = random.Random(a.seed ^ 0xC3EA19)
    perm = list(range(400))
    if a.perm:
        rng.shuffle(perm)
    clauses, pos = base_clauses(pt_lines, perm=perm, shuffle_rng=rng if a.shuffle else None)
    base_len = len(clauses)
    masks = pools.get(a.pool, [])
    rs18 = [json.loads(l) for l in (ROOT / "research/experiments/w37-asym-sat-round18-20261226/results.jsonl").read_text().splitlines() if l.strip()]
    r18_masks = [int(r["hex"], 16) for r in rs18]
    blockers = list(dict.fromkeys(list(masks) + r18_masks))
    clauses += block_clauses(blockers, pos)
    nvars = 400
    init_h_count = 0; init_clause_count = 0
    if a.init_round18_h:
        tr18 = json.loads((HERE / "out" / "round18_transports.json").read_text())
        order = list(range(len(tr18))); rng.shuffle(order)
        for ii in order:
            rec = tr18[ii]; assert rec["success"]
            hp = rec.get("h_perm")
            if hp is None:
                hp = transport.line_perm_from_matrix(rec["h_matrix"])
                assert transport.apply_perm_to_mask(hp, int(rec["hex"], 16)) == int(rec["hex"], 16)
            cc, nvars = stabilizer_clauses(hp, pos, nvars)
            clauses += cc; init_h_count += 1; init_clause_count += len(cc)
    if a.shuffle:
        rng.shuffle(clauses)
    phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, 401)] if a.rndphase else None
    log(lf, f"START tag={a.tag} solver={a.solver} nonincremental_rebuild seed={a.seed} perm={a.perm} rndphase={a.rndphase} shuffle={a.shuffle} pool={a.pool}({len(masks)}) blockers_plus_r18={len(blockers)} base={base_len} total_clauses_initial={len(clauses)} nvars_initial={nvars} init_h={init_h_count} init_h_clauses={init_clause_count} maxtime={a.maxtime} walksteps={a.walksteps}")
    from pysat.solvers import Solver as GenericSolver
    idx = 0; status = "unknown"; h_added = 0
    while True:
        elapsed = time.time() - t0; remaining = a.maxtime - elapsed
        if remaining <= 1.0:
            log(lf, f"DEADLINE elapsed={elapsed:.2f} models={idx} h_clauses_added={h_added}"); status = "deadline"; break
        if a.limit and idx >= a.limit:
            log(lf, f"LIMIT elapsed={elapsed:.2f} models={idx} h_clauses_added={h_added}"); status = "limit"; break
        tb = time.time()
        try:
            solver = GenericSolver(name=a.solver, bootstrap_with=clauses)
            configure_solver(solver, a, a.seed, lf)
            if phase_lits is not None:
                try: solver.set_phases(phase_lits); log(lf, f"set_phases ok build_elapsed={time.time()-tb:.2f}")
                except Exception as e: log(lf, "set_phases_FAIL", repr(e))
        except Exception as e:
            log(lf, "BUILD_FAIL", repr(e)); status = "build_fail"; break
        ts = time.time()
        try:
            sat = solver.solve()
        except Exception as e:
            log(lf, "SOLVE_FAIL", repr(e)); status = "solve_fail"; solver.delete(); break
        solve_elapsed = time.time() - ts
        if sat is False:
            log(lf, f"UNSAT idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f} h_added={h_added}"); status = "unsat"; solver.delete(); break
        if sat is None:
            log(lf, f"UNKNOWN idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}"); status = "unknown"; solver.delete(); break
        model = solver.get_model(); solver.delete()
        model_lits = [v for v in model if v != 0]
        new_true = sorted(v for v in model if 1 <= v <= 400)
        H = sorted(perm[v - 1] for v in new_true)
        loads = [0] * 400
        for l in H:
            for p in lines[l]: loads[p] += 1
        ok = len(H) == 100 and len(set(H)) == 100 and all(v == 2 for v in loads)
        m = sum(1 << l for l in H)
        rec = {"tag": a.tag, "solver": a.solver, "seed": a.seed, "perm": a.perm, "rndphase": a.rndphase,
               "shuffle": a.shuffle, "pool": a.pool, "idx": idx, "time": time.time(),
               "solve_elapsed": round(solve_elapsed, 3), "total_elapsed": round(time.time() - t0, 3),
               "hex": format(m, "0100x"), "lines": H, "valid": bool(ok),
               "loads_hist": {str(k): v for k, v in sorted(Counter(loads).items())},
               "profile": profile_of(H, lines) if ok else None}
        rec["profile_label"] = profile_label(rec["profile"]) if ok else None
        tr = transport.transport_for_mask(m, max_steps=a.walksteps, seed=a.seed * 1009 + idx * 17 + 3)
        rec["transport_success"] = bool(tr.get("success"))
        rec["walk_hit_step"] = tr.get("hit_step", 0); rec["walk_elapsed"] = tr.get("walk_elapsed", 0.0)
        clauses.append([-v for v in model_lits])
        if rec["transport_success"]:
            rec["h_matrix"] = tr["h_matrix"]; rec["h_perm"] = tr["h_perm"]
            rec["line_fixed"] = tr["line_fixed"]; rec["line_pairs"] = tr["line_pairs"]
            cc, nvars2 = stabilizer_clauses(tr["h_perm"], pos, nvars)
            zval = [((m >> l) & 1) != ((m >> tr["h_perm"][l]) & 1) for l in range(400)]
            assert not any(zval), "new stabilizer clause is unexpectedly satisfied by D"
            clauses += cc; nvars = nvars2; h_added += 1
            rec["h_clause_added"] = True; rec["h_nvars_after"] = nvars
            log(lf, f"CEGAR_ADD idx={idx} hex=0x{rec['hex']} profile={rec['profile_label']} walk_hit={rec['walk_hit_step']} h_fixed={tr['line_fixed']} h_pairs={tr['line_pairs']} added_clauses={len(cc)+1} nvars_now={nvars} h_added_total={h_added}")
        else:
            rec["h_clause_added"] = False
            log(lf, f"WALK_MISS idx={idx} hex=0x{rec['hex']} profile={rec['profile_label']} steps={a.walksteps} (NO stabilizer clause added; flag for Aut check)")
        with open(jsonpath, "a", encoding="utf-8") as jf:
            jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(lf, f"MODEL idx={idx} valid={ok} profile={rec['profile_label']} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f} hex=0x{rec['hex']}")
        idx += 1
    log(lf, f"DONE status={status} models={idx} h_added={h_added} total={time.time()-t0:.2f}")

if __name__ == "__main__":
    main()
