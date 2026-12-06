"""Independent cross-check of splitting.py with a MILP (HiGHS).

Same decision problem: is there T subset S with |T cap L| = 2 for every W-line?
The DFS in splitting.py is the exact decider (with a passing control); this script is
a second, structurally different implementation.  Floating point infeasibility is
evidence only, and is reported as such.
"""

import json

import numpy as np
from scipy.optimize import LinearConstraint, milp

import pg


def load_masks(path):
    with open(path) as fh:
        rep = json.load(fh)
    out = []
    for name, entry in rep["classes"].items():
        for w in entry["witnesses"]:
            out.append((name, int(w["bitmask_hex"], 16)))
    return out


def feasible(G, S):
    pts = [i for i in range(len(G.pts)) if S >> i & 1]
    local = {p: k for k, p in enumerate(pts)}
    rows = []
    for li in G.iso:
        row = np.zeros(len(pts))
        for i in G.lines[li]:
            if (S >> i) & 1:
                row[local[i]] = 1
        rows.append(row)
    res = milp(c=np.zeros(len(pts)), constraints=[LinearConstraint(np.array(rows),
                                                                   lb=2, ub=2)],
               integrality=np.ones(len(pts)), bounds=(0, 1))
    return res.status, res.x


def main():
    G = pg.Geometry(7)
    w4 = load_masks("output/q7_m4.json")
    w2 = load_masks("output/q7_m2.json")

    ctrl = None
    for i in range(len(w2)):
        for j in range(i + 1, len(w2)):
            if w2[i][1] & w2[j][1] == 0 and G.is_movoid(w2[i][1] | w2[j][1], 4):
                ctrl = w2[i][1] | w2[j][1]
                break
        if ctrl:
            break
    ctrl_status, _ = feasible(G, ctrl)
    st = ctrl_status
    print("control (known-decomposable union of two 2-ovoids): MILP status=%d "
          "(0 = optimal/feasible)" % st, flush=True)
    if st != 0:
        raise SystemExit("MILP control failed -- cross-check is not trustworthy")

    out = []
    for name, S in w4:
        assert G.is_movoid(S, 4)
        st, x = feasible(G, S)
        out.append({"class": name, "status": int(st), "feasible": bool(st == 0)})
        print("%s: MILP status=%d feasible=%s" % (name, st, st == 0), flush=True)

    with open("output/q7_m4_splitting_milp.json", "w", newline="\n") as fh:
        json.dump({"control_status": int(ctrl_status), "results": out},
                  fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote output/q7_m4_splitting_milp.json", flush=True)


if __name__ == "__main__":
    main()
