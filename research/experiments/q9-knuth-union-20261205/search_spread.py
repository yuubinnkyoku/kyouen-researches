"""Exact-cover (= partition) search for a spread of W(3,q) avoiding forbidden lines.

A spread of W(3,q) is a set of q^2+1 pairwise disjoint totally isotropic lines
covering all (q+1)(q^2+1) points: an exact cover of the point set by lines.
The search is Algorithm X specialised to "the chosen lines must be disjoint":

  * `live`   = lines that are not forbidden and lie entirely in the uncovered set
  * `cnt[p]` = number of live lines through p
  * branch on the uncovered point with the smallest cnt (fail if any is 0)

`find_spread` is exhaustive within its budget: a `None` result with
`exhausted=True` proves that no spread avoids the forbidden lines.
"""
import time


def line_masks(W):
    return [sum(1 << p for p in s) for s in W["lines"]]


class SpreadSearch:
    def __init__(self, W, masks=None):
        self.W = W
        self.q = W["q"]
        self.inc = W["inc"]
        self.npts = len(W["pts"])
        self.masks = masks if masks is not None else line_masks(W)
        self.nlines = len(self.masks)

    def find(self, forbidden=frozenset(), time_limit=120.0, node_limit=None,
             verbose=False, rng_skip=0):
        masks, inc, npts, nlines = self.masks, self.inc, self.npts, self.nlines
        q = self.q
        t0 = time.time()
        stats = {"nodes": 0, "timed_out": False, "seconds": 0.0, "maxdepth": 0}
        dead = set(forbidden)
        cnt = [0] * npts
        for p in range(npts):
            c = 0
            for li in inc[p]:
                if li not in dead:
                    c += 1
            cnt[p] = c
        solution = []
        live = set(li for li in range(nlines) if li not in dead)
        aborted = [False]

        def kill(line_ids, cnt, live, uncovered):
            """remove lines from live, updating cnt; return list of losers"""
            losers = []
            for li in line_ids:
                if li not in live:
                    continue
                live.discard(li)
                m = masks[li]
                while m:
                    lb = m & -m
                    p = lb.bit_length() - 1
                    m ^= lb
                    cnt[p] -= 1
                    if cnt[p] == 0 and (uncovered >> p) & 1:
                        losers.append(p)
            return losers, live

        def rec(uncovered, cnt, live):
            if aborted[0]:
                return False
            if not uncovered:
                return True
            stats["nodes"] += 1
            if node_limit is not None and stats["nodes"] > node_limit:
                aborted[0] = True
                stats["timed_out"] = True
                return False
            if time.time() - t0 > time_limit:
                aborted[0] = True
                stats["timed_out"] = True
                return False
            # MRV
            best_p, best_c = -1, 10 ** 9
            m = uncovered
            while m:
                lb = m & -m
                p = lb.bit_length() - 1
                m ^= lb
                if cnt[p] < best_c:
                    best_c, best_p = cnt[p], p
                    if best_c <= 1:
                        break
            if best_c == 0:
                return False
            p = best_p
            cands = [li for li in inc[p] if li in live]
            if rng_skip:
                cands = cands[rng_skip:] + cands[:rng_skip]
            for li in cands:
                M = masks[li]
                newun = uncovered & ~M
                newcnt = cnt[:]
                newlive = set(live)
                # every live line meeting M must die
                killers = []
                mm = M
                while mm:
                    lb = mm & -mm
                    pp = lb.bit_length() - 1
                    mm ^= lb
                    for l2 in inc[pp]:
                        if l2 in newlive:
                            killers.append(l2)
                losers, newlive = kill(killers, newcnt, newlive, newun)
                if losers:
                    continue
                solution.append(li)
                if len(solution) > stats["maxdepth"]:
                    stats["maxdepth"] = len(solution)
                if rec(newun, newcnt, newlive):
                    return True
                solution.pop()
            return False

        found = rec((1 << npts) - 1, cnt, live)
        stats["seconds"] = round(time.time() - t0, 2)
        sp = sorted(solution) if found else None
        if sp is not None:
            assert len(sp) == q * q + 1, f"bad spread size {len(sp)}"
        stats["exhausted"] = (not found) and (not stats["timed_out"])
        if verbose:
            print(f"  find(forbidden={len(forbidden)}): found={found} "
                  f"nodes={stats['nodes']} t={stats['seconds']}s "
                  f"exhausted={stats['exhausted']} timed_out={stats['timed_out']}")
        return sp, stats


def find_spread(W, forbidden=frozenset(), time_limit=120.0, node_limit=None,
                masks=None, verbose=False, rng_skip=0):
    return SpreadSearch(W, masks).find(forbidden, time_limit, node_limit, verbose, rng_skip)
