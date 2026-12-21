"""Independent verification of a partial ovoid (independent set) of W(3,7).

Checks, from two independent sources:
  (a) COORDINATES: rebuild W(3,7) from F_7^4 with B(x,y)=x0y1-x1y0+x2y3-x3y2 as
      points = 1-dim subspaces and lines = totally isotropic 2-spaces; the rebuilt line list
      must equal the board file, and no two witness points may be collinear (B != 0).
  (b) RAW BOARD: every one of the 400 board lines contains at most one witness point.

Also checks that every witness point is non-collinear with board point 0, so the set
together with point 0 is a partial ovoid of W(3,7) of size |S|+1 (i.e. K(1) >= |S|+1).

Usage: python verify.py WITNESS_FILE [WITNESS_FILE...]
       WITNESS_FILE = whitespace-separated H-indices (0..342) or board ids prefixed "p".
Writes verify_out.txt and (for the first file) witness.json.
"""
import itertools, json, sys
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOARD = ROOT / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"

out_lines = []
def say(s):
    print(s); out_lines.append(s)

# ---------------------------------------------------------------- board file
with open(BOARD) as f:
    hdr = f.readline().split()
    NP, NL = int(hdr[0]), int(hdr[1])
    board = [[int(x) for x in f.readline().split()] for _ in range(NL)]
say("[board] file %s : %d points, %d lines" % (BOARD.name, NP, NL))
line_set_file = {frozenset(L) for L in board}
assert len(line_set_file) == NL

# ------------------------------------------------------ geometry from scratch
def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError

PTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(PTS)}
assert len(PTS) == NP, (len(PTS), NP)

def B(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % Q

lines_rebuilt = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(PTS[i], PTS[j]) != 0:
            continue
        span = set()
        for a in range(Q):
            for b in range(Q):
                if (a, b) == (0, 0):
                    continue
                span.add(IDX[canon(tuple((a*PTS[i][k] + b*PTS[j][k]) % Q for k in range(4)))])
        if len(span) == Q + 1:
            lines_rebuilt.add(frozenset(span))
say("[geom ] rebuilt lines = %d ; equals board line set: %s"
    % (len(lines_rebuilt), lines_rebuilt == line_set_file))
assert lines_rebuilt == line_set_file, "line conventions disagree with the board file"

# point 0 and the 343 points not collinear with it
coll0 = set()
for L in board:
    if 0 in L:
        coll0 |= set(L)
H_ids = [p for p in range(NP) if p not in coll0]
say("[geom ] |perp(0) including 0| = %d ; H = %d points" % (len(coll0), len(H_ids)))
assert len(H_ids) == 343

def independent(ids):
    ids = sorted(set(ids))
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            if B(PTS[ids[a]], PTS[ids[b]]) == 0:
                return False, (ids[a], ids[b])
    return True, None

def board_ok(ids):
    s = set(ids)
    worst = 0
    for L in board:
        worst = max(worst, len(s & set(L)))
    return worst

# ------------------------------------------------------------------ witnesses
files = [Path(a) for a in sys.argv[1:]]
if not files:
    files = [HERE / "seed32.txt"]
summary = {}
for wf in files:
    txt = wf.read_text().split()
    ids = []
    for t in txt:
        t = t.strip()
        if not t:
            continue
        if t.startswith("p"):
            ids.append(int(t[1:]))
        else:
            ids.append(H_ids[int(t)])
    ids = sorted(set(ids))
    ok_pair, bad = independent(ids)
    m = board_ok(ids)
    noncol0 = all(B(PTS[p], PTS[0]) != 0 for p in ids)
    say("")
    say("=== %s ===" % wf.name)
    say("  |S| = %d (distinct)" % len(ids))
    say("  (a) coordinates: pairwise B != 0 (no two collinear) = %s %s" % (ok_pair, "" if ok_pair else bad))
    say("  (b) raw board   : max witness points on any of the 400 lines = %d (must be <= 1) -> %s"
        % (m, "OK" if m <= 1 else "FAIL"))
    say("  every point non-collinear with point 0 = %s  => partial ovoid size %d in W(3,7)"
        % (noncol0, len(ids) + (1 if noncol0 else 0)))
    say("  board ids: %s" % ids)
    summary[wf.name] = {"size": len(ids), "coord_ok": ok_pair, "max_per_line": m,
                        "noncollinear_with_0": noncol0, "board_ids": ids}
    if len(ids) >= 32:
        (HERE / "witness.json").write_text(json.dumps({
            "graph": "H = 343 points of W(3,7) not collinear with point 0",
            "independent_set_size": len(ids),
            "H_indices": [int(t) for t in txt if not t.startswith("p")],
            "board_point_ids": ids,
            "partial_ovoid_size_with_point_0": len(ids) + 1,
            "verified": {"coordinates_pairwise_noncollinear": ok_pair,
                         "raw_board_max_per_line": m,
                         "noncollinear_with_point_0": noncol0},
        }, indent=1) + "\n")
        say("  -> wrote witness.json")

(HERE / "verify_out.txt").write_text("\n".join(out_lines) + "\n")
allok = all(v["coord_ok"] and v["max_per_line"] <= 1 for v in summary.values())
say("")
say("VERDICT: %s" % ("ALL CHECKS PASS" if allok else "SOME CHECK FAILED"))
