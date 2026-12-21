"""Driver: Go retrograde for n=2,3,4; Python retrograde for n=2,3;
Python BFS state/edge recount for n=4.  Asserts agreement and writes
output/results.json (deterministic, no timing fields).
"""

import json
import os
import shutil
import subprocess
import tempfile

import brute

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def go_solve(n):
    go = shutil.which("go")
    assert go, "go toolchain not found on PATH"
    solver_dir = os.path.join(HERE, "solver")
    exe = os.path.join(tempfile.gettempdir(), "sim_solver.exe")
    subprocess.run([go, "build", "-o", exe, "."], cwd=solver_dir, check=True)
    out = subprocess.run(
        [exe, str(n), "400000000"], capture_output=True, text=True, check=True
    )
    return json.loads(out.stdout.strip().splitlines()[-1])


def main():
    results = {"boards": {}, "checks": {}}
    for n in (2, 3, 4):
        g = go_solve(n)
        entry = {"go": g}
        if n <= 3:
            b = brute.solve(n)
            entry["python"] = b
            for key in ("outcome", "states", "edges", "nquads",
                        "p1_win_states", "p2_win_states", "draw_states",
                        "winning_first_moves"):
                gv = g[key] if g[key] is not None else []
                assert gv == b[key], (n, key, g[key], b[key])
            results["checks"][f"n{n}_go_python_agree"] = True
        else:
            b = brute.count_graph(n)
            entry["python_bfs_count"] = b
            assert g["states"] == b["states"], (g["states"], b["states"])
            assert g["edges"] == b["edges"], (g["edges"], b["edges"])
            assert g["nquads"] == b["nquads"]
            results["checks"]["n4_go_python_bfs_agree"] = True
        results["boards"][f"n{n}"] = entry
        print(f"n={n}: {g['outcome']} states={g['states']} edges={g['edges']}", flush=True)

    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "results.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
