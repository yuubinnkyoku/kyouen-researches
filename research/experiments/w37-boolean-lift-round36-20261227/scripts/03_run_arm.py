#!/usr/bin/env python3
"""Bounded SAT arm for the exact Boolean lift encoding.

Examples:
  python 03_run_arm.py --tag full_g42_s1 --variant full --solver glucose42 \
      --seed 1 --maxtime 120 --perm 1 --shuffle 1 --rndphase 1
Supports incremental blocking of every found model for glucose42/mergesat3;
CaDiCaL195 runs one solve (non-incremental) but may be pre-blocked.
"""
from __future__ import annotations
import argparse, collections, json, random, sys, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import lift36  # noqa: E402

RES = HERE / "results"
RUNS = RES / "runs"
RUNS.mkdir(parents=True, exist_ok=True)

PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def log(lf, *xs):
    lf.write(" ".join(str(x) for x in xs) + "\n")
    lf.flush()


def profile_of(mask, pt_lines):
    sel = [l for l in range(400) if (mask >> l) & 1]
    pos = {l: i for i, l in enumerate(sel)}
    adj = [0] * len(sel)
    for pl in pt_lines:
        chosen = [l for l in pl if l in pos]
        if len(chosen) != 2:
            return None
        a, b = pos[chosen[0]], pos[chosen[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    h = collections.Counter()
    for i in range(len(sel)):
        ai = adj[i]
        for j in range(i + 1, len(sel)):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def profile_label(prof):
    for k, v in PROFILES.items():
        if prof == v:
            return k
    return "NEW" if prof is not None else "INVALID"


def load_known():
    k1428 = lift36.load_mask_list(ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt")
    orb = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    k10080 = [int(h, 16) for h in orb["mask_hex"]]
    orbit39000 = []
    p = ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
    with open(p, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        mi = header.index("mask_hex")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) > mi:
                orbit39000.append(int(parts[mi], 16))
    return set(k1428), set(k10080), set(orbit39000), orbit39000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--variant", default="full",
                    choices=["full", "full_no_weight", "e2_weight", "e2_e4_weight"])
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--maxtime", type=float, default=100.0)
    ap.add_argument("--perm", type=int, default=1)
    ap.add_argument("--shuffle", type=int, default=1)
    ap.add_argument("--rndphase", type=int, default=1)
    ap.add_argument("--block", default="none")
    ap.add_argument("--hint", default="none", help="none|Y0|known1428:INDEX (initial phases)")
    ap.add_argument("--card", default="mtotalizer")
    ap.add_argument("--max_models", type=int, default=0, help="0=until deadline/unsat")
    a = ap.parse_args()
    t0 = time.time()
    lf = open(RUNS / f"{a.tag}.log", "w", encoding="utf-8", buffering=1)
    recpath = RUNS / f"{a.tag}.models.jsonl"
    N, lines, pt_lines = lift36.load_geometry()
    k1428s, k10080s, orbit39000s, orbitrows = load_known()
    y0mask = sum(1 << int(l) for l in json.load(open(
        ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))["solution"])
    rng = random.Random((a.seed * 1000003) ^ 0x36A7C0DE)
    pos = list(range(400))
    if a.perm:
        rng.shuffle(pos)
    from pysat.card import EncType
    card_enc = {"mtotalizer": EncType.mtotalizer, "totalizer": EncType.totalizer,
                "kmtotalizer": EncType.kmtotalizer, "seqcounter": EncType.seqcounter}[a.card]
    b = lift36.Builder(pos=pos)
    info = b.encode(pt_lines, variant=a.variant, card_enc=card_enc)
    base_clauses_for_hint = list(b.clauses) if a.hint != "none" else None
    blocked = []
    if a.block in ("1428", "10080", "both"):
        pool = []
        if a.block in ("1428", "both"):
            pool += list(k1428s)
        if a.block in ("10080", "both"):
            pool += list(k10080s)
        for m in sorted(set(pool)):
            blk = []
            mm = m
            while mm:
                bit = mm & -mm
                ol = bit.bit_length() - 1
                blk.append(-(pos[ol] + 1))
                mm ^= bit
            b.clauses.append(blk)
            blocked.append(m)
    if a.shuffle:
        rng.shuffle(b.clauses)
    log(lf, json.dumps({"event": "START", "tag": a.tag, "args": vars(a), **{
        k: info[k] for k in ("variant", "nvars", "nclauses", "gate_info", "weight", "build_seconds")
    }, "blocked": len(blocked)}, separators=(",", ":")))

    clause_list = b.clauses
    from pysat.solvers import Solver
    incremental = a.solver in ("glucose42", "mergesat3", "glucose4")
    try:
        if incremental:
            solver = Solver(name=a.solver, bootstrap_with=clause_list, incr=True)
        else:
            solver = Solver(name=a.solver, bootstrap_with=clause_list)
    except Exception as e:
        log(lf, json.dumps({"event": "BUILD_FAIL", "error": repr(e)}))
        return 3
    # Solver-specific diversification.
    try:
        if a.solver.startswith("cadical"):
            opts = {"seed": max(1, a.seed), "lucky": 0, "shuffle": 1}
            solver.configure(opts)
            log(lf, "configure", opts)
        elif a.solver == "glucose42":
            for fn, arg in [("set_rnd_seed", max(1, a.seed)), ("set_rnd_pol", True),
                            ("set_rnd_init_act", True), ("set_rnd_freq", 0.03)]:
                try:
                    getattr(solver, fn)(arg)
                except Exception as e:
                    log(lf, "tune_FAIL", fn, repr(e))
            log(lf, "glucose_tuned seed", a.seed)
        elif a.solver == "mergesat3":
            try:
                solver.configure({"seed": max(1, a.seed)})
                log(lf, "mergesat_configure seed", a.seed)
            except Exception as e:
                log(lf, "mergesat_configure_FAIL", repr(e))
    except Exception as e:
        log(lf, "tune_outer_FAIL", repr(e))
    if a.hint != "none":
        if a.hint == "Y0":
            hintmask = y0mask
            hintname = "Y0"
        elif a.hint.startswith("known1428:"):
            hi = int(a.hint.split(":", 1)[1])
            hintmask = sorted(k1428s)[hi]
            hintname = f"known1428:{hi}"
        else:
            raise ValueError(a.hint)
        # Complete hint assignment: gate/x values from recurrence, cardinality
        # auxiliaries from a quick auxiliary SAT solve with x fixed to the hint.
        av = b.assignment_from_mask(hintmask)
        th = time.time()
        try:
            with Solver(name="cadical195", bootstrap_with=base_clauses_for_hint) as hs:
                xassump = [((pos[ol] + 1) if ((hintmask >> ol) & 1) else -(pos[ol] + 1)) for ol in range(400)]
                hsat = hs.solve(assumptions=xassump)
                if hsat:
                    hm = hs.get_model()
                    for lit in hm:
                        if lit > 0:
                            av[lit] = 1
                        elif lit < 0:
                            av[-lit] = 0
            log(lf, f"hint_aux_solve sat={hsat} elapsed={time.time()-th:.3f}")
        except Exception as e:
            log(lf, "hint_aux_solve_FAIL", repr(e))
        phase_lits = [0] * info["nvars"]
        assigned = 0
        for v in range(1, info["nvars"] + 1):
            if v in av:
                phase_lits[v - 1] = v if av[v] else -v
                assigned += 1
            else:
                phase_lits[v - 1] = v if rng.getrandbits(1) else -v
        log(lf, f"hint_phases from {hintname}; complete assigned={assigned}/{info['nvars']}")
        try:
            solver.set_phases(phase_lits)
            log(lf, "set_phases(hint) ok")
        except Exception as e:
            log(lf, "set_phases(hint)_FAIL", repr(e))
    elif a.rndphase:
        phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, info["nvars"] + 1)]
        try:
            solver.set_phases(phase_lits)
            log(lf, "set_phases ok")
        except Exception as e:
            log(lf, "set_phases_FAIL", repr(e))
    log(lf, f"built+configured elapsed={time.time()-t0:.2f} incremental={incremental}")

    idx = 0
    status = "unknown"
    nmodels = 0
    solve_time_total = 0.0
    while True:
        elapsed = time.time() - t0
        remaining = a.maxtime - elapsed
        if remaining <= 1.0:
            log(lf, f"DEADLINE total={elapsed:.2f} models={idx}")
            status = "deadline"
            break
        timer = threading.Timer(remaining, solver.interrupt)
        timer.daemon = True
        timer.start()
        ts = time.time()
        try:
            sat = solver.solve_limited(expect_interrupt=True)
        except Exception as e:
            timer.cancel()
            log(lf, "SOLVE_FAIL", repr(e))
            status = "solve_fail"
            break
        timer.cancel()
        dt = time.time() - ts
        solve_time_total += dt
        if sat is None:
            log(lf, f"INTERRUPT_OR_NONE idx={idx} solve_elapsed={dt:.3f} total={time.time()-t0:.3f}")
            try:
                solver.clear_interrupt()
            except Exception:
                pass
            status = "interrupted_or_unknown"
            break
        if not sat:
            log(lf, f"UNSAT idx={idx} solve_elapsed={dt:.3f} total={time.time()-t0:.3f}")
            status = "unsat"
            break
        model = solver.get_model()
        truevars = {lit for lit in model if lit > 0}
        sel = [ol for ol in range(400) if (pos[ol] + 1) in truevars]
        mask = sum(1 << l for l in sel)
        # Independent direct checks.
        x = [(mask >> l) & 1 for l in range(400)]
        loads = [0] * 400
        for l in sel:
            for p in lines[l]:
                loads[p] += 1
        valid = (len(sel) == 100 and len(set(sel)) == 100 and all(d == 2 for d in loads))
        e_ok = all(d == 2 for d in loads)
        prof = profile_of(mask, pt_lines) if valid else None
        label = profile_label(prof)
        rec = {
            "tag": a.tag, "solver": a.solver, "seed": a.seed, "variant": a.variant,
            "block": a.block, "perm": a.perm, "shuffle": a.shuffle, "rndphase": a.rndphase,
            "idx": idx, "solve_elapsed": round(dt, 3), "total_elapsed": round(time.time() - t0, 3),
            "hex": format(mask, "0100x"), "lines": sel, "size": len(sel), "valid_2cover": bool(valid),
            "loads_hist": {str(k): v for k, v in sorted(collections.Counter(loads).items())},
            "e1_e2_e4_ok": bool(e_ok), "profile": {str(k): v for k, v in prof.items()} if prof else None,
            "profile_label": label,
            "overlap_Y0": (mask & y0mask).bit_count(),
            "in_known1428": mask in k1428s, "in_literal_known10080": mask in k10080s,
            "in_orbit39000": mask in orbit39000s,
            "n_distinct_lines_orbit39000": len(orbit39000s),
        }
        with open(recpath, "a", encoding="utf-8") as rf:
            rf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(lf, f"MODEL idx={idx} valid={valid} label={label} ovY0={rec['overlap_Y0']} in1428={rec['in_known1428']} in10080={rec['in_literal_known10080']} inOrbit39000={rec['in_orbit39000']} solve_elapsed={dt:.3f} total={time.time()-t0:.3f} hex=0x{rec['hex']}")
        nmodels += 1
        idx += 1
        if a.max_models and nmodels >= a.max_models:
            status = "model_limit"
            break
        if not incremental:
            status = "sat_single_model"
            break
        solver.add_clause([-(pos[ol] + 1) for ol in sel])
        log(lf, f"blocked model {idx-1}, continuing incremental")
    try:
        solver.delete()
    except Exception:
        pass
    meta = {"tag": a.tag, "status": status, "nmodels": nmodels,
            "total_elapsed": round(time.time() - t0, 3),
            "solve_time_sum": round(solve_time_total, 3),
            "nvars": info["nvars"], "nclauses": len(clause_list),
            "blocked_pre": len(blocked), "args": vars(a)}
    (RUNS / f"{a.tag}.meta.json").write_text(json.dumps(meta, indent=1))
    log(lf, "DONE " + json.dumps(meta, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
