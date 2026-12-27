"""Build registry_final.tsv, summary.json, timeline.tsv from live run artifacts."""
from __future__ import annotations

import collections
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa


def main():
    t0 = time.time()
    meta = load_run_meta()
    start_epoch = float(meta["start_epoch"])
    stop_epoch = float(meta["stop_epoch"])
    now = time.time()
    known_summary = json.loads((EXP / "known_summary.json").read_text(encoding="utf-8"))
    specs = json.loads((RUN / "worker_specs.json").read_text(encoding="utf-8"))
    rows = read_registry()
    known_rows = [r for r in rows if int(r["orbit_id"]) <= 286]
    new_rows = [r for r in rows if int(r["orbit_id"]) > 286]
    assert len(known_rows) == 286, len(known_rows)
    # Registry integrity checks.
    keys = [r["key_hex"] for r in rows]
    assert len(keys) == len(set(keys)), "duplicate key in registry"
    for r in new_rows:
        assert len(r["raw_hex"]) == 100 and int(r["raw_hex"], 16).bit_count() == 100
        assert r["orbit_size"] in ("36", "72", "144")
        assert int(r["stab_order"]) == 144 // int(r["orbit_size"])

    cls_rows = read_classification()
    cls_by_id = {str(c["orbit_id"]): c for c in cls_rows}
    lab_counts = collections.Counter(c["status"] for c in cls_rows)
    alerts = []
    if ALERTS.exists():
        for ln in ALERTS.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                try:
                    alerts.append(json.loads(ln))
                except Exception:
                    alerts.append({"unparsed": ln})

    # Worker events.
    worker_stats = []
    all_events = []
    for spec in specs:
        wid = spec["worker_id"]
        evpath = RUN / f"events_{wid}.jsonl"
        ev = []
        if evpath.exists():
            for ln in evpath.read_text(encoding="utf-8").splitlines():
                if ln.strip():
                    try:
                        ev.append(json.loads(ln))
                    except Exception:
                        pass
        all_events.extend(ev)
        kinds = collections.Counter(e["kind"] for e in ev)
        outcomes = [e for e in ev if e["kind"] == "ORBIT_OUTCOME"]
        own_new = [e for e in outcomes if e["status"] == "NEW_ORBIT_REGISTERED"]
        dup = [e for e in outcomes if e["status"] == "DUPLICATE_ALREADY_REGISTERED"]
        chunk_events = [e for e in ev if e["kind"] == "CHUNK_UNKNOWN"]
        sat_events = [e for e in ev if e["kind"] == "SOLVE_SAT"]
        unsat_events = [e for e in ev if e["kind"] == "UNSAT_FULL_286"]
        loaded = next((e for e in ev if e["kind"] == "LOADED"), None)
        models = [e for e in ev if e["kind"] == "MODEL_VALIDATED"]
        last = ev[-1] if ev else None
        max_conf = 0
        max_dec = 0
        solve_wall_sum = 0.0
        max_chunk_wall = 0.0
        for e in chunk_events:
            max_conf = max(max_conf, int(e.get("conflicts_total") or 0))
            max_dec = max(max_dec, int(e.get("decisions_total") or 0))
            max_chunk_wall = max(max_chunk_wall, float(e.get("chunk_wall_s") or 0))
            solve_wall_sum = max(solve_wall_sum, float(e.get("total_solve_s") or 0))
        for e in sat_events + unsat_events:
            max_conf = max(max_conf, int(e.get("conflicts_total") or 0))
            max_dec = max(max_dec, int(e.get("decisions_total") or 0))
            solve_wall_sum = max(solve_wall_sum, float(e.get("solve_s") or 0))
        first_model_elapsed = min((float(e["elapsed_s"]) for e in outcomes), default=None)
        worker_stats.append({
            "worker_id": wid, "spec": spec,
            "pid": (loaded or ev[0]).get("pid") if ev else None,
            "loaded": bool(loaded),
            "setup_s": loaded.get("setup_s") if loaded else None,
            "cnf_clauses": loaded.get("cnf_clauses") if loaded else None,
            "known_member_blocks_preloaded": loaded.get("known_member_blocks") if loaded else None,
            "event_counts": dict(kinds),
            "solve_attempts_sat_or_unsat": len(sat_events) + len(unsat_events),
            "sat_models_validated": len(models),
            "own_new_orbits_registered": len(own_new),
            "duplicate_models_already_registered": len(dup),
            "unsat_full": len(unsat_events),
            "chunks_unknown": len(chunk_events),
            "max_chunk_wall_s": round(max_chunk_wall, 4),
            "max_conflicts_reported": max_conf,
            "max_decisions_reported": max_dec,
            "solve_wall_reported_s": round(solve_wall_sum, 4),
            "first_model_event_elapsed_s": first_model_elapsed,
            "blocked_refound_anomalies": kinds.get("BLOCKED_REFOUND_ANOMALY", 0),
            "fatal": kinds.get("WORKER_FATAL", 0),
            "last_event": {"kind": last["kind"], "elapsed_s": last["elapsed_s"],
                           "wall_time": last["wall_time"]} if last else None,
            "events_file": str(evpath),
            "stdout_log": str(RUN / f"{wid}.stdout.log"),
        })

    # Enriched final registry table.
    final_header = REGISTRY_HEADER + [
        "classified_status", "label", "direct_hit_step", "direct_max_steps",
        "spwalk_hit_step", "spwalk_max_steps", "terminal_label", "classifier_wall_s",
    ]
    timeline = []
    with open(EXP / "registry_final.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(final_header) + "\n")
        for r in rows:
            oid = str(r["orbit_id"])
            c = cls_by_id.get(oid)
            if c:
                extra = [c["status"], c["direct_label"] if c["direct_label"] != "MISS" else "-",
                         c["direct_hit_step"], c["direct_max_steps"], c["spwalk_hit_step"],
                         c["spwalk_max_steps"], c["terminal_label"], c["classifier_wall_s"]]
            else:
                extra = [r.get("classification", ""), "-", "-", "-", "-", "-", "-", "-"]
            f.write("\t".join([r[c] for c in REGISTRY_HEADER] + extra) + "\n")
            if int(r["orbit_id"]) > 286:
                timeline.append([
                    r["orbit_id"], r["key_hex"], r["raw_hex"], r["orbit_size"], r["stab_order"],
                    r["worker"], r["elapsed_s"], r["wall_time"], r["solve_s"],
                    c["status"] if c else "PENDING",
                    (c["direct_label"] if c else "-") or "-",
                    c["spwalk_hit_step"] if c else "-",
                    c["classifier_wall_s"] if c else "-",
                ])
    with open(EXP / "timeline.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("orbit_id\tkey_hex\traw_hex\torbit_size\tstab_order\tworker\tdiscovered_elapsed_s\twall_time\tsolve_s\tclassification_status\tlabel\tspwalk_hit_step\tclassifier_wall_s\n")
        for row in timeline:
            f.write("\t".join(map(str, row)) + "\n")

    new_count = len(new_rows)
    new_raw = sum(int(r["orbit_size"]) for r in new_rows)
    n_unsat = sum(1 for w in worker_stats if w["unsat_full"] > 0)
    anomalies = sum(1 for w in worker_stats if w["blocked_refound_anomalies"] > 0 or w["fatal"] > 0)
    total_fatal = sum(w["fatal"] for w in worker_stats)
    if n_unsat > 0:
        run_status = "UNSAT_FULL_REPORTED_BY_CADICAL195_AFTER_286_ORBIT_BLOCKS"
    elif new_count > 0:
        run_status = "BOUNDED_TIME_PARTIAL_NEW_ORBIT_OUTSIDE_GENERATED286_FOUND"
    else:
        run_status = "BOUNDED_TIME_NO_NEW_ORBIT_NO_UNSAT"
    if total_fatal > 0 or anomalies > 0:
        run_status += "_WITH_ANOMALIES"
    elapsed_to_stop = stop_epoch - start_epoch
    elapsed_at_finalize = now - start_epoch
    all_labels = collections.Counter(c["label"] for c in cls_rows if c["label"] != "MISS")
    miss_rows = [c for c in cls_rows if c["direct_label"] == "MISS" or c["spwalk_hit_step"] == "0"]
    summary = {
        "task": "task-196 round41 multi-seed shared-orbit portfolio, pivoted to full286 known census",
        "run_status": run_status,
        "unsat_full_reported_workers": [w["worker_id"] for w in worker_stats if w["unsat_full"] > 0],
        "anomalies": anomalies,
        "start_wall": meta["start_wall"], "stop_wall": meta["stop_wall"],
        "elapsed_planned_s": elapsed_to_stop,
        "elapsed_actual_wall_s": elapsed_at_finalize,
        "known_census_preblocked": {
            "n_H_orbits": 286, "n_raw_models": 37296,
            "orbit_size_hist": known_summary["generated286"]["orbit_size_hist"],
            "stab_order_hist": known_summary["generated286"]["stab_order_hist"],
            "label_orbits": known_summary["generated286"]["orbit_by_label"],
            "label_raw": known_summary["generated286"]["raw_by_label"],
            "independent_validation": known_summary["generated286"],
            "known91_subset": known_summary["subset"],
        },
        "new_orbits_outside_generated286": new_count,
        "new_raw_models_accounted": new_raw,
        "accounted_total_orbits": 286 + new_count,
        "accounted_total_raw": 37296 + new_raw,
        "rates": {
            "observed_new_orbits_per_s_wall": new_count / elapsed_to_stop,
            "observed_new_raw_per_s_wall": new_raw / elapsed_to_stop,
            "accounted_total_raw_per_s_wall_incl_preblocked": (37296 + new_raw) / elapsed_to_stop,
            "new_orbits_per_worker": new_count / len(specs),
            "note": "rates use planned wall window; new counts bounded by timeout/UNSAT, preblocked37296 is input not this run's discovery rate",
        },
        "solver_outcomes": {
            "workers_launched": len(specs), "workers_loaded": sum(1 for w in worker_stats if w["loaded"]),
            "workers_reported_unsat_full": n_unsat,
            "workers_with_sat_models": sum(1 for w in worker_stats if w["sat_models_validated"] > 0),
            "total_chunks_unknown": sum(w["chunks_unknown"] for w in worker_stats),
            "total_sat_models_validated": sum(w["sat_models_validated"] for w in worker_stats),
            "total_duplicate_models_already_registered": sum(w["duplicate_models_already_registered"] for w in worker_stats),
            "total_anomalies": anomalies, "total_fatal": total_fatal,
        },
        "classification": {
            "n_new_rows_classified": len(cls_rows), "n_new_rows_pending": new_count - len(cls_rows),
            "status_counts": dict(lab_counts), "label_counts": dict(all_labels),
            "rows_with_direct_or_spwalk_miss": len(miss_rows),
            "alerts_count": len(alerts),
            "alerts": alerts,
            "tools": "tracked classify_walk.c (targets10080_labels, max3M seed20261228) + tracked spwalk.c (known1428, max5M seed180302)",
        },
        "new_orbits": timeline,
        "workers": worker_stats,
        "files_sha256": {
            "registry.tsv": sha256_file(REGISTRY),
            "registry_final.tsv": sha256_file(EXP / "registry_final.tsv"),
            "timeline.tsv": sha256_file(EXP / "timeline.tsv"),
            "classification.tsv": sha256_file(CLASSIFICATION) if CLASSIFICATION.exists() else None,
            "known_orbits.tsv": sha256_file(KNOWN_ORBITS),
            "known_members.tsv": sha256_file(KNOWN_MEMBERS),
            "known_summary.json": sha256_file(EXP / "known_summary.json"),
            "tracked_CNF": sha256_file(CNF_PATH),
            "tracked_Hcand": H_SHA,
            "classify_walk.exe": sha256_file(BIN / "classify_walk.exe"),
            "spwalk.exe": sha256_file(BIN / "spwalk.exe"),
        },
        "finalize_elapsed_s": time.time() - t0,
    }
    (EXP / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(f"FINALIZED status={run_status} new_orbits={new_count} new_raw={new_raw} "
          f"unsat_workers={n_unsat} classified={len(cls_rows)} alerts={len(alerts)} "
          f"anomalies={anomalies} fatal={total_fatal}")


if __name__ == "__main__":
    main()
