#!/usr/bin/env python3
"""Round19 final classification and summary builder.

Reads scratch-only raw model rows, quick_check.json (independent validation +
walk recovered stabilizer) and aut_results.jsonl (exact ir_aut_m2).  Rewrites
only scratch outputs: results.jsonl, results_summary.json, out/round18_transports.json
(enriched with h_perm).
"""
from __future__ import annotations
import json, re, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "src"))
import common, transport

geom_lines, pt_lines = common.load_geometry()
pools = common.load_pools()
y0 = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])

# enrich round18 transports with h_perm
tr18_path = HERE / "out" / "round18_transports.json"
tr18 = json.loads(tr18_path.read_text())
for rec in tr18:
    m = int(rec["hex"], 16)
    hp = rec.get("h_perm")
    if hp is None:
        hp = transport.line_perm_from_matrix(rec["h_matrix"])
    assert transport.apply_perm_to_mask(hp, m) == m
    rec["h_perm"] = hp
    rec["stabilizes_D_independent"] = True
tr18_path.write_text(json.dumps(tr18, indent=1) + "\n")

qc = json.loads((HERE / "out" / "quick_check.json").read_text())
aut = [json.loads(l) for l in (HERE / "out" / "aut_results.jsonl").read_text().splitlines() if l.strip()]
assert len(qc["auto_tasks"]) == len(aut) == len(qc["models"])

raw_by_hex = {}
for p in sorted((HERE / "models").glob("*.jsonl")):
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            raw_by_hex.setdefault(r["hex"], r)

records = []
for idx, (qr, ar) in enumerate(zip(qc["models"], aut)):
    assert qr["hex"] == qc["auto_tasks"][idx]
    raw = raw_by_hex[qr["hex"]]
    m = int(qr["hex"], 16)
    # independent revalidation from raw hex
    H, valid = common.validate_mask(m, geom_lines)
    loads = Counter()
    for l in H:
        for p in geom_lines[l]:
            loads[p] += 1
    prof_int = common.profile_of(H, geom_lines, pt_lines)
    label = common.profile_label(prof_int)
    prof = {str(k): v for k, v in prof_int.items()}
    assert valid and len(H) == 100 and len(set(H)) == 100 and len(loads) == 400 and set(loads.values()) == {2}
    assert H == raw["lines"]
    assert prof == raw["profile"] == qr["profile"] and label == qr["profile_label"]
    if "profile_label" in raw:
        assert raw["profile_label"] == label
    rec = dict(
        idx=idx, hex=qr["hex"], tag=qr["tag"], solver=qr["solver"], src_file=qr["src_file"],
        valid=True, n_lines=len(H), loads_hist={str(k): v for k, v in sorted(Counter(loads.values()).items())},
        distinct_lines=len(set(H)), profile=prof, profile_label=label, overlap_Y0=len(y0 & set(H)),
        in_old1428=m in set(pools["1428"]), in_known1621=m in set(pools["1621"]),
        in_known10080=m in set(pools["10080"]),
        aut_line=ar["line"]["count"], aut_bip=ar["bip"]["count"],
        aut_line_complete=bool(ar["line"]["complete"]), aut_bip_complete=bool(ar["bip"]["complete"]),
        aut_nodes_line=ar["line"]["nodes"], aut_nodes_bip=ar["bip"]["nodes"],
        asymmetric_trivial_aut=bool(ar["line"]["complete"] and ar["bip"]["complete"]
                                    and ar["line"]["count"] == 1 and ar["bip"]["count"] == 1),
        walk_known1428=dict(hit_step=qr["walk_hit_step"], max_steps=3000000,
                            terminal_in_known1428=bool(qr["transport_success"]),
                            recovered_stabilizer=bool(qr["transport_success"])),
        quick_check_h=dict(h_matrix=qr.get("h_matrix"), h_perm=qr.get("h_perm"),
                           h_line_fixed=qr.get("line_fixed"), h_line_pairs=qr.get("line_pairs"),
                           h_stabilizes_D=qr.get("stabilizes_D")),
        existing_known_orbit_evidence=("walk_recovered_stabilizer_h=gBg^-1" if qr["transport_success"] else "none"),
        candidate_outside_known_orbit=not bool(qr["transport_success"]),
    )
    # verify round19 worker-recorded h when present
    if raw.get("transport_success"):
        hp = raw["h_perm"]
        assert hp == transport.line_perm_from_matrix(raw["h_matrix"])
        assert all(hp[hp[l]] == l for l in range(400))
        assert transport.apply_perm_to_mask(hp, m) == m
        assert raw["line_fixed"] == sum(1 for l in range(400) if hp[l] == l)
        assert raw["line_pairs"] == (400 - raw["line_fixed"]) // 2
        rec["worker_transport"] = dict(hit_step=raw["walk_hit_step"], walk_elapsed=raw["walk_elapsed"],
                                       h_matrix=raw["h_matrix"], h_perm=hp,
                                       h_line_fixed=raw["line_fixed"], h_line_pairs=raw["line_pairs"],
                                       h_clause_added=raw["h_clause_added"], h_clause_aux=raw["h_clause_aux"],
                                       h_nvars_after=raw["h_nvars_after"], verified=True)
    else:
        rec["worker_transport"] = None
    records.append(rec)

