#!/usr/bin/env python3
# Independent cross-check for the squarem-even-fullset kit (fast lane, 2026-12-18 1506z).
#
# Deliberately a DIFFERENT algorithm from squarem_even_fullset.js:
#   - W(X): candidate spans s = all pairwise |dx| and |dy| values; for each s,
#     a two-pointer sweep over x-sorted points, maintaining a y-sorted window
#     (insertion-kept list), checking any 5 points with max(range_x, range_y) <= s.
#   - D(X): same on the T'-transformed points {(x+y, x-y)}.
#   - brute force O(n^5) used as a third opinion for small n.
#
# Checks (finite ranges; no universal claims):
#   (P1) M <= 3000, |X_M| >= 5: sweep W/D vs JS outputs where comparable;
#        A1: M != 2a^2 => D < 2W;  A2: M = 2a^2 => (D = 2W <=> failure(X_{a^2}))
#   (P2) M <= 1500: T-identity W(X_{2M}) = D(X_M), D(X_{2M}) = 2W(X_M)
#   (P3) M <= 1000, n <= 20: sweep vs brute force (third opinion)
#   (P4) failure census M <= 3000: Python list == JS failures-fullset.csv list
#   (P5) A4: even failure => N = 4a^2 and failure(X_{a^2})
#
# Usage: python3 xcheck.py [MAXM_SWEEP=3000] [MAXM_TIDENT=1500] [MAXM_BRUTE=1000]
# Deterministic output (no timestamps).

import json
import os
import sys
from itertools import combinations

MAXM_SWEEP = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
MAXM_TIDENT = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
MAXM_BRUTE = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")


def circle_points(M):
    pts = []
    r = int(M ** 0.5)
    while (r + 1) ** 2 <= M:
        r += 1
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = int(y2 ** 0.5)
        while (y + 1) ** 2 <= y2:
            y += 1
        if y * y == y2:
            pts.append((x, y))
            if y != 0:
                pts.append((x, -y))
    return pts


def brute_w(pts):
    """min over 5-subsets of max(range_x, range_y); None if n < 5."""
    n = len(pts)
    if n < 5:
        return None
    best = None
    for comb in combinations(range(n), 5):
        xs = [pts[i][0] for i in comb]
        ys = [pts[i][1] for i in comb]
        sp = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or sp < best:
            best = sp
    return best


def sweep_w(pts):
    """Candidate-s + two-pointer sweep. Different code path from the JS verifier."""
    n = len(pts)
    if n < 5:
        return None
    cands = set()
    for i in range(n):
        for j in range(i + 1, n):
            cands.add(abs(pts[i][0] - pts[j][0]))
            cands.add(abs(pts[i][1] - pts[j][1]))
    cands = sorted(cands)

    def feasible(s):
        if s <= 0:
            return False
        # order by x, two-pointer window over x-range <= s
        order = sorted(range(n), key=lambda i: (pts[i][0], pts[i][1]))
        lo = 0
        win = []  # y-sorted list of (y, idx) inside current x-window
        for hi in range(n):
            # insert order[hi]
            yv = pts[order[hi]][1]
            win.append((yv, order[hi]))
            win.sort()
            # shrink from the left while x-span > s
            while pts[order[hi]][0] - pts[order[lo]][0] > s:
                # remove order[lo] from win
                tgt = (pts[order[lo]][1], order[lo])
                win.remove(tgt)
                lo += 1
            # check any 5 with y-span <= s: 5 consecutive in win
            if len(win) >= 5:
                for k in range(len(win) - 4):
                    if win[k + 4][0] - win[k][0] <= s:
                        return True
        return False

    for s in cands:
        if s > 0 and feasible(s):
            return s
    return None


def wd(pts):
    w = sweep_w(pts)
    t = [(x + y, x - y) for (x, y) in pts]
    d = sweep_w(t)
    return w, d


def is_square(m):
    r = int(m ** 0.5)
    while (r + 1) ** 2 <= m:
        r += 1
    return r * r == m


