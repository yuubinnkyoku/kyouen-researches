"""W(3,9) の互いに素な spread を剥がし、Q(4,9) の m-ovoid 全 spectrum を構成する。

Klein 対応より D(W(3,9)) ≅ Q(4,9) で、
  W(3,9) の点をちょうど j 本が通る直線集合  <->  Q(4,9) の j-ovoid。
spread（q²+1=82 本が 820 点を分割）= Q(4,9) の ovoid。
互いに素な spread を j 個合わせると j-ovoid、補集合で (10−j)-ovoid。
"""
import json
import sys
import time

import geom_gf as geom


class ExactCover:
    def __init__(self, P, L, line_pts, q):
        self.P, self.L, self.q = P, L, q
        self.line_pts = line_pts
        self.lines_of = [[] for _ in range(P)]
        for li, pts in enumerate(line_pts):
            for p in pts:
                self.lines_of[p].append(li)

    def find(self, avail_mask=None, budget=10**9):
        """avail_mask: 使用可能な直線の set（None は全部）。1 つの完全分割を返す。"""
        P, q = self.P, self.q
        cnt = [q + 1] * self.L
        covered = [False] * P
        if avail_mask is not None:
            for li in range(self.L):
                if li not in avail_mask:
                    cnt[li] = -10**6  # 使用不可
        st = {"nodes": 0}

        def rec(rem):
            st["nodes"] += 1
            if st["nodes"] > budget:
                raise TimeoutError
            if not rem:
                return []
            best = None
            for p in rem:
                c = [li for li in self.lines_of[p] if cnt[li] == q + 1]
                if not c:
                    return None
                if best is None or len(c) < len(best[1]):
                    best = (p, c)
            for li in best[1]:
                touched = []
                for p in self.line_pts[li]:
                    if not covered[p]:
                        covered[p] = True
                        touched.append(p)
                        for m in self.lines_of[p]:
                            cnt[m] -= 1
                r = rec(rem - set(self.line_pts[li]))
                if r is not None:
                    return [li] + r
                for p in touched:
                    covered[p] = False
                    for m in self.lines_of[p]:
                        cnt[m] += 1
            return None

        try:
            s = rec(frozenset(range(P)))
            return s, st["nodes"], False
        except TimeoutError:
            return None, st["nodes"], True


def main(q, want, budget, exhaust_check=False):
    t0 = time.time()
    pts, lines, A = geom.incidence(q)
    P, L = len(pts), len(lines)
    line_pts = [[p for p in range(P) if A[i][p]] for i in range(L)]
    ec = ExactCover(P, L, line_pts, q)
    out = {"q": q, "points": P, "lines": L, "spreads": [], "unions": {}}
    avail = set(range(L))
    while len(out["spreads"]) < want:
        s, nodes, hit = ec.find(avail_mask=avail, budget=budget)
        print(
            f"  spread #{len(out['spreads'])}: found={s is not None} nodes={nodes} "
            f"budget_hit={hit} {time.time()-t0:.1f}s",
            flush=True,
        )
        if s is None:
            break
        assert len(s) == q * q + 1, (len(s), q * q + 1)
        covered = set()
        for li in s:
            assert not (covered & set(line_pts[li])), "lines must be disjoint"
            covered |= set(line_pts[li])
        assert covered == set(range(P)), "spread must cover all points"
        out["spreads"].append(sorted(s))
        avail -= set(s)
    # 合併が j-cover か（= Q(4,q) の j-ovoid）
    At = [list(c) for c in zip(*A)]
    for j in range(0, len(out["spreads"]) + 1):
        y = [0] * L
        for s in out["spreads"][:j]:
            for li in s:
                y[li] = 1
        deg = [sum(At[p][li] * y[li] for li in range(L)) for p in range(P)]
        ok = all(d == j for d in deg)
        out["unions"][str(j)] = {
            "lines": int(sum(y)),
            "verified_j_cover": bool(ok),
            "distinct_degrees": sorted(set(deg)),
        }
        print(f"  union of {j}: {sum(y)} lines, j-cover={ok}", flush=True)
    # 補集合: (q+1)-j cover
    for j in range(1, len(out["spreads"]) + 1):
        y = [1] * L
        for s in out["spreads"][:j]:
            for li in s:
                y[li] = 0
        deg = [sum(At[p][li] * y[li] for li in range(L)) for p in range(P)]
        ok = all(d == (q + 1) - j for d in deg)
        out["unions"][f"comp{j}"] = {
            "m": (q + 1) - j,
            "lines": int(sum(y)),
            "verified": bool(ok),
        }
        print(f"  complement of {j}: m={(q+1)-j} verified={ok}", flush=True)
    out["max_disjoint_spreads"] = len(out["spreads"])
    out["seconds"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    q = int(sys.argv[1])
    want = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    budget = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    print(json.dumps(main(q, want, budget), indent=1))
