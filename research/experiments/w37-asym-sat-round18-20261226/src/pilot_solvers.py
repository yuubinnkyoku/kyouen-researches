#!/usr/bin/env python3
"""Short pilot: which PySAT backends build and return a first model quickly?"""
from __future__ import annotations
import json, multiprocessing as mp, random, time
from pathlib import Path
from common import HERE, load_geometry, base_clauses


def try_solver(name, perm, rndphase, pt_lines, q):
    try:
        import pysat.solvers as ps
        clauses, pos = base_clauses(pt_lines, perm=perm, shuffle_rng=random.Random(12345))
        t0 = time.time()
        cls = getattr(ps, name, None)
        if cls is not None:
            try:
                s = cls(bootstrap_with=clauses)
            except Exception as e:
                q.put((name, "init1_fail", repr(e)[:150], 0, None)); return
            configs = []
            if name.startswith("Cadical"):
                configs = [{"seed": 777, "lucky": 0, "shuffle": 1}] if name == "Cadical195" else [{"seed": 777}]
            elif name.startswith("Glucose"):
                configs = [("rnd", 777)]
            for c in configs:
                try:
                    if isinstance(c, dict):
                        s.configure(c)
                    else:
                        s.set_rnd_seed(777); s.set_rnd_pol(True); s.set_rnd_init_act(True); s.set_rnd_freq(0.03)
                except Exception as e:
                    q.put((name, "tune_fail", repr(e)[:100], time.time() - t0, None))
            try:
                s.set_phases([v if rndphase[v - 1] else -v for v in range(1, 401)])
            except Exception:
                pass
            sat = s.solve()
            dt = time.time() - t0
            if sat:
                model = s.get_model()
                tru = sorted(v for v in model if 1 <= v <= 400)
                q.put((name, "SAT", "", dt, len(tru)))
                try:
                    s.add_clause([-v for v in tru])
                    t1 = time.time(); sat2 = s.solve()
                    q.put((name, "SAT2" if sat2 else "UNSAT2", "", time.time() - t1, None))
                except Exception as e:
                    q.put((name, "add_after_fail", repr(e)[:100], 0, None))
            else:
                q.put((name, "UNSAT" if sat is False else "UNKNOWN", "", dt, None))
            try: s.delete()
            except Exception: pass
        else:
            from pysat.solvers import Solver
            t0 = time.time()
            s = Solver(name=name, bootstrap_with=clauses)
            sat = s.solve()
            dt = time.time() - t0
            if sat:
                model = s.get_model(); tru = sorted(v for v in model if 1 <= v <= 400)
                q.put((name, "SAT", "", dt, len(tru)))
            else:
                q.put((name, "UNSAT" if sat is False else "UNKNOWN", "", dt, None))
            try:
                s.add_clause([-v for v in tru])
                t1 = time.time(); sat2 = s.solve()
                q.put((name, "SAT2" if sat2 else "UNSAT2", "", time.time() - t1, None))
            except Exception as e:
                q.put((name, "add_after_fail", repr(e)[:100], 0, None))
            try: s.delete()
            except Exception: pass
    except Exception as e:
        q.put((name, "EXC", repr(e)[:150], 0, None))


if __name__ == "__main__":
    LINES, PT_LINES = load_geometry()
    rng = random.Random(20261226)
    perm = list(range(400)); rng.shuffle(perm)
    rndphase = [rng.getrandbits(1) for _ in range(400)]
    names = ["Cadical195", "Cadical300", "Cadical153", "Cadical103", "Glucose42", "Glucose4",
             "Glucose41", "Glucose3", "MapleChrono", "MapleCM", "MapleSAT", "MergeSat3",
             "Lingeling", "MiniSat22", "Kissat404", "MiniSatGH"]
    q = mp.Queue()
    procs = {}
    for n in names:
        p = mp.Process(target=try_solver, args=(n, perm, rndphase, PT_LINES, q)); p.start(); procs[n] = p
    out = {}
    t0 = time.time()
    limit = 20.0
    while time.time() - t0 < limit and any(p.is_alive() for p in procs.values()):
        try:
            rec = q.get(timeout=0.2)
            out.setdefault(rec[0], []).append(rec)
            print(rec, flush=True)
        except Exception:
            pass
    for n, p in procs.items():
        if p.is_alive():
            print((n, "TIMEOUT_KILL", round(time.time() - t0, 1)), flush=True)
            p.terminate()
    for p in procs.values(): p.join(timeout=2)
    while not q.empty():
        rec = q.get(); out.setdefault(rec[0], []).append(rec); print(rec, flush=True)
    (HERE / "out" / "pilot_solvers.json").write_text(json.dumps(out, indent=1))