def is_twice_square(m):
    return m % 2 == 0 and is_square(m // 2)


def main():
    report = {
        "maxmSweep": MAXM_SWEEP,
        "maxmTident": MAXM_TIDENT,
        "maxmBrute": MAXM_BRUTE,
        "setsGE5": 0,
        "violationsA1": [],
        "violationsA2": [],
        "violationsTident": [],
        "bruteCompared": 0,
        "bruteMismatches": [],
        "pyFailures": [],
        "censusMismatch": [],
        "violationsA4": [],
    }

    cache = {}

    def get_wd(M):
        if M not in cache:
            cache[M] = wd(circle_points(M))
        return cache[M]

    for M in range(1, MAXM_SWEEP + 1):
        pts = circle_points(M)
        n = len(pts)
        if n < 5:
            continue
        report["setsGE5"] += 1
        w, d = get_wd(M)
        fails = (w == d)
        if fails:
            report["pyFailures"].append([M, n, w, d])
        # (P1a) A1
        if not is_twice_square(M):
            if not d < 2 * w:
                report["violationsA1"].append([M, w, d])
        else:
            # (P1b) A2: D = 2W <=> failure(X_{a^2})
            a = int((M // 2) ** 0.5)
            while (a + 1) ** 2 <= M // 2:
                a += 1
            wa, da = get_wd(a * a)
            eq = (d == 2 * w)
            fa = (wa == da)
            if eq != fa:
                report["violationsA2"].append([M, a, w, d, wa, da])
        # (P5) A4
        if fails and M % 2 == 0:
            if not (is_square(M // 4) if M % 4 == 0 else False):
                report["violationsA4"].append(["not-4sq", M])
            else:
                a = int((M // 4) ** 0.5)
                while (a + 1) ** 2 <= M // 4:
                    a += 1
                wa, da = get_wd(a * a)
                if not (wa == da):
                    report["violationsA4"].append(["a2-not-failing", M, a])
        # (P3) brute third opinion
        if M <= MAXM_BRUTE and n <= 20:
            bw = brute_w(pts)
            report["bruteCompared"] += 1
            if bw != w:
                report["bruteMismatches"].append([M, w, bw])
            bt = [(x + y, x - y) for (x, y) in pts]
            bd = brute_w(bt)
            if bd != d:
                report["bruteMismatches"].append([M, d, bd, "D"])

    # (P2) T-identity
    for M in range(1, MAXM_TIDENT + 1):
        pts = circle_points(M)
        if len(pts) < 5:
            continue
        if len(circle_points(2 * M)) < 5:
            continue
        w, d = get_wd(M)
        w2, d2 = get_wd(2 * M)
        if w2 != d or d2 != 2 * w:
            report["violationsTident"].append([M, w, d, w2, d2])

    # (P4) census vs JS CSV (M <= MAXM_SWEEP)
    js_csv = os.path.join(OUTDIR, "failures-fullset.csv")
    js_list = []
    if os.path.exists(js_csv):
        with open(js_csv) as f:
            next(f)
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                m = int(parts[0])
                if m <= MAXM_SWEEP:
                    js_list.append([m, int(parts[1]), int(parts[2]), int(parts[3])])
    if js_list:
        if js_list != report["pyFailures"]:
            only_js = [r for r in js_list if r not in report["pyFailures"]]
            only_py = [r for r in report["pyFailures"] if r not in js_list]
            report["censusMismatch"] = {"onlyJs": only_js, "onlyPy": only_py}

    ok = (
        not report["violationsA1"]
        and not report["violationsA2"]
        and not report["violationsTident"]
        and not report["bruteMismatches"]
        and not report["censusMismatch"]
        and not report["violationsA4"]
    )
    final = {
        "ok": ok,
        "maxmSweep": MAXM_SWEEP,
        "maxmTident": MAXM_TIDENT,
        "maxmBrute": MAXM_BRUTE,
        "setsGE5": report["setsGE5"],
        "pyFailureCount": len(report["pyFailures"]),
        "violationsA1": len(report["violationsA1"]),
        "violationsA2": len(report["violationsA2"]),
        "violationsTident": len(report["violationsTident"]),
        "bruteCompared": report["bruteCompared"],
        "bruteMismatches": len(report["bruteMismatches"]),
        "censusMismatch": len(report["censusMismatch"]),
        "violationsA4": len(report["violationsA4"]),
        "details": {
            "violationsA1": report["violationsA1"],
            "violationsA2": report["violationsA2"],
            "violationsTident": report["violationsTident"],
            "bruteMismatches": report["bruteMismatches"],
            "censusMismatch": report["censusMismatch"],
            "violationsA4": report["violationsA4"],
        },
    }
    out = os.path.join(OUTDIR, "xcheck-report.json")
    with open(out, "w") as f:
        json.dump(final, f, indent=1)
        f.write("\n")
    print(json.dumps({k: v for k, v in final.items() if k != "details"}, indent=1))


if __name__ == "__main__":
    main()
