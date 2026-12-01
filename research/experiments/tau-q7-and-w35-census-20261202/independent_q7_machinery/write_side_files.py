"""Write plain-text geometry side files for the C programs."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
g = json.loads((OUT / "w37_geom.json").read_text(encoding="utf-8"))
pts = g["points"]
assert len(pts) == 400
(OUT / "points_w37.txt").write_text(
    "\n".join(" ".join(str(c) for c in p) for p in pts) + "\n", encoding="utf-8")

sp = json.loads((OUT / "spreads.json").read_text(encoding="utf-8"))["one_spread"]
assert len(sp) == 50
(OUT / "spread_w37.txt").write_text("\n".join(str(x) for x in sp) + "\n", encoding="utf-8")
print("wrote points_w37.txt (%d) and spread_w37.txt (%d)" % (len(pts), len(sp)))
