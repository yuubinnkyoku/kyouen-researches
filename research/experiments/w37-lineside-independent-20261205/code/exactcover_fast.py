"""Second (faster) implementation of the complete m-exact-cover search.

Same specification as exactcover.m_exact_cover -- subsets S of the "chosen"
objects with |S cap contents(g)| = m for every group g -- but propagation is
driven by a worklist of affected groups instead of rescanning every group, which
makes the q=7 instances tractable.

It is a *separate* implementation (not a refactor of the other one) and the two
are required to agree on every instance where both finish; see selftest.py.
"""
from __future__ import annotations

import itertools
import math
import random
import time
from dataclasses import dataclass, field
from typing import Sequence


@dataclass
class Result:
    count: int = 0
    solutions: list[list[int]] = field(default_factory=list)
    nodes: int = 0
    leaves: int = 0
    complete: bool = False
    hit_cap: str | None = None
    seconds: float = 0.0


def m_exact_cover_fast(contents: Sequence[Sequence[int]],
                       chosen_groups: Sequence[Sequence[int]],
                       m: int,
                       max_solutions: int | None = None,
                       max_nodes: int | None = None,
                       time_limit: float | None = None,
                       shuffle_seed: int | None = None,
                       keep_solutions: bool = True,
                       forced_in: Sequence[int] = ()) -> Result:
    ng = len(contents)
    nobj = len(chosen_groups)
    free = [k for k in range(nobj) if not chosen_groups[k]]
    free_factor = 1 << len(free)
    st = bytearray(nobj)                 # 0 undecided, 1 in, 2 out
    cnt = [0] * ng
    avail = [len(c) for c in contents]
    trail: list[int] = []
    res = Result()
    rng = random.Random(shuffle_seed)
    t0 = time.perf_counter()
    cap: list[str | None] = [None]

    work: list[int] = []

    def set_in(p: int) -> None:
        st[p] = 1
        trail.append(p)
        for j in chosen_groups[p]:
            cnt[j] += 1
            avail[j] -= 1
            work.append(j)

    def set_out(p: int) -> None:
        st[p] = 2
        trail.append(p)
        for j in chosen_groups[p]:
            avail[j] -= 1
            work.append(j)

    def undo(mark: int) -> None:
        while len(trail) > mark:
            p = trail.pop()
            if st[p] == 1:
                for j in chosen_groups[p]:
                    cnt[j] -= 1
                    avail[j] += 1
            else:
                for j in chosen_groups[p]:
                    avail[j] += 1
            st[p] = 0

    def propagate() -> bool:
        while work:
            j = work.pop()
            need = m - cnt[j]
            a = avail[j]
            if need < 0 or need > a:
                work.clear()
                return False
            if a == 0 or need == 0:
                if need == 0 and a:
                    for p in contents[j]:
                        if st[p] == 0:
                            set_out(p)
                continue
            if need == a:
                for p in contents[j]:
                    if st[p] == 0:
                        set_in(p)
        return True

    order = list(range(ng))

    def choose_group() -> int | None:
        best = None
        best_score = None
        idx = order
        if shuffle_seed is not None:
            rng.shuffle(idx)
        for j in idx:
            need = m - cnt[j]
            if need <= 0:
                continue
            a = avail[j]
            score = math.comb(a, need)
            if best_score is None or score < best_score:
                best, best_score = j, score
                if score <= 1:
                    break
        return best

    def rec() -> None:
        if cap[0] is not None:
            return
        res.nodes += 1
        if max_nodes is not None and res.nodes > max_nodes:
            cap[0] = "nodes"
            return
        if time_limit is not None and (res.nodes & 511) == 0:
            if time.perf_counter() - t0 > time_limit:
                cap[0] = "time"
                return
        mark = len(trail)
        if propagate():
            j = choose_group()
            if j is None:
                res.leaves += 1
                res.count += free_factor
                if keep_solutions:
                    res.solutions.append([p for p in range(nobj) if st[p] == 1])
                if max_solutions is not None and res.count >= max_solutions:
                    cap[0] = "solutions"
            else:
                need = m - cnt[j]
                und = [p for p in contents[j] if st[p] == 0]
                for S in itertools.combinations(und, need):
                    mark2 = len(trail)
                    Sset = set(S)
                    for p in S:
                        set_in(p)
                    for p in und:
                        if p not in Sset:
                            set_out(p)
                    rec()
                    undo(mark2)
                    if cap[0] is not None:
                        break
        undo(mark)

    # objects that are forced into the solution (valid WLOG only for positives)
    for p in forced_in:
        set_in(p)
    rec()
    res.seconds = time.perf_counter() - t0
    res.complete = cap[0] is None
    res.hit_cap = cap[0]
    return res
