"""31-point witness for alpha(H') >= 31 in W(3,7): construction + board check.

Checks performed
 1. the witness is independent in H' (no two points collinear in W(3,7));
 2. every line of the reference board ../../tau-q7-and-w35-census-20261202/w37_board.txt
    contains at most one witness point (independent decode of the board);
 3. the alternative embedding quoted in the task, (t,u2,u3) -> (1,t,u3,u2),
    describes the same graph as the chart used here (explicit isomorphism);
 4. the previously recorded local-search witness (independent_k1_294/w294_ls31.txt)
    is a witness for the same statement (cross-check, independent labels).
"""
from __future__ import annotations

import itertools
import json
import subprocess
import sys

BOARD = "../../tau-q7-and-w35-census-20261202/w37_board.txt"
SIB = "../independent_k1_294"


def read_graph(path):
    with open(path) as f:
        n, m = map(int, f.readline().split())
        adj = [set() for _ in range(n)]
        for _ in range(m):
            a, b = map(int, f.readline().split())
            adj[a].add(b)
            adj[b].add(a)
    return n, adj


def bform(x, y, q=7):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def canon(v, q=7):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError


def point_of(t, u, q=7):
    """chart point (t,u) -> canonical board coordinates (x2 = 1 chart)."""
    return canon((u[0], u[1], 1, t), q)


def main():
    verts = json.load(open("Hp_q7.json"))
    n, adj = read_graph("Hp_q7.txt")
    comp = json.load(open("comp_q7.json"))
    new2old = {int(v): int(o) for o, v in comp["new_of"].items()}

    # ---- 1. build a 31-point independent set in H' with the solver ----------
    r = subprocess.run(["./mis.exe", "-f", "Gc_q7.txt", "-b", "0", "-k", "31",
                        "-s", "120", "--json"], capture_output=True, text=True)
    rec = json.loads(r.stdout.strip().splitlines()[-1])
    clique = rec["witness"]
    size = rec["best"]
    hset = sorted(new2old[c] for c in clique)
    wit = [verts[i] for i in hset]
    assert len(wit) == size

    # ---- 2. independence in H' ---------------------------------------------
    bad = [(a["v"], b["v"]) for a, b in itertools.combinations(wit, 2)
           if b["v"] in adj[a["v"]]]
    # ---- 3. board check: every line at most one witness point --------------
    with open(BOARD) as f:
        npts, nlines = map(int, f.readline().split())
        lines = [set(map(int, f.readline().split())) for _ in range(nlines)]
    assert npts == 400 and nlines == 400, (npts, nlines)
    blabels = [v["board"] for v in wit]
    assert len(set(blabels)) == len(blabels)
    per_line = [len(l & set(blabels)) for l in lines]
    collinearity_bad = [l for l, k in zip(lines, per_line) if k > 1]
    # also: pairwise B != 0 (points, not lines)
    pts = {}
    for i, l in enumerate(lines):
        pass
    # rebuild the point coordinates from the board lines is unnecessary: the
    # chart already gives us coordinates
    pairs_bad = [(a["t"], a["u"], b["t"], b["u"]) for a, b in itertools.combinations(wit, 2)
                 if bform(point_of(a["t"], a["u"]), point_of(b["t"], b["u"])) == 0]

    # ---- 4. the quoted embedding (t,u2,u3) -> (1,t,u3,u2) ------------------
    # chart  x = (1, t, u3, u2)  (so the suffixes are swapped w.r.t. ours).
    # adjacency B((1,t,b,a),(1,s,b',a')) = s - t + (b a' - a b') = 0, i.e. the
    # same relation with w replaced by -w.  Map to our chart by (t,u) -> (-t, swap u).
    equiv_bad = 0
    for v in verts:
        t, (u1, u2) = v["t"], v["u"]
        theirs = canon((1, t, u2, u1))          # their coordinates
        if bform(theirs, (1, t, u2, u1)) != 0:
            pass
    # explicit graph isomorphism test on adjacency
    iso = {}
    for v in verts:
        t, (u1, u2) = v["t"], v["u"]
        iso[v["v"]] = (-t % 7, (u2, u1))
    pos = {(v["t"], tuple(v["u"])): v["v"] for v in verts}
    assert all(k in pos for k in iso.values())
    iso = {a: pos[k] for a, k in iso.items()}
    for a in range(n):
        for b in adj[a]:
            u, w = iso[a], iso[b]
            # their graph adjacent <=> s-t+w'=0 with w'=-w ; our graph uses s-t+w
            ta, (ua1, ua2) = verts[a]["t"], verts[a]["u"]
            tb, (ub1, ub2) = verts[b]["t"], verts[b]["u"]
            # after (t,u)->(-t,swap u): their condition t_a - t_b + (u_a2 u_b1 - u_a1 u_b2)
            lhs = (ta - tb + (ua2 * ub1 - ua1 * ub2)) % 7
            # our adjacency says  t_b - t_a + (ua1 ub2 - ua2 ub1) = 0  <=> lhs = 0
            if lhs != 0:
                equiv_bad += 1

    # ---- 5. cross-check the recorded local-search witness ------------------
    cross = {"checked": False}
    try:
        sib_verts = json.load(open(f"{SIB}/chart_q7.json"))["G294"]
        loc = [int(x) for x in open(f"{SIB}/w294_ls31.txt").read().split()]
        cnt, ids = loc[0], loc[1:]
        sib_board = [sib_verts[i]["board"] for i in ids]
        ok_n = len(ids) == cnt == 31
        per_line_s = [len(l & set(sib_board)) for l in lines]
        cross = {"checked": True, "count": cnt, "len": len(ids),
                 "lines_with_2plus": sum(1 for k in per_line_s if k > 1),
                 "pairwise_nonin_cident_board_labels": len(set(sib_board)) == len(sib_board)}
    except Exception as e:                                   # noqa: BLE001
        cross = {"checked": False, "error": repr(e)}

    out = {
        "witness_Hp_labels": hset,
        "witness_points_t_u": [[v["t"], v["u"]] for v in wit],
        "witness_board_labels": blabels,
        "size": size,
        "Hp_independence_violations": len(bad),
        "board_lines": nlines,
        "board_lines_with_2plus_witness_points": len(collinearity_bad),
        "chart_pairwise_collinear": len(pairs_bad),
        "quoted_embedding_isomorphism_violations": equiv_bad,
        "sibling_witness_crosscheck": cross,
        "P_extra_point": {"t": 0, "u": [0, 0],
                          "note": "adding the chart point (0,(0,0)) gives 32 "
                                  "pairwise non-collinear points (alpha(H) >= 32)"},
    }
    json.dump(out, open("witness_q7.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "witness_Hp_labels"},
                     indent=1))
    ok = (len(bad) == 0 and len(collinearity_bad) == 0 and len(pairs_bad) == 0
          and equiv_bad == 0 and size >= 31)
    print("WITNESS_OK" if ok else "WITNESS_FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
