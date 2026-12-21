"""Go saturated-search extension: exact s(n) for n=23..27 (and attempt n=28).

Same method as go_search.py: solver/satsearch.go with the Python
find_saturated_of_size pruning.  For each n, k is searched upward until a
witness is found; s is exact iff all smaller k exhausted without a find.
Writes output/go_search2.json.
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
NODE_LIMIT = "4000000000"


def verify_witness(n, ts):
    ts = list(ts)
    for quad in itertools.combinations(ts, 4):
        assert not geom.independent_forbidden(quad), (n, quad)
    wset = set(ts)
    for t in range(-n, n + 1):
        if t in wset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(ts, 3)), (n, t)


def instance_path(n):
    pts = geom.board_points(n)
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    inst = os.path.join(SOLVER_DIR, f"instance_n{n}.json")
    with open(inst, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"points": pts, "quads": [list(q) for q in quads]}, fh)
    return inst, pts, len(quads)


def main():
    ns = [int(x) for x in sys.argv[1:]] or [23, 24, 25, 26, 27]
    go = shutil.which("go")
    assert go, "go toolchain not found on PATH"
    exe = os.path.join(tempfile.gettempdir(), "parasat.exe")
    subprocess.run([go, "build", "-o", exe, "."], cwd=SOLVER_DIR, check=True)
    results = {"boards": {}}
    prev_path = os.path.join(OUT, "go_search2.json")
    if os.path.exists(prev_path):
        results["boards"].update(json.load(open(prev_path))["boards"])
    for n in ns:
        inst, pts, nquads = instance_path(n)
        entry = {"n": n, "points": len(pts), "forbidden": nquads, "searches": {}}
        s_val = None
        for k in range(3, 12):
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
                s_val = k
            entry["searches"][str(k)] = rec
            print(f"n={n} k={k} found={r['found']} exhausted={r['exhausted']} nodes={r['nodes']}", flush=True)
            if not r["exhausted"]:
                break
            if r["found"]:
                break
        entry["s"] = s_val
        # exactness: every smaller k (from 3) exhausted-not-found
        entry["s_exact"] = bool(
            s_val is not None
            and all(entry["searches"][str(k)]["exhausted"] and not entry["searches"][str(k)]["found"]
                    for k in range(3, s_val))
        )
        results["boards"][f"n{n}"] = entry
        print(f"n={n} s={s_val} exact={entry['s_exact']}", flush=True)
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, "go_search2.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(results, fh, indent=1, sort_keys=True)
            fh.write("\n")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "go_search2.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
