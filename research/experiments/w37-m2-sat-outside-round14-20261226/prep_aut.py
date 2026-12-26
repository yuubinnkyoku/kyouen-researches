#!/usr/bin/env python3
"""Prepare geometry.txt / tasks.bin for ir_aut_m2.exe from classified results."""
import json, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402
lines = [tuple(sorted(L)) for L in wplane.build(7)["iso_lines"]]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
with open(HERE / "geometry.txt", "w", encoding="ascii") as f:
    f.write("400 400\n")
    for L in lines:
        f.write(" ".join(str(p) for p in L) + "\n")
# read all masks from results.jsonl (classified, validated) or models_hex if none
hexes = []
res = HERE / "results.jsonl"
if res.exists():
    for ln in res.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            hexes.append(json.loads(ln)["hex"])
if not hexes:
    for ln in (HERE / "models_hex.txt").read_text(encoding="ascii").splitlines():
        if ln.strip():
            hexes.append(ln.strip())
# dedupe preserving order
seen = set(); uniq = []
for h in hexes:
    if h not in seen:
        seen.add(h); uniq.append(h)
with open(HERE / "aut_tasks_hex.txt", "w", encoding="ascii") as f:
    for h in uniq:
        f.write(h + "\n")
with open(HERE / "tasks.bin", "wb") as f:
    f.write(struct.pack("<I", len(uniq)))
    for h in uniq:
        m = int(h, 16)
        ls = [l for l in range(400) if (m >> l) & 1]
        assert len(ls) == 100
        f.write(struct.pack("<100H", *ls))
print("tasks", len(uniq), "geometries", len(lines))