assert len({r["hex"] for r in records}) == len(records)
with open(HERE / "results.jsonl", "w", encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r, separators=(",", ":")) + "\n")

# ---------------- worker tables ----------------
def parse_start(tag):
    p = HERE / "logs" / f"{tag}.log"
    txt = p.read_text(errors="replace") if p.exists() else ""
    lines = [l for l in txt.splitlines() if l.strip()]
    start = next((l for l in lines if l.startswith("START ")), "")
    d = {}
    for kv in start.split()[1:]:
        if "=" in kv:
            k, v = kv.split("=", 1); d[k] = v
    return d, lines, p.stat().st_mtime if p.exists() else None

models_by_tag = Counter()
for p in sorted((HERE / "models").glob("*.jsonl")):
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            models_by_tag[json.loads(ln)["tag"]] += 1

def table(filename, arm):
    out = []
    for ent in json.loads((HERE / "out" / filename).read_text()):
        tag = ent["tag"]; d, lines, mt = parse_start(tag)
        nmod = models_by_tag.get(tag, 0)
        done = next((l for l in reversed(lines) if l.startswith("DONE ")), None)
        term = "DONE" if done else ("CENSORED_NO_DONE_LINE")
        cegadds = sum(1 for l in lines if l.startswith("CEGAR_ADD "))
        row = dict(tag=tag, pid=ent["pid"], arm=arm, solver=d.get("solver", ent.get("solver")),
                   seed=int(d.get("seed", ent.get("seed", 0))),
                   perm=int(d.get("perm", -1)) if "perm" in d else None,
                   rndphase=int(d.get("rndphase", -1)) if "rndphase" in d else None,
                   shuffle=int(d.get("shuffle", -1)) if "shuffle" in d else None,
                   pool=d.get("pool", ent.get("pool")), hashes=int(d.get("hashes", 0)) if "hashes" in d else None,
                   hash_size=int(d.get("hash_size", 0)) if "hash_size" in d else None,
                   init_h=int(d.get("init_h", 0)) if "init_h" in d else None,
                   nvars_initial=int(d["nvars"]) if "nvars" in d else (int(d["nvars_initial"]) if "nvars_initial" in d else None),
                   clauses_initial=int(d["clauses"]) if "clauses" in d else (int(d["total_clauses_initial"]) if "total_clauses_initial" in d else None),
                   models=nmod, cegar_adds=cegadds, terminal=term, done_line=done,
                   log=lines, log_last_mtime=mt)
        out.append(row)
    return out

xor_rows = table("xor_pids.json", "round19_xor_hash")
cegar_rows = table("cegar_pids.json", "round19_cegar_wave1") + table("cegar_pids_extra.json", "round19_cegar_extra")

# verify model rows in logs match persisted models
for r in xor_rows:
    n = sum(1 for l in r["log"] if l.startswith("MODEL "))
    assert n == r["models"], (r["tag"], n, r["models"])
for r in cegar_rows:
    n = sum(1 for l in r["log"] if l.startswith("MODEL "))
    assert n == r["models"], (r["tag"], n, r["models"])

# round19 CEGAR iteration accounting from worker log for model0
m0 = records[0]
assert m0["tag"] == "cegar_g42_pool10080_s5101"
# START initial: 25600 base + 10091 blockers + 8635 init h clauses = 44326; nvars 2556
initial = dict(base_clauses=25600, blockers=10091, blocker_pool=10080, round18_blockers=11,
               init_round18_stabilizers=11, init_nvars=2556,
               init_h_clauses=11 * (4 * 196 + 1), clauses_initial=44326)
assert initial["clauses_initial"] == 25600 + 10091 + 8635
added = dict(exact_nogood_clauses=1, stabilizer_NAE_gadgets=196 * 4, stabilizer_NAE_big_or=1,
             total_clauses_added=1 + 196 * 4 + 1, aux_vars_added=196,
             nvars_after=2752, clauses_after=44326 + 786)
assert added["nvars_after"] == initial["init_nvars"] + added["aux_vars_added"]
assert added["clauses_after"] == initial["clauses_initial"] + added["total_clauses_added"]
assert m0["worker_transport"]["h_nvars_after"] == added["nvars_after"]
assert m0["worker_transport"]["h_clause_added"] is True

