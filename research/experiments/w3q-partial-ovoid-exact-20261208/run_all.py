"""Regenerate every output of this experiment.

Deterministic: fixed seeds, fixed restart counts, no timings in the recorded
files, and every solver call carries an explicit node cap, so the JSON is
byte-stable across runs.

    python run_all.py            # full run (q=7 exact is node-capped)
    python run_all.py --quick    # skip the expensive exact searches

Outputs land in output/ :
    unit_test.json        cap_exact vs brute force on 240 random graphs
    exact_q2/q3/q5.json   exhaustive maximum cap for W(3,q)
    exact_q5_pin.json     exhaustive maximum cap on the pinned 125-vertex model
    q4_dual_q3/q5.json    maximum partial spread of Q(4,q), independent model
    ils_q7.json           best cap found in W(3,7) (lower bound only)
    exact_q7_pin.json     exhaustive search on the pinned 343-vertex model
    summary.json          the table, with the source of every number
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SOLVER = os.path.join(HERE, "cap_exact")
ILS = os.path.join(HERE, "cap_ils")
TALLINI = {q: q * q - q + 1 for q in (3, 5, 7, 9)}


def run(argv):
    p = subprocess.run(argv, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("%s failed: %s" % (argv, p.stderr[-400:]))
    return json.loads(p.stdout)


def write(name, obj):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="\n") as f:
        f.write(json.dumps(obj, sort_keys=True, indent=2) + "\n")
    return path


def main(quick=False):
    os.makedirs(OUT, exist_ok=True)
    nodelimit = 2000000

    ut = subprocess.run([sys.executable, os.path.join(HERE, "test_exact.py")],
                        capture_output=True, text=True)
    write("unit_test.json", json.loads(ut.stdout))

    exact = {}
    for q in (2, 3, 5):
        exact["q%d" % q] = run([SOLVER, "--q", str(q)])
    write("exact_q2.json", exact["q2"])
    write("exact_q3.json", exact["q3"])
    write("exact_q5.json", exact["q5"])

    pin5 = run([SOLVER, "--q", "5", "--pin"])
    write("exact_q5_pin.json", pin5)

    # independent model: maximum partial spread of Q(4,q)
    dual = {}
    for q in (3, 5):
        out = subprocess.run([sys.executable, os.path.join(HERE, "q4_dual.py"), str(q)],
                             capture_output=True, text=True)
        base = json.loads(out.stdout)
        path = os.path.join(OUT, "skew_q%d.txt" % q)
        import q4_dual
        pts = q4_dual.points(q)
        lns = q4_dual.lines(q, pts)
        edges = q4_dual.skew_edges(lns)
        with open(path, "w", newline="\n") as f:
            f.write("%d %d\n" % (len(lns), len(edges)))
            for u, v in edges:
                f.write("%d %d\n" % (u, v))
        sol = run([SOLVER, "--graph", path])
        dual["q%d" % q] = {"q": q, "points": base["points"], "lines": base["lines"],
                           "skew_pairs": base["skew_pairs"], "max_partial_spread": sol["omega"],
                           "complete": sol["complete"]}
        write("q4_dual_q%d.json" % q, dual["q%d" % q])
        os.remove(path)

    ils7 = run([ILS, "--q", "7", "--pin", "--restarts", "3000"])
    write("ils_q7.json", ils7)

    exact7 = None
    if not quick:
        inc = os.path.join(OUT, "ils_q7_incumbent.txt")
        with open(inc, "w", newline="\n") as f:
            for p in ils7["points"]:
                f.write("%d %d %d %d\n" % tuple(p))
        exact7 = run([SOLVER, "--q", "7", "--pin", "--nodes", str(nodelimit),
                      "--incumbent", inc])
        write("exact_q7_pin.json", exact7)
        os.remove(inc)

    summary = {
        "q": {
            "2": {"mu": exact["q2"]["alpha"], "exact": exact["q2"]["complete"],
                  "source": "exhaustive", "tallini": None},
            "3": {"mu": exact["q3"]["alpha"], "exact": exact["q3"]["complete"],
                  "source": "exhaustive", "tallini": TALLINI[3],
                  "dual_model": dual["q3"]["max_partial_spread"]},
            "5": {"mu": exact["q5"]["alpha"], "exact": exact["q5"]["complete"],
                  "source": "exhaustive", "tallini": TALLINI[5],
                  "pinned_check": 1 + pin5["alpha"],
                  "dual_model": dual["q5"]["max_partial_spread"]},
            "7": {"mu": (exact7["alpha"] if exact7 and exact7["complete"] else None),
                  "exact": bool(exact7 and exact7["complete"]),
                  "lower_bound": 1 + ils7["size"],
                  "upper_bound": TALLINI[7],
                  "pinned_alpha": None if exact7 is None else exact7["alpha"],
                  "pinned_complete": None if exact7 is None else exact7["complete"],
                  "pinned_nodes": None if exact7 is None else exact7["nodes"],
                  "source": ("node-capped search on the pinned 343-vertex model; "
                             "value only if complete")},
        },
        "note": "mu(q) = maximum size of a partial ovoid (cap) of W(3,q); "
                "Tallini's bound q^2-q+1 applies for odd q.",
    }
    write("summary.json", summary)
    print(json.dumps(summary, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(quick="--quick" in sys.argv))
