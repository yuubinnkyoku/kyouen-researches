#!/usr/bin/env python3
"""Round18 random XOR/hash-partition SAT worker.

Adds k random parity equations on random subsets of the 400 line variables
(Tseitin CNF chain), then enumerates exact-2of8 models in that hash cell with
per-model no-goods. Incremental CaDiCaL/Glucose backends only.
"""
from __future__ import annotations
import argparse, json, random, sys, threading, time
from collections import Counter
from common import HERE, load_geometry, load_pools, base_clauses, block_clauses, profile_of


def log(lf, *xs):
    lf.write(" ".join(str(x) for x in xs) + "\n"); lf.flush()


def add_xor(clauses, lits, rhs, nvars):
    """Append CNF for XOR(lits)=rhs; return new nvars."""
    assert len(lits) >= 2
    prev = lits[0]
    for lit in lits[1:]:
        t = nvars + 1; nvars += 1
        a, b = prev, lit
        clauses.append([-a, -b, -t])
        clauses.append([a, b, -t])
        clauses.append([a, -b, t])
        clauses.append([-a, b, t])
        prev = t
    clauses.append([prev] if rhs else [-prev])
    return nvars


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", default="cadical153")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--perm", type=int, default=1)
    ap.add_argument("--rndphase", type=int, default=1)
    ap.add_argument("--shuffle", type=int, default=1)
    ap.add_argument("--pool", default="none")
    ap.add_argument("--hashes", type=int, default=2)
    ap.add_argument("--hash_size", type=int, default=128)
    ap.add_argument("--maxtime", type=float, default=1250.0)
    a = ap.parse_args()
    outdir = HERE / "models"; logdir = HERE / "logs"; logdir.mkdir(exist_ok=True)
    jsonpath = outdir / f"{a.tag}.models.jsonl"
    lf = open(logdir / f"{a.tag}.log", "a", encoding="utf-8", buffering=1)
    t0 = time.time()
    lines, pt_lines = load_geometry(); pools = load_pools()
    rng = random.Random(a.seed ^ 0x70A5C0DE)
    perm = list(range(400))
    if a.perm: rng.shuffle(perm)
    clauses, pos = base_clauses(pt_lines, perm=perm, shuffle_rng=rng if a.shuffle else None)
    masks = pools.get(a.pool, [])
    clauses += block_clauses(masks, pos)
    nvars = 400
    hash_specs = []
    used = set()
    for hi in range(a.hashes):
        while True:
            subset = tuple(sorted(rng.sample(range(400), a.hash_size)))
            if subset not in used: break
        used.add(subset)
        rhs = rng.getrandbits(1)
        lits = [pos[ol] + 1 for ol in subset]
        nvars = add_xor(clauses, lits, rhs, nvars)
        hash_specs.append({"orig_lines": list(subset), "rhs": rhs})
    if a.shuffle: rng.shuffle(clauses)
    phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, nvars + 1)] if a.rndphase else None
    log(lf, f"START tag={a.tag} solver={a.solver} seed={a.seed} perm={a.perm} rndphase={a.rndphase} shuffle={a.shuffle} pool={a.pool}({len(masks)}) hashes={a.hashes} hash_size={a.hash_size} nvars={nvars} clauses={len(clauses)} maxtime={a.maxtime}")
    log(lf, "hash_specs", json.dumps(hash_specs))
    import pysat.solvers as ps
    # Round19 fix: round18 eagerly evaluated ps.Glucose41 (absent in pysat 1.9.dev27).
    clsmap = {"cadical195": ps.Cadical195, "cadical300": ps.Cadical300, "cadical153": ps.Cadical153, "cadical103": ps.Cadical103,
              "glucose42": ps.Glucose42, "glucose4": ps.Glucose4, "glucose3": ps.Glucose3}
    clsmap = {k: v for k, v in clsmap.items() if v is not None}
    try:
        cls = clsmap[a.solver]
        solver = cls(bootstrap_with=clauses, incr=True) if a.solver.startswith("glucose") else cls(bootstrap_with=clauses)
        if a.solver.startswith("cadical"):
            opts = {"seed": max(1, a.seed)}
            if a.solver == "cadical195": opts.update({"lucky": 0, "shuffle": 1})
            try: solver.configure(opts); log(lf, "configure", opts)
            except Exception as e: log(lf, "configure_FAIL", repr(e))
        elif a.solver in ("glucose42", "glucose41"):
            for fn, arg in [("set_rnd_seed", max(1, a.seed)), ("set_rnd_pol", True), ("set_rnd_init_act", True), ("set_rnd_freq", 0.03)]:
                try: getattr(solver, fn)(arg)
                except Exception as e: log(lf, "tune_FAIL", fn, repr(e))
        if phase_lits is not None:
            try: solver.set_phases(phase_lits); log(lf, "set_phases ok")
            except Exception as e: log(lf, "set_phases_FAIL", repr(e))
        log(lf, f"solver_built elapsed={time.time()-t0:.2f}")
    except Exception as e:
        log(lf, "BUILD_FAIL", repr(e)); return 3
    idx = 0; status = "unknown"
    while True:
        elapsed = time.time() - t0; remaining = a.maxtime - elapsed
        if remaining <= 1.0:
            log(lf, f"DEADLINE elapsed={elapsed:.2f} models={idx}"); status = "deadline"; break
        timer = threading.Timer(remaining, solver.interrupt); timer.daemon = True; timer.start()
        ts = time.time()
        try:
            sat = solver.solve_limited(expect_interrupt=True)
        except Exception as e:
            timer.cancel(); log(lf, "SOLVE_FAIL", repr(e)); status = "solve_fail"; break
        timer.cancel(); solve_elapsed = time.time() - ts
        if sat is None:
            log(lf, f"INTERRUPT_OR_UNKNOWN idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
            try: solver.clear_interrupt()
            except Exception: pass
            status = "interrupted"; break
        if sat is False:
            log(lf, f"UNSAT idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}"); status = "unsat"; break
        model = solver.get_model()
        model_lits = [v for v in model if v != 0]
        new_true = sorted(v for v in model if 1 <= v <= 400)
        H = sorted(perm[v - 1] for v in new_true)
        loads = [0] * 400
        for l in H:
            for p in lines[l]: loads[p] += 1
        ok = len(H) == 100 and len(set(H)) == 100 and all(v == 2 for v in loads)
        m = sum(1 << l for l in H)
        # independently check all hash parities from original H
        parity_ok = all(sum(1 for l in hs["orig_lines"] if (m >> l) & 1) % 2 == hs["rhs"] for hs in hash_specs)
        rec = {"tag": a.tag, "solver": a.solver, "seed": a.seed, "perm": a.perm, "rndphase": a.rndphase, "shuffle": a.shuffle,
               "pool": a.pool, "xor": a.hashes, "hash_size": a.hash_size, "idx": idx, "time": time.time(),
               "solve_elapsed": round(solve_elapsed, 3), "total_elapsed": round(time.time() - t0, 3),
               "hex": format(m, "0100x"), "lines": H, "valid": bool(ok and parity_ok), "parity_ok": bool(parity_ok),
               "loads_hist": {str(k): v for k, v in sorted(Counter(loads).items())}, "profile": profile_of(H, lines) if ok else None}
        with open(jsonpath, "a", encoding="utf-8") as jf:
            jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(lf, f"MODEL idx={idx} valid={ok} parity_ok={parity_ok} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f} hex=0x{rec['hex']}")
        solver.add_clause([-v for v in model_lits]); idx += 1
    try: solver.delete()
    except Exception: pass
    log(lf, f"DONE status={status} models={idx} total={time.time()-t0:.2f}")


if __name__ == "__main__":
    main()
