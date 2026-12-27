"""One incremental CaDiCaL195 portfolio worker with shared orbit registry.

Loads all 286 generated known H-orbits (37,296 explicit member blocking
clauses) plus the pure residual exact-cover CNF. Any SAT model therefore is
outside the generated known-six census; it is fully geometry-validated and
published to the shared registry, where the classifier picks it up.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from common import *  # noqa

from pysat.solvers import Cadical195


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker-id", required=True)
    args = ap.parse_args()
    wid = args.worker_id
    specs = json.loads((RUN / "worker_specs.json").read_text(encoding="utf-8"))
    spec = next(x for x in specs if x["worker_id"] == wid)
    run_meta = load_run_meta()
    START_EPOCH = float(run_meta["start_epoch"])
    STOP_EPOCH = float(run_meta["stop_epoch"])
    evpath = RUN / f"events_{wid}.jsonl"
    evf = open(evpath, "a", encoding="utf-8", buffering=1, newline="\n")

    def emit(kind, **kw):
        rec = {"kind": kind, "worker": wid, "pid": os.getpid(),
               "wall_time": now_iso(), "wall_epoch": round(time.time(), 3),
               "elapsed_s": round(time.time() - START_EPOCH, 3)}
        rec.update(kw)
        evf.write(json.dumps(rec, sort_keys=True) + "\n")
        evf.flush()
        print(f"[{wid} {rec['elapsed_s']:8.2f}s] {kind} " +
              " ".join(f"{k}={v}" for k, v in kw.items()), flush=True)

    t_setup = time.time()
    emit("WORKER_START", budget=spec.get("budget", 0), phases=spec.get("phases"),
         seed=spec.get("seed"), config=json.dumps(spec.get("config", {}), sort_keys=True))
    try:
        cnf = load_cnf()
        with open(KNOWN_MEMBERS, "r", encoding="utf-8") as f:
            member_hexes = [ln.strip() for ln in f if ln.strip()]
        assert len(member_hexes) == 37296, len(member_hexes)
        blocks = []
        for hx in member_hexes:
            sel = mask_to_sel(int(hx, 16))
            assert len(sel) == 96, (hx, len(sel))
            blocks.append([-v for v in sel])
        # All 286 known keys are preblocked; seen_keys prevents re-adding or duplicates.
        seen_keys = set()
        with open(KNOWN_ORBITS, "r", encoding="utf-8") as f:
            for ln in f:
                if ln.startswith("#") or not ln.strip():
                    continue
                seen_keys.add(ln.split("\t")[1])
        assert len(seen_keys) == 286, len(seen_keys)

        s = Cadical195(use_timer=True)
        cfg = dict(spec.get("config", {}))
        if cfg:
            s.configure({k: int(v) for k, v in cfg.items()})
            emit("CONFIGURED", config=json.dumps(cfg, sort_keys=True))
        for cl in cnf:
            ok = s.add_clause(cl)
            assert ok is not False
        for cl in blocks:
            ok = s.add_clause(cl)
            assert ok is not False
        emit("LOADED", cnf_clauses=len(cnf), known_orbits_preblocked=len(seen_keys),
             known_member_blocks=len(blocks), nvars=NV,
             setup_s=round(time.time() - t_setup, 3),
             nof_clauses=s.nof_clauses())

        def phase_literals():
            mode = spec.get("phases", "y0")
            p = float(spec.get("phase_p", 0.258))
            rng = np.random.default_rng(int(spec.get("phase_seed", 1000 + int(spec.get("seed", 0)) * 977)))
            vals = rng.random(NV)
            if mode == "y0":
                return [v if v in Y0_VARS else -v for v in range(1, NV + 1)]
            if mode == "inverse_y0":
                return [-v if v in Y0_VARS else v for v in range(1, NV + 1)]
            if mode == "random":
                return [v if vals[v - 1] < p else -v for v in range(1, NV + 1)]
            if mode == "random_sign":
                return [v if vals[v - 1] < 0.5 else -v for v in range(1, NV + 1)]
            if mode == "all_true":
                return list(range(1, NV + 1))
            if mode == "all_false":
                return [-v for v in range(1, NV + 1)]
            raise ValueError(f"unknown phases mode {mode}")

        phase_lits = phase_literals()
        s.set_phases(phase_lits)
        emit("PHASES_SET", phases=spec.get("phases"), phase_p=spec.get("phase_p"),
             n_positive_hint=sum(1 for x in phase_lits if x > 0),
             y0_overlap_hint=sum(1 for v in range(1, NV + 1)
                                 if ((phase_lits[v - 1] > 0) == (v in Y0_VARS))))

        def sync_registry(where):
            """Poll shared registry after a solve; add blocks for newly published orbits."""
            rows = read_registry_locked()
            added = []
            for row in rows:
                key = row["key_hex"]
                if key in seen_keys:
                    continue
                raw_mask = int(row["raw_hex"], 16)
                o = validated_orbit(raw_mask)
                assert o["key_hex"] == key, ("registry key mismatch", key, o["key_hex"])
                assert o["orbit_size"] == int(row["orbit_size"])
                assert o["stab_order"] == int(row["stab_order"])
                for mem in o["members"]:
                    ok = s.add_clause([-v for v in mem])
                    assert ok is not False
                seen_keys.add(key)
                added.append({"key_hex": key, "orbit_id": row["orbit_id"],
                              "raw_hex": row["raw_hex"], "orbit_size": o["orbit_size"],
                              "worker_source": row["worker"]})
            if added:
                emit("REGISTRY_SYNC", where=where, added=added,
                     known_plus_new_blocks=len(seen_keys))
            return added

        def add_local_blocks(o):
            key = o["key_hex"]
            if key in seen_keys:
                return False
            for mem in o["members"]:
                ok = s.add_clause([-v for v in mem])
                assert ok is not False
            seen_keys.add(key)
            return True

        def alert_file(name, obj):
            try:
                CLS.mkdir(parents=True, exist_ok=True)
                p = CLS / name
                p.write_text(json.dumps(obj, indent=1), encoding="utf-8")
            except Exception:
                pass

        def process_sat_model(solve_s, solve_kind):
            """Validate model, classify-or-publish relative to shared registry."""
            model = s.get_model()
            sel = sorted(lit for lit in model if 1 <= lit <= NV)
            full_mask = validate_sel(sel)
            o = validated_orbit(full_mask)
            osize = o["orbit_size"]
            stab = o["stab_order"]
            key = o["key_hex"]
            assert osize in (36, 72, 144) and H_ORDER % osize == 0
            emit("MODEL_VALIDATED", raw_hex=o["raw_hex"], key_hex=key,
                 orbit_size=osize, stab_order=stab, sel_count=len(sel),
                 all_orbit_members_geometry_valid=True, solve_kind=solve_kind,
                 solve_s=round(solve_s, 4))
            # Publish atomically: lock -> re-read -> append only if distinct.
            with registry_lock():
                rows = read_registry()
                reg_keys = {r["key_hex"] for r in rows}
                if key in reg_keys:
                    status = "DUPLICATE_ALREADY_REGISTERED"
                    existing = next(r for r in rows if r["key_hex"] == key)
                    new_id = existing["orbit_id"]
                    existing_worker = existing["worker"]
                else:
                    new_id = len(rows) + 1
                    existing_worker = None
                    append_registry_row([
                        new_id, key, o["raw_hex"], osize, stab, wid, now_iso(),
                        f"{time.time() - START_EPOCH:.4f}", f"{solve_s:.4f}", "PENDING",
                    ])
                    status = "NEW_ORBIT_REGISTERED"
            was_unseen = key not in seen_keys
            if was_unseen:
                add_local_blocks(o)
            emit("ORBIT_OUTCOME", status=status, orbit_id=new_id, key_hex=key,
                 raw_hex=o["raw_hex"], orbit_size=osize, stab_order=stab,
                 previously_seen_locally=not was_unseen,
                 registered_by_other_worker=existing_worker,
                 solve_s=round(solve_s, 4), solve_kind=solve_kind)
            if not was_unseen and status == "DUPLICATE_ALREADY_REGISTERED":
                # A model of an already-blocked orbit is a soundness anomaly.
                obj = {"kind": "BLOCKED_REFOUND_ANOMALY", "worker": wid,
                       "wall_time": now_iso(), "raw_hex": o["raw_hex"], "key_hex": key,
                       "orbit_id": new_id, "worker_registered": existing_worker}
                emit("BLOCKED_REFOUND_ANOMALY", raw_hex=o["raw_hex"], key_hex=key,
                     orbit_id=new_id)
                alert_file(f"ALERT_BLOCKED_REFOUND_{wid}.json", obj)
            if status == "NEW_ORBIT_REGISTERED":
                summary = json.loads((EXP / "known_summary.json").read_text())
                alert_file(f"NEW_{new_id}_{wid}.json", {
                    "kind": "NEW_ORBIT_OUTSIDE_GENERATED286", "orbit_id": new_id,
                    "worker": wid, "wall_time": now_iso(),
                    "raw_hex": o["raw_hex"], "key_hex": key,
                    "orbit_size": osize, "stab_order": stab, "solve_s": solve_s,
                    "known_raw_before": summary["generated286"]["n_raw_members"],
                    "classification": "PENDING",
                })
            return status

        sync_registry("startup")
        n_sat = n_unknown_chunks = n_unsat = n_new = n_dup = 0
        chunk_conflicts_cum = 0
        while True:
            now = time.time()
            if now >= STOP_EPOCH:
                emit("EXIT_DEADLINE_BEFORE_SOLVE", chunks=n_unknown_chunks, new_orbits=n_new,
                     duplicates=n_dup, sat_models=n_sat)
                break
            mode = spec.get("chunk_mode", "unbounded")
            ts = time.time()
            total_solve_s = 0.0
            if mode == "unbounded":
                try:
                    res = s.solve()
                except Exception as e:
                    emit("SOLVER_EXCEPTION", error=repr(e))
                    alert_file(f"ALERT_SOLVER_ERROR_{wid}.json",
                               {"worker": wid, "error": repr(e), "trace": traceback.format_exc()})
                    raise
                total_solve_s = time.time() - ts
                solve_kind = "unbounded"
            else:
                budget = int(spec.get("budget", 100000))
                res = None
                solve_kind = "chunked"
                rephase = bool(spec.get("rephase_each", 0))
                while True:
                    if time.time() >= STOP_EPOCH:
                        res = "DEADLINE"
                        break
                    if rephase and n_unknown_chunks > 0:
                        s.set_phases(phase_lits)
                    s.conf_budget(budget)
                    tchunk = time.time()
                    res = s.solve_limited([], False)
                    dt = time.time() - tchunk
                    total_solve_s += dt
                    if res is None:
                        n_unknown_chunks += 1
                        st = s.accum_stats()
                        emit("CHUNK_UNKNOWN", chunk_idx=n_unknown_chunks, budget=budget,
                             chunk_wall_s=round(dt, 4), total_solve_s=round(total_solve_s, 3),
                             conflicts_total=st.get("conflicts"),
                             decisions_total=st.get("decisions"),
                             restarts_total=st.get("restarts"), rephase_each=rephase)
                        sync_registry(f"after_chunk_{n_unknown_chunks}")
                        continue
                    break
                if res == "DEADLINE":
                    emit("EXIT_DEADLINE_IN_CHUNK", chunks=n_unknown_chunks, new_orbits=n_new,
                         duplicates=n_dup, sat_models=n_sat)
                    break
            st = s.accum_stats() if res is not None else {}
            if res is True:
                n_sat += 1
                emit("SOLVE_SAT", solve_kind=solve_kind, solve_s=round(total_solve_s, 4),
                     conflicts_total=st.get("conflicts"), decisions_total=st.get("decisions"),
                     chunks=n_unknown_chunks, n_sat=n_sat)
                outcome = process_sat_model(total_solve_s, solve_kind)
                if outcome == "NEW_ORBIT_REGISTERED":
                    n_new += 1
                else:
                    n_dup += 1
                sync_registry("after_sat")
                continue
            if res is False:
                n_unsat += 1
                emit("UNSAT_FULL_286", solve_kind=solve_kind, solve_s=round(total_solve_s, 4),
                     conflicts_total=st.get("conflicts"), decisions_total=st.get("decisions"),
                     known_orbits_blocked=len(seen_keys),
                     known_plus_new_raw_blocked_expected="37296 + discovered new raw")
                alert_file(f"ALERT_UNSAT_FULL_{wid}.json", {
                    "kind": "UNSAT_FULL_GENERATED286_PREBLOCKED", "worker": wid,
                    "wall_time": now_iso(), "elapsed_s": time.time() - START_EPOCH,
                    "solve_s": total_solve_s, "known_orbits_blocked": len(seen_keys),
                    "registry_new_orbits": len(seen_keys) - 286,
                    "stats": st, "solve_kind": solve_kind,
                })
                break
            # Unknown only if something unexpected.
            emit("SOLVE_UNEXPECTED_RESULT", result=repr(res))
            break
        emit("WORKER_EXIT", new_orbits=n_new, duplicates=n_dup, sat_models=n_sat,
             unsat=n_unsat, chunks=n_unknown_chunks, known_plus_new_orbits=len(seen_keys))
    except Exception as e:
        emit("WORKER_FATAL", error=repr(e), trace=traceback.format_exc())
        try:
            alert_file(f"ALERT_WORKER_FATAL_{wid}.json",
                       {"worker": wid, "error": repr(e), "trace": traceback.format_exc()})
        except Exception:
            pass
        raise
    finally:
        evf.close()


if __name__ == "__main__":
    main()
