"""Does a 4-ovoid of W(3,7) split as a union of two disjoint 2-ovoids?

A 4-ovoid S has |S cap L| = 4 for every W-line L.  A splitting is a subset T of S with

    |T cap L| = 2   for every W-line L

(because then also |(S-T) cap L| = 4 - 2 = 2, so both halves are 2-ovoids, and
|T| = 100 is forced).  This is an exact-2 cover and is decided here by depth-first
search with propagation, so a negative answer is exhaustive, not a floating point
infeasibility.

Control: the union of two *disjoint* 2-ovoids is a 4-ovoid that splits by
construction, so the same routine must find a splitting for it.
"""

import json
import sys
import time

import pg

HERE = "."


def load_masks(path):
    with open(path) as fh:
        rep = json.load(fh)
    out = []
    for name, entry in rep["classes"].items():
        for w in entry["witnesses"]:
            out.append((name, int(w["bitmask_hex"], 16)))
    return rep, out


def splits(G, S, cap=1):
    """All T subset S with |T cap L| = 2 for every W-line, up to `cap` of them."""
    from itertools import combinations

    pts = [i for i in range(len(G.pts)) if S >> i & 1]
    local = {p: k for k, p in enumerate(pts)}
    n = len(pts)
    lines = []
    for li in G.iso:
        lines.append([local[i] for i in G.lines[li] if (S >> i) & 1])
    pt_lines = [[] for _ in range(n)]
    for k, ins in enumerate(lines):
        for i in ins:
            pt_lines[i].append(k)
    status = [0] * n
    cnt = [0] * len(lines)
    sols = []

    def prop():
        while True:
            changed = False
            for k, ins in enumerate(lines):
                und = [i for i in ins if status[i] == 0]
                if cnt[k] > 2 or cnt[k] + len(und) < 2:
                    return False
                if cnt[k] == 2 and und:
                    for i in und:
                        status[i] = -1
                    changed = True
                elif cnt[k] + len(und) == 2 and und:
                    for i in und:
                        status[i] = 1
                        for kk in pt_lines[i]:
                            cnt[kk] += 1
                    changed = True
            if not changed:
                return True

    def rec():
        if len(sols) >= cap:
            return
        saved_status = list(status)
        saved_cnt = list(cnt)
        if prop():
            best, bestkey = None, None
            for k, ins in enumerate(lines):
                if cnt[k] == 2:
                    continue
                und = [i for i in ins if status[i] == 0]
                key = len(und)
                if best is None or key < bestkey:
                    best, bestkey = k, key
            if best is None:
                T = 0
                for i in range(n):
                    if status[i] == 1:
                        T |= 1 << pts[i]
                sols.append(T)
            else:
                und = [i for i in lines[best] if status[i] == 0]
                need = 2 - cnt[best]
                for pick in combinations(und, need):
                    for i in und:
                        status[i] = -1
                    for i in pick:
                        status[i] = 1
                        for k in pt_lines[i]:
                            cnt[k] += 1
                    rec()
                    for i in und:
                        status[i] = saved_status[i]
                    for k in range(len(cnt)):
                        cnt[k] = saved_cnt[k]
        for i in range(n):
            status[i] = saved_status[i]
        for k in range(len(cnt)):
            cnt[k] = saved_cnt[k]

    sys.setrecursionlimit(100000)
    rec()
    return sols, n


def main():
    t0 = time.time()
    G = pg.Geometry(7)
    rep4, w4 = load_masks("output/q7_m4.json")
    rep2, w2 = load_masks("output/q7_m2.json")
    print("geometry %.1fs; %d four-ovoid witnesses, %d two-ovoid witnesses"
          % (time.time() - t0, len(w4), len(w2)), flush=True)

    # ---- control: a union of two disjoint 2-ovoids must split
    ctrl = None
    for i in range(len(w2)):
        for j in range(i + 1, len(w2)):
            a, b = w2[i][1], w2[j][1]
            if a & b == 0:
                S = a | b
                if G.is_movoid(S, 4):
                    ctrl = (i, j, S)
                    break
        if ctrl:
            break
    if ctrl is None:
        print("CONTROL NOT AVAILABLE: no two disjoint two-ovoid witnesses", flush=True)
    else:
        i, j, S = ctrl
        t = time.time()
        sols, n = splits(G, S, cap=1)
        ok = bool(sols) and G.is_movoid(sols[0], 2)
        print("control (union of two disjoint 2-ovoids #%d,#%d, |S|=%d): split found=%s "
              "valid_2ovoid=%s (%.2fs)" % (i, j, bin(S).count("1"), bool(sols), ok,
                                           time.time() - t), flush=True)
        if not (sols and ok):
            raise SystemExit("CONTROL FAILED -- routine is unsound")

    # ---- the eight four-ovoids
    report = {"split": [], "non_split": [], "control": None}
    for name, S in w4:
        assert G.is_movoid(S, 4)
        t = time.time()
        sols, n = splits(G, S, cap=1)
        if sols:
            assert G.is_movoid(sols[0], 2), "returned half is not a 2-ovoid"
            assert sols[0] & S == sols[0]
            half = sols[0]
            comp = S ^ half
            assert G.is_movoid(comp, 2)
            report["split"].append({"class": name, "n0": None,
                                    "half_hex": format(half, "x")})
            print("%s: SPLITS (T and S-T both verified 2-ovoids) %.2fs"
                  % (name, time.time() - t), flush=True)
        else:
            report["non_split"].append({"class": name})
            print("%s: NO SPLITTING (exhaustive) %.2fs" % (name, time.time() - t),
                  flush=True)

    with open("output/q7_m4_splitting.json", "w", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("split=%d non_split=%d; wrote output/q7_m4_splitting.json"
          % (len(report["split"]), len(report["non_split"])), flush=True)


if __name__ == "__main__":
    main()
