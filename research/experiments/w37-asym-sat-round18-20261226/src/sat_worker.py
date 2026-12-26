#!/usr/bin/env python3
"""Round18 worker: randomized PySAT sampling of W(3,7) exact-2-cover models.

Scratch only; reads tracked geometry/pool artifacts read-only.
Writes models/<tag>.models.jsonl and logs/<tag>.log.
"""
from __future__ import annotations
import argparse, json, random, sys, threading, time
from collections import Counter
from pathlib import Path
from common import HERE, load_geometry, load_pools, base_clauses, block_clauses, profile_of, profile_label


def log(lf, *xs):
    lf.write(" ".join(str(x) for x in xs) + "\n"); lf.flush()


def configure_solver(solver, a, seed, lf):
    s = a.solver
    try:
        if s in ("cadical195", "cadical300", "cadical153", "cadical103"):
            opts = {}
            if a.seed or a.perm or a.rndphase or a.shuffle:
                opts["seed"] = max(1, seed)
            if s == "cadical195" and (a.perm or a.rndphase or a.shuffle or a.xor):
                opts.update({"lucky": 0, "shuffle": 1})
            if a.cfg:
                for kv in a.cfg.split(","):
                    k, v = kv.split("=")
                    opts[k] = int(v) if v.lstrip("-").isdigit() else v
            if opts:
                solver.configure(opts); log(lf, "configure", opts)
        elif s in ("glucose42", "glucose41", "glucose4", "glucose3"):
            for fn, arg in [("set_rnd_seed", max(1, seed)), ("set_rnd_pol", True), ("set_rnd_init_act", True), ("set_rnd_freq", 0.03)]:
                try:
                    getattr(solver, fn)(arg); log(lf, "tuned", fn, arg)
                except Exception as e:
                    log(lf, "tune_FAIL", fn, repr(e))
            if a.cfg:
                for kv in a.cfg.split(","):
                    fn, v = kv.split("=")
                    try:
                        getattr(solver, fn)(float(v) if "." in v else int(v)); log(lf, "cfg", fn, v)
                    except Exception as e:
                        log(lf, "cfg_FAIL", fn, repr(e))
        elif a.cfg:
            for kv in a.cfg.split(","):
                k, v = kv.split("=")
                try:
                    solver.configure({k: int(v) if v.lstrip("-").isdigit() else v}); log(lf, "configure", kv)
                except Exception as e:
                    log(lf, "configure_FAIL", kv, repr(e))
    except Exception as e:
        log(lf, "configure_outer_FAIL", repr(e))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--perm", type=int, default=0)
    ap.add_argument("--rndphase", type=int, default=0)
    ap.add_argument("--shuffle", type=int, default=0)
    ap.add_argument("--pool", default="1621")
    ap.add_argument("--cfg", default="")
    ap.add_argument("--maxtime", type=float, default=1500.0)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    outdir = HERE / "models"; outdir.mkdir(exist_ok=True)
    logdir = HERE / "logs"; logdir.mkdir(exist_ok=True)
    jsonpath = outdir / f"{a.tag}.models.jsonl"
    lf = open(logdir / f"{a.tag}.log", "a", encoding="utf-8", buffering=1)
    t0 = time.time()
    lines, pt_lines = load_geometry()
    pools = load_pools()
    rng = random.Random(a.seed ^ 0x5A17C0DE)
    perm = list(range(400))
    if a.perm:
        rng.shuffle(perm)
    clauses, pos = base_clauses(pt_lines, perm=perm, shuffle_rng=rng if a.shuffle else None)
    base_len = len(clauses)
    masks = pools.get(a.pool, [])
    clauses = clauses + block_clauses(masks, pos)
    if a.shuffle:
        rng.shuffle(clauses)
    phase_lits = None
    if a.rndphase:
        phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, 401)]
    log(lf, f"START tag={a.tag} solver={a.solver} seed={a.seed} perm={a.perm} rndphase={a.rndphase} shuffle={a.shuffle} pool={a.pool}({len(masks)}) base={base_len} total={len(clauses)} maxtime={a.maxtime}")

    direct_cls = {"cadical195": "Cadical195", "cadical300": "Cadical300", "cadical153": "Cadical153", "cadical103": "Cadical103",
                  "glucose42": "Glucose42", "glucose41": "Glucose41", "glucose4": "Glucose4", "glucose3": "Glucose3"}
    incremental = a.solver in direct_cls
    solver = None
    if incremental:
        try:
            import pysat.solvers as ps
            cls = getattr(ps, direct_cls[a.solver])
            if a.solver.startswith("glucose"):
                solver = cls(bootstrap_with=clauses, incr=True)
            else:
                solver = cls(bootstrap_with=clauses)
            configure_solver(solver, a, a.seed, lf)
            if phase_lits is not None:
                try:
                    solver.set_phases(phase_lits); log(lf, "set_phases ok")
                except Exception as e:
                    log(lf, "set_phases_FAIL", repr(e))
            log(lf, f"solver_built elapsed={time.time()-t0:.2f}")
        except Exception as e:
            log(lf, "BUILD_FAIL", repr(e)); lf.close(); return 3

    from pysat.solvers import Solver as GenericSolver
    nogoods = []
    idx = 0
    status = "unknown"
    while True:
        elapsed = time.time() - t0
        remaining = a.maxtime - elapsed
        if remaining <= 1.0:
            log(lf, f"DEADLINE elapsed={elapsed:.2f} models={idx}"); status = "deadline"; break
        if a.limit and idx >= a.limit:
            log(lf, f"LIMIT elapsed={elapsed:.2f} models={idx}"); status = "limit"; break
        if not incremental:
            try:
                solver = GenericSolver(name=a.solver, bootstrap_with=clauses + nogoods)
                configure_solver(solver, a, a.seed, lf)
                if phase_lits is not None:
                    try:
                        solver.set_phases(phase_lits)
                    except Exception:
                        pass
            except Exception as e:
                log(lf, "BUILD_FAIL", repr(e)); status = "build_fail"; break
        ts = time.time()
        timer = None
        try:
            if incremental:
                timer = threading.Timer(remaining, solver.interrupt); timer.daemon = True; timer.start()
                sat = solver.solve_limited(expect_interrupt=True)
            else:
                # Non-incremental backends: solve() only. Parent watchdog enforces global stop.
                sat = solver.solve()
        except NotImplementedError as e:
            log(lf, "SOLVE_NOTIMPL", repr(e)); status = "notimpl"; break
        except Exception as e:
            log(lf, "SOLVE_FAIL", repr(e)); status = "solve_fail"; break
        finally:
            if timer is not None: timer.cancel()
        solve_elapsed = time.time() - ts
        if sat is None:
            log(lf, f"INTERRUPT_OR_UNKNOWN idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
            if incremental:
                try: solver.clear_interrupt()
                except Exception: pass
            status = "interrupted"; break
        if sat is False:
            log(lf, f"UNSAT idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
            status = "unsat"; break
        try:
            model = solver.get_model()
        except Exception as e:
            log(lf, "GET_MODEL_FAIL", repr(e)); status = "get_model_fail"; break
        model_lits = [v for v in model if v != 0]
        new_true = sorted(v for v in model if 1 <= v <= 400)
        H = sorted(perm[v - 1] for v in new_true)
        loads = [0] * 400
        for l in H:
            for p in lines[l]:
                loads[p] += 1
        ok = len(H) == 100 and len(set(H)) == 100 and all(v == 2 for v in loads)
        m = sum(1 << l for l in H)
        rec = {"tag": a.tag, "solver": a.solver, "seed": a.seed, "perm": a.perm, "rndphase": a.rndphase,
               "shuffle": a.shuffle, "pool": a.pool, "xor": 0, "idx": idx, "time": time.time(),
               "solve_elapsed": round(solve_elapsed, 3), "total_elapsed": round(time.time() - t0, 3),
               "hex": format(m, "0100x"), "lines": H, "valid": bool(ok),
               "loads_hist": {str(k): v for k, v in sorted(Counter(loads).items())},
               "profile": profile_of(H, lines) if ok else None}
        with open(jsonpath, "a", encoding="utf-8") as jf:
            jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(lf, f"MODEL idx={idx} valid={ok} size={len(H)} loads={rec['loads_hist']} solve_elapsed={solve_elapsed:.2f} total_elapsed={time.time()-t0:.2f} hex=0x{rec['hex']}")
        no_good = [-v for v in model_lits]
        if incremental:
            solver.add_clause(no_good)
        else:
            nogoods.append(no_good)
            try: solver.delete()
            except Exception: pass
            solver = None
        idx += 1
    if solver is not None:
        try: solver.delete()
        except Exception: pass
    log(lf, f"DONE status={status} models={idx} total={time.time()-t0:.2f}")


if __name__ == "__main__":
    main()
