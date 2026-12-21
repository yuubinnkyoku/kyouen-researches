"""Collect every run in output/search_runs into one summary JSON.

Reads only files that quotient_search.exe / verify_solutions.py / the Python
reference runner actually wrote, so the summary cannot contain a number that
was not printed by a program.

usage: python output/search_runs/make_summary.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent  # experiment directory

RUNS = [
    ("W33-identity-m2_points", "W33-identity-m2", "points",
     "system W(3,3), g=identity, m=2; q=3 (calibration, K1716 = 432)"),
    ("p5_02_points", "p5_02", "points", "cell p5_02, point side"),
    ("q7_22a_points", "q7_22a", "points", "cell q7_22a, point side"),
    ("p5_02_lines", "p5_02", "lines",
     "POSITIVE CONTROL: p5_02, line side (3-cover of W(3,7))"),
    ("p3_00_points", "p3_00", "points", "cell p3_00: forcing contradictory"),
    ("p3_01_points", "p3_01", "points", "cell p3_01 (default flags)"),
    ("p3_01_short_subset", "p3_01", "points", "cell p3_01, --heur short --branch subset"),
    ("p3_01_short_wdeg", "p3_01", "points",
     "cell p3_01, --heur short --branch var --varpick wdeg"),
    ("p3_01_short_first_nu", "p3_01", "points",
     "cell p3_01, --heur short --branch var --varpick first --nu"),
]


def read_log(path):
    stats, opts = {}, None
    for raw in Path(path).read_text().splitlines():
        if raw.startswith("# options "):
            opts = raw[len("# options "):]
        f = raw.split()
        if len(f) == 2 and not raw.startswith("#"):
            stats[f[0]] = f[1]
    return stats, opts


def main():
    runs = []
    for tag, cell, side, note in RUNS:
        log = HERE / f"{tag}.log"
        if not log.exists():
            continue
        stats, opts = read_log(log)
        ver = HERE / f"{tag}.json"
        v = json.load(open(ver)) if ver.exists() else None
        runs.append(dict(
            tag=tag, cell=cell, side=side, note=note,
            system=f"output/systems/{tag}.txt",
            log=f"output/search_runs/{tag}.log",
            options=opts,
            status=stats.get("status"),
            solutions=int(stats.get("solutions", -1)),
            nodes=int(stats.get("nodes", -1)),
            entries=int(stats.get("entries", -1)),
            conflicts=int(stats.get("conflicts", -1)),
            elapsed_s=float(stats.get("elapsed_s", -1)),
            nodes_per_s=float(stats.get("nodes_per_s", -1)),
            capped=int(stats.get("capped", -1)),
            limited=int(stats.get("limited", -1)),
            timeout=int(stats.get("timeout", -1)),
            exhaustive=(stats.get("status") in ("exhausted", "trivial_fail")
                        and stats.get("capped") == "0"
                        and stats.get("timeout") == "0"
                        and stats.get("limited") == "0"),
            verified=v,
        ))

    refs = []
    for f in sorted(HERE.glob("*python*.log")):
        for raw in Path(f).read_text().splitlines():
            if raw.startswith("PYRESULT"):
                refs.append(dict(file=f"output/search_runs/{f.name}", line=raw))

    summary = dict(
        binary="quotient_search.exe (gcc 15.2.0, -O3 -std=c11)",
        dump_script="dump_system.py (calls quotient.model_for(name, rep, q, m, force=True))",
        verify_script="verify_solutions.py (rebuilds the model, re-checks every "
                      "equation, then quotient.verify_solution on the full geometry)",
        runs=runs, python_reference=refs,
    )
    path = HERE / "summary.json"
    json.dump(summary, open(path, "w"), indent=1)
    print(f"wrote {path}")
    for r in runs:
        v = r["verified"] or {}
        print(f"  {r['tag']:<26} {r['status']:<12} sol={r['solutions']:<4} "
              f"nodes={r['nodes']:<9} {r['elapsed_s']:.3f}s "
              f"exhaustive={r['exhaustive']} "
              f"verified={v.get('all_verified')} max_bad={v.get('max_bad_lines')}")
    for r in refs:
        print("  ref:", r["line"])


if __name__ == "__main__":
    main()
