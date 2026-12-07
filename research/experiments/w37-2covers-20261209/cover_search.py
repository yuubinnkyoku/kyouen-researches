"""Complete search for line-side k-covers of W(3,q).

A k-cover is a set of lines meeting every point in exactly k points.  The
search is a complete depth-first enumeration with

  * forced propagation:  need[p] == 0  -> forbid all undecided lines at p
                         need[p] == cand[p] -> force all undecided lines at p
  * include/exclude branching at the point with the fewest undecided lines,
    which makes the enumeration duplicate-free (branch i sets line i to 1 and
    lines before it to 0).

`count` mode stops at a cap; `first` mode stops at the first solution.

Usage:
  python cover_search.py --q 7 --k 2 --mode first --nodes 5000000
"""

import argparse
import json
import sys
import time

from w37geo import incidence


class Search:
    def __init__(self, q, k, node_limit):
        self.q = q
        self.k = k
        self.points, self.lines, self.point_lines = incidence(q)
        self.npts = len(self.points)
        self.nl = len(self.lines)
        self.node_limit = node_limit
        self.nodes = 0
        self.solutions = []
        self.aborted = False

    def run(self, cap=1):
        nl, npts, k = self.nl, self.npts, self.k
        decided = [-1] * nl
        need = [k] * npts
        cand = [len(pl) for pl in self.point_lines]

        def set_line(li, val, trail):
            if decided[li] != -1:
                return decided[li] == val
            decided[li] = val
            trail.append(("line", li))
            for p in self.lines[li]:
                trail.append(("point", p, need[p], cand[p]))
                if val == 1:
                    need[p] -= 1
                    if need[p] < 0:
                        return False
                cand[p] -= 1
            return True

        def propagate(queue, trail):
            while queue:
                p = queue.pop()
                if need[p] < 0 or need[p] > cand[p]:
                    return False
                if cand[p] == 0:
                    continue
                if need[p] == 0 or need[p] == cand[p]:
                    want = 1 if need[p] == cand[p] else 0
                    for li in self.point_lines[p]:
                        if decided[li] == -1:
                            if not set_line(li, want, trail):
                                return False
                            queue.extend(self.lines[li])
            return True

        def rec(trail_base):
            self.nodes += 1
            if self.nodes > self.node_limit:
                self.aborted = True
                return True
            # pick a point that still needs lines
            best, bestc = -1, None
            for p in range(npts):
                if need[p] > 0 and (bestc is None or cand[p] < bestc):
                    best, bestc = p, cand[p]
                    if bestc == 1:
                        break
            if best == -1:
                chosen = [i for i in range(nl) if decided[i] == 1]
                self.solutions.append(chosen)
                return len(self.solutions) >= cap
            options = [li for li in self.point_lines[best] if decided[li] == -1]
            # include/exclude: exclude options[0..i-1], include options[i]
            for i, li in enumerate(options):
                trail = []
                queue = []
                ok = True
                for j in range(i):
                    if not set_line(options[j], 0, trail):
                        ok = False
                        break
                    queue.extend(self.lines[options[j]])
                if ok and set_line(li, 1, trail):
                    queue.extend(self.lines[li])
                    queue.append(best)
                    ok = propagate(queue, trail)
                if ok and rec(trail):
                    for kind, *rest in reversed(trail):
                        if kind == "line":
                            decided[rest[0]] = -1
                        else:
                            need[rest[0]] = rest[1]
                            cand[rest[0]] = rest[2]
                    return True
                for kind, *rest in reversed(trail):
                    if kind == "line":
                        decided[rest[0]] = -1
                    else:
                        need[rest[0]] = rest[1]
                        cand[rest[0]] = rest[2]
                if self.aborted:
                    return True
            return False

        trail = []
        queue = list(range(npts))
        if not propagate(queue, trail):
            return 0
        rec(trail)
        return len(self.solutions)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--mode", default="first")
    ap.add_argument("--cap", type=int, default=1)
    ap.add_argument("--nodes", type=int, default=3000000)
    ap.add_argument("--dump", default="")
    args = ap.parse_args(argv)

    t0 = time.time()
    s = Search(args.q, args.k, args.nodes)
    n = s.run(cap=args.cap if args.mode == "count" else 1)
    out = {
        "q": args.q,
        "k": args.k,
        "found": n,
        "nodes": s.nodes,
        "aborted": s.aborted,
        "complete": (not s.aborted) and args.mode == "count",
    }
    if s.solutions:
        lines = s.lines
        chosen = s.solutions[0]
        counts = [0] * s.npts
        for li in chosen:
            for p in lines[li]:
                counts[p] += 1
        out["num_lines"] = len(chosen)
        out["verified"] = all(c == args.k for c in counts)
        out["histogram"] = {str(c): counts.count(c) for c in sorted(set(counts))}
        if args.dump:
            with open(args.dump, "w", encoding="utf-8", newline="\n") as f:
                json.dump({"q": args.q, "k": args.k, "lines": sorted(chosen)}, f)
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
