#!/usr/bin/env python3
"""Round14 scratch worker: enumerate W(3,7) line-side m=2 covers (100 lines,
load 2 at each of 400 points) outside the explicit 1621-cover pool.

Encoding: 400 line vars; for each point its 8 incident lines have exact sum 2.
  at-most-2: all C(8,3)=56 negative triples per point (22400 clauses)
  at-least-2: 8 positive clauses of size 7 (omit one var), 3200 clauses
Explicit blockers: one 100-literal all-negative clause for each of the 1621
independently verified masks in tracked pools.json.gz (186 repaired + 1428
fixed + Y0/extras). Incremental no-good clauses are added after each model.
Optional random variable permutation / shuffled clauses / random polarity /
solver random seed diversify the CDCL search over the same formula.
Scratch only; reads tracked artifacts read-only.
"""
from __future__ import annotations
import argparse, gzip, itertools, json, random, sys, threading, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"


def load_geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(x) == 8 for x in pt_lines)
    return lines, pt_lines


def load_known():
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        d = json.load(f)
    masks = []
    for k in ("A", "B", "E"):
        for r in d[k]:
            m = int(r["hex"], 16)
            assert m.bit_count() == 100
            masks.append(m)
    assert len(masks) == 1621 and len(set(masks)) == 1621, (len(masks), len(set(masks)))
    return masks


