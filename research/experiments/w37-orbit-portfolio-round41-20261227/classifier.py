"""Immediate positive orbit classification for new registry entries.

Runs BOTH tracked transvection-walk classifiers on each new raw representative:
  1. tracked round37 classify_walk.c with round37 targets10080_labeled.txt
     (O1..O6 labels; same tool/params as tracked round40);
  2. tracked round19 spwalk.c against round19 out/known1428_hex.txt
     (positive literal known1428 hit; terminal 100-line mask mapped to O1..O6
      through targets10080_labeled.txt).
Any MISS, label mismatch, or error is appended to classify/alerts.log
immediately (and manager prints it); status is never overstated.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa

TRANSVEctions = ROUND19 / "out/transvections.bin"
TARGETS = ROUND37 / "targets10080_labeled.txt"
KNOWN1428 = ROUND19 / "out/known1428_hex.txt"
DIRECT_EXE = BIN / "classify_walk.exe"
SPWALK_EXE = BIN / "spwalk.exe"
DIRECT_MAX = 3_000_000
DIRECT_SEED = 20261228
SPWALK_MAX = 5_000_000
SPWALK_SEED = 180302
THREADS = 2


def load_label_map():
    m = {}
    with open(TARGETS, "r", encoding="utf-8") as f:
        for ln in f:
            p = ln.split()
            if len(p) == 2 and len(p[0]) == 100:
                m[p[0]] = p[1]
    return m


def run_direct(hexes, tag, max_steps=DIRECT_MAX, seed=DIRECT_SEED, threads=THREADS, timeout=420):
    inp = CLS / f"direct_input_{tag}.hex"
    inp.write_text("\n".join(hexes) + "\n", encoding="utf-8")
    out = CLS / f"direct_output_{tag}.tsv"
    err = CLS / f"direct_stderr_{tag}.log"
    t0 = time.time()
    cp = subprocess.run([str(DIRECT_EXE), str(TRANSVEctions), str(TARGETS), str(inp),
                         str(max_steps), str(seed), str(threads), str(out)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        timeout=timeout)
    wall = time.time() - t0
    err.write_text(cp.stderr or "", encoding="utf-8")
    rows = []
    if out.exists():
        for ln in out.read_text(encoding="utf-8").splitlines():
            p = ln.split("\t")
            if len(p) == 5:
                rows.append({"idx": int(p[0]), "hit_step": int(p[1]),
                             "max_steps": int(p[2]), "label": p[3] if p[3] != "MISS" else None,
                             "hex": p[4]})
    return {"returncode": cp.returncode, "wall_s": wall, "rows": rows,
            "stderr": cp.stderr, "stdout": cp.stdout}


def run_spwalk(hexes, tag, max_steps=SPWALK_MAX, seed=SPWALK_SEED, threads=THREADS, timeout=420):
    inp = CLS / f"spwalk_input_{tag}.hex"
    inp.write_text("\n".join(hexes) + "\n", encoding="utf-8")
    out = CLS / f"spwalk_output_{tag}.stdout"
    err = CLS / f"spwalk_stderr_{tag}.log"
    t0 = time.time()
    cp = subprocess.run([str(SPWALK_EXE), str(TRANSVEctions), str(KNOWN1428), str(inp),
                         str(max_steps), str(seed), str(threads)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        timeout=timeout)
    wall = time.time() - t0
    out.write_text(cp.stdout or "", encoding="utf-8")
    err.write_text(cp.stderr or "", encoding="utf-8")
    rows = []
    for ln in (cp.stdout or "").splitlines():
        if not ln.startswith("SPWALK\t"):
            continue
        p = ln.split("\t")
        if len(p) < 6:
            continue
        hit = int(p[2])
        mx = int(p[3])
        lines = [int(x) for x in p[5].split()]
        terminal = None
        if hit > 0 and len(lines) == 100 and len(set(lines)) == 100 and all(0 <= L < 400 for L in lines):
            m = 0
            for L in lines:
                m |= 1 << L
            terminal = mask_to_hex(m)
        rows.append({"idx": int(p[1]), "hit_step": hit, "max_steps": mx,
                     "elapsed_ms": float(p[4]), "terminal_hex": terminal,
                     "terminal_lines": lines if hit > 0 else None})
    return {"returncode": cp.returncode, "wall_s": wall, "rows": rows,
            "stderr": cp.stderr, "stdout": cp.stdout}


def classify_one(orbit_id, raw_hex, label_map, known1428_set):
    """Run both walks for one raw representative; return full record."""
    cid = str(orbit_id)
    rec = {"orbit_id": cid, "raw_hex": raw_hex, "wall_time": now_iso(),
           "direct": {}, "spwalk": {}, "alerts": []}
    # Direct O1..O6 labeled walk.
    direct_label = None
    direct_hit = 0
    direct_max = 0
    try:
        dr = run_direct([raw_hex], cid)
        rec["direct"] = {k: v for k, v in dr.items() if k != "rows"}
        rec["direct"]["rows"] = dr["rows"]
        if dr["returncode"] != 0 or len(dr["rows"]) != 1:
            rec["alerts"].append({"kind": "DIRECT_RUN_ERROR", "returncode": dr["returncode"],
                                  "nrows": len(dr["rows"]), "stderr": dr["stderr"][-1000:]})
        else:
            r = dr["rows"][0]
            direct_label = r["label"]
            direct_hit = r["hit_step"]
            direct_max = r["max_steps"]
            if r["hex"] != raw_hex:
                rec["alerts"].append({"kind": "DIRECT_HEX_ECHO_MISMATCH", "echo": r["hex"]})
    except Exception as e:
        rec["direct"]["exception"] = repr(e)
        rec["alerts"].append({"kind": "DIRECT_EXCEPTION", "error": repr(e)})
        direct_max = DIRECT_MAX
    if direct_hit == 0 and not rec["alerts"]:
        rec["alerts"].append({"kind": "DIRECT_SPWALK_MISS_AGAINST_TARGETS10080",
                              "max_steps": direct_max})
    # Independent known1428 literal walk.
    sw_hit = 0
    sw_max = 0
    terminal_hex = None
    terminal_label = None
    try:
        sr = run_spwalk([raw_hex], cid)
        rec["spwalk"] = {k: v for k, v in sr.items() if k != "rows"}
        rec["spwalk"]["rows"] = sr["rows"]
        if sr["returncode"] != 0 or len(sr["rows"]) != 1:
            rec["alerts"].append({"kind": "SPWALK_RUN_ERROR", "returncode": sr["returncode"],
                                  "nrows": len(sr["rows"]), "stderr": sr["stderr"][-1000:]})
        else:
            r = sr["rows"][0]
            sw_hit = r["hit_step"]
            sw_max = r["max_steps"]
            if sw_hit > 0:
                terminal_hex = r["terminal_hex"]
                if terminal_hex is None or terminal_hex not in known1428_set:
                    rec["alerts"].append({"kind": "SPWALK_TERMINAL_INVALID",
                                          "terminal_hex": terminal_hex})
                else:
                    terminal_label = label_map.get(terminal_hex)
                    if terminal_label is None:
                        rec["alerts"].append({"kind": "SPWALK_TERMINAL_LABEL_UNMAPPED",
                                              "terminal_hex": terminal_hex})
    except Exception as e:
        rec["spwalk"]["exception"] = repr(e)
        rec["alerts"].append({"kind": "SPWALK_EXCEPTION", "error": repr(e)})
        sw_max = SPWALK_MAX
    if sw_hit == 0 and not any(a["kind"].endswith("_EXCEPTION") or a["kind"].endswith("_ERROR")
                               or a["kind"] in ("SPWALK_TERMINAL_INVALID", "SPWALK_TERMINAL_LABEL_UNMAPPED")
                               for a in rec["alerts"]):
        rec["alerts"].append({"kind": "LITERAL_SPWALK_MISS_AGAINST_KNOWN1428",
                              "max_steps": sw_max})

    # Status decision (never overstate).
    error_alerts = [a for a in rec["alerts"] if a["kind"].endswith(("_ERROR", "_EXCEPTION"))
                    or a["kind"] in ("DIRECT_HEX_ECHO_MISMATCH", "SPWALK_TERMINAL_INVALID",
                                     "SPWALK_TERMINAL_LABEL_UNMAPPED")]
    if error_alerts:
        status = "CLASSIFIER_ERROR"
    elif direct_label is not None and terminal_label is not None and direct_label != terminal_label:
        status = "LABEL_MISMATCH"
        rec["alerts"].append({"kind": "LABEL_MISMATCH", "direct_label": direct_label,
                              "terminal_label": terminal_label})
    elif direct_label is not None and terminal_label is not None:
        status = "KNOWN_ORBIT_BOTH_POSITIVE"
    elif direct_label is not None and sw_hit == 0:
        status = "KNOWN_DIRECT_POSITIVE_SPWALK_MISS"
    elif direct_label is None and terminal_label is not None:
        status = "KNOWN_VIA_KNOWN1428_DIRECT_MISS"
    elif direct_label is None and sw_hit == 0:
        status = "OUTSIDE_OR_UNCLASSIFIED_BOTH_MISS"
    else:
        status = "CLASSIFIER_UNKNOWN_STATE"
    rec["status"] = status
    rec["label"] = direct_label or terminal_label
    rec["direct_label"] = direct_label
    rec["direct_hit"] = direct_hit
    rec["direct_max"] = direct_max
    rec["spwalk_hit"] = sw_hit
    rec["spwalk_max"] = sw_max
    rec["terminal_hex"] = terminal_hex
    rec["terminal_label"] = terminal_label
    return rec


def alert_finalize(rec, writer_id="classifier"):
    """Append alert JSON line for any non-clean-positive or any MISS/mismatch/error."""
    kinds = {a["kind"] for a in rec["alerts"]}
    clean = rec["status"] == "KNOWN_ORBIT_BOTH_POSITIVE" and not kinds
    if clean:
        return
    if rec["status"] == "OUTSIDE_OR_UNCLASSIFIED_BOTH_MISS" or "DIRECT_SPWALK_MISS_AGAINST_TARGETS10080" in kinds or "LITERAL_SPWALK_MISS_AGAINST_KNOWN1428" in kinds:
        severity = "MISS_OR_OUTSIDE"
    elif rec["status"] in ("LABEL_MISMATCH", "CLASSIFIER_ERROR", "KNOWN_DIRECT_POSITIVE_SPWALK_MISS"):
        severity = "ANOMALY"
    else:
        severity = "ANOMALY"
    alert = {
        "kind": "ORBIT_CLASSIFICATION_ALERT", "severity": severity,
        "orbit_id": rec["orbit_id"], "raw_hex": rec["raw_hex"],
        "status": rec["status"], "direct_label": rec["direct_label"],
        "direct_hit_step": rec["direct_hit"], "direct_max_steps": rec["direct_max"],
        "spwalk_hit_step": rec["spwalk_hit"], "spwalk_max_steps": rec["spwalk_max"],
        "terminal_label": rec["terminal_label"], "terminal_hex": rec["terminal_hex"],
        "alerts": rec["alerts"], "wall_time": now_iso(),
    }
    CLS.mkdir(parents=True, exist_ok=True)
    with open(ALERTS, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(alert, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())
    (CLS / f"ALERT_ORBIT_{rec['orbit_id']}.json").write_text(json.dumps(alert, indent=1), encoding="utf-8")
    return alert


def main():
    CLS.mkdir(parents=True, exist_ok=True)
    label_map = load_label_map()
    known1428 = [x.strip() for x in KNOWN1428.read_text(encoding="utf-8").splitlines() if x.strip()]
    assert len(known1428) == 1428
    known1428_set = set(known1428)
    missing_map = known1428_set - set(label_map)
    assert not missing_map, ("known1428 seeds absent from targets label map", len(missing_map))
    run_meta = load_run_meta()
    hard_end = float(run_meta["stop_epoch"]) + 70.0
    n_done = 0
    while True:
        rows = read_registry_locked()
        done_now = {str(r["orbit_id"]) for r in read_classification()}
        pending = [r for r in rows if r.get("classification") == "PENDING"
                   and str(r["orbit_id"]) not in done_now]
        if pending:
            row = pending[0]
            oid = str(row["orbit_id"])
            print(f"[classifier {now_iso()}] classifying orbit_id={oid} raw={row['raw_hex'][:24]}...", flush=True)
            rec = classify_one(oid, row["raw_hex"], label_map, known1428_set)
            rec["key_hex"] = row["key_hex"]
            rec["orbit_size"] = int(row["orbit_size"])
            rec["stab_order"] = int(row["stab_order"])
            rec["found_by_worker"] = row["worker"]
            alert = alert_finalize(rec)
            rec["alert"] = alert
            (CLS / f"result_orbit_{oid}.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
            append_classification_row([
                oid, row["key_hex"], row["raw_hex"],
                rec["direct_label"] or "MISS", rec["direct_hit"], rec["direct_max"],
                rec["spwalk_hit"], rec["spwalk_max"],
                rec["terminal_hex"] or "-", rec["terminal_label"] or "-",
                rec["status"], f"{rec['direct'].get('wall_s', 0) + rec['spwalk'].get('wall_s', 0):.4f}",
            ])
            n_done += 1
            print(f"[classifier {now_iso()}] orbit_id={oid} status={rec['status']} "
                  f"label={rec['label']} direct={rec['direct_label']}({rec['direct_hit']}) "
                  f"spwalk={rec['spwalk_hit']} termlabel={rec['terminal_label']} alert={bool(alert)}", flush=True)
            continue
        if (RUN / "STOP_CLASSIFIER").exists() or time.time() >= hard_end:
            break
        time.sleep(0.2)
    (CLS / "classifier_summary.json").write_text(json.dumps({
        "finished_at": now_iso(), "n_classified_this_process": n_done,
        "direct_tool": str(DIRECT_EXE), "direct_max_steps": DIRECT_MAX,
        "direct_seed": DIRECT_SEED, "direct_threads": THREADS,
        "spwalk_tool": str(SPWALK_EXE), "spwalk_max_steps": SPWALK_MAX,
        "spwalk_seed": SPWALK_SEED, "spwalk_threads": THREADS,
        "targets": str(TARGETS), "known1428": str(KNOWN1428),
    }, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
