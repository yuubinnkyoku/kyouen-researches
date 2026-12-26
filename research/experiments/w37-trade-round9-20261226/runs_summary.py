#!/usr/bin/env python3
"""Summarise all round9 CP-SAT result JSONs into output/runs_summary.json."""
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
OUT = HERE / "output" / "runs_summary.json"


def main():
    rows = []
    for p in sorted(RUNS.glob("*.json")):
        d = json.loads(p.read_text())
        rows.append(dict(
            file=p.name, tag=d.get("tag"), a=d.get("a"), n2=d.get("n2"),
            partial=d.get("partial"), workers=d.get("workers"),
            time_limit=d.get("time_limit"), status=d.get("status"),
            wall_s=d.get("wall_s"), solve_s=d.get("solve_s"),
            conflicts=d.get("conflicts"), branches=d.get("branches"),
            found=d.get("FOUND", False),
            verification_ok=(d.get("verification") or {}).get("ok") if d.get("verification") else None,
        ))
    rows.sort(key=lambda r: (r["a"], bool(r["partial"]), r["n2"], str(r["tag"])))
    out = dict(count=len(rows), any_found=any(r["found"] for r in rows), rows=rows)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(f"{'file':34s} {'a':>2s} {'n2':>2s} {'part':>5s} {'lim':>5s} {'status':>12s} {'wall':>7s} {'conf':>7s}")
    for r in rows:
        print(f"{r['file'][:34]:34s} {r['a']:2d} {r['n2']:2d} {str(r['partial']):>5s} {r['time_limit']:5.0f} {str(r['status']):>12s} {r['wall_s']:7.2f} {str(r['conflicts']):>7s}")


if __name__ == "__main__":
    main()
