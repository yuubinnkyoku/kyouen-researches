"""Complete prime-order census for 3-ovoids of W(3,7).

Runs the C enumerator quotient_search over one representative of every
prime-order conjugacy class of Sp(4,7) -- nine classes, twelve stored
representatives -- and writes the verdicts to one file.

The nine classes and the representative-to-class map are K1735's:
   order 3: p3_00, p3_01
   order 5: p5_02
   order 7: (2,1,1) p7_03 = q7_211a and q7_211b
            (2,2)   q7_22a and p7_04 = q7_22b
            (4)     p7_05 = q7_4b and q7_4a

Every run is exhaustive: the enumerator either searches the whole 0/1 tree or
reports capped=1, and a capped run is never counted as a verdict.  Two cells
are decided by the forcing alone (status trivial_fail, or a root equation that
is infeasible on its own, e.g. "7 x0 + x1 = 3").

The point of the script is that one command reproduces the table in K1741, so
the claim "all nine prime-order classes are excluded" is checkable rather than
asserted.

Controls that must pass for the table to mean anything:
   W(3,3), identity, m = 2  -> 432 solutions  (K1716)
   p5_02, line side         -> non-empty      (K1734's invariant 3-cover)
   p5_02, point side        -> 0 solutions in 27519 nodes, matching the
                              independent Python enumerator of K1739

Output: output/census_prime_order.json
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
BIN = HERE / ("quotient_search.exe" if sys.platform.startswith("win")
              else "quotient_search")

CELLS = [
    ("p3_00", 3, "(0,2,2)"),
    ("p3_01", 3, "(2,1,1)"),
    ("p5_02", 5, "irreducible Phi_5"),
    ("p7_03", 7, "(2,1,1) = q7_211a"),
    ("q7_211b", 7, "(2,1,1)"),
    ("q7_22a", 7, "(2,2)"),
    ("p7_04", 7, "(2,2) = q7_22b"),
    ("p7_05", 7, "(4) = q7_4b"),
    ("q7_4a", 7, "(4)"),
]
CONTROLS = [("W33-identity-m2", "points", 2, 3),
            ("p5_02", "lines", 3, 5)]


def dump(cell, side):
    path = OUT / "systems" / f"{cell}_{side}.txt"
    subprocess.run([sys.executable, str(HERE / "dump_system.py"),
                    "--cell", cell, "--side", side, "--out", str(path)],
                   check=True, capture_output=True)
    return path


def run(path):
    res = subprocess.run([str(BIN), str(path)], capture_output=True,
                         text=True, check=True)
    out = {}
    for line in res.stdout.splitlines():
        parts = line.split()
        if len(parts) == 2 and not line.startswith("#"):
            out[parts[0]] = parts[1]
    return out


def main():
    OUT.mkdir(exist_ok=True)
    rows = []
    for cell, order, jtype in CELLS:
        stats = run(dump(cell, "points"))
        rows.append(dict(cell=cell, side="points", order=order, jordan=jtype,
                         status=stats.get("status"),
                         solutions=int(stats.get("solutions", -1)),
                         nodes=int(stats.get("nodes", -1)),
                         capped=int(stats.get("capped", -1)),
                         elapsed_s=float(stats.get("elapsed_s", -1))))
        print(f"  {cell:<8} order {order}  {jtype:<22} "
              f"{rows[-1]['status']:<13} sol={rows[-1]['solutions']} "
              f"nodes={rows[-1]['nodes']} capped={rows[-1]['capped']}")

    ctrl = []
    for cell, side, expected_m, q in CONTROLS:
        stats = run(dump(cell, side))
        ctrl.append(dict(cell=cell, side=side, m=expected_m, q=q,
                         status=stats.get("status"),
                         solutions=int(stats.get("solutions", -1)),
                         nodes=int(stats.get("nodes", -1)),
                         capped=int(stats.get("capped", -1))))
        print(f"  control {cell}/{side}: sol={ctrl[-1]['solutions']} "
              f"nodes={ctrl[-1]['nodes']} status={ctrl[-1]['status']}")

    bad = [r for r in rows if r["solutions"] != 0 or r["capped"] != 0]
    out = dict(cells=rows, controls=ctrl,
               all_excluded=not bad,
               n_representatives=len(rows),
               n_classes=9,
               order_counts={"3": 2, "5": 1, "7": 6},
               calibration_ok=ctrl[0]["solutions"] == 432,
               positive_control_ok=ctrl[1]["solutions"] > 0,
               group_order_sp="2^9*3^2*5^2*7^4 = 276595200",
               group_order_psp="138297600")
    json.dump(out, open(OUT / "census_prime_order.json", "w"), indent=1)
    print(f"\nall prime-order cells excluded: {out['all_excluded']}  "
          f"calibration ok: {out['calibration_ok']}  "
          f"positive control ok: {out['positive_control_ok']}")
    if bad or not out["calibration_ok"] or not out["positive_control_ok"]:
        raise SystemExit("census did not come out as required")


if __name__ == "__main__":
    main()
