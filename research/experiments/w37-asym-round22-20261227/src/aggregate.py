#!/usr/bin/env python3
"""Aggregate all asym-round22 CEGAR models + Aut results + arms into results/REPORT."""
from __future__ import annotations
import json, struct, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

def load_jsonl(p):
    return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]

def main():
    qc = json.loads((HERE / "out" / "fast_check.json").read_text())
    rows = qc["models"]
    aut = load_jsonl(HERE / "out" / "aut_results.jsonl") if (HERE / "out" / "aut_results.jsonl").exists() else []
    assert len(aut) == len(rows), (len(aut), len(rows))
    results = []
    for r, a in zip(rows, aut):
        # r corresponds to unique hex in order; aut idx = task index
        assert a["idx"] == len(results)
        rec = dict(r)
        rec["aut_line"] = a["line"]; rec["aut_bip"] = a["bip"]
        rec["aut_trivial"] = bool(a["line"]["count"] == 1 and a["line"]["complete"] and a["bip"]["count"] == 1 and a["bip"]["complete"])
        # attach raw worker rows for this hex
        raw = []
        for p in sorted((HERE / "models").glob("*.jsonl")):
            for w in load_jsonl(p):
                if w.get("hex") == r["hex"]:
                    raw.append({k: w.get(k) for k in ("tag", "solver", "seed", "perm", "rndphase", "shuffle", "pool", "idx", "solve_elapsed", "total_elapsed", "h_clause_added", "walk_hit_step", "line_fixed", "line_pairs")})
        rec["worker_rows"] = raw
        results.append(rec)
    # arm table from live logs
    arms = []
    launched = []
    for f in ("launched_arms.json", "launched_arms_round2.json"):
        p = HERE / "out" / f
        if p.exists(): launched += json.loads(p.read_text())
    for a in launched:
        logp = HERE / "logs" / f"{a['tag']}.log"
        lines = logp.read_text(encoding="utf-8", errors="replace").splitlines() if logp.exists() else []
        models = [l for l in lines if l.startswith("MODEL ")]
        cegar = [l for l in lines if l.startswith("CEGAR_ADD ")]
        done = [l for l in lines if l.startswith("DONE ")]
        unsat = [l for l in lines if l.startswith("UNSAT ")]
        arms.append(dict(**a, models=len(models), cegar_adds=len(cegar), done=done[-1] if done else None, unsat=bool(unsat), last_log_line=lines[-1] if lines else None))
    out = {"experiment": "asym-round22-fresh-asymmetric-2cover", "generated": time.time(),
           "generated_jst": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
           "models_total": len(rows), "models_valid": sum(1 for r in results if r["valid"]),
           "profiles": dict(Counter(r["profile_label"] for r in results)),
           "aut_line_orders": dict(Counter(r["aut_line"]["count"] for r in results)),
           "aut_bip_orders": dict(Counter(r["aut_bip"]["count"] for r in results)),
           "aut_trivial_count": sum(1 for r in results if r["aut_trivial"]),
           "walk_hits_worker": sum(1 for r in results if r["worker_walk_hit_step"]),
           "h_verified": sum(1 for r in results if r["h_verified"]),
           "literal_in_known1428": sum(1 for r in results if r["in_old1428"]),
           "literal_in_known10080": sum(1 for r in results if r["in_known10080"]),
           "models": results, "arms": arms}
    OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (OUT / "results.jsonl").write_text("\n".join(json.dumps(r, separators=(",", ":")) for r in results) + "\n", encoding="utf-8")
    (OUT / "arms.json").write_text(json.dumps(arms, indent=1), encoding="utf-8")
    print("models", len(results), "valid", out["models_valid"], "profiles", out["profiles"], "aut_line", out["aut_line_orders"], "aut_bip", out["aut_bip_orders"], "trivial", out["aut_trivial_count"], "walk_hits", out["walk_hits_worker"], "h_verified", out["h_verified"])
    for r in results:
        print(" MODEL", r["hex"][:24], "prof", r["profile_label"], "Aut", r["aut_line"]["count"], r["aut_bip"]["count"], "complete", r["aut_line"]["complete"], r["aut_bip"]["complete"], "walk", r["worker_walk_hit_step"], "h_ok", r["h_verified"], "ovY0", r["overlap_Y0"], "src", r["tag"])
    for a in arms:
        print(" ARM", a["tag"], "models", a["models"], "cegar", a["cegar_adds"], "done", a["done"], "unsat", a["unsat"])

if __name__ == "__main__":
    main()
