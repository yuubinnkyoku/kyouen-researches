#!/usr/bin/env python3
"""Round19 CEGAR SAT worker: exact-2of8 2-covers + stabilizer-avoidance NAE
clauses.  For every SAT model D that random transvection walk transports into
known1428, recover h=g B g^-1, verify h stabilizes D, then add the Tseitin CNF
for  OR_{pairs {l,h(l)}} (x_l XOR x_{h(l)})  = 1  (i.e. forbid h-invariance).
Scratch only; reads tracked artifacts read-only.
"""
from __future__ import annotations
import argparse, json, random, sys, threading, time
from collections import Counter
from common import HERE, load_geometry, load_pools, base_clauses, block_clauses, profile_of, profile_label
import transport

ROOT = HERE.parents[1]


def log(lf, *xs):
    lf.write(" ".join(str(x) for x in xs) + "\n"); lf.flush()


def stabilizer_clauses(hp, pos, nvars):
    """CNF for OR over non-fixed h-pairs of (x_l XOR x_{h(l)}) = 1.
    Returns (clauses, nvars_after).  pos[orig_line] = new index 0..399.
    """
    pairs = [(l, hp[l]) for l in range(400) if hp[l] > l]
    assert pairs, "identity h has no pairs"
    clauses = []
    zs = []
    for l, l2 in pairs:
        a = pos[l] + 1
        b = pos[l2] + 1
        nvars += 1
        z = nvars
        zs.append(z)
        # z <-> a XOR b
        clauses.append([a, b, -z])
        clauses.append([-a, -b, -z])
        clauses.append([a, -b, z])
        clauses.append([-a, b, z])
    clauses.append(zs)  # at least one pair differs
    return clauses, nvars


