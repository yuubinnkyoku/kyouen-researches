"""Generate instance JSONs (points, quads) for the parabola zero-sum board."""
import json, os, sys
import geom

SOLVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "solver")

def gen(n):
    pts = geom.board_points(n)
    quads = geom.forbidden_quads(n, geom.primary_forbidden)
    path = os.path.join(SOLVER, f"instance_n{n}.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"points": pts, "quads": [list(q) for q in quads]}, fh)
    print(f"n={n} points={len(pts)} quads={len(quads)} -> {path}")

if __name__ == "__main__":
    for n in [int(x) for x in sys.argv[1:]]:
        gen(n)
