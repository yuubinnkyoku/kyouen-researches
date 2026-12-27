#!/usr/bin/env python3
"""Residual 2cover completion containing R49=S0-{line} for all 50 lines; lean CaDiCaL.
Also tests a49 fixed pair U=index0,V=index25 R=A0.
Writes results/residual_a49_sat.json.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import residual as RR

PACK = RR.PACK


def init():
    global SPREADS, LINES, THROUGH
    SPREADS = json.load(open(PACK))["spreads"]
    LINES, THROUGH = RR.load_geom()


def task(line):
    S0 = set(SPREADS[8])
    R = sorted(S0 - {line})
    assert len(R) == 49
    out = RR.solve_sat(LINES, THROUGH, R, 180, 0)
    out["removed_line"] = line
    if "solution" in out:
        out["solution"].pop("C", None)
    return out


def main():
    spreads = json.load(open(PACK))["spreads"]
    S0 = set(spreads[8])
    lines = sorted(S0)
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=15, initializer=init) as ex:
        futs = {ex.submit(task, l): l for l in lines}
        for fut in as_completed(futs):
            out = fut.result()
            results.append(out)
            print(f"line {out['removed_line']:3d} {out['status']:8s} wall {out['wall']:.2f}", flush=True)
    results.sort(key=lambda r: r["removed_line"])
    # explicit lead pair (U=0,V=25), R0=U-{0}
    U0 = set(spreads[0]); V25 = set(spreads[25])
    assert U0 & V25 == {0}
    R0 = sorted(U0 - {0})
    LINES, THROUGH = RR.load_geom()
    ex0 = RR.solve_sat(LINES, THROUGH, R0, 180, 0)
    ex0["example"] = "U=index0,V=index25,R=U-{0}"
    if "solution" in ex0:
        ex0["solution"].pop("C", None)
    out = dict(a49_all50_sat_status_hist={}, rows=results, example_U0_V25=ex0, wall=time.time() - t0,
               note="R49=S0-{line}, 50 distinct R49 for S0=index8; plus lead pair R=U0-{0}")
    from collections import Counter
    out["a49_all50_sat_status_hist"] = dict(Counter(r["status"] for r in results))
    (HERE / "results" / "residual_a49_sat.json").write_text(json.dumps(out, indent=1))
    print("HIST", out["a49_all50_sat_status_hist"], "example", ex0["status"], "wall", out["wall"])


if __name__ == "__main__":
    main()