def configure_solver(solver, a, seed, lf):
    s = a.solver
    try:
        if s in ("cadical195", "cadical300", "cadical153", "cadical103"):
            opts = {"seed": max(1, seed)}
            if s == "cadical195":
                opts.update({"lucky": 0, "shuffle": 1})
            solver.configure(opts); log(lf, "configure", opts)
        elif s.startswith("glucose"):
            for fn, arg in [("set_rnd_seed", max(1, seed)), ("set_rnd_pol", True), ("set_rnd_init_act", True), ("set_rnd_freq", 0.03)]:
                try:
                    getattr(solver, fn)(arg)
                except Exception as e:
                    log(lf, "tune_FAIL", fn, repr(e))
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
    ap.add_argument("--pool", default="10080")
    ap.add_argument("--maxtime", type=float, default=780.0)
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
    blockers = list(masks)
    # always add the explicit 11 round18 models as blockers
    rs18 = [json.loads(l) for l in (ROOT / "research/experiments/w37-asym-sat-round18-20261226/results.jsonl").read_text().splitlines() if l.strip()]
    r18_masks = [int(r["hex"], 16) for r in rs18]
    blockers = blockers + r18_masks
    blockers = list(dict.fromkeys(blockers))
    clauses += block_clauses(blockers, pos)
    nvars = 400
    init_h_count = 0
    init_clause_count = 0
    if a.init_round18_h:
        tr18 = json.loads((HERE / "out" / "round18_transports.json").read_text())
        # random-order insertion of the 11 known-model stabilizer constraints
        order = list(range(len(tr18)))
        rng.shuffle(order)
        for ii in order:
            rec = tr18[ii]
            assert rec["success"]
            hp = rec.get("h_perm")
            if hp is None:
                hp = transport.line_perm_from_matrix(rec["h_matrix"])
                assert transport.apply_perm_to_mask(hp, int(rec["hex"], 16)) == int(rec["hex"], 16)
            cc, nvars = stabilizer_clauses(hp, pos, nvars)
            clauses += cc
            init_h_count += 1
            init_clause_count += len(cc)
    if a.shuffle:
        rng.shuffle(clauses)
    phase_lits = None
    if a.rndphase:
        phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, 401)]
    log(lf, f"START tag={a.tag} solver={a.solver} seed={a.seed} perm={a.perm} rndphase={a.rndphase} shuffle={a.shuffle} pool={a.pool}({len(masks)}) blockers_plus_r18={len(blockers)} base={base_len} total_clauses_initial={len(clauses)} nvars_initial={nvars} init_h={init_h_count} init_h_clauses={init_clause_count} maxtime={a.maxtime} walksteps={a.walksteps}")

    import pysat.solvers as ps
    clsmap = {"cadical195": ps.Cadical195, "cadical300": ps.Cadical300, "cadical153": ps.Cadical153, "cadical103": ps.Cadical103,
              "glucose42": ps.Glucose42, "glucose4": ps.Glucose4, "glucose3": ps.Glucose3}
    try:
        cls = clsmap[a.solver]
        solver = cls(bootstrap_with=clauses, incr=True) if a.solver.startswith("glucose") else cls(bootstrap_with=clauses)
        configure_solver(solver, a, a.seed, lf)
        if phase_lits is not None:
            try:
                solver.set_phases(phase_lits); log(lf, "set_phases ok")
            except Exception as e:
                log(lf, "set_phases_FAIL", repr(e))
        log(lf, f"solver_built elapsed={time.time()-t0:.2f}")
    except Exception as e:
        log(lf, "BUILD_FAIL", repr(e)); return 3

    idx = 0
    status = "unknown"
    h_added = 0
    while True:
        elapsed = time.time() - t0
        remaining = a.maxtime - elapsed
        if remaining <= 1.0:
            log(lf, f"DEADLINE elapsed={elapsed:.2f} models={idx} h_clauses_added={h_added}"); status = "deadline"; break
        if a.limit and idx >= a.limit:
            log(lf, f"LIMIT elapsed={elapsed:.2f} models={idx} h_clauses_added={h_added}"); status = "limit"; break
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
            log(lf, f"UNSAT idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f} h_added={h_added}"); status = "unsat"; break
        model = solver.get_model()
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
        # CEGAR step: transport to known1428 and recover explicit stabilizer h
        tr = transport.transport_for_mask(m, max_steps=a.walksteps, seed=a.seed * 1009 + idx * 17 + 3)
        rec["transport_success"] = bool(tr.get("success"))
        rec["walk_hit_step"] = tr.get("hit_step", 0)
        rec["walk_elapsed"] = tr.get("walk_elapsed", 0.0)
        if rec["transport_success"]:
            rec["h_matrix"] = tr["h_matrix"]; rec["h_perm"] = tr["h_perm"]
            rec["line_fixed"] = tr["line_fixed"]; rec["line_pairs"] = tr["line_pairs"]
            cc, nvars2 = stabilizer_clauses(tr["h_perm"], pos, nvars)
            # Internal check: the recovered model D must violate the new NAE clause before adding it.
            zval = [((m >> l) & 1) != ((m >> tr["h_perm"][l]) & 1) for l in range(400)]
            assert not any(zval), "new stabilizer clause is unexpectedly satisfied by D"
            solver.add_clause([-v for v in model_lits])  # exact no-good
            for c in cc:
                solver.add_clause(c)
            nvars = nvars2
            h_added += 1
            rec["h_clause_added"] = True
            rec["h_clause_aux"] = tr["line_pairs"]
            rec["h_nvars_after"] = nvars
            log(lf, f"CEGAR_ADD idx={idx} hex=0x{rec['hex']} profile={rec['profile_label']} walk_hit={rec['walk_hit_step']} h_fixed={tr['line_fixed']} h_pairs={tr['line_pairs']} added_clauses={len(cc)+1} nvars_now={nvars} h_added_total={h_added}")
        else:
            # No stabilizer recovered: only exact no-good, flag as possible outside-known candidate.
            solver.add_clause([-v for v in model_lits])
            rec["h_clause_added"] = False
            log(lf, f"WALK_MISS idx={idx} hex=0x{rec['hex']} profile={rec['profile_label']} steps={a.walksteps} (NO stabilizer clause added; flag for Aut check)")
        with open(jsonpath, "a", encoding="utf-8") as jf:
            jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(lf, f"MODEL idx={idx} valid={ok} profile={rec['profile_label']} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f} hex=0x{rec['hex']}")
        idx += 1
    try: solver.delete()
    except Exception: pass
    log(lf, f"DONE status={status} models={idx} h_added={h_added} total={time.time()-t0:.2f}")


if __name__ == "__main__":
    main()
