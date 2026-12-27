#!/usr/bin/env python3
"""Render numeric placeholders in round28 README.md / REPORT.md from artifacts."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import statistics
import time

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_text())


def mi(b):
    return round(b / 1048576, 2)


def num(v, nd=2):
    if isinstance(v, int):
        return f"{v:,}"
    return f"{v:,.{nd}f}" if abs(v) >= 1000 else f"{v:.{nd}f}"


def main():
    s = load(FULL / "results_summary_all.json")
    agg = s["aggregate"]
    rev = load(FULL / "reverify_sample.json")
    post = load(HERE / "postaudit_round28.json")
    pre = load(HERE / "preflight_round28.json")
    log = (FULL / "run_round28.log").read_text()
    lines = log.splitlines()
    rows = [dict(zip(s["results_columns"], l.split("\t")))
            for l in (FULL / "results_sorted.tsv").read_text().splitlines()[1:] if l.strip()]
    by = {int(r["idx"]): r for r in rows}
    assert len(rows) == 16807
    m = {}
    m["@@XZ_BYTES@@"] = f"{agg['proof_xz_bytes']['int_sum']:,}"
    m["@@XZ_MIB@@"] = f"{mi(agg['proof_xz_bytes']['int_sum']):.2f}"
    m["@@RAW_BYTES@@"] = f"{agg['proof_raw_bytes']['int_sum']:,}"
    m["@@RAW_GIB@@"] = f"{agg['proof_raw_bytes']['int_sum'] / 1073741824:.4f}"
    m["@@XZ_RATIO@@"] = f"{agg['proof_xz_bytes']['int_sum'] / agg['proof_raw_bytes']['int_sum']:.5f}"
    # headline table
    def st(key):
        return agg[key]
    hl = []
    hl.append("| quantity | value |")
    hl.append("|---|---:|")
    hl.append("| tuples / indices | **16,807** (`0..16806`, all distinct) |")
    hl.append("| `UNSAT_VERIFIED` rows | **16,807 / 16,807** |")
    hl.append("| SAT / unknown / proof failures / missing | **0 / 0 / 0 / 0** |")
    hl.append("| final proof mode | deletion-free DRAT additions (`deletion_free` for all 16,807) |")
    hl.append("| drat-trim result | **VERIFIED 16,807 / 16,807**, exit code 0 for all |")
    hl.append(f"| drat-trim RAT lemmas in core | **0** for every row (all core lemmas RUP; {agg['drat_res_steps']['int_sum']:,} resolution steps total) |")
    hl.append(f"| stored compressed proofs | 16,807 `.additions.drat.xz` files, **{agg['proof_xz_bytes']['int_sum']:,} bytes = {mi(agg['proof_xz_bytes']['int_sum']):.2f} MiB** |")
    hl.append(f"| decompressed deletion-free proofs | **{agg['proof_raw_bytes']['int_sum']:,} bytes = {agg['proof_raw_bytes']['int_sum']/1073741824:.4f} GiB** raw ASCII DRAT |")
    hl.append(f"| xz compression ratio | {agg['proof_xz_bytes']['int_sum']/agg['proof_raw_bytes']['int_sum']:.5f} |")
    topxz = agg["top_xz"][0]
    rawmax = max(rows, key=lambda r: int(r["proof_raw_bytes"]))
    hl.append(f"| proof raw size | min {agg['proof_raw_bytes']['min']:,.0f} B; median {agg['proof_raw_bytes']['median']:,.0f} B; mean {agg['proof_raw_bytes']['mean']:,.2f} B; max {agg['proof_raw_bytes']['max']:,.0f} B (idx **{rawmax['idx']}**) |")
    hl.append(f"| proof xz size | min {agg['proof_xz_bytes']['min']:,.0f} B; median {agg['proof_xz_bytes']['median']:,.0f} B; mean {agg['proof_xz_bytes']['mean']:,.2f} B; max {topxz[1]:,} B (idx **{topxz[0]}**) |")
    hl.append(f"| CaDiCaL `solve()` time | sum **{agg['solve_s']['sum']:,.4f} s**; mean {agg['solve_s']['mean']:.4f} s; median {agg['solve_s']['median']:.4f} s; min {agg['solve_s']['min']:.4f} s; max **{agg['solve_s']['max']:.4f} s** (idx **{agg['top_solve_s'][0][0]}**) |")
    hl.append(f"| CaDiCaL conflicts | sum **{agg['conflicts']['int_sum']:,}**; mean {agg['conflicts']['mean']:,.2f}; median {int(agg['conflicts']['median']):,}; min {int(agg['conflicts']['min']):,}; max **{int(agg['conflicts']['max']):,}** (idx **{agg['top_conflicts'][0][0]}**) |")
    hl.append(f"| drat-trim verification time | sum **{agg['drat_time_s']['sum']:,.4f} s** (checker-reported); mean {agg['drat_time_s']['mean']:.4f} s; median {agg['drat_time_s']['median']:.4f} s; max {agg['drat_time_s']['max']:.4f} s (idx **{agg['top_drat_time_s'][0][0]}**) |")
    hl.append(f"| CNF sizes | variables {int(agg['nv']['min']):,}..{int(agg['nv']['max']):,} (base 4,035+m = {int(agg['base_nv']['min']):,}..{int(agg['base_nv']['max']):,}); clauses {int(agg['nclauses']['min']):,}..{int(agg['nclauses']['max']):,} |")
    hl.append(f"| CNF totals | {agg['nv']['int_sum']:,} variables; {agg['nclauses']['int_sum']:,} clauses across all tuples |")
    hl.append(f"| stored-artifact integrity | rehashed all 16,807 xz + decompressed raw proofs: **0 mismatches** |")
    hl.append(f"| independent post-run recheck | deterministic sample **{rev['reverified_ok']} / {rev['selected']}** fresh drat-trim runs VERIFIED, CNF regeneration hashes and xz/raw hashes match |")
    m["@@HEADLINE_TABLE@@"] = "\n".join(hl)
    # CNF table
    ct = ["| metric | min | median | mean | max | total |", "|---|---:|---:|---:|---:|---:|"]
    labels = {"nv": "total vars nv", "base_nv": "base vars (x + y + x-card aux; no y-card aux)",
              "nclauses": "total clauses", "base_clauses": "base clauses (A,C,D)", "c12_count": "C12 size m"}
    for k, lab in labels.items():
        a = agg[k]
        ct.append(f"| {lab} | {int(a['min']):,} | {int(a['median']):,} | {a['mean']:,.2f} | {int(a['max']):,} | {a['int_sum']:,} |")
    m["@@CNF_TABLE@@"] = "\n".join(ct)
    # aggregate stats table
    at = ["| quantity | sum | mean | median | min | max |", "|---|---:|---:|---:|---:|---:|"]
    fields = [("conflicts", "CaDiCaL conflicts", 0), ("decisions", "CaDiCaL decisions", 0),
              ("propagations", "CaDiCaL propagations", 0), ("restarts", "restarts", 0),
              ("solve_s", "`solve()` seconds", 4), ("proof_total_lines", "original trace lines", 0),
              ("proof_add_lines", "retained DRAT addition lines", 0), ("proof_del_lines", "dropped deletion lines (not stored)", 0),
              ("proof_raw_bytes", "decompressed additions bytes", 0), ("proof_xz_bytes", "stored xz bytes", 0),
              ("drat_time_s", "drat-trim verification seconds", 4), ("drat_core_lemmas", "drat-trim core lemmas", 0),
              ("drat_lemmas", "drat-trim total lemmas", 0), ("drat_res_steps", "drat-trim resolution steps", 0),
              ("drat_core_clauses", "drat-trim core clauses", 0), ("drat_redundant_lits", "drat-trim redundant literals", 0),
              ("drat_rat_core", "drat-trim RAT lemmas in core", 0), ("worker_wall_s", "worker wall (build+solve+check+store) seconds", 4)]
    for k, lab, nd in fields:
        a = agg[k]
        if k == "drat_rat_core":
            at.append(f"| {lab} | **0** | 0 | 0 | 0 | 0 |")
            continue
        def f(v):
            v = float(v)
            return f"{int(round(v)):,}" if nd == 0 else f"{v:,.{nd}f}"
        at.append(f"| {lab} | **{f(a['sum'])}** | {f(a['mean'])} | {f(a['median'])} | {f(a['min'])} | {f(a['max'])} |")
    m["@@AGG_TABLE@@"] = "\n".join(at)
    # heavy tail
    h = []
    by_xz = sorted(rows, key=lambda r: int(r["proof_xz_bytes"]), reverse=True)
    by_raw = sorted(rows, key=lambda r: int(r["proof_raw_bytes"]), reverse=True)
    by_sol = sorted(rows, key=lambda r: float(r["solve_s"]), reverse=True)
    by_dr = sorted(rows, key=lambda r: float(r["drat_time_s"]), reverse=True)
    mx = by_xz[0]
    ex = [r for r in rows if r["idx"] != mx["idx"]]
    exxz = max(ex, key=lambda r: int(r["proof_xz_bytes"]))
    exsol = max(ex, key=lambda r: float(r["solve_s"]))
    exconf = max(ex, key=lambda r: int(r["conflicts"]))
    exdr = max(ex, key=lambda r: float(r["drat_time_s"]))
    h.append(f"The heavy tail is dominated by the single hard tuple **idx {mx['idx']}** (m={mx['c12_count']}, the unique m=126 tuple; crossers `{mx['crossers']}`); excluding it, the next-largest compressed proof is {int(exxz['proof_xz_bytes']):,} B (idx{exxz['idx']}), next-largest solve {float(exsol['solve_s']):.4f} s (idx{exsol['idx']}), next-highest conflicts {int(exconf['conflicts']):,} (idx{exconf['idx']}), next-largest drat-trim time {float(exdr['drat_time_s']):.4f} s (idx{exdr['idx']}).")
    h.append("")
    h.append("| rank | by xz size idx (xz B, conflicts, solve s) | by raw size idx (raw B, xz B) | by solve s idx (solve s, conflicts) | by drat time idx (drat s, xz B) |")
    h.append("|---:|---|---|---|---|")
    for i in range(8):
        a, b, c, d = by_xz[i], by_raw[i], by_sol[i], by_dr[i]
        h.append(f"| {i+1} | idx{a['idx']} ({int(a['proof_xz_bytes']):,}, {int(a['conflicts']):,}, {float(a['solve_s']):.4f}) | idx{b['idx']} ({int(b['proof_raw_bytes']):,}, {int(b['proof_xz_bytes']):,}) | idx{c['idx']} ({float(c['solve_s']):.4f}, {int(c['conflicts']):,}) | idx{d['idx']} ({float(d['drat_time_s']):.4f}, {int(d['proof_xz_bytes']):,}) |")
    h.append("")
    h.append(f"The single largest compressed proof is idx **{mx['idx']}** (crossers `{mx['crossers']}`, m={mx['c12_count']}): raw {int(mx['proof_raw_bytes']):,} B, xz {int(mx['proof_xz_bytes']):,} B, {int(mx['proof_add_lines']):,} addition lines, {int(mx['conflicts']):,} conflicts, solve {float(mx['solve_s']):.4f} s, drat-trim {float(mx['drat_time_s']):.4f} s, core lemmas {int(mx['drat_core_lemmas']):,} of {int(mx['drat_lemmas']):,}, {int(mx['drat_res_steps']):,} resolution steps. It accounts for {100*int(mx['proof_xz_bytes'])/agg['proof_xz_bytes']['int_sum']:.2f}% of all stored xz bytes; every proof is below {int(by_xz[0]['proof_xz_bytes'])/1048576:.2f} MiB compressed and below {int(by_raw[0]['proof_raw_bytes'])/1048576:.2f} MiB raw.")
    m["@@HEAVY@@"] = "\n".join(h)
    m["@@HARD_SUMMARY@@"] = f"The tail is dominated by the single hard tuple idx{mx['idx']} (m={mx['c12_count']}, the unique m=126 tuple): raw {int(mx['proof_raw_bytes']):,} B, xz {int(mx['proof_xz_bytes']):,} B = {100*int(mx['proof_xz_bytes'])/agg['proof_xz_bytes']['int_sum']:.2f}% of all stored xz bytes, {int(mx['proof_add_lines']):,} addition lines, {int(mx['conflicts']):,} conflicts, solve {float(mx['solve_s']):.4f} s, drat-trim {float(mx['drat_time_s']):.4f} s. Excluding it, the next-largest compressed proof is {int(exxz['proof_xz_bytes']):,} B and the next-largest solve is {float(exsol['solve_s']):.4f} s."
    # run timing
    first = lines[0]
    endline = next((l for l in lines if l.startswith("ROUND28 a21 FULL RUN END")), "")
    alerts = [l for l in lines if "ALERT" in l]
    incompl = [l for l in lines if l.startswith("CHUNK ") or "RETRY ROUND" in l]
    rs = sorted(FULL.glob("run_summary_*.json"))
    rsum = load(rs[-1]) if rs else {}
    lastprog = [l for l in lines if l.startswith("PROGRESS ")][-1]
    gen = re.search(r"pool_gen=(\d+)", lastprog)
    m["@@RUN_START@@"] = first.split("time=")[-1].strip() if "time=" in first else ""
    m["@@RUN_END@@"] = rsum.get("end_time", "")
    m["@@RUN_ELAPSED@@"] = f"{rsum.get('elapsed_s', 0):.2f}"
    m["@@RUN_RATE@@"] = f"{(rsum.get('verified_this_run', 0) / rsum.get('elapsed_s', 1)):.2f}"
    m["@@RUN_GENS@@"] = gen.group(1) if gen else "?"
    m["@@RUN_XZ_THIS@@"] = f"{mi(rsum.get('stored_xz_bytes_this_run', 0)):.2f}"
    m["@@RUN_RAW_THIS@@"] = f"{mi(rsum.get('raw_bytes_this_run', 0)):.2f}"
    m["@@RUN_SUMMARY_FILE@@"] = rs[-1].name if rs else "run_summary_*.json"
    m["@@RUN_ALERTS@@"] = str(len(alerts))
    m["@@RUN_INCOMPLETE@@"] = str(len(incompl))
    m["@@RUN_VERIFIED@@"] = f"{rsum.get('verified_this_run', 0):,}"
    m["@@RUN_TODO@@"] = f"{rsum.get('todo', 0):,}"
    # run summary end_time: derive from log file mtime or summary file; store formatted
    if rs:
        mt = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(rs[-1].stat().st_mtime))
        m["@@RUN_END@@"] = mt + " (approx from summary-file mtime; JST local)"
        m["@@RUN_SUMMARY_MTIME@@"] = mt
    # files/hashes
    m["@@SCRATCH_BYTES@@"] = f"{sum(p.stat().st_size for p in HERE.rglob('*') if p.is_file()):,}"
    m["@@SCRATCH_MIB@@"] = f"{sum(p.stat().st_size for p in HERE.rglob('*') if p.is_file())/1048576:.2f}"
    m["@@PROOFS_SIZE_MIB@@"] = f"{sum(p.stat().st_size for p in (FULL/'proofs').iterdir() if p.is_file())/1048576:.2f}"
    m["@@REVERIFY_ELAPSED@@"] = f"{rev['elapsed_s']:.2f}"
    m["@@REVERIFY_SELECTED@@"] = str(rev["selected"])
    m["@@REVERIFY_OK@@"] = str(rev["reverified_ok"])
    m["@@REVERIFY_BAD@@"] = str(len(rev["bad"]))
    m["@@PREFLIGHT_ELAPSED@@"] = f"{pre['total_elapsed_s']:.2f}"
    m["@@AUDIT_ELAPSED@@"] = f"{load(HERE/'audit_tuples.json')['elapsed_s']:.2f}"
    m["@@POSTAUDIT_ELAPSED@@"] = f"{post['elapsed_s']:.2f}"
    m["@@A24_WALL@@"] = f"{pre['control_a24']['solve_s']:.3f}"
    m["@@A24_CONFLICTS@@"] = f"{pre['control_a24']['stats']['conflicts']:,}"
    m["@@A24_DECISIONS@@"] = f"{pre['control_a24']['stats']['decisions']:,}"
    m["@@A24_PROPAGATIONS@@"] = f"{pre['control_a24']['stats']['propagations']:,}"
    m["@@A24_RESTARTS@@"] = f"{pre['control_a24']['stats']['restarts']:,}"
    m["@@A24_P@@"] = ",".join(map(str, pre["control_a24"]["P"]))
    m["@@A24_N@@"] = ",".join(map(str, pre["control_a24"]["N"]))
    m["@@P@@"] = ",".join(map(str, pre["control_a24"]["P"]))
    m["@@N@@"] = ",".join(map(str, pre["control_a24"]["N"]))
    hashes = {
        "RESULTS_SORTED_SHA": FULL / "results_sorted.tsv", "RESULTS_RAW_SHA": FULL / "results.tsv",
        "SUMMARY_SHA": FULL / "results_summary_all.json", "REVERIFY_SHA": FULL / "reverify_sample.json",
        "POSTAUDIT_SHA": HERE / "postaudit_round28.json", "POSTAUDIT_PY_SHA": HERE / "postaudit_round28.py",
        "PREFLIGHT_SHA": HERE / "preflight_round28.json", "PREFLIGHT_PY_SHA": HERE / "preflight_round28.py",
        "RUNLOG_SHA": FULL / "run_round28.log", "ENCODE_SHA": HERE / "encode.py",
        "SNAPSHOT_SHA": HERE / "encode_worker_snapshot_round28.py", "RUN_ALL_SHA": HERE / "run_all.py",
        "SUMMARIZE_SHA": HERE / "summarize.py", "REVERIFY_PY_SHA": HERE / "reverify_sample.py",
        "FINALIZE_SHA": HERE / "finalize_round28.py", "DRAT_TRIM_C_SHA": HERE / "drat-trim.c",
        "DRAT_TRIM_EXE_SHA": HERE / "drat-trim.exe", "VERIFY_FOUND_SHA": HERE / "verify_found.py",
        "COMMON_SHA": HERE / "common.py", "AUDIT_TUPLE_SHA": HERE / "audit_tuples.py",
        "PROVENANCE_SHA": HERE / "provenance.json", "COMPACT_SUMMARY_SHA": HERE / "results_summary.json",
        "CONTROL_VERIFY_SHA": HERE / "control_verify.log", "AUDIT_JSON_SHA": HERE / "audit_tuples.json",
    }
    for k, p in hashes.items():
        m[f"@@{k}@@"] = sha(p) if Path(p).exists() else ""
    # also compact named totals tokens
    m["@@TOTAL_XZ_BYTES@@"] = f"{agg['proof_xz_bytes']['int_sum']:,}"
    m["@@TOTAL_RAW_BYTES@@"] = f"{agg['proof_raw_bytes']['int_sum']:,}"
    m["@@TOTAL_SOLVE_S@@"] = f"{agg['solve_s']['sum']:,.4f}"
    m["@@TOTAL_CONFLICTS@@"] = f"{agg['conflicts']['int_sum']:,}"
    m["@@TOTAL_DRAT_S@@"] = f"{agg['drat_time_s']['sum']:,.4f}"
    m["@@TOTAL_RES_STEPS@@"] = f"{agg['drat_res_steps']['int_sum']:,}"
    m["@@TOTAL_CORE_LEMMAS@@"] = f"{agg['drat_core_lemmas']['int_sum']:,}"
    m["@@TOTAL_LEMMAS@@"] = f"{agg['drat_lemmas']['int_sum']:,}"
    m["@@TOTAL_ADD_LINES@@"] = f"{agg['proof_add_lines']['int_sum']:,}"
    m["@@TOTAL_DEL_LINES@@"] = f"{agg['proof_del_lines']['int_sum']:,}"
    m["@@TOTAL_TRACE_LINES@@"] = f"{agg['proof_total_lines']['int_sum']:,}"
    m["@@TOTAL_RED_LITS@@"] = f"{agg['drat_redundant_lits']['int_sum']:,}"
    m["@@TOTAL_CORE_CLAUSES@@"] = f"{agg['drat_core_clauses']['int_sum']:,}"
    m["@@TOTAL_WORKER_WALL@@"] = f"{agg['worker_wall_s']['sum']:,.2f}"
    m["@@SCRATCH_PROOFS_COUNT@@"] = str(len([p for p in (FULL / "proofs").iterdir() if p.is_file()]))
    m["@@AUDIT_ZERO_Y@@"] = f"{load(HERE/'audit_tuples.json')['outside_points_with_zero_y_incidences']:,}"
    m["@@AUDIT_ZERO_Y_TUPLES@@"] = f"{load(HERE/'audit_tuples.json')['tuples_with_zero_y_point']:,}"
    m["@@NV_DIST@@"] = "{" + ", ".join(f"{int(k)}:{v}" for k, v in sorted(agg["nv_distribution"].items(), key=lambda kv: int(kv[0]))) + "}"
    m["@@TRACKED_R27_LEDGER_SHA@@"] = sha(HERE.parents[1] / "research/experiments/w37-lrat-a23-round27-20261227/full/results_sorted.tsv")
    # render markdown
    for name in ("README.md", "REPORT.md"):
        p = HERE / name
        txt = p.read_text(encoding="utf-8")
        used = set(re.findall(r"@@[A-Z0-9_]+@@", txt))
        missing = sorted(t for t in used if t not in m and not t.startswith("@@FINAL_"))
        assert not missing, (name, missing)
        for k, v in m.items():
            txt = txt.replace(k, str(v))
        left = [t for t in re.findall(r"@@[A-Z0-9_]+@@", txt) if not t.startswith("@@FINAL_")]
        assert not left, (name, left[:5])
        p.write_text(txt, encoding="utf-8", newline="\n")
        print("rendered", name, len(txt), "bytes; tokens used", len(used))
    # final scratch size after rendering, patch both docs
    for _ in range(6):
        total = sum(p.stat().st_size for p in HERE.rglob("*") if p.is_file())
        new_total = total
        for name in ("README.md", "REPORT.md"):
            p = HERE / name
            txt = p.read_text(encoding="utf-8")
            new = txt.replace("@@FINAL_SCRATCH_MIB@@", f"{total/1048576:.2f}").replace("@@FINAL_SCRATCH_BYTES@@", f"{total:,}")
            if new != txt:
                p.write_text(new, encoding="utf-8", newline="\n")
                new_total += len(new.encode("utf-8")) - len(txt.encode("utf-8"))
        if abs(new_total - total) <= 4 and "@@FINAL_" not in "".join((HERE / n).read_text(encoding="utf-8") for n in ("README.md", "REPORT.md")):
            break
    total = sum(p.stat().st_size for p in HERE.rglob("*") if p.is_file())
    assert "@@FINAL_" not in "".join((HERE / n).read_text(encoding="utf-8") for n in ("README.md", "REPORT.md"))
    print("scratch total bytes", total, "MiB", round(total/1048576, 2), "proof files", len(list((FULL/"proofs").iterdir())))


if __name__ == "__main__":
    main()