def profile(lines, H):
    pos = {l: i for i, l in enumerate(H)}
    pt_lines = [[] for _ in range(400)]
    for l in H:
        for p in lines[l]:
            pt_lines[p].append(l)
    adj = [0] * len(H)
    for pl in pt_lines:
        for a in pl:
            for b in pl:
                if a != b:
                    adj[pos[a]] |= 1 << pos[b]
    cmp = [0] * len(H)
    for i in range(len(H)):
        x = adj[i]
        while x:
            b = x & -x
            cmp[b.bit_length() - 1] = i
            x ^= b
    hist = Counter()
    for i in range(len(H)):
        ai = adj[i]
        for j in range(i + 1, len(H)):
            if not ((ai >> j) & 1):
                hist[(ai & adj[j]).bit_count()] += 1
    return {str(k): v for k, v in sorted(hist.items())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solver", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--perm", type=int, default=0)
    ap.add_argument("--rndphase", type=int, default=0)
    ap.add_argument("--shuffle", type=int, default=0)
    ap.add_argument("--maxtime", type=float, default=900.0)
    a = ap.parse_args()
    outdir = HERE / "models"
    outdir.mkdir(exist_ok=True)
    logpath = outdir / f"{a.tag}.log"
    jsonpath = outdir / f"{a.tag}.models.jsonl"
    lf = open(logpath, "a", encoding="utf-8", buffering=1)

    def log(*xs):
        msg = " ".join(str(x) for x in xs)
        lf.write(msg + "\n")
        lf.flush()

    t0 = time.time()
    lines, pt_lines = load_geometry()
    known = load_known()
    rng = random.Random(a.seed ^ 0x5A17C0DE)
    perm = list(range(400))
    if a.perm:
        rng.shuffle(perm)
    pos = [0] * 400
    for new_i, orig_l in enumerate(perm):
        pos[orig_l] = new_i

    def V(l):
        return pos[l] + 1

    clauses = []
    for p in range(400):
        g = [V(l) for l in pt_lines[p]]
        for tri in itertools.combinations(g, 3):
            clauses.append([-x for x in tri])
        for omit in range(8):
            clauses.append([g[i] for i in range(8) if i != omit])
    assert len(clauses) == 25600, len(clauses)
    base_clauses = list(clauses)
    # explicit blockers for all 1621 known masks, in new variable numbering
    for m in known:
        blk = []
        x = m
        while x:
            b = x & -x
            l = b.bit_length() - 1
            blk.append(-V(l))
            x ^= b
        assert len(blk) == 100
        clauses.append(blk)
    if a.shuffle:
        rng.shuffle(clauses)
    log(f"START tag={a.tag} solver={a.solver} seed={a.seed} perm={a.perm} rndphase={a.rndphase} shuffle={a.shuffle} maxtime={a.maxtime} base={len(base_clauses)} blocked={len(known)} total={len(clauses)}")

    phase_lits = None
    if a.rndphase:
        phase_lits = [v if rng.getrandbits(1) else -v for v in range(1, 401)]

    solver = None
    try:
        if a.solver in ("cadical195", "cadical300", "cadical153", "cadical103"):
            cls = {"cadical195": __import__("pysat.solvers", fromlist=["Cadical195"]).Cadical195,
                   "cadical300": __import__("pysat.solvers", fromlist=["Cadical300"]).Cadical300,
                   "cadical153": __import__("pysat.solvers", fromlist=["Cadical153"]).Cadical153,
                   "cadical103": __import__("pysat.solvers", fromlist=["Cadical103"]).Cadical103}[a.solver]
            solver = cls(bootstrap_with=clauses)
            opts = {}
            if a.seed:
                opts["seed"] = a.seed
            if a.solver == "cadical195" and (a.perm or a.rndphase or a.shuffle):
                # randomized runs: disable deterministic lucky-phase shortcuts
                opts["lucky"] = 0
                opts["shuffle"] = 1
            # C300/153 keep near defaults; seed still diversifies
            if opts:
                try:
                    solver.configure(opts)
                    log("configure", opts)
                except Exception as e:
                    log("configure_FAIL", repr(e))
            if phase_lits is not None:
                try:
                    solver.set_phases(phase_lits)
                    log("set_phases ok")
                except Exception as e:
                    log("set_phases_FAIL", repr(e))
        elif a.solver in ("glucose42", "glucose41", "glucose4", "glucose3"):
            cls = {"glucose42": __import__("pysat.solvers", fromlist=["Glucose42"]).Glucose42,
                   "glucose4": __import__("pysat.solvers", fromlist=["Glucose4"]).Glucose4,
                   "glucose3": __import__("pysat.solvers", fromlist=["Glucose3"]).Glucose3}[a.solver]
            solver = cls(bootstrap_with=clauses, incr=True)
            for fn, arg in [("set_rnd_seed", max(1, a.seed)), ("set_rnd_pol", True), ("set_rnd_init_act", True), ("set_rnd_freq", 0.03)]:
                try:
                    getattr(solver, fn)(arg)
                    log("tuned", fn, arg)
                except Exception as e:
                    log("tune_FAIL", fn, repr(e))
            if phase_lits is not None:
                try:
                    solver.set_phases(phase_lits)
                    log("set_phases ok")
                except Exception as e:
                    log("set_phases_FAIL", repr(e))
        else:
            from pysat.solvers import Solver
            solver = Solver(name=a.solver, bootstrap_with=clauses, incr=True)
        log(f"solver_built elapsed={time.time()-t0:.2f}")
    except Exception as e:
        log("BUILD_FAIL", repr(e))
        return 3

    idx = 0
    while True:
        remaining = a.maxtime - (time.time() - t0)
        if remaining <= 1.0:
            log(f"DEADLINE elapsed={time.time()-t0:.2f} models={idx}")
            break
        timer = threading.Timer(remaining, solver.interrupt)
        timer.daemon = True
        timer.start()
        ts = time.time()
        try:
            sat = solver.solve_limited(expect_interrupt=True)
        except TypeError:
            try:
                sat = solver.solve_limited()
            except Exception as e:
                log("SOLVE_FAIL", idx, repr(e))
                timer.cancel()
                break
        except Exception as e:
            log("SOLVE_FAIL", idx, repr(e))
            timer.cancel()
            break
        finally:
            timer.cancel()
        solve_elapsed = time.time() - ts
        if sat is None:
            log(f"INTERRUPT_OR_UNKNOWN idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
            try:
                solver.clear_interrupt()
            except Exception:
                pass
            # interrupted solve: stop (deadline reached)
            break
        if not sat:
            log(f"UNSAT idx={idx} solve_elapsed={solve_elapsed:.2f} total={time.time()-t0:.2f}")
            break
        try:
            model = solver.get_model()
        except Exception as e:
            log("GET_MODEL_FAIL", repr(e))
            break
        new_true = sorted(v for v in model if 1 <= v <= 400)
        H = sorted(perm[v - 1] for v in new_true)
        ok = len(H) == 100 and len(set(H)) == 100
        loads = Counter()
        for l in H:
            for p in lines[l]:
                loads[p] += 1
        ok = ok and dict(loads) == {2: 400}
        mask = sum(1 << l for l in H)
        assert mask not in known, "worker returned explicitly blocked mask!"
        rec = {"tag": a.tag, "solver": a.solver, "seed": a.seed, "perm": a.perm, "rndphase": a.rndphase,
               "shuffle": a.shuffle, "idx": idx, "time": time.time(), "solve_elapsed": round(solve_elapsed, 3),
               "total_elapsed": round(time.time() - t0, 3), "hex": format(mask, "0100x"), "lines": H,
               "valid": bool(ok), "loads": {str(k): v for k, v in sorted(loads.items())}, "profile": profile(lines, H)}
        with open(jsonpath, "a", encoding="utf-8") as jf:
            jf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log(f"MODEL idx={idx} valid={ok} size={len(H)} loads={dict(sorted(loads.items()))} solve_elapsed={solve_elapsed:.2f} total_elapsed={time.time()-t0:.2f} profile={rec['profile']} hex=0x{rec['hex']}")
        # persistent incremental no-good for this model (in worker variable numbering)
        no_good = [-v for v in new_true]
        solver.add_clause(no_good)
        idx += 1
    try:
        solver.delete()
    except Exception:
        pass
    log(f"DONE models={idx} total={time.time()-t0:.2f}")


if __name__ == "__main__":
    main()
