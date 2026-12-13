import json, sys
from geom import board_points, forbidden_quads, primary_forbidden
n = int(sys.argv[1])
out = sys.argv[2]
pts = board_points(n)
quads = [list(q) for q in forbidden_quads(n, primary_forbidden)]
with open(out, "w") as f:
    json.dump({"points": pts, "quads": quads}, f)
print(f"n={n} m={len(pts)} quads={len(quads)} -> {out}")
