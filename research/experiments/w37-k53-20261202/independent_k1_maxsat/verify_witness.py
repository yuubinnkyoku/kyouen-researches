"""Independent verification of the witness, sharing no code with the solvers.

Three levels:
 1. graph level   : the 31 indices in Hprime_q7.txt are pairwise non-adjacent
 2. coordinate level: all pairs of the corresponding projective points have B != 0
 3. board-file level: every one of the 400 lines of w37_board.txt contains at
    most one witness point (the criterion required by the task).
"""
import json
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "tau-q7-and-w35-census-20261202" / "w37_board.txt"
Q = 7


def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError


POINTS = sorted({canon(v) for v in product(range(Q), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(POINTS)}


def hprime_vertex(i):
    """H' vertex i (order written by build.py) -> projective point (t,1,u2,u3)."""
    t = i // 49 + 1
    u2 = (i % 49) // 7
    u3 = i % 7
    return (t, 1, u2, u3)


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def load_graph():
    toks = (HERE / "Hprime_q7.txt").read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, {(min(vals[2 * i], vals[2 * i + 1]), max(vals[2 * i], vals[2 * i + 1]))
               for i in range(m)}


def main():
    n, E = load_graph()
    out = {}
    for name in ("witness_Hprime.txt", "witness_H32_board_labels.txt"):
        pass
    toks = (HERE / "witness_Hprime.txt").read_text().split()
    sz = int(toks[0])
    W = [int(x) for x in toks[1:1 + sz]]
    assert len(set(W)) == sz
    # 1. graph level
    bad_edges = [(u, v) for i, u in enumerate(W) for v in W[i + 1:]
                 if (min(u, v), max(u, v)) in E]
    out["graph"] = dict(size=sz, edges_inside=len(bad_edges), ok=not bad_edges)
    # 2. coordinate level
    pts = [hprime_vertex(i) for i in W]
    orth = sum(1 for i in range(sz) for j in range(i + 1, sz) if B(pts[i], pts[j]) == 0)
    out["coordinates"] = dict(pairs=sz * (sz - 1) // 2, collinear=orth, ok=orth == 0)
    # + the chart origin (t=0,u=0) gives an independent 32-set of H, + p0 = 33
    origin = (0, 1, 0, 0)
    pts32 = pts + [origin]
    orth32 = sum(1 for i in range(len(pts32)) for j in range(i + 1, len(pts32))
                 if B(pts32[i], pts32[j]) == 0)
    out["H_32set"] = dict(pairs=len(pts32) * (len(pts32) - 1) // 2,
                          collinear=orth32, ok=orth32 == 0)
    # 3. board-file level
    bl = sorted(IDX[canon(p)] for p in pts32)
    toksb = BOARD.read_text().split()
    npb, nlb = int(toksb[0]), int(toksb[1])
    vals = list(map(int, toksb[2:]))
    per = len(vals) // nlb
    lines = [vals[i * per:(i + 1) * per] for i in range(nlb)]
    hist = {}
    bad_lines = 0
    for L in lines:
        c = len([x for x in bl if x in L])
        hist[c] = hist.get(c, 0) + 1
        if c > 1:
            bad_lines += 1
    out["board"] = dict(points=npb, lines=nlb, witness_board_points=bl,
                        line_hit_histogram=hist, lines_with_2plus=bad_lines,
                        ok=bad_lines == 0)
    out["verdict"] = ("PASS: 31-point independent set in H' (32 in H, 33 in W(3,7) "
                      "with p0), all three levels"
                      if out["graph"]["ok"] and out["coordinates"]["ok"]
                      and out["H_32set"]["ok"] and out["board"]["ok"] else "FAIL")
    print(json.dumps(out, indent=1))
    (HERE / "verify_witness_out.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
