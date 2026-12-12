"""Go saturated-search driver: exact s(n) for n=15,19,20,21,22.

Generates instance JSONs into solver/, builds solver/satsearch.go to a temp
binary, runs k=6,7,8 searches, verifies witnesses in Python (zero-sum
predicate + determinant spot-check), writes output/go_search.json.
Deterministic except node counts are machine-independent (same algorithm).
"""

import itertools
import json
import os
import shutil
import subprocess
import sys
import tempfile

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SOLVER_DIR = os.path.join(HERE, "solver")
NS = (15, 19, 20, 21, 22)
KS = (6, 7, 8)
NODE_LIMIT = "2000000000"


def verify_witness(n, ts):
    ts = list(ts)
    for quad in itertools.combinations(ts, 4):
        assert not geom.independent_forbidden(quad), (n, quad)
    wset = set(ts)
    for t in range(-n, n + 1):
        if t in wset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(ts, 3)), (n, t)


def main():
    go = shutil.which("go")
    assert go, "go toolchain not found on PATH"
    exe = os.path.join(tempfile.gettempdir(), "parasat.exe")
    subprocess.run([go, "build", "-o", exe, "."], cwd=SOLVER_DIR, check=True)
    results = {"boards": {}}
    for n in NS:
        pts = geom.board_points(n)
        quads = geom.forbidden_quads(n, geom.primary_forbidden)
        inst = os.path.join(SOLVER_DIR, f"instance_n{n}.json")
        with open(inst, "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"points": pts, "quads": [list(q) for q in quads]}, fh)
        entry = {"n": n, "points": len(pts), "forbidden": len(quads), "searches": {}}
        s_val = None
        for k in KS:
            out = subprocess.run(
                [exe, inst, str(k), NODE_LIMIT],
                capture_output=True, text=True, check=True,
            )
            r = json.loads(out.stdout.strip().splitlines()[-1])
            rec = {"found": r["found"], "exhausted": r["exhausted"], "nodes": r["nodes"]}
            if r["found"]:
                wts = [pts[i] for i in r["witness_idx"]]
                verify_witness(n, wts)
                rec["witness_t"] = wts
                if s_val is None:
                    s_val = k
            entry["searches"][str(k)] = rec
            print(f"n={n} k={k} found={r['found']} exhausted={r['exhausted']} nodes={r['nodes']}", flush=True)
        # exactness: all smaller k exhausted-and-not-found, witness at s_val
        if s_val is not None:
            for k in KS:
                if k < s_val:
                    assert entry["searches"][str(k)]["exhausted"]
                    assert not entry["searches"][str(k)]["found"]
        entry["s"] = s_val
        results["boards"][f"n{n}"] = entry
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "go_search.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
