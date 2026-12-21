"""Verify the q=7 board against the sibling reference w37_board.txt."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ref = (HERE.parents[1] / "tau-q7-and-w35-census-20261202" / "w37_board.txt").read_text().splitlines()
npts, nlines = map(int, ref[0].split())
want = [tuple(map(int, ln.split())) for ln in ref[1:] if ln.strip()]
d = json.loads((HERE / "board_q7.json").read_text())
got = [tuple(L) for L in d["lines"]]
pts = [tuple(x) for x in d["points"]]
ok = got == want
print("reference:", npts, "points", nlines, "lines | mine:", len(pts), len(got))
print("lines identical:", ok)
if not ok:
    print("first difference:", [ (i, got[i], want[i]) for i in range(min(len(got), len(want))) if got[i] != want[i] ][:3])
# independent structural check straight from the coordinates
Q = 7


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


assert len(pts) == len(set(pts)) == 400
idxs = {p: i for i, p in enumerate(pts)}
for L in got:
    assert len(L) == 8 and len(set(L)) == 8
    base = pts[L[0]]
    for a in L:
        for b in L:
            assert B(pts[a], pts[b]) == 0, "line not totally isotropic"
# every isotropic pair lies on exactly one listed line
nc = 0
for i in range(400):
    for j in range(i + 1, 400):
        if B(pts[i], pts[j]) == 0:
            nc += 1
cnt = [[0] * 400 for _ in range(400)] if False else None
pair = {}
for li, L in enumerate(got):
    for a in range(8):
        for b in range(a + 1, 8):
            pair[(L[a], L[b])] = pair.get((L[a], L[b]), 0) + 1
print("isotropic pairs:", nc, "| pairs covered once:", len(pair),
      "| all multiplicity 1:", set(pair.values()) == {1})
assert len(pair) == nc and set(pair.values()) == {1}
lines_txt = "\n".join([
    f"reference {npts} points {nlines} lines",
    f"mine {len(pts)} points {len(got)} lines",
    f"lines_identical={ok}",
    f"isotropic_pairs={nc} pairs_on_unique_line={len(pair)}",
])
(HERE / "board_compare.txt").write_text(lines_txt + "\n")
print(lines_txt)
