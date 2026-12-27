#!/usr/bin/env python3
"""Exact CNF encodings for the signed ternary incidence kernel problem.

Input is a finite point/line incidence hypergraph given as ``through``:
for each point p, a list of line indices incident with p.  Variables P_l,N_l
mean x_l=+1 / x_l=-1.  P_l+N_l<=1 makes x_l in {-1,0,1}.  For every point,
incidence sums of P and N must be equal.  Optionally P_0=1,N_0=0 is imposed,
and the global support sum(P+N) is bounded by S.

Two independent encodings are provided:
* direct  : shared unary threshold variables k_{p,i} with explicit combination
            clauses defining k_{p,i} <=> count_P(p)>=i and <=> count_N(p)>=i;
* totalizer: PySAT ITotalizer forward trees for each side, made exact by
            explicit reverse-threshold clauses, with equated output thresholds.

No claim about satisfiability is made here; the report records unit tests that
exhaustively compare each encoding's projection onto P,N with brute force.
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Sequence

from pysat.card import ITotalizer


@dataclass
class Model:
    L: int
    S: int
    clauses: list[list[int]]
    top: int
    P: list[int]
    N: list[int]
    kind: str
    aux: dict = field(default_factory=dict)

    def solution_literals(self):
        return [self.P[l] for l in range(self.L)] + [self.N[l] for l in range(self.L)]


def _add_atmost(clauses: list[list[int]], lits: list[int], bound: int, top: int):
    """Append sound/exact CNF for sum(lits)<=bound; return new top id."""
    n = len(lits)
    if bound < 0:
        clauses.append([])
        return top
    if bound >= n:
        return top
    if bound == 0:
        clauses.extend([-x] for x in lits)
        return top
    tg = ITotalizer(lits=lits, ubound=bound, top_id=top)
    clauses.extend([list(c) for c in tg.cnf.clauses])
    assert len(tg.rhs) == bound + 1, (len(lits), bound, len(tg.rhs))
    clauses.append([-tg.rhs[bound]])
    return max(top, tg.top_id)


def build_direct(
    through: Sequence[Sequence[int]],
    L: int,
    S: int,
    *,
    normalize_line: int | None = 0,
    individual_bounds: bool | None = None,
):
    """Shared-threshold direct encoding, exact for every P,N assignment."""
    P = [l + 1 for l in range(L)]
    N = [L + l + 1 for l in range(L)]
    top = 2 * L
    clauses: list[list[int]] = []
    # x_l in {-1,0,1}: not both signs on one line.
    for l in range(L):
        clauses.append([-P[l], -N[l]])
    if normalize_line is not None:
        z = normalize_line
        clauses.append([P[z]])
        clauses.append([-N[z]])
    kvars: dict[tuple[int, int], int] = {}
    for p, ls in enumerate(through):
        ls = list(ls)
        assert len(ls) == len(set(ls)) and all(0 <= l < L for l in ls)
        d = len(ls)
        K = d // 2
        if d == 0:
            continue
        # Allocate the shared threshold variables once per point.
        for i in range(1, K + 1):
            top += 1
            kvars[(p, i)] = top
        for side, base in (("P", P), ("N", N)):
            lits = [base[l] for l in ls]
            # Explicitly forbid counts >= K+1 (counts can never exceed d).
            for sub in itertools.combinations(range(d), K + 1):
                clauses.append([-lits[j] for j in sub])
            for i in range(1, K + 1):
                ki = kvars[(p, i)]
                # k_i -> at least i true inputs.
                for sub in itertools.combinations(range(d), d - i + 1):
                    clauses.append([-ki] + [lits[j] for j in sub])
                # at least i true inputs -> k_i (contrapositive: k_i=false
                # forbids every size-i subset from being all true).
                for sub in itertools.combinations(range(d), i):
                    clauses.append([ki] + [-lits[j] for j in sub])
        # The shared k_{p,i} variables are used for both sides.  Since every
        # side count > K is forbidden, matching thresholds 1..K is equivalent
        # to exact equality of the two point counts.
    deg = [0] * L
    for ls in through:
        for l in ls:
            deg[l] += 1
    regular = bool(deg) and min(deg) > 0 and len(set(deg)) == 1
    use_individual = regular if individual_bounds is None else individual_bounds
    if individual_bounds is True and not regular:
        raise ValueError("individual |P|,|N|<=S//2 bounds require a regular hypergraph")
    all_lits = P + N
    top = _add_atmost(clauses, all_lits, S, top)
    aux_bounds = {}
    if use_individual:
        b = S // 2
        top = _add_atmost(clauses, P, b, top)
        aux_bounds["P"] = b
        top = _add_atmost(clauses, N, b, top)
        aux_bounds["N"] = b
    return Model(L=L, S=S, clauses=clauses, top=top, P=P, N=N, kind="direct",
                 aux={"kvars": kvars, "individual_bounds": aux_bounds, "regular": regular})


def build_totalizer(
    through: Sequence[Sequence[int]],
    L: int,
    S: int,
    *,
    normalize_line: int | None = 0,
    individual_bounds: bool | None = None,
):
    """PySAT ITotalizer encoding with explicit reverse threshold implications."""
    P = [l + 1 for l in range(L)]
    N = [L + l + 1 for l in range(L)]
    top = 2 * L
    clauses: list[list[int]] = []
    for l in range(L):
        clauses.append([-P[l], -N[l]])
    if normalize_line is not None:
        z = normalize_line
        clauses.append([P[z]])
        clauses.append([-N[z]])
    for p, ls in enumerate(through):
        ls = list(ls)
        assert len(ls) == len(set(ls)) and all(0 <= l < L for l in ls)
        d = len(ls)
        if d == 0:
            continue
        K = d // 2
        lp = [P[l] for l in ls]
        ln = [N[l] for l in ls]
        tp = ITotalizer(lits=lp, ubound=d, top_id=top)
        top = max(top, tp.top_id)
        tn = ITotalizer(lits=ln, ubound=d, top_id=top)
        top = max(top, tn.top_id)
        clauses.extend([list(c) for c in tp.cnf.clauses])
        clauses.extend([list(c) for c in tn.cnf.clauses])
        assert len(tp.rhs) >= K + 1 and len(tn.rhs) >= K + 1, (d, K, len(tp.rhs), len(tn.rhs))
        # Forward tree gives: count >= i+1 => rhs[i].  Reverse clauses below
        # give: rhs[i] => count >= i+1.  Hence rhs[i] is exact count>=i+1.
        for i in range(K):
            r = i + 1
            for lits, rhs in ((lp, tp.rhs), (ln, tn.rhs)):
                for sub in itertools.combinations(range(d), d - r + 1):
                    clauses.append([-rhs[i]] + [lits[j] for j in sub])
        # Forbid each side count >= K+1.
        clauses.append([-tp.rhs[K]])
        clauses.append([-tn.rhs[K]])
        # Exact threshold equivalence for i=1..K (rhs indices 0..K-1).
        for i in range(K):
            clauses.append([-tp.rhs[i], tn.rhs[i]])
            clauses.append([-tn.rhs[i], tp.rhs[i]])
    deg = [0] * L
    for ls in through:
        for l in ls:
            deg[l] += 1
    regular = bool(deg) and min(deg) > 0 and len(set(deg)) == 1
    use_individual = regular if individual_bounds is None else individual_bounds
    if individual_bounds is True and not regular:
        raise ValueError("individual |P|,|N|<=S//2 bounds require a regular hypergraph")
    top = _add_atmost(clauses, P + N, S, top)
    aux_bounds = {}
    if use_individual:
        b = S // 2
        top = _add_atmost(clauses, P, b, top)
        aux_bounds["P"] = b
        top = _add_atmost(clauses, N, b, top)
        aux_bounds["N"] = b
    return Model(L=L, S=S, clauses=clauses, top=top, P=P, N=N, kind="totalizer",
                 aux={"individual_bounds": aux_bounds, "regular": regular})


def decode_model(model_obj: Model, model: list[int]):
    vals = {abs(x): x > 0 for x in model}
    pos = [l for l in range(model_obj.L) if vals.get(model_obj.P[l], False)]
    neg = [l for l in range(model_obj.L) if vals.get(model_obj.N[l], False)]
    return pos, neg
