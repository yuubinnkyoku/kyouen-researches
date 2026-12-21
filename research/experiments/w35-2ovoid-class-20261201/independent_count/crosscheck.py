"""Independent Python enumeration cross-check for the C 2-ovoid counter.

Runs the same fixed-point DFS in pure Python for the first N starting
configurations, and compares the exact solution sets with the masks dumped by
count.c.  Also re-verifies that each dumped C solution is a genuine 2-ovoid
and recomputes its common-neighbour histogram.
"""

import sys
import time
import json

import board as bd

STORED_PATH = (r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
               r"\research\experiments\cis-constant-intersection-20261201"
               r"\output\w35_ovoid.json")


def enum_start(board, start, p=0):
    lines = board["lines"]
    pt_lines = board["pt_lines"]
    NP = len(board["points"])
    NL = len(lines)

    state = [0] * NP
    cnt = [0] * NL
    free = [6] * NL
    q = []

    def set_point(pt, val):
        if state[pt]:
            return state[pt] == val
        state[pt] = val
        for L in pt_lines[pt]:
            free[L] -= 1
            if val == 1:
                cnt[L] += 1
                if cnt[L] > 2:
                    return False
                if cnt[L] == 2:
                    for qq in lines[L]:
                        if state[qq] == 0:
                            q.append((qq, -1))
            else:
                if cnt[L] + free[L] < 2:
                    return False
                if cnt[L] + free[L] == 2:
                    for qq in lines[L]:
                        if state[qq] == 0:
                            q.append((qq, 1))
        return True

    def propagate():
        while q:
            pt, val = q.pop()
            if state[pt]:
                if state[pt] != val:
                    return False
                continue
            if not set_point(pt, val):
                return False
        return True

    q.append((p, 1))
    s = start
    for k in range(6):
        c = s % 5
        s //= 5
        L = pt_lines[p][k]
        others = [x for x in lines[L] if x != p]
        q.append((others[c], 1))
        for j, x in enumerate(others):
            if j != c:
                q.append((x, -1))
    if not propagate():
        return []

    sols = []

    def dfs():
        best = -1
        bestops = 10 ** 9
        bestneed = 0
        for L in range(NL):
            if cnt[L] >= 2:
                continue
            need = 2 - cnt[L]
            f = free[L]
            if f < need:
                return
            ops = f if need == 1 else f * (f - 1) // 2
            if ops < bestops:
                bestops = ops
                best = L
                bestneed = need
                if ops == 2:
                    break
        if best < 0:
            sols.append(tuple(i for i in range(NP) if state[i] == 1))
            return
        fp = [x for x in lines[best] if state[x] == 0]
        saved = (state.copy(), cnt.copy(), free.copy())
        if bestneed == 1:
            for a in range(len(fp)):
                q.clear()
                for j, x in enumerate(fp):
                    q.append((x, 1 if j == a else -1))
                if propagate():
                    dfs()
                state[:], cnt[:], free[:] = saved
        else:
            for a in range(len(fp)):
                for b in range(a + 1, len(fp)):
                    q.clear()
                    for j, x in enumerate(fp):
                        q.append((x, 1 if (j == a or j == b) else -1))
                    if propagate():
                        dfs()
                    state[:], cnt[:], free[:] = saved

    dfs()
    return sols


def main():
    nstarts = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    dumpfile = sys.argv[2] if len(sys.argv) > 2 else "solutions_slice_c.txt"

    board = bd.build_board("lex_asc")
    bd.validate(board)
    stored = json.load(open(STORED_PATH))["points"]
    assert bd.is_2ovoid(board, stored)
    stored_hist = bd.common_neighbour_histogram(board, stored)
    print("stored histogram:", stored_hist,
          "4cycles:", bd.four_cycles_from_hist(stored_hist))

    # C solutions from dump
    c_sols = set()
    with open(dumpfile) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            mask = int(line, 16)
            pts = tuple(i for i in range(156) if (mask >> i) & 1)
            c_sols.add(pts)
    print("C dump solutions:", len(c_sols))

    t0 = time.time()
    py_sols = set()
    n_per_start = []
    for start in range(nstarts):
        sols = enum_start(board, start, 0)
        n_per_start.append(len(sols))
        py_sols.update(sols)
    dt = time.time() - t0
    print("python solutions:", len(py_sols), "starts:", nstarts, "seconds:", round(dt, 3))
    print("solution sets equal:", py_sols == c_sols)
    if py_sols != c_sols:
        only_c = c_sols - py_sols
        only_py = py_sols - c_sols
        print("only C:", len(only_c), "only Python:", len(only_py))
        for x in list(only_c)[:3]:
            print("  C-only example:", x)
        for x in list(only_py)[:3]:
            print("  Py-only example:", x)

    # independent validation of every C solution + histogram
    hist_counts = {}
    four_cycles = 0
    bad = 0
    for S in c_sols:
        lc = bd.line_counts(board, S)
        if len(S) != 52 or any(c != 2 for c in lc):
            bad += 1
            continue
        h = bd.common_neighbour_histogram(board, S)
        key = bd.hist_key(h)
        hist_counts[key] = hist_counts.get(key, 0) + 1
        four_cycles += bd.four_cycles_from_hist(h)
    print("C solutions invalid:", bad)
    print("C-slice histogram classes:")
    for key, n in sorted(hist_counts.items()):
        print("  ", key, n)
    print("sum of 4-cycles over slice:", four_cycles)

    # stored object start index
    others_idx = []
    p = 0
    s = 0
    for k in range(6):
        L = board["pt_lines"][p][k]
        others = [x for x in board["lines"][L] if x != p]
        hit = [i for i, x in enumerate(others) if x in set(stored)]
        assert len(hit) == 1
        s += hit[0] * (5 ** k)
    print("stored start index:", s, "in checked slice:", s < nstarts)

    ok = (py_sols == c_sols) and bad == 0
    with open("python_crosscheck.json", "w") as f:
        json.dump({
            "n_starts": nstarts,
            "c_dump_solutions": len(c_sols),
            "python_solutions": len(py_sols),
            "sets_equal": py_sols == c_sols,
            "invalid_c_solutions": bad,
            "python_seconds": dt,
            "slice_histogram_classes": hist_counts,
            "stored_histogram": {str(k): v for k, v in stored_hist.items()},
            "stored_start_index": s,
            "per_start_counts": n_per_start,
            "agreement": ok,
        }, f, indent=1)
    print("agreement:", ok)


if __name__ == "__main__":
    main()