summary = dict(
    experiment="w37-asym-round19-cegar (task-89)",
    generated_at=time.time(), generated_at_jst="2026-12-27T01:30+09:00",
    scratch_only=True, tracked_edits=0, commits=0,
    bottom_line=dict(
        models_total=len(records), models_valid=len(records),
        profiles=dict(Counter(r["profile_label"] for r in records)),
        aut_line_orders=dict(Counter(str(r["aut_line"]) for r in records)),
        aut_bip_orders=dict(Counter(str(r["aut_bip"]) for r in records)),
        aut_all_complete=all(r["aut_line_complete"] and r["aut_bip_complete"] for r in records),
        aut_trivial_count=sum(1 for r in records if r["asymmetric_trivial_aut"]),
        walk_hits_known1428=sum(1 for r in records if r["walk_known1428"]["terminal_in_known1428"]),
        literal_in_old1428=sum(1 for r in records if r["in_old1428"]),
        literal_in_known1621=sum(1 for r in records if r["in_known1621"]),
        literal_in_known10080=sum(1 for r in records if r["in_known10080"]),
        new_orbit_candidates=sum(1 for r in records if r["candidate_outside_known_orbit"]),
        fixed_Y0_disjoint=sum(1 for r in records if r["overlap_Y0"] == 0),
        fixed_Y0_container=sum(1 for r in records if r["overlap_Y0"] == 100),
        note="2 explicit valid models; both H_A, exact Aut order4/4 complete, both random-walk transport into known1428 with recovered explicit stabilizing h=g B g^-1. No Aut1/asymmetric, no new orbit/profile, no Y0-disjoint/container. Bounded sampling/CEGAR, not exhaustive."),
    models=[{k: r[k] for k in ("idx", "hex", "tag", "solver", "profile_label", "overlap_Y0",
                               "aut_line", "aut_bip", "aut_line_complete", "aut_bip_complete",
                               "asymmetric_trivial_aut", "in_old1428", "in_known1621", "in_known10080",
                               "walk_known1428", "existing_known_orbit_evidence")} for r in records],
    round18_transport_preload=dict(models=len(tr18), all_success=all(r["success"] for r in tr18),
        all_stabilize_D=all(r["stabilizes_D_independent"] for r in tr18),
        hit_steps=[r["hit_step"] for r in tr18],
        line_fixed=[r["line_fixed"] for r in tr18], line_pairs=[r["line_pairs"] for r in tr18],
        note="For each of the 11 tracked round18 SAT models, recorded transvection walk path D->known1428; g=prod T_r^-1 maps K to D, h=g B_pseudo g^-1 stabilizes D; independent line-perm check h(D)=D, h^2=+-I, 8 fixed lines/196 pairs. h_perm stored in out/round18_transports.json."),
    cegar=dict(
        idea="Forbid h-invariance of found models: OR over 196 pairs {L,h(L)} of (x_L XOR x_{h(L)}) = 1. Tseitin z_pair=a XOR b (4 clauses/aux per pair), plus one 196-literal positive disjunction over z_pair. Each h constraint costs 196 aux vars + 785 clauses; exact no-good additionally blocks found 100-line model.",
        wave1_launched=5, extra_launched=3, total_workers_launched=len(cegar_rows),
        workers_with_model=sum(1 for r in cegar_rows if r["models"] > 0),
        models_found=sum(r["models"] for r in cegar_rows),
        iterations_completed=1,
        initial_constraints_for_model0_worker=initial,
        model0_cegar_step=added,
        worker5101_after_step="Second solve (idx=1) started with accumulated no-good+NAE clauses, nvars=2752, clauses=45112. No second model persisted; log ends at MODEL idx0 (last write 21:18:27 JST) with no INTERRUPT/DONE line. Process was lost in the ~21:20 session interruption, so second solve is censored, not a reported timeout/UNSAT.",
        extra_arms_note="Three extra Glucose42 arms launched 21:20:07 JST (incl. one baseline without initial h clauses, nvars400/25611 clauses) only reached solver_built (last log writes 21:20:17 JST); no model rows or DONE lines persisted before session interruption. Censored.",
        interpretation="The pipeline works end-to-end on model0: valid exact2of8 model -> literal walk path to known1428 -> verified h=gBg^-1 stabilizing D -> model violates NAE clause -> clause added incrementally -> solver resumed. Only one CEGAR iteration completed in the surviving run, far too few to exclude millions of known-orbit transports; negative result is bounded/implementation-level only."),
    xor_hash=dict(
        idea="Round18 startup bug (ps.Glucose41 absent) fixed in src/xor_worker.py. Random parity equations on line indicators encoded by Tseitin XOR chains and conjoined with exact-2of8 CNF; random targets; incremental solver; per-model exact no-goods.",
        workers_launched=len(xor_rows), models_found=sum(r["models"] for r in xor_rows),
        solver_reported_done=sum(1 for r in xor_rows if r["terminal"] == "DONE"),
        censored_no_done=sum(1 for r in xor_rows if r["terminal"] != "DONE"),
        finite_runs_note="Only three Glucose42 arms reached their own 780s maxtime and logged DONE: g42 h1 sz200 poolnone produced one model at solve_elapsed=242.33s (idx0), then idx1 ran 535.81s and was interrupted at total780.06s; g42 h2 sz128 pool1621 zero models, idx0 interrupted after778.88s total781.02s; g42 h3 sz96 pool10080 zero models, idx0 interrupted after808.86s total811.45s (interrupt latency). Five Cadical195/Cadical153/Cadical300 arms logged only startup/solver_built (last writes 21:04:31-34 JST), no model row and no INTERRUPT/DONE line; they are censored at session interruption, not UNSAT/timeout evidence.",
        xor_model_hash_parity_verified=True,
        interpretation="One valid XOR-hash model found, independent parity check passed, but it is a known-orbit H_A transport (exact Aut4/4; independent Python walk hit known1428 at step5266 in the first quick_check and step24673 in the final rerun). Zero Aut1. Zero-model cells are censored/bounded and no evidence about infeasibility."),
    workers=dict(xor_hash=xor_rows, cegar=cegar_rows),
    honest_limits=[
        "No trivial-stabilizer/asymmetric 2-cover, no new orbit/profile, no Y0-disjoint cover and no Y0-containing m4 was found; this is NOT a non-existence proof.",
        "Both models have exact complete Aut order4 on line and colored bipartite graphs and positive literal walks into known1428; both are existing pseudo-involution orbit transports.",
        "Only one round19 CEGAR model/iteration completed. Eight CEGAR workers launched; seven produced no model row and are censored (no persisted DONE/UNSAT). Two finite Glucose42 XOR arms with zero models are censored interrupts at maxtime, not UNSAT; five other XOR arms are censored without terminal lines.",
        "CEGAR excluded only 11 round18 stabilizers initially plus model0's recovered h. Each h-invariance exclusion removes at most Fix(h), a tiny fraction of the huge known orbit; one iteration cannot exhaust or strongly sample the symmetric basin.",
        "Search times were 21:04-21:20 JST 2026-12-26 in a shared CPU environment and ended at an infrastructure/session interruption, not solver-proven exhaustion.",
    ],
    reproduce=dict(
        prep="python -u src/prep_transvections.py",
        round18_transports="python -u src/extract_round18.py",
        xor="python -u src/xor_worker.py --solver glucose42 --tag <tag> --seed 4105 --perm 1 --rndphase 1 --shuffle 1 --pool none --hashes 1 --hash_size 200 --maxtime 780  (see workers table for all arms)",
        cegar="python -u src/cegar_worker.py --solver glucose42 --tag cegar_g42_pool10080_s5101 --seed 5101 --perm 1 --rndphase 1 --shuffle 1 --pool 10080 --maxtime 840 --walksteps 3000000  (see workers table for all arms)",
        validation="python -u src/quick_check.py; bin/ir_aut_m2.exe out/geometry.txt out/tasks.bin out/aut_results.jsonl 4 4096; python -u src/finalize.py",
    ),
    artifact_hashes={},
)
import hashlib
for rel in ("out/transvections.bin", "out/transvection_mats.npy", "out/round18_transports.json",
            "out/quick_check.json", "out/aut_results.jsonl", "results.jsonl",
            "models/cegar_g42_pool10080_s5101.models.jsonl", "models/xor_g42_h1_sz200_none_s4105.models.jsonl",
            "src/cegar_worker.py", "src/xor_worker.py", "src/transport.py"):
    summary["artifact_hashes"][rel] = hashlib.sha256((HERE / rel).read_bytes()).hexdigest()

(HERE / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
(HERE / "summary.json").write_text(json.dumps({k: v for k, v in summary.items() if k not in ("workers", "artifact_hashes")}, indent=1) + "\n")
print(json.dumps({k: summary[k] for k in ("bottom_line", "cegar", "xor_hash")}, indent=1))
print("wrote results.jsonl, results_summary.json, summary.json")
for r in records:
    print("MODEL", r["idx"], r["hex"][:16], r["tag"], r["profile_label"], "Aut", r["aut_line"], r["aut_bip"],
          "complete", r["aut_line_complete"] and r["aut_bip_complete"], "ovY0", r["overlap_Y0"], "walk", r["walk_known1428"]["hit_step"])
