#!/usr/bin/env python3
"""Render compact human-readable tables from output/results_summary.json."""
from __future__ import annotations
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def main():
    d = json.loads((OUT / "results_summary.json").read_text())
    lines = []
    w = lines.append
    w("# a19 round19 tables (generated from output/results_summary.json)")
    w(f"generated_at_read = {d['generated']}")
    w("")
    w("## Direct attempts")
    for m in d["direct_model"]["attempts"]:
        w(f"- {m['tag']}: attempted={m['attempted_cases']} persisted_json={m['persisted_case_json']} statuses={m['status_counts']} any_found={m['any_found']} note={m['note']}")
    w("")
    w(f"Direct final: {d['direct_model']['final_status_counts']} all_55_infeasible={d['direct_model']['all_55_infeasible']}")
    if d["direct_model"].get("wall_stats_s_infeasible"):
        w(f"Direct INFEASIBLE wall stats s: {d['direct_model']['wall_stats_s_infeasible']}")
    w("")
    w("## Direct per-case")
    w("| n2 | R-pair | final | solved in | wall s | conflicts | branches | workers | attempts |")
    w("|---|---|---|---|---|---|---|---|---|")
    for r in d["direct_model"]["cases"]:
        atts = "; ".join(
            f"{a['tag']}:{a['status']}" + (f"@{a.get('wall')}" if a.get("wall") is not None else "")
            for a in r["attempts"])
        w(f"| {r['n2']} | {{{r['rep'][0]},{r['rep'][1]}}} | {r['final_status']} | {r['solved_in'] or '-'} | "
          f"{r['wall_s'] if r['wall_s'] is not None else '-'} | {r['conflicts'] if r['conflicts'] is not None else '-'} | "
          f"{r['branches'] if r['branches'] is not None else '-'} | {r['workers'] if r['workers'] is not None else '-'} | {atts} |")
    w("")
    w("## Compact per-pattern summary")
    w(f"total cases={d['compact_model']['n_cases']} statuses={d['compact_model']['final_status_counts']} all_175_infeasible={d['compact_model']['all_175_infeasible']} any_found={d['compact_model']['any_found']}")
    st = d["compact_model"].get("solve_s_stats")
    wt = d["compact_model"].get("wall_s_stats")
    w(f"solve_s stats={st}")
    w(f"wall_s stats={wt}")
    w("")
    w("| pattern | degrees | cases | status | solve s min-max | conflicts max | branches max | nP/nN/shared range | vars max | cons max |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in d["compact_model"]["cases"]:
        by[r["pattern"]].append(r)
    for pname in sorted(by):
        rs = by[pname]
        deg = tuple(int(c) for c in pname[1:])
        sts = Counter(r["status"] for r in rs)
        solve = [r["solve_s"] for r in rs]
        nuniq = sorted({(r["nP"], r["nN"], r["shared"]) for r in rs})
        w(f"| {pname} | {deg} | {len(rs)} | {dict(sts)} | {min(solve):.3f}-{max(solve):.3f} | "
          f"{max(r['conflicts'] for r in rs)} | {max(r['branches'] for r in rs)} | {nuniq} | "
          f"{max(r['nmodel_vars'] for r in rs)} | {max(r['nmodel_constraints'] for r in rs)} |")
    w("")
    w("## Compact per-case (175 rows)")
    w("| pattern | rep | status | solve s | build s | conflicts | branches |")
    w("|---|---|---|---|---|---|---|")
    for r in d["compact_model"]["cases"]:
        w(f"| {r['pattern']} | {r['rep']} | {r['status']} | {r['solve_s']} | {r['build_s']} | {r['conflicts']} | {r['branches']} |")
    w("")
    w("## Conclusion")
    for k, v in d["conclusion"].items():
        w(f"- {k}: {v}")
    (OUT / "report_tables.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", OUT / "report_tables.txt", "lines", len(lines))


if __name__ == "__main__":
    main()
