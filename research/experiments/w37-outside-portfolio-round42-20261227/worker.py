"""Independent SAT portfolio worker for full286 outside-known decision.

Loads scratch/outside-portfolio-round42/full286.cnf (20,712 residual clauses +
37,296 known-member blocking clauses). Emits JSONL events and atomically saves
SAT/UNSAT evidence under scratch/outside-portfolio-round42/. Never edits tracked files.
"""
from __future__ import annotations
import argparse, hashlib, json, os, sys, time, traceback
from pathlib import Path

EXP = Path(__file__).resolve().parent
EVENTS = EXP / "events"
ALERTS = EXP / "alerts"
PROOFS = EXP / "proofs"
SOLUTIONS = EXP / "solutions"
LOGS = EXP / "logs"

def now_iso():
    return __import__("datetime").datetime.now().astimezone().isoformat(timespec="milliseconds")

def write_json_atomic(path, obj):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1))
    os.replace(tmp, path)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    args = ap.parse_args()
    wid = args.id
    for d in (EVENTS, ALERTS, PROOFS, SOLUTIONS, LOGS):
        d.mkdir(parents=True, exist_ok=True)
    specs = json.loads((EXP / "portfolio.json").read_text())
    spec = next(x for x in specs if x["id"] == wid)
    run_meta = json.loads((EXP / "run_meta.json").read_text())
    START_EPOCH = float(run_meta["start_epoch"])
    STOP_EPOCH = float(run_meta["stop_epoch"])
    evf = open(EVENTS / f"{wid}.jsonl", "a", encoding="utf-8", buffering=1, newline="\n")
    t0 = time.time()

    def emit(kind, **kw):
        rec = {"kind": kind, "id": wid, "pid": os.getpid(), "wall_time": now_iso(),
               "wall_epoch": round(time.time(), 3), "elapsed_s": round(time.time() - START_EPOCH, 3)}
        rec.update(kw)
        evf.write(json.dumps(rec, sort_keys=True) + "\n")
        evf.flush()
        print(f"[{wid} {rec['elapsed_s']:8.2f}s] {kind} " + " ".join(f"{k}={v}" for k, v in kw.items()), flush=True)

    emit("WORKER_START", solver=spec["solver"], proof=spec.get("with_proof", False),
         config=json.dumps(spec.get("config", {}), sort_keys=True), phases=spec.get("phases"),
         chunk_budget=spec.get("chunk_budget", 0))

    # Load full CNF and verify exact SHA/header.
    raw = (EXP / "full286.cnf").read_bytes()
    meta = json.loads((EXP / "full286_meta.json").read_text())
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == meta["full_cnf_sha256"], "full CNF SHA mismatch"
    lines = raw.decode("ascii").splitlines()
    hdr = lines[0].split()
    NV = int(meta["nvars"]); NCL = int(meta["nclauses"])
    assert hdr == ["p", "cnf", str(NV), str(NCL)] and NCL == 58008
    clauses = [[int(x) for x in ln.split()[:-1]] for ln in lines[1:]]
    assert len(clauses) == NCL
    assert len(clauses[:20712]) == 20712 and len(clauses[20712:]) == 37296
    lines_geom = meta["lines"]; cand = meta["cand"]
    LINES = [tuple(x) for x in lines_geom]
    y0 = set(meta["y0_residual_vars"])

    def phase_literals():
        mode = spec.get("phases", "y0")
        p = float(spec.get("phase_p", 0.258))
        rs = int(spec.get("phase_seed", 1000 + int(spec.get("seed", 0)) * 977 + 17))
        import numpy as np
        rng = np.random.default_rng(rs)
        vals = rng.random(NV)
        if mode == "y0":
            return [v if v in y0 else -v for v in range(1, NV + 1)]
        if mode == "inverse_y0":
            return [-v if v in y0 else v for v in range(1, NV + 1)]
        if mode == "random":
            return [v if vals[v - 1] < p else -v for v in range(1, NV + 1)]
        if mode == "random_sign":
            return [v if vals[v - 1] < 0.5 else -v for v in range(1, NV + 1)]
        if mode == "all_true":
            return list(range(1, NV + 1))
        if mode == "all_false":
            return [-v for v in range(1, NV + 1)]
        if mode == "none":
            return None
        raise ValueError(f"unknown phases mode {mode}")

    from pysat import solvers as S
    Cls = getattr(S, spec["solver"])
    proof = bool(spec.get("with_proof", False))
    t_setup = time.time()
    s = None
    try:
        kwargs = {"use_timer": True}
        if proof:
            kwargs["with_proof"] = True
        s = Cls(**kwargs)
        cfg = dict(spec.get("config", {}))
        if cfg:
            if not hasattr(s, "configure"):
                raise RuntimeError(f"{spec['solver']} wrapper has no configure()")
            s.configure({k: int(v) for k, v in cfg.items()})
            emit("CONFIGURED", config=json.dumps(cfg, sort_keys=True))
        for cl in clauses:
            ok = s.add_clause(cl)
            assert ok is not False, "add_clause returned False while loading"
        try:
            nload = s.nof_clauses()
        except Exception:
            nload = None
        emit("LOADED", clauses_loaded=NCL, nof_clauses=nload, nvars=NV,
             setup_s=round(time.time() - t_setup, 3), cnf_sha256=sha)

        pl = phase_literals()
        if pl is not None:
            if hasattr(s, "set_phases"):
                try:
                    s.set_phases(pl)
                    emit("PHASES_SET", phases=spec.get("phases"), n_positive=int(sum(1 for x in pl if x > 0)),
                         y0_agree=int(sum(1 for v in range(1, NV + 1) if ((pl[v - 1] > 0) == (v in y0)))))
                except Exception as e:
                    emit("PHASES_UNSUPPORTED", error=repr(e))
            else:
                emit("PHASES_UNSUPPORTED", error="no set_phases method")

        def validate_model(literals):
            """Validate against original 58,008 CNF plus independent geometry."""
            ms = set(literals)
            # Every variable 1..372 must be assigned exactly once; all clauses satisfiable.
            sel = sorted(abs(l) for l in ms if 1 <= abs(l) <= NV and l > 0)
            violated = []
            unsat_count = 0
            for ci, cl in enumerate(clauses):
                if not any(l in ms for l in cl):
                    unsat_count += 1
                    if len(violated) < 5:
                        violated.append(ci)
            mask = 0
            for L in meta["anchor_lines"]:
                assert (not any(abs(l) == 0 for l in ms))
                mask |= 1 << L
            assert len(sel) == 96 and len(set(sel)) == 96, ("selected count", len(sel))
            for v in sel:
                L = cand[v - 1]
                assert (mask >> L) & 1 == 0
                mask |= 1 << L
            loads = [0] * 400
            for L in range(400):
                if (mask >> L) & 1:
                    for p in LINES[L]:
                        loads[p] += 1
            res = {
                "selected_vars_count": len(sel), "selected_vars": sel,
                "full_mask_hex": f"{mask:0100x}", "n_lines": mask.bit_count(),
                "load_hist": {str(k): loads.count(k) for k in sorted(set(loads))},
                "anchored_all4": all((mask >> L) & 1 for L in meta["anchor_lines"]),
                "cnf_clauses_unsatisfied": unsat_count, "violated_clause_indices": violated,
                "cnf_assignment_len": len(ms),
                "all_400_loads_exact2": all(x == 2 for x in loads),
                "valid_anchored_2cover": unsat_count == 0 and len(sel) == 96 and mask.bit_count() == 100 and all(x == 2 for x in loads),
                "blocked_member": tuple(sel) in blocked_sel_set if blocked_sel_set is not None else None,
            }
            return res

        blocked_sel_set = None
        if spec["solver"] in ("Cadical195", "Cadical300", "Cadical153", "Cadical103") and spec.get("_validation_blocks", True):
            # Build blocked member lookup only from the blocking clauses in-memory (first 20712 are residual).
            blocked_sel_set = {tuple(sorted(-x for x in cl)) for cl in clauses[20712:]}
            assert len(blocked_sel_set) == 37296

        # Main solve loop
        chunk_budget = int(spec.get("chunk_budget", 0))
        res = None
        solve_kind = "chunked" if chunk_budget > 0 else "unbounded"
        n_chunks = 0
        t_solve = time.time()
        if chunk_budget > 0:
            while True:
                if time.time() >= STOP_EPOCH:
                    emit("EXIT_DEADLINE_IN_CHUNK", chunks_completed=n_chunks,
                         elapsed_s=round(time.time() - START_EPOCH, 3), proof=proof)
                    break
                try:
                    s.conf_budget(chunk_budget)
                except Exception as e:
                    emit("BUDGET_UNSUPPORTED_FALLBACK_UNBOUNDED", error=repr(e))
                    solve_kind = "unbounded_after_budget_error"
                    chunk_budget = 0
                    break
                tc = time.time()
                try:
                    r = s.solve_limited([], False)
                except TypeError:
                    r = s.solve_limited()
                dt = time.time() - tc
                n_chunks += 1
                st = {}
                try:
                    st = s.accum_stats()
                except Exception:
                    pass
                if r is None:
                    emit("CHECKPOINT_UNKNOWN", chunk_idx=n_chunks, chunk_wall_s=round(dt, 4),
                         total_solve_s=round(time.time() - t_solve, 3), conflicts_total=st.get("conflicts"),
                         decisions_total=st.get("decisions"), restarts_total=st.get("restarts"),
                         propagations_total=st.get("propagations"), proof=proof)
                    continue
                res = r
                break
        if chunk_budget == 0 and res is None and time.time() < STOP_EPOCH:
            emit("SOLVE_START_UNBOUNDED", proof=proof)
            try:
                res = s.solve()
            except Exception as e:
                emit("SOLVE_EXCEPTION", error=repr(e), trace=traceback.format_exc())
                raise
        solve_s = time.time() - t_solve
        st = {}
        try:
            st = s.accum_stats()
        except Exception:
            pass
        if res is True:
            model = s.get_model()
            info = validate_model(model)
            info.update({"id": wid, "solver": spec["solver"], "wall_time": now_iso(),
                         "solve_s": round(solve_s, 4), "chunks": n_chunks, "stats": st,
                         "config": spec.get("config", {}), "phases": spec.get("phases"),
                         "proof_enabled": proof})
            path = SOLUTIONS / f"SAT_{wid}.json"
            write_json_atomic(path, info)
            emit("SOLVE_SAT", solve_s=round(solve_s, 4), chunks=n_chunks, stats=st,
                 valid=info["valid_anchored_2cover"], n_lines=info["n_lines"],
                 load_hist=json.dumps(info["load_hist"], sort_keys=True),
                 blocked_member=info["blocked_member"], mask=info["full_mask_hex"])
            if info["valid_anchored_2cover"] and not info["blocked_member"]:
                alert = {"kind": "SAT_OUTSIDE_KNOWN286", "id": wid, "wall_time": now_iso(),
                         "mask_hex": info["full_mask_hex"], "selected_vars": info["selected_vars"],
                         "solve_s": round(solve_s, 4), "stats": st, "solver": spec["solver"]}
                write_json_atomic(ALERTS / f"SAT_OUTSIDE_{wid}.json", alert)
                emit("ALERT_SAT_OUTSIDE_KNOWN", alert_path=str(ALERTS / f"SAT_OUTSIDE_{wid}.json"), mask=info["full_mask_hex"])
                (EXP / "STOP_NOW.txt").write_text("SAT_OUTSIDE_KNOWN " + wid + "\n")
            elif info["valid_anchored_2cover"] and info["blocked_member"]:
                write_json_atomic(ALERTS / f"ANOMALY_BLOCKED_MEMBER_SAT_{wid}.json", info)
                emit("ANOMALY_BLOCKED_MEMBER_SAT")
                (EXP / "STOP_NOW.txt").write_text("ANOMALY_BLOCKED_MEMBER_SAT " + wid + "\n")
            else:
                write_json_atomic(ALERTS / f"ANOMALY_INVALID_SAT_{wid}.json", info)
                emit("ANOMALY_INVALID_SAT")
                (EXP / "STOP_NOW.txt").write_text("ANOMALY_INVALID_SAT " + wid + "\n")
        elif res is False:
            info = {"id": wid, "solver": spec["solver"], "wall_time": now_iso(), "solve_s": round(solve_s, 4),
                    "chunks": n_chunks, "stats": st, "config": spec.get("config", {}),
                    "phases": spec.get("phases"), "proof_enabled": proof,
                    "nclauses": NCL, "nvars": NV, "cnf_sha256": sha}
            emit("SOLVE_UNSAT", solve_s=round(solve_s, 4), chunks=n_chunks, stats=st, proof=proof)
            if proof:
                try:
                    plines = s.get_proof()
                    if isinstance(plines, bytes):
                        data = plines
                    else:
                        data = ("\n".join(str(x) for x in plines) + "\n").encode("utf-8")
                    pp = PROOFS / f"{wid}.drat"
                    pp.write_bytes(data)
                    info.update({"proof_path": str(pp), "proof_bytes": len(data),
                                 "proof_sha256": hashlib.sha256(data).hexdigest()})
                    emit("PROOF_SAVED", proof_path=str(pp), proof_bytes=len(data),
                         proof_sha256=info["proof_sha256"])
                except Exception as e:
                    info["proof_error"] = repr(e)
                    emit("PROOF_SAVE_ERROR", error=repr(e))
            write_json_atomic(ALERTS / f"UNSAT_{wid}.json", info)
            emit("ALERT_UNSAT_FULL286", alert_path=str(ALERTS / f"UNSAT_{wid}.json"))
            (EXP / "STOP_NOW.txt").write_text("UNSAT " + wid + "\n")
        else:
            emit("EXIT_DEADLINE_OR_UNKNOWN", res=repr(res), elapsed_s=round(time.time() - START_EPOCH, 3))
        emit("WORKER_EXIT", chunks=n_chunks, solver=spec["solver"], proof=proof)
    except Exception as e:
        emit("WORKER_FATAL", error=repr(e), trace=traceback.format_exc())
        raise
    finally:
        try:
            if s is not None:
                s.delete()
        except Exception:
            pass
        evf.close()

if __name__ == "__main__":
    main()
