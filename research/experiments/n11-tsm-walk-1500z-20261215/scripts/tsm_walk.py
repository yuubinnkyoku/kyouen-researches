#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2401 kit (provisional number): TSM fin bounds,
sound boundary structure and blanket walk-order menus
(TSMWALK).

Long lane 1500z, 2026-12-15.  Closes K2398 next-task (b)
by reusing the K2398 kit (interleave.py) parts A..M
verbatim (all published pins reproduce, including the
part-M interleave sweep and closed over-walk structure)
and adding part N:

  * SOUND-BOUNDARY AUDIT: the published split/hybrid
    walks consume a probe before running the boundary
    fin / try_cert checks whose suffix bounds exclude
    it, so a consumed-unprobed probe is outside the
    very bound that justifies skipping it (a latent
    proof gap, never manifested on this census; the
    published merged and interleave walks are sound).
    Part N audits the gap directly and measures the
    sound fix (HYB-S: the same geometric bound at the
    fetched probe's index).

  * TSM fin bound: the exact per-side suffix min/max
    of A/B (tighter than the published geometric
    minA/sufB bound at the same index), evaluated at
    the fetched probe's index (sound skip).  TSM-HYB
    (both firsts) is constructively <= HYB-S per pair;
    TSM-MERGED is constructively <= the published
    merged walk per pair.

  * Blanket walk-order menus: per-group hindsight-best
    walk selection over 22 variants at a-priori group
    keys, decomposing the merged-to-floor gap into the
    per-group-recoverable and per-pair-only parts.

The historical docstring of the reused K2398 kit
(itself reusing the K2396 kit) follows.

K2397 kit (provisional number): interleave family
and closed over-walk structure (INTERLEAVE).

Long lane 1145z, 2026-12-15.  Closes K2390 next-task (d)
(= K2396 next-task (d)) by reusing the K2396 kit (exc_rule.py)
parts A..L verbatim (all published pins reproduce, including the
part-L savings census, feature decomposition, rule curves and
position-split CV) and adding part M:

  * The phase-1-extended hybrid (part I) recovers the certified
    loss of the sign-split walk (certified 733,096 -> 571,475)
    but over-walks closed pairs (closed 406,255 -> 1,051,558):
    closure needs both running extremes, and a phase-ordered
    walk cannot close before phase 1 finishes the first side.
    Part M measures the structure of that over-walk and sweeps
    the design space between the balanced merged order (best
    closed cost) and the depth-first hybrid order (best
    certified cost):

    - M1 WALK PINS: merged / SS-NF / SS-PF / HYB-NF / HYB-PF
      recomputed per NONE pair and pinned against part I (route
      totals and per-merged-term-type costs).

    - M2 INTERLEAVE-K: the two sign sublists alternate every k
      entered r4 classes (k grid 1/2/4/8/16/32, both first
      sides), with the same per-side suffix fin bounds as the
      split/hybrid walks (checked at class boundaries, free
      inside the boundary bcheck unit, and immediately after an
      extreme update, one bcheck unit - the same units the
      hybrid pays), certification as soon as both sides are
      final, closure on the crossing of running extremes, and a
      final side never walked again.  k=1 is class-synchronized
      alternation (the balanced end); k -> infinity is the
      hybrid (the depth-first end).  Each side is scanned in
      its own (r4, ux, uy) order, so the per-side suffix bounds
      and the closure monotonicity of the split walk apply
      unchanged.  Soundness machine-checked per pair: closed
      agreement with the merged walk, final-extreme equality on
      non-closed pairs, independent O(1) verification of every
      closure, term-type validity.  A turn switch at a class
      boundary registers the boundary (one bcheck unit) without
      probing the fetched probe, so a resumed side never pays
      the same boundary twice and no probe is skipped except
      after its side is final (sound: a final side's remaining
      probes cannot improve its extreme, and closure fires at
      the other side's updates).

    - M3 CLOSED OVER-WALK STRUCTURE: for merged-closed pairs,
      the hybrid over-walk (u_hyb - u) with histogram, the
      phase-1 depth (a mirror of walk_side_fin's accounting,
      prefix property machine-checked against the hybrid walk),
      the fraction of closed pairs whose phase-1 depth alone
      already exceeds the merged closure cost, and feature
      strata (dm2, (dm2, d2bucket), g, wk).  Certified pairs
      are stratified the same way (where the hybrid wins).

    - M4 WALK-FAMILY FLOOR: per-pair min over all 17 walk
      variants - the hindsight upper bound for walk-order
      adaptivity on NONE pairs.

    - M5 MENU EXT5: the 12 interleave walks added as candidate
      routes to the part-I per-dm2 / per-(dm2, d2bucket) ext4
      menus (group NONE counts pinned against the ext4 tables;
      ext5 <= ext4 machine-checked).

  * Part M re-runs the census loop over the same 229 positions
    (NONE pairs only; ONE/BOTH routes are out of scope for the
    interleave question) and pins its walk aggregates against
    part I instead of repeating part-I's per-pair soundness
    checks on the merged/split/hybrid walks (disclosed; those
    walks are identical computations already verified on the
    same pairs).  The interleave walks' soundness IS checked
    per pair (new code).

Epistemic note: all measurements are proof-accounting on
the same disclosed synthetic census (229 positions, 568,836
pairs, 126,518 level-1-UNRESOLVED); nothing here consumes
verdicts or decides any position's outcome.  The 11x11 empty
board remains UNKNOWN; this kit measures certificate
machinery on synthetic positions only.

Below, the K2396 kit description is kept verbatim.

==== K2396 kit (verbatim below) ====

K2396 kit (provisional number): non-hindsight
exception selection (EXC-RULE).

Long lane 1035z, 2026-12-15.  Closes K2394 next-task (c) by
reusing the K2394 kit (foldback.py) parts A..K verbatim (all
published pins reproduce, including the part-K lattice,
fold-back, exception curves and position-split CV) and adding
part L:

  * The K2394 exception list ranks dcls groups by their
    MEASURED pair-weighted saving (hindsight: a census fit).
    Part L asks which A-PRIORI features of a dcls group
    predict a positive saving, how much of the hindsight
    saving a non-hindsight selection rule recovers, and
    whether exception deployment generalizes out-of-sample:

    - L1 SAVINGS CENSUS: per-dcls-group saving for the four
      exception bases (db, dbg, dbgw, dbd), rebuilt and
      pinned against the part-K exception curves (total
      saving, positive groups, full-override identity,
      K50/K90, the whole hindsight curve).

    - L2 FEATURE DECOMPOSITION: exact-Fraction one-way
      between-group sum-of-squares decomposition of the
      saving on the a-priori features of the dcls key (dm2,
      d2 exact, d2bucket, g, wk, nbd - pure functions of
      the sign-canonical displacement and dm2; wk/nbd are
      pair-aggregated modes because the band half-width is
      sign-sensitive) plus census-shape features (group
      size, route mix, dcls brute flag), with per-value
      strata tables and deterministic forward selection.

    - L3 RULE CURVES: exception curves for non-hindsight
      rankings (feature cell means and single features)
      against the hindsight curve: capture at the hindsight
      entry count, argmin over the K grid, and the
      predicted-positive deployment.

    - L4 POSITION-SPLIT CV (the honest generalization
      measurement): the full train-fit pipeline (train dcls
      decisions -> train fold-back or re-fit base -> train
      savings -> rule fitted on train) evaluated on
      held-out positions, for fold-back bases (L4A) and
      re-fit bases (L4B), against the test-fold re-fit
      lower bound.  L4B base-only fold costs pin against
      the part-K CV folds.

  * Part L re-runs the part-K census loop (same walks, same
    order, same 229 positions) and pins its aggregates
    against part K instead of repeating the per-pair
    soundness checks (disclosed; the walks are identical
    computations already verified on the same pairs).

Epistemic note: all measurements are proof-accounting on
the same disclosed synthetic census (229 positions, 568,836
pairs, 126,518 level-1-UNRESOLVED); nothing here consumes
verdicts or decides any position's outcome.  The 11x11 empty
board remains UNKNOWN; this kit measures certificate
machinery on synthetic positions only.

Below, the K2394 kit description is kept verbatim.

==== K2394 kit (verbatim below) ====

dcls-table fold-back
compression (FOLDBACK).

Long lane 0905z, 2026-12-15.  Closes K2392 next-task (b) by
reusing the K2392 kit (gap_features.py) parts A..J verbatim
(all published pins reproduce, including the part-J menus and
oracles) and adding part K:

  * The dcls menu (2,143 groups, 2,509,448 = 4.86% of naive) is
    the finest a-priori sound configuration but a heavy census
    fit (median group size 26).  Part K measures the
    size-vs-effect trade-off of deploying it in compressed form:

    - K1 RE-FIT LATTICE: menu totals for the full lattice of 14
      a-priori group keys between (dm2) and dcls - (dm2),
      db=(dm2,d2bucket) [pin], dg, dw, dgw, dbg [pin], dbw [pin],
      dbgw [pin], dbd=(dm2,d2) [pin], ddg, ddw, ddgw,
      full=(dm2,d2,g,wk,nbd) [pin], dcls [pin] - so the part-J
      seven points become a complete refinement curve, with
      refinement monotonicity machine-checked along the lattice
      partial order.

    - K2 FOLD-BACK: for every family, the table obtained by
      folding the dcls DECISIONS back to the coarser key
      (pair-weighted per-route plurality vote, ties broken
      lexicographically; no re-fitting - exactly what
      compressing the published dcls table without the census
      gives), with per-route brute/cert semantics.  Fold-back
      >= re-fit per family (machine-checked: any F-table is
      also a valid dcls-table), and fold-back(dcls) ==
      re-fit(dcls) exactly.

    - K3 EXCEPTIONS: fold-back table + top-K dcls-group
      overrides ranked by pair-weighted saving - the practical
      "coarse table + exception list" deployment; the K-curve
      shows how many exception entries recover how much of the
      44,761 db-vs-dcls difference.

    - K4 POSITION-SPLIT CV: deterministic position splits
      (pid % 2 on seven families, pid % 5 on five families);
      tables fitted on train positions only, evaluated on the
      held-out positions with the fallback chain family ->
      (dm2) -> global train decision.  This quantifies the
      dcls overfit disclosure: how much of each family's
      in-sample advantage survives out-of-sample on the same
      disclosed census.  Every candidate is sound on every
      pair, so CV measures cost only, never correctness.

  * Part K re-runs the part-J census loop (same walks, same
    order, same 229 positions) and pins its aggregates against
    part J (route counts, both oracles, all seven menu totals /
    group counts / median sizes) instead of repeating the
    per-pair soundness checks - the walks are identical
    computations already verified by part J on the same pairs
    (disclosed).

Epistemic note: all measurements are proof-accounting on the
same disclosed synthetic census (229 positions, 568,836 pairs,
126,518 level-1-UNRESOLVED); nothing here consumes verdicts or
decides any position's outcome.  The 11x11 empty board remains
UNKNOWN; this kit measures certificate machinery on synthetic
positions only.

Below, the K2392 kit description is kept verbatim.

==== K2392 kit (verbatim below) ====

beyond d2 (GAPFEATURES).

Long lane 0830z, 2026-12-15.  Closes K2390 next-task (c) by
reusing the K2390 kit (split_hybrid.py) parts A..I verbatim (all
published pins reproduce, including the part-I ext4 menus and
oracles) and adding part J:

  * A-PRIORI PAIR FEATURES (K2390 next-task (c)): the residual
    gap of the per-(dm2, d2bucket) ext4 menu to the per-pair
    oracles (147,563 tight / 234,155 early-brute) is re-measured
    under finer a-priori grouping with features that are pure
    O(1) functions of the pair (dx, dy), memoized per d-class
    (the btest stage computes them already; brute-all groups pay
    a memoized lookup, counted as 0 units - disclosed):
    g = gcd(|dx|,|dy|), wk = sign+magnitude bucket of T_hi^lat
    (the GEN-THIGH lattice band half-width), nbd = number of
    binders (1 or 2), and the exact d2.  Group keys: db (pin),
    dbg = db + g, dbw = db + wk, dbgw = db + g + wk,
    dbd = (dm2, d2 exact), full = (dm2, d2, g, wk, nbd) - the
    complete cheap a-priori pair signature, and dcls =
    (dm2, sign-canonical (dx, dy)) - the finest possible
    a-priori pair key (walk probes/bchecks are translation
    invariant given (dx, dy), so the dcls residual against the
    per-pair oracle is exactly the D-content heterogeneity).  The full-key
    residual against the per-pair oracle is the part of the gap
    that NO cheap a-priori pair feature can see (it correlates
    with D content - exactly what the coordinator's runtime
    certificate-candidate selection observes).

  * Part J re-runs the part-I census loop (same walks, same
    soundness checks, J-prefixed labels) and re-derives the
    per-pair ext4 oracles as pins (tight 2,406,646 /
    early-brute 2,320,054), then accumulates per-group candidate
    sums for the seven keys, reports menu totals, group counts,
    median group sizes, strategy histograms, the best-candidate
    census by feature, and the per-pair early-brute gap
    decomposition (non-negative by construction,
    machine-checked) by route / wk / g / chosen family.

  * K2390 next-task (d) note: the ONE-side budget-B cap is
    already a per-group menu candidate (part I group_config
    includes the B grid for route "one" since K2387), so (d) is
    subsumed by the published menus; no new measurement needed.

RENUMBERING NOTE: this kit was developed as provisional
K2391, but the fast lane published K2391 ACH-ASCENT
(b98d00fb3d, 08:27:13Z) first; per the 0330z/0455z
precedent the later publisher renumbers, so this is
K2392.  Only the docstring changed (logs/JSON contain
no K number and are byte-identical to the provisional
runs; re-verified with 3 fresh runs).

==== K2390 kit (verbatim below) ====

K2389 kit (provisional number): sign-split NONE-route walk
(SPLITWALK).

Long lane 0720z (second publication), 2026-12-15.  Closes K2388
next-task (c) by reusing the K2388 kit (stage_front.py) parts
A/A5/B/C/D/E/F verbatim (all published pins reproduce) and
adding part H:

  * SIGN-SPLIT NONE WALK (K2388 next-task (c)): the full-board
    probe list is split by the sign of B into pos (B>0, hi side)
    and neg (B<0, lo side) sublists, each in the same (r4, ux,
    uy) order, with per-side suffix max|B| arrays.  SS-NF walks
    the neg sublist until the first lo extreme is established
    (or the side exhausts), then the pos sublist until closure /
    certification, then resumes neg if needed; SS-PF is
    symmetric.  Soundness rests on the same monotonicity as the
    merged walk: running hi only increases over walked pos
    probes and running lo only decreases over walked neg probes,
    so a crossing of running extremes certifies the band empty.
    BAND-FINAL style certification uses per-side suffix bounds
    (tighter than the merged suffix bound).  All term types
    resolve the pair; the resolution and final extremes equal
    the merged walk's (machine-checked per pair, plus
    independent O(1) blocker-certificate verification of every
    split closure).

  * HONEST NEGATIVE RESULT: as a blanket replacement of the
    NONE-route full walk the split walk is WORSE (SS-NF total
    2,253,473 vs merged 1,541,607 on this census): the merged
    walk's global suffix bound certifies "certified" pairs much
    earlier than the split walk's per-side bounds, because the
    phase-1 prefix leaves the other side's bound weak.  The
    "probe halving" hypothesis is false in aggregate.  Per
    merged term type, split wins on closed pairs (-11.3%) and on
    merged-exhausted pairs (-37%, via early per-side
    certification), and loses heavily on certified pairs.

  * MENU ENTRY: with the split walks (and budget-B caps on
    them) added to the per-dm2 / per-(dm2, d2bucket) adaptive
    menus, the extended per-(dm2, d2bucket) configuration is a
    new best sound configuration (see part H output), and the
    per-pair oracles drop below the K2388 STAGED-NORACLE
    invariant values (that invariant covered the staged/budget
    families only; split walks can cost less than the merged
    walk on individual pairs).

Below, the K2388 kit description is kept verbatim.

==== K2388 kit (verbatim below) ====


Long lane 0720z, 2026-12-15. Closes K2387 next-tasks (b) and (c)
by reusing the K2387 kit (route_front.py) parts A/A5/B/C/D/E
verbatim (all published pins reproduce) and adding part F:

  * STAGED-K (K2387 next-task (c)): the ONE-route sublist walk
    and the NONE-route full walk are re-run with a per-eval
    cumulative-cost trace, and the staged-k rule is measured:
    walk until the k-th D point on the walked side(s); if the
    walk resolves (closure / BAND-FINAL certification / list
    exhaustion) at or before the k-th D point, take that
    resolution; otherwise abandon and brute (sound: brute is
    the ground truth, and no unresolved pair is ever given a
    verdict by the abandoned walk).

  * PER-DM2 ADAPTIVE (K2387 next-task (b)): dm2 = |D| - 2 is
    constant within a position and known a priori, so the
    configuration may choose per dm2 value v between brute-all
    (skip the 2 btest units) and btest + per-route strategy
    (route brute / staged-k / unit budget B / scan16+brute /
    full walk).  This family contains the published early-brute
    best (G0=24, B1=64, B2=24) as a special case, so its optimum
    is <= 2,848,753 by construction (machine-checked).

  * TIGHTENED ORACLES: per-pair hindsight lower bounds over the
    families {brute, full walk, scan16+brute, staged-k, budget-B}
    with and without the always-paid btest.

Below, the K2387 kit description is kept verbatim.

==== K2387 kit (verbatim below) ====

Long lane 0705z, 2026-12-15. Closes K2384 next-tasks (b) and (c)
and corrects one accounting error in the K2384 hybrid:

  * SOUNDNESS AUDIT of the published binder-diverted pipeline2p
    K16 hybrid: its residue term paid brute only on the 12,209
    non-empty-band pairs.  Per-pair machine audit: at K = 16 the
    window scan leaves 5,659 EMPTY non-diverted (ONE/NONE route)
    pairs unclosed, so the sound residue brute must also cover
    them.  Sound hybrid at K16 = 3,446,840, which is 5,157 ABOVE
    the published best guarded K16 (3,441,683): the K2384 claim
    that the hybrid 3,169,680 (= 6.15% of naive) was "the new
    best measured configuration" is RETRACTED here (honest
    correction; the missing term is 277,160 units).

  * FRONT(K) (K2384 next-task (c)): binder-positive ONE pairs
    skip the window scan entirely and launch the sign-filtered
    sublist walk directly (the walk fully resolves every ONE
    pair - closure or exact band endpoints, machine-verified
    against brute in K2384 and re-verified here); NONE pairs pay
    the K-truncated window scan plus brute on every unclosed
    NONE pair (empty or band); BOTH pairs pay the O(1)
    BOTH-BINDER-EMPTY certificate.  front(16) = 3,026,101 =
    5.86% of naive, 12.1% below guarded K16 - the new best
    measured sound configuration on this census.

  * ADAPTIVE ROUTE STRATEGIES: per-route (guarded threshold G,
    walk budget B) sweep from the per-pair (dm2, walk-units)
    histograms.  Guarded: pairs with dm2 <= G go straight to
    brute (a-priori sound: dm2 is known before the walk).
    Budgeted: a walk exceeding B units is abandoned and the
    pair goes to brute (sound: brute is the ground truth).
    The sweep measures the census-optimal (G, B) per route and
    the global early-brute threshold G0 (brute before paying
    the 2 btest units when dm2 <= G0).

  * LEVEL-1 ORDERING CENSUS (K2384 next-task (b)): the verdict
    column REJECT_BOTH (34,847 pairs) integrates at zero extra
    cost AFTER midrow/blocker (the current btest stage IS the
    integration); front-loading the binder test BEFORE the
    blocker test (g=1) or BEFORE the midrow test (g>=2) is
    measured and is counterproductive on this census.

Parts A, A5, B/C, D are verbatim from the published K2384 kit
(all published pins re-checked); part E is new.  Exact
arithmetic only (int + Fraction).  No floats, no timestamps,
no randomness beyond the disclosed fixed-seed LCG position
generators (verbatim from the published K2370/K2378/K2381/
K2384 kits).  Three runs byte-identical.  The 11x11 empty
board remains UNKNOWN; this kit measures certificate
machinery on synthetic positions only.
"""



from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
import json
import os
import sys

CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL: " + label)


# ---------------------------------------------------------------- board
N = 10
BOARD = [(x, y) for x in range(N + 1) for y in range(N + 1)]
BOARDSET = frozenset(BOARD)

REJ_MIDROW, REJ_BLOCKER, AVAIL_UNIT, UNRESOLVED = 0, 1, 2, 3
VNAMES = ["REJECT_MIDROW", "REJECT_BLOCKER", "AVAILABLE_UNIT", "UNRESOLVED"]

H_MAX = 4
K_GRID = [4, 8, 16, 32, 64, 128]
K_FULL = 10 ** 9
# K2387: walk-budget and guarded-threshold grids (part E sweep)
B_GRID = [0, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 10 ** 9]
G_GRID = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 32, 10 ** 9]
# published K2384 hybrid constant (the value under audit)
PIN_HYBRID_PUBLISHED = 3169680
# audit-verified facts (this census, same code path as the kit):
# empty non-diverted pairs left unclosed by the K16 window scan
PIN_NONDIV_EMPTY_UNCLOSED_K16 = 5659
PIN_ONE_UNCLOSED_DM2_K16 = 581202
PIN_NONE_UNCLOSED_DM2_K16 = 457033
PIN_ONE_UNCLOSED_DM2_FULL = 492373
PIN_NONE_UNCLOSED_DM2_FULL = 268702


# ---------------------------------------------------------------- geometry
def pair_geom(q1, q2):
    dx = q2[0] - q1[0]
    dy = q2[1] - q1[1]
    return dx, dy, (-dy, dx), dx * dx + dy * dy, gcd(abs(dx), abs(dy))


def A_of(q1, q2, p):
    return ((p[0] - q1[0]) * (p[0] - q2[0])
            + (p[1] - q1[1]) * (p[1] - q2[1]))


def B_of(q1, v, p):
    return v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])


def ceil_sqrt(d2):
    s = isqrt(d2)
    if s * s < d2:
        s += 1
    return s


def shell_of(r4, d2, s):
    """Shell index: 0 = Thales disk (r4 <= d2); k >= 1 smallest with
    r4 <= (s+2k)^2.  Monotone in r4."""
    if r4 <= d2:
        return 0
    k = 1
    while r4 > (s + 2 * k) ** 2:
        k += 1
    return k


def brute_band(q1, q2, dom):
    """Exact band over dom by integer cross-multiplication tracking.

    Returns dict: nonempty, killer, lo = (A, B, p) argmax f over B < 0,
    hi = (A, B, p) argmin f over B > 0, evals.  Comparison laws
    (machine-checked in part A):
      B>0 min:  f_new < f_cur  <=>  A_new*B_cur < A_cur*B_new
      B<0 max:  f_new > f_cur  <=>  A_new*B_cur > A_cur*B_new
      band nonempty (no killer, both sides) <=> A_lo*B_hi > A_hi*B_lo.
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    vx, vy = v
    q1x, q1y = q1
    q2x, q2y = q2
    killer = None
    lo = None
    hi = None
    evals = 0
    for p in dom:
        if p == q1 or p == q2:
            continue
        evals += 1
        A = (p[0] - q1x) * (p[0] - q2x) + (p[1] - q1y) * (p[1] - q2y)
        B = vx * (p[0] - q1x) + vy * (p[1] - q1y)
        if B == 0:
            if A <= 0 and killer is None:
                killer = p
            continue
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, p)
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, p)
    nonempty = (killer is None
                and (lo is None or hi is None or lo[0] * hi[1] > hi[0] * lo[1]))
    return {"nonempty": nonempty, "killer": killer, "lo": lo, "hi": hi,
            "evals": evals}


def blocker_points(q1, q2):
    """Closed-form bbox blockers for g = 1, d2 >= 2 (K2368 BBOX-EMPTY)."""
    dx, dy, v, d2, g = pair_geom(q1, q2)
    assert g == 1 and d2 >= 2
    if (dx % 2) != (dy % 2):
        if dx % 2 != 0:
            my = q1[1] + dy // 2
            x0 = q1[0] + (dx - 1) // 2
            return "near2", [(x0, my), (x0 + 1, my)]
        mx = q1[0] + dx // 2
        y0 = q1[1] + (dy - 1) // 2
        return "near2", [(mx, y0), (mx, y0 + 1)]
    x0 = q1[0] + (dx - 1) // 2
    y0 = q1[1] + (dy - 1) // 2
    pts = [(x0 + i, y0 + j) for i in (0, 1) for j in (0, 1)]
    return "near4", [p for p in pts if p != q1 and p != q2]


def prune1(D, q1, q2):
    """Level-1 O(1) pruning interface (K2370, fresh implementation).

    Returns (verdict, certificate, tests).  Certificate formats:
    ('killer', p) | ('blocker', ppos, pneg) | ('unit',) | None.
    """
    dx, dy, v, d2, g = pair_geom(q1, q2)
    if d2 == 1:
        return AVAIL_UNIT, ("unit",), 0
    if g >= 2:
        sx = dx // g
        sy = dy // g
        tests = 0
        for k in range(1, g):
            p = (q1[0] + k * sx, q1[1] + k * sy)
            tests += 1
            if p in D:
                return REJ_MIDROW, ("killer", p), tests
        return UNRESOLVED, None, tests
    kind, pts = blocker_points(q1, q2)
    tests = 0
    ppos = None
    pneg = None
    for p in pts:
        tests += 1
        if p in D:
            b = B_of(q1, v, p)
            if b > 0:
                if ppos is None:
                    ppos = p
            elif b < 0:
                if pneg is None:
                    pneg = p
            if ppos is not None and pneg is not None:
                return REJ_BLOCKER, ("blocker", ppos, pneg), tests
    return UNRESOLVED, None, tests


def verify_cert(D, q1, q2, cert):
    """Independent O(1) verification of a killer/blocker certificate."""
    dx, dy, v, d2, g = pair_geom(q1, q2)
    kind = cert[0]
    if kind == "killer":
        p = cert[1]
        if p not in D or p == q1 or p == q2:
            return False
        return B_of(q1, v, p) == 0 and A_of(q1, q2, p) <= 0
    if kind == "blocker":
        ppos, pneg = cert[1], cert[2]
        if ppos not in D or pneg not in D:
            return False
        Ap = A_of(q1, q2, ppos)
        Bp = B_of(q1, v, ppos)
        An = A_of(q1, q2, pneg)
        Bn = B_of(q1, v, pneg)
        return Bp > 0 > Bn and Ap * Bn >= An * Bp
    if kind == "unit":
        return d2 == 1
    return False


# ------------------------------------------------- full-board probe lists
PROBE_MEMO = {}


def probe_list_full(dx, dy):
    """Full-board ordered probe list + suffix arrays for displacement
    d = (dx, dy), memoized per d-class.

    Entries (r4, ux, uy, A, B) sorted by (r4, ux, uy), depending
    only on d.  The published H = 4 window list (K2378 probe_list,
    verbatim box + r4 <= (s+8)^2 filter, INCLUDING offsets that are
    off-board for every q1, e.g. |u| > 10) is a prefix of this list
    in the same order; beyond the window the list continues with
    every board-reachable offset (-10 <= ux, uy <= 10, r4 > window).
    u != 0, u != d, B = v.u != 0 throughout.

    Suffix arrays (indexed at the first entry of the "remaining"
    suffix): suf_absB[i] = max |B| over entries >= i (0 past the
    end), suf_pos[i] = 1 iff some entry >= i has B > 0, suf_neg
    likewise, suf_arg[i] = smallest index >= i achieving suf_absB[i]
    (len(lst) past the end).
    """
    key = (dx, dy)
    cached = PROBE_MEMO.get(key)
    if cached is not None:
        return cached
    d2 = dx * dx + dy * dy
    vx, vy = -dy, dx
    s = ceil_sqrt(d2)
    r = s + 2 * H_MAX
    lim = r * r
    ux0 = (dx - r + 1) // 2
    ux1 = (dx + r) // 2
    uy0 = (dy - r + 1) // 2
    uy1 = (dy + r) // 2
    lst = []
    # window entries: published K2378 probe_list verbatim (box +
    # r4 filter; includes offsets off-board for every q1)
    for ux in range(ux0, ux1 + 1):
        for uy in range(uy0, uy1 + 1):
            if (ux == 0 and uy == 0) or (ux == dx and uy == dy):
                continue
            B = vx * ux + vy * uy
            if B == 0:
                continue
            r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
            if r4 > lim:
                continue
            A = ux * (ux - dx) + uy * (uy - dy)
            lst.append((r4, ux, uy, A, B))
    # beyond-window board-reachable entries
    for ux in range(-N, N + 1):
        for uy in range(-N, N + 1):
            if (ux == 0 and uy == 0) or (ux == dx and uy == dy):
                continue
            B = vx * ux + vy * uy
            if B == 0:
                continue
            r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
            if r4 <= lim:
                continue
            A = ux * (ux - dx) + uy * (uy - dy)
            lst.append((r4, ux, uy, A, B))
    lst.sort()
    n = len(lst)
    suf_absB = [0] * (n + 1)
    suf_pos = [0] * (n + 1)
    suf_neg = [0] * (n + 1)
    suf_arg = [n] * (n + 1)
    for i in range(n - 1, -1, -1):
        B = lst[i][4]
        suf_absB[i] = max(suf_absB[i + 1], abs(B))
        suf_pos[i] = 1 if (B > 0 or suf_pos[i + 1]) else 0
        suf_neg[i] = 1 if (B < 0 or suf_neg[i + 1]) else 0
        if abs(B) >= suf_absB[i + 1]:
            suf_arg[i] = i
        else:
            suf_arg[i] = suf_arg[i + 1]
    cached = (lst, suf_absB, suf_pos, suf_neg, suf_arg)
    PROBE_MEMO[key] = cached
    return cached


def band_walk(occ, q1, q2, use_final):
    """Full-board band walk for a level-1-UNRESOLVED (killer-free) pair.

    Walks the full-board probe list in (r4, ux, uy) order maintaining
    running hi (argmin f, B>0) and lo (argmax f, B<0):

      - stops at the first contradiction f(hi) <= f(lo)
        (cross-mult hi[0]*lo[1] >= lo[0]*hi[1]) -> closed, O(1)
        certificate (ppos, pneg), same scan order and same
        certificates as the published window l2p scan (the window
        list is a prefix of this list);
      - with use_final=True, at every r4-group boundary checks the
        BAND-FINAL criterion (THEOREM BAND-FINAL) and stops when both
        sides are final, delivering the exact band endpoints with
        achiever points; with use_final=False the walk never stops
        early (published replication mode; bchecks stay 0);
      - records the window snapshot (probes, evals at the last window
        entry) for the published accounting replication.

    occ: occupancy grid, occ[x][y] = 1 iff (x, y) in D.
    Cost units (disclosed): each walked list entry costs one probe;
    each on-board occupied entry costs one eval (extreme update);
    each BAND-FINAL group-boundary check costs one bcheck
    (use_final=True only).

    Returns dict with keys:
      closed, cert, shell_found, probes_close, evals_close,
      closed_in_window, win_probes, win_evals (window snapshot),
      probes, evals, bchecks, and for unclosed pairs additionally:
      hi, lo (final extremes as (A, B, pt) or None), certified (True
      iff BAND-FINAL fired; False = list exhausted), certified_r4
      (None if exhausted), certified_in_window.
    """
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    shell_found = -1
    probes_close = 0
    evals_close = 0
    closed_in_window = False
    win_probes = 0
    win_evals = 0
    win_done = False
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            # ---- r4-group boundary: remaining suffix starts at i ----
            if use_final:
                bchecks += 1
                a4min = r4 - d2
                if a4min > 0:
                    bmax = suf_absB[i]
                    if hi is None:
                        hi_fin = not suf_pos[i]
                    else:
                        hi_fin = 4 * hi[0] * bmax <= a4min * hi[1]
                    if lo is None:
                        lo_fin = not suf_neg[i]
                    else:
                        lo_fin = 4 * lo[0] * bmax <= -a4min * lo[1]
                    if hi_fin and lo_fin:
                        certified = True
                        certified_r4 = r4
                        certified_in_window = r4 <= win_lim
                        break
        prev_r4 = r4
        probes += 1
        if not win_done and r4 > win_lim:
            win_probes = probes - 1
            win_evals = evals
            win_done = True
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            shell_found = 0 if r4 <= d2 else shell_of(r4, d2, s)
            closed = True
            cert = (hi[2], lo[2])
            probes_close = probes
            evals_close = evals
            closed_in_window = r4 <= win_lim
            break
    if not win_done:
        win_probes = probes
        win_evals = evals
    out = {"closed": closed, "cert": cert, "shell_found": shell_found,
           "probes_close": probes_close, "evals_close": evals_close,
           "closed_in_window": closed_in_window,
           "win_probes": win_probes, "win_evals": win_evals,
           "probes": probes, "evals": evals, "bchecks": bchecks}
    if not closed:
        out["hi"] = hi
        out["lo"] = lo
        out["certified"] = certified
        out["certified_r4"] = certified_r4
        out["certified_in_window"] = certified_in_window
    return out


# ------------------------------------------------------- GEN-THIGH (K2373)
LAT_MEMO = {}


def ext_gcd_solve(a, b):
    """Return (x, y) with a*x + b*y = 1 (a, b coprime, not both 0).

    Sign-normalized: the raw iterative extended Euclid can end at
    gcd -1 for negative inputs; the result is flipped then, and the
    identity is re-asserted by the caller.
    """
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    if old_r < 0:
        old_x, old_y = -old_x, -old_y
        old_r = -old_r
    assert old_r == 1
    return old_x, old_y


def dist_to_int(x):
    """dist(x, Z) for a Fraction x, exact."""
    fl = x.numerator // x.denominator
    frac = x - fl
    if frac > F(1, 2):
        return 1 - frac
    return frac


def lat_band(dx, dy):
    """GEN-THIGH closed form (K2373), memoized per d-class.

    Row-1 lattice {w + s*d' : s in Z} (B = g exactly); with
    s* = g/2 - w.d'/d'^2 the exact quadratic minimizer,
      A(w + s*d') = d'^2 (s - s*)^2 + 1/d'^2 - d^2/4
    (Lagrange: |w|^2 d'^2 - (w.d')^2 = (v'.w)^2 = 1), so
      T_hi^lat = [1/d'^2 - d^2/4 + d'^2 delta1^2] / (2g),
      delta1 = dist(s*, Z),
    achieved at the binder(s) w + s1*d', s1 = nearest integer to s*
    (two binders iff s* is a half-integer).  The published reduced
    form (sigma1 = w.d' mod d'^2, rho' = sigma1/d'^2,
    delta1 = dist(rho' - g/2, Z)) is cross-checked equal.

    Returns dict with g, dp2, s_star (Fraction), delta1, t_hi,
    t_lo = -t_hi, binders (offset list), w, dp.
    """
    key = (dx, dy)
    cached = LAT_MEMO.get(key)
    if cached is not None:
        return cached
    g = gcd(abs(dx), abs(dy))
    dpx, dpy = dx // g, dy // g
    d2 = dx * dx + dy * dy
    dp2 = dpx * dpx + dpy * dpy
    vpx, vpy = -dpy, dpx
    wx, wy = ext_gcd_solve(vpx, vpy)
    check(vpx * wx + vpy * wy == 1, "A lat extgcd identity")
    s1p = wx * dpx + wy * dpy
    s_star = F(g, 2) - F(s1p, dp2)
    delta1 = dist_to_int(s_star)
    t_hi = (F(1, dp2) - F(d2, 4) + dp2 * delta1 * delta1) / (2 * g)
    # published reduced-form cross-check (K2373)
    sigma1 = s1p % dp2
    rho = F(sigma1, dp2)
    delta1_pub = dist_to_int(rho - F(g, 2))
    t_hi_pub = (F(1, dp2) - F(d2, 4)
                + dp2 * delta1_pub * delta1_pub) / (2 * g)
    check(t_hi == t_hi_pub, "A lat t_hi reduced == unreduced")
    # binder s1 = nearest integer(s*), tie -> both
    fl = s_star.numerator // s_star.denominator
    frac = s_star - fl
    if frac == F(1, 2):
        s_list = [fl, fl + 1]
    elif frac > F(1, 2):
        s_list = [fl + 1]
    else:
        s_list = [fl]
    binders = [(wx + s * dpx, wy + s * dpy) for s in s_list]
    check(min(abs(F(s) - s_star) for s in s_list) == delta1,
          "A lat binder nearest")
    for (bx, by) in binders:
        A = bx * (bx - dx) + by * (by - dy)
        B = (-dy) * bx + dx * by
        check(B == g, "A lat binder B=g")
        check(F(A, 2 * g) == t_hi, "A lat binder achieves t_hi")
    cached = {"g": g, "dp2": dp2, "s_star": s_star, "delta1": delta1,
              "t_hi": t_hi, "t_lo": -t_hi, "binders": binders,
              "w": (wx, wy), "dp": (dpx, dpy)}
    LAT_MEMO[key] = cached
    return cached


# ---------------------------------------------------------------- positions
class LCG:
    """Deterministic 64-bit LCG (constants disclosed; not cryptographic).

    Verbatim from the published K2370/K2378 kits."""
    M = 1 << 64
    A = 6364136223846793005
    C = 1442695040888963407

    def __init__(self, seed):
        self.x = (seed * 0x9E3779B97F4A7C15 + 0x1234) % self.M

    def next(self):
        self.x = (self.A * self.x + self.C) % self.M
        return self.x


def uniform_position(board, n_occ, seed):
    occ = set()
    rng = LCG(seed)
    while len(occ) < n_occ:
        occ.add(board[rng.next() % len(board)])
    return sorted(p for p in board if p not in occ)


CLUSTER_ORDER = sorted(BOARD,
                       key=lambda p: ((p[0] - 5) ** 2 + (p[1] - 5) ** 2, p))
ROW_ORDER = sorted(BOARD, key=lambda p: (p[1], p[0]))
CHECKER_ORDER = sorted(BOARD, key=lambda p: ((p[0] + p[1]) % 2, p[1], p[0]))


def ordered_position(order, n_occ):
    occ = set(order[:n_occ])
    return sorted(p for p in BOARD if p not in occ)


def occ_grid(D):
    grid = [[0] * (N + 1) for _ in range(N + 1)]
    for (x, y) in D:
        grid[x][y] = 1
    return grid


FILLS = [6, 12, 24, 36, 48, 61, 73, 85, 97, 109, 115]

# published K2370/K2378 aggregates (igprune-log.json sha256
# d9fc015f351965f20b973d15d52ffc00e583fb1f6bd714d71a0f28c3bddf0b39;
# l2prune-log.json part_bc.overall)
PIN_OVERALL = {"pairs": 568836, "rej_midrow": 189826,
               "rej_blocker": 235034, "avail_unit": 17458,
               "unresolved": 126518, "unres_empty": 114309,
               "unres_nonempty": 12209, "tests": 1021162,
               "brute_evals": 51612288, "naive_evals": 51612288,
               "certs_verified": 424860,
               "false_reject": 0, "false_avail": 0}
PIN_PIPELINE1 = 10139519
PIN_UNRES_EMPTY_BY_FILL = {"6": 5774, "12": 9738, "24": 16419,
                           "36": 19116, "48": 18587, "61": 15983,
                           "73": 12001, "85": 7415, "97": 3415,
                           "109": 696, "115": 85}
PIN_UNRES_EMPTY_BY_FAMILY = {"checker": 1342, "cluster": 3723, "rows": 15}
# published l2p probe-scan accounting (l2prune-log.json)
PIN_L2P_PROBES_CLOSED = 770066
PIN_L2P_EVALS_CLOSED = 333103
PIN_L2P_PROBES_FULL = 1010154
PIN_L2P_EVALS_FULL = 322000
PIN_SHELL_HIST = {"0": 109530, "1": 4522, "2": 216, "3": 33, "4": 8}
PIN_PROBE_HIST = {"2": 6129, "3": 26466, "4": 19957, "5": 20303,
                   "6": 10939, "7": 5691, "8": 5503, "9": 3477,
                   "10": 2845, "11": 2049, "12": 1532, "13": 1041,
                   "14": 891, "15": 765, "16": 648, "17": 468,
                   "18": 451, "19": 456, "20": 381, "21": 275,
                   "22": 249, "23": 198, "24": 216, "25": 193,
                   "26": 203, "27": 256, "28": 214, "29": 124,
                   "30": 96, "31": 101, "32": 88, "33": 74, "34": 95,
                   "35": 72, "36": 71, "37": 79, "38": 70, "39": 83,
                   "40": 66, "41": 46, "42": 54, "43": 56, "44": 67,
                   "45": 67, "46": 65, "47": 72, "48": 64, "49": 73,
                   "50": 43, "51": 48, "52": 46, "53": 45, "54": 52,
                   "55": 42, "56": 29, "57": 23, "58": 26, "59": 28,
                   "60": 15, "61": 19, "62": 26, "63": 21, "64": 467}
PIN_CLOSED_AT_K = [52552, 94988, 108236, 112205, 113860, 114299, 114309]
PIN_COST_AT_K = [823152, 1095747, 1375551, 1735282, 2199319, 2414372,
                 2435323]
PIN_PIPELINE2P_K16 = 3466648
PIN_PIPELINE2P_GUARDED_K16 = 3441683
PIN_NAIVE = 51612288




# ------------------------------------------------- K2381 published pins
# (bandwalk-log.json, commit d50381c3; the binder statistics and the
#  band-walk cost accounting this kit routes around)
PIN_K2381_LAT = {"lat_checked": 126518, "lat_binder_in_D": 66516,
                 "lat_refl_in_D": 66167, "lat_both_in_D": 34847,
                 "lat_both_in_D_empty": 34847,
                 "lat_hi_equal": 66516, "lat_lo_equal": 66167}
PIN_ROUTE = {"both": 34847, "hionly": 31669, "loonly": 31320,
             "none": 28682}
PIN_ROUTE_EMPTY = {"both": 34847, "hionly": 28298, "loonly": 28165,
                   "none": 22999}
PIN_ROUTE_BAND = {"hionly": 3371, "loonly": 3155, "none": 5683}
PIN_BANDWALK_PIPELINE = 4498263
PIN_BAND_COST = {"band_probes_sum": 1583308, "band_evals_sum": 334506,
                 "band_bchecks_sum": 294245}
PIN_RESIDUE_WALK = 2212059
PIN_RESIDUE_BRUTE = 761075
PIN_BAND_PAIRS = 12209
PIN_LAM0_IN_BAND = 3144

# ---------------------------------------------------------------- part A
def part_a():
    n = {"disk_id": 0, "mod4": 0, "cmp_law": 0, "bfinal_bound": 0,
         "bfinal_full": 0, "suffix_recompute": 0, "witness": 0,
         "lat_row": 0, "lat_census": 0, "lat_small_pairs": 0,
         "lat_small_domains": 0}
    # A1: disk identity 4A = r4 - d2 and r4 = d2 mod 4 (grids)
    for ox, oy in ((0, 0), (2, -1)):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                d2 = dx * dx + dy * dy
                for ux in range(-3, 4):
                    for uy in range(-3, 4):
                        u = (ux, uy)
                        if u == (0, 0) or u == (dx, dy):
                            continue
                        A = A_of(q1, q2, (ox + ux, oy + uy))
                        r4 = (2 * ux - dx) ** 2 + (2 * uy - dy) ** 2
                        check(4 * A == r4 - d2, "A1 disk identity 4A=r4-d2")
                        check(r4 % 4 == d2 % 4, "A1 r4=d2 mod 4")
                        n["disk_id"] += 1
                        n["mod4"] += 1
    # A2: cross-mult comparison laws (f ordering) on integer grids
    for A1 in range(-4, 5):
        for B1 in list(range(-4, 0)) + list(range(1, 5)):
            for A2 in range(-4, 5):
                for B2 in list(range(-4, 0)) + list(range(1, 5)):
                    f1 = F(A1, 2 * B1)
                    f2 = F(A2, 2 * B2)
                    if B1 > 0 and B2 > 0:
                        check((f1 < f2) == (A1 * B2 < A2 * B1),
                              "A2 min law")
                    if B1 < 0 and B2 < 0:
                        check((f1 > f2) == (A1 * B2 > A2 * B1),
                              "A2 max law")
                    n["cmp_law"] += 1
    # A3: BAND-FINAL bound law on suffix grids over full-board lists:
    # for every group boundary j (r4n = lst[j][0] > d2) and every
    # remaining entry e >= j:
    #   4*A_e*suf_absB[j] >= (r4n-d2)*|B_e|
    # (|f_e| >= (r4n-d2)/(8*suf_absB[j]) when A_e > 0).  Checked at
    # e in {j, suffix argmax |B|, last} for all boundaries of all
    # classes, and for ALL e >= j on the d2 <= 2 classes.
    for dx in range(-6, 7):
        for dy in range(-6, 7):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
            check(lst == sorted(lst), "A3 list sorted")
            m = len(lst)
            # independent suffix-array recomputation
            b2 = [0] * (m + 1)
            p2 = [0] * (m + 1)
            g2 = [0] * (m + 1)
            a2 = [m] * (m + 1)
            for i in range(m - 1, -1, -1):
                B = lst[i][4]
                b2[i] = max(b2[i + 1], abs(B))
                p2[i] = 1 if (B > 0 or p2[i + 1]) else 0
                g2[i] = 1 if (B < 0 or g2[i + 1]) else 0
                if abs(B) >= b2[i + 1]:
                    a2[i] = i
                else:
                    a2[i] = a2[i + 1]
            check(b2 == suf_absB, "A3 suffix absB recompute")
            check(p2 == suf_pos, "A3 suffix pos recompute")
            check(g2 == suf_neg, "A3 suffix neg recompute")
            check(a2 == suf_arg, "A3 suffix arg recompute")
            n["suffix_recompute"] += m
            mono = all(lst[i][0] >= lst[i - 1][0] for i in range(1, m))
            check(mono, "A3 r4 monotone")
            full = d2 <= 2
            for j in range(m):
                r4n = lst[j][0]
                if r4n <= d2:
                    continue
                bmax = suf_absB[j]
                if bmax == 0:
                    check(not suf_pos[j] and not suf_neg[j],
                          "A3 suffix bmax0 sides")
                    continue
                if full:
                    for e in range(j, m):
                        (r4e, _, _, Ae, Be) = lst[e]
                        check(r4e >= r4n, "A3 r4 monotone suffix")
                        check(4 * Ae * bmax >= (r4n - d2) * abs(Be),
                              "A3 BAND-FINAL bound law")
                        n["bfinal_full"] += 1
                else:
                    for e in (j, suf_arg[j], m - 1):
                        (r4e, _, _, Ae, Be) = lst[e]
                        check(r4e >= r4n, "A3 r4 monotone suffix")
                        check(4 * Ae * bmax >= (r4n - d2) * abs(Be),
                              "A3 BAND-FINAL bound law")
                    n["bfinal_bound"] += 3
    # A4: witness law on small boards: for pairs with a brute-nonempty
    # band, lambda* = midpoint gives A_p - 2*lambda*B_p > 0 for all
    # p in D \ {q1, q2} and A = 0 on the pair; one-sided bands use
    # lambda* = T_hi - 1 / T_lo + 1 / 0.
    small_board = [(x, y) for x in range(6) for y in range(6)]
    for seed in range(1, 13):
        D = uniform_position(small_board, 12, seed)
        for q1, q2 in combinations(D, 2):
            dx, dy, v, d2, g = pair_geom(q1, q2)
            band = brute_band(q1, q2, D)
            if band["killer"] is not None:
                continue
            hi, lo = band["hi"], band["lo"]
            if hi is None and lo is None:
                lam = F(0)
            elif lo is None:
                lam = F(hi[0], 2 * hi[1]) - 1
            elif hi is None:
                lam = F(lo[0], 2 * lo[1]) + 1
            else:
                if not band["nonempty"]:
                    continue
                lam = (F(hi[0], 2 * hi[1]) + F(lo[0], 2 * lo[1])) / 2
            ok = True
            for p in D:
                if p == q1 or p == q2:
                    continue
                Ap = A_of(q1, q2, p)
                Bp = v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])
                if Ap - 2 * lam * Bp <= 0:
                    ok = False
                    break
            check(ok, "A4 witness positivity")
            check(A_of(q1, q2, q1) == 0 and A_of(q1, q2, q2) == 0,
                  "A4 pair anchors")
            n["witness"] += 1
    # A5: GEN-THIGH census: formula vs box brute, row-1 identity,
    # tie class
    for dx in range(-5, 6):
        for dy in range(-5, 6):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            g = gcd(abs(dx), abs(dy))
            info = lat_band(dx, dy)
            t_hi = info["t_hi"]
            dp2 = info["dp2"]
            wx, wy = info["w"]
            dpx, dpy = info["dp"]
            s_star = info["s_star"]
            # row-1 identity: A(w + s*d') = d'^2 (s - s*)^2
            #                            + 1/d'^2 - d^2/4
            for s in range(-3, 4):
                u = (wx + s * dpx, wy + s * dpy)
                A = u[0] * (u[0] - dx) + u[1] * (u[1] - dy)
                rhs = dp2 * (F(s) - s_star) ** 2 + F(1, dp2) - F(d2, 4)
                check(A == rhs, "A5 row-1 identity")
                B = (-dy) * u[0] + dx * u[1]
                check(B == g, "A5 row-1 B=g")
                n["lat_row"] += 1
            # box brute over u in [-12,12]^2 (contains every binder:
            # |s1*d'| ~ |d|/2 <= 3.54 and |w| <= 5 for |dx|,|dy| <= 5)
            best = None
            best_pts = []
            worst = None
            worst_pts = []
            for ux in range(-12, 13):
                for uy in range(-12, 13):
                    if (ux, uy) == (0, 0) or (ux, uy) == (dx, dy):
                        continue
                    B = (-dy) * ux + dx * uy
                    if B == 0:
                        continue
                    A = ux * (ux - dx) + uy * (uy - dy)
                    f = F(A, 2 * B)
                    if B > 0:
                        if best is None or f < best:
                            best = f
                            best_pts = [(ux, uy)]
                        elif f == best:
                            best_pts.append((ux, uy))
                    else:
                        if worst is None or f > worst:
                            worst = f
                            worst_pts = [(ux, uy)]
                        elif f == worst:
                            worst_pts.append((ux, uy))
            check(best == t_hi, "A5 census box min == T_hi^lat")
            check(worst == -t_hi, "A5 census box max == -T_hi^lat")
            check(sorted(best_pts) == sorted(info["binders"]),
                  "A5 census argmin == binder set")
            refl = sorted((dx - bx, dy - by) for (bx, by) in info["binders"])
            check(sorted(worst_pts) == refl,
                  "A5 census argmax == reflection binder set")
            # tie class law (TIE-CLASS-ALLG)
            is_tie = (info["delta1"] == F(1, 2))
            pred = (g % 2 == 1 and dp2 == 1) or (g % 2 == 0 and dp2 == 2)
            check(is_tie == pred, "A5 tie class")
            n["lat_census"] += 1
    # A6: GEN-THIGH small-domain equality law: T_hi(D) >= T_hi^lat with
    # equality iff binder in D (and reflection side), random 8x8 domains
    small8 = [(x, y) for x in range(8) for y in range(8)]
    for seed in range(1, 21):
        D = uniform_position(small8, 20, seed)
        Dset = set(D)
        for q1, q2 in combinations(D, 2):
            dx, dy, v, d2, g = pair_geom(q1, q2)
            if d2 == 1:
                continue
            info = lat_band(dx, dy)
            band = brute_band(q1, q2, D)
            if band["killer"] is not None:
                continue
            hi, lo = band["hi"], band["lo"]
            t_hi = info["t_hi"]
            bind_in = any((q1[0] + bx, q1[1] + by) in Dset
                          for (bx, by) in info["binders"])
            if hi is None:
                check(not bind_in, "A6 hi None -> binder not in D")
            else:
                f_hi = F(hi[0], 2 * hi[1])
                check(f_hi >= t_hi, "A6 T_hi(D) >= T_hi^lat")
                check((f_hi == t_hi) == bind_in,
                      "A6 T_hi equality iff binder in D")
            refl_in = any((q1[0] + dx - bx, q1[1] + dy - by) in Dset
                          for (bx, by) in info["binders"])
            if lo is None:
                check(not refl_in, "A6 lo None -> refl not in D")
            else:
                f_lo = F(lo[0], 2 * lo[1])
                check(f_lo <= -t_hi, "A6 T_lo(D) <= T_lo^lat")
                check((f_lo == -t_hi) == refl_in,
                      "A6 T_lo equality iff refl in D")
            n["lat_small_pairs"] += 1
        n["lat_small_domains"] += 1
    return n




# ------------------------------------------------- side-split probe lists
SIDE_MEMO = {}


def side_list(dx, dy, sgn):
    """Sign-filtered full-board probe sublist for one band side,
    memoized per (d-class, side).

    sgn = +1: entries with B > 0 (hi side); sgn = -1: entries with
    B < 0 (lo side).  Same (r4, ux, uy) order as the full list;
    suf_absB is the suffix max of |B| over the sublist.

    Per-side BAND-FINAL on the sublist is sound by the same theorem
    as the two-sided version: at the first sublist entry of a new
    r4 group, every remaining sublist entry has r4 >= that value,
    hence A = (r4-d2)/4 >= a4min/4 with a4min = r4-d2 > 0
    (r4 = d2 mod 4), and |f| = A/(2|B|) >= a4min/(8*suf_absB) - the
    sublist Bmax is <= the full-list Bmax, which only strengthens
    the bound.
    """
    key = (dx, dy, sgn)
    cached = SIDE_MEMO.get(key)
    if cached is not None:
        return cached
    lst, _, _, _, _ = probe_list_full(dx, dy)
    sub = [e for e in lst if (1 if e[4] > 0 else -1) == sgn]
    n = len(sub)
    suf_absB = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf_absB[i] = max(suf_absB[i + 1], abs(sub[i][4]))
    cached = (sub, suf_absB)
    SIDE_MEMO[key] = cached
    return cached


def routed_walk(occ, q1, q2, known, known_ext):
    """One-sided full-board band walk for a pair whose known-side
    extreme is O(1) from the GEN-THIGH binder (in D).

    known: 'hi' (a binder in D, B > 0) or 'lo' (a reflection binder
    in D, B < 0).  known_ext: (A, B, pt) with f(known_ext) equal to
    T_hi^lat resp. T_lo^lat - the exact D-extreme of the known side,
    because the binder achieves the lattice-wide extreme and is in D.

    Walks ONLY the unknown side's sign-filtered sublist: probes of
    the known side's sign can never update the unknown extreme and
    the known extreme is final at time 0, so they are skipped
    entirely.  Per-side BAND-FINAL certifies the unknown extreme at
    a sublist r4-group boundary; closure against the known extreme
    is checked at every eval (running extremes are monotone, so the
    first crossing is a valid closure; the unknown achiever is
    probed before any per-side final can fire, so a closing pair is
    always detected).

    Cost units (disclosed): probe/eval/bcheck as in K2381; the
    known side costs 0 probes (O(1) binder); the caller charges 2
    btest units for the two membership tests.

    Returns dict with keys: closed, cert (blocker pair, closure
    only), shell_found, probes_close, evals_close, closed_in_window,
    probes, evals, bchecks, and for unclosed pairs additionally:
    ext (final unknown extreme (A, B, pt) or None), certified,
    certified_r4, certified_in_window.
    """
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    if known == "hi":
        sgn = -1                     # unknown side is lo
    else:
        sgn = 1                      # unknown side is hi
    sub, suf_absB = side_list(dx, dy, sgn)
    kA, kB, kpt = known_ext
    ext = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(sub)
    r4 = None
    for i in range(n):
        (r4, ux, uy, A, B) = sub[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0 and ext is not None:
                bmax = suf_absB[i]
                if sgn < 0:
                    fin = 4 * ext[0] * bmax <= -a4min * ext[1]
                else:
                    fin = 4 * ext[0] * bmax <= a4min * ext[1]
                if fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
                    break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if sgn < 0:
            if ext is None or A * ext[1] > ext[0] * B:
                ext = (A, B, (px, py))
        else:
            if ext is None or A * ext[1] < ext[0] * B:
                ext = (A, B, (px, py))
        # closure against the known side (cross-mult, machine-checked
        # law: closed iff f(hi) <= f(lo) iff A_hi*B_lo >= A_lo*B_hi)
        if sgn < 0:
            # ext is lo (B < 0), known is hi (kB > 0)
            if kA * ext[1] >= ext[0] * kB:
                closed = True
                cert = (kpt, ext[2])
                break
        else:
            # ext is hi (B > 0), known is lo (kB < 0)
            if ext[0] * kB >= kA * ext[1]:
                closed = True
                cert = (ext[2], kpt)
                break
    out = {"probes": probes, "evals": evals, "bchecks": bchecks}
    if closed:
        out["closed"] = True
        out["cert"] = cert
        out["shell_found"] = 0 if r4 <= d2 else shell_of(r4, d2, s)
        out["probes_close"] = probes
        out["evals_close"] = evals
        out["closed_in_window"] = r4 <= win_lim
    else:
        out["closed"] = False
        out["cert"] = None
        out["ext"] = ext
        out["certified"] = certified
        out["certified_r4"] = certified_r4
        out["certified_in_window"] = certified_in_window
    return out


# ------------------------------------------------- part A5: routing theory
def part_a5():
    n = {"lat_nonpos": 0, "d2eq2_odd": 0, "dpeq3_bound": 0,
         "refl_id": 0, "refl_binder": 0, "sublist_suffix": 0,
         "sublist_slice": 0, "disk_mono": 0,
         "perside_final": 0, "closure_law": 0}
    # A5.1 LAT-NONPOS: T_hi^lat <= 0 for every d with d^2 >= 2.
    #     g >= 2: K2373 BAND-EMPTY-G2.  g = 1 (d'^2 = d^2 >= 2):
    #     d'^2 = 2 -> sigma1 odd -> delta1 = 0 -> T = 0;
    #     d'^2 >= 3 -> 1/d'^2 + delta1^2 <= 1/3 + 1/4 < d'^2/4.
    for dx in range(-N, N + 1):
        for dy in range(-N, N + 1):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 < 2:
                continue
            info = lat_band(dx, dy)
            check(info["t_hi"] <= 0, "A5 lat t_hi <= 0 (LAT-NONPOS)")
            n["lat_nonpos"] += 1
            if info["g"] == 1:
                if info["dp2"] == 2:
                    # sigma1 = w.d' mod d'^2 is odd -> rho' = 1/2 ->
                    # delta1 = dist(rho' - 1/2, Z) = 0 -> T = 0
                    wx, wy = info["w"]
                    dpx, dpy = info["dp"]
                    check((wx * dpx + wy * dpy) % 2 == 1,
                          "A5 d'^2=2 sigma1 odd")
                    check(info["delta1"] == 0, "A5 d'^2=2 delta1 = 0")
                    check(info["t_hi"] == 0, "A5 d'^2=2 t_hi = 0")
                    n["d2eq2_odd"] += 1
                elif info["dp2"] >= 3:
                    check(F(1, info["dp2"]) + info["delta1"] ** 2
                          <= F(info["dp2"], 4),
                          "A5 d'^2>=3 nonpos inequality")
                    n["dpeq3_bound"] += 1
    # A5.2 reflection identities: p' = q1+q2-p has A(p') = A(p) and
    #     B(p') = -B(p); the reflection of a binder achieves -T_hi^lat.
    for ox, oy in ((0, 0), (3, -2)):
        for dx in range(-4, 5):
            for dy in range(-4, 5):
                if dx == 0 and dy == 0:
                    continue
                q1 = (ox, oy)
                q2 = (ox + dx, oy + dy)
                _, _, v, d2, g = pair_geom(q1, q2)
                info = lat_band(dx, dy)
                for (bx, by) in info["binders"]:
                    p = (q1[0] + bx, q1[1] + by)
                    pr = (q1[0] + dx - bx, q1[1] + dy - by)
                    check(A_of(q1, q2, pr) == A_of(q1, q2, p),
                          "A5 reflection A identity")
                    check(B_of(q1, v, pr) == -B_of(q1, v, p),
                          "A5 reflection B flip")
                    check(f_of((A_of(q1, q2, pr), B_of(q1, v, pr), pr))
                          == -info["t_hi"],
                          "A5 reflection binder achieves -t_hi")
                    n["refl_id"] += 1
                n["refl_binder"] += 1
    # A5.3 sublist integrity for every board d class (one sign of d
    #     suffices: the mirrored class swaps the two sides), both
    #     sides: disk identity 4A = r4 - d2 on every entry, A
    #     non-decreasing along the (r4, ux, uy) order (so at a group
    #     boundary every remaining entry has A >= a4min/4 - the
    #     per-side BAND-FINAL premise), B sign pure, suffix max of
    #     |B| recomputed by an independent backward pass; classes
    #     with d^2 <= 8 additionally get a slice-max() check at 8
    #     sampled indices per side.
    for dx in range(0, N + 1):
        for dy in range(-N, N + 1):
            if dx == 0 and dy <= 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 < 2:
                continue
            for sgn in (1, -1):
                sub, suf_absB = side_list(dx, dy, sgn)
                m = len(sub)
                ok = True
                prev_r4 = None
                prev_A = None
                for (r4, ux, uy, A, B) in sub:
                    if 4 * A != r4 - d2:
                        ok = False
                        break
                    if (1 if B > 0 else -1) != sgn:
                        ok = False
                        break
                    if prev_r4 is not None and r4 < prev_r4:
                        ok = False
                        break
                    if prev_A is not None and A < prev_A:
                        ok = False
                        break
                    prev_r4 = r4
                    prev_A = A
                check(ok, "A5 sublist disk identity + order + sign")
                n["disk_mono"] += 1
                # independent backward recomputation of the suffix max
                back = [0] * (m + 1)
                for i in range(m - 1, -1, -1):
                    back[i] = max(back[i + 1], abs(sub[i][4]))
                check(back == suf_absB, "A5 sublist suffix recompute")
                n["sublist_suffix"] += 1
                if d2 <= 8:
                    step = max(1, m // 8)
                    for i in list(range(0, m, step)) + [m]:
                        bmax = max((abs(e[4]) for e in sub[i:]),
                                   default=0)
                        check(suf_absB[i] == bmax,
                              "A5 sublist suffix slice max")
                        n["sublist_slice"] += 1
    # A5.4 per-side BAND-FINAL sufficiency, direct brute on the small
    #     classes (d^2 <= 8, both signs of d, both sides): at every
    #     sublist group boundary with a4min > 0, for every candidate
    #     extreme (A_e, B_e) drawn from the sublist entries, if the
    #     criterion fires then no remaining entry beats f_e (checked
    #     against the exact suffix argmin/argmax of f, itself built by
    #     cross-mult running comparison).
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            if dx == 0 and dy == 0:
                continue
            d2 = dx * dx + dy * dy
            if d2 > 8 or d2 < 2:
                continue
            for sgn in (1, -1):
                sub, suf_absB = side_list(dx, dy, sgn)
                m = len(sub)
                # suffix argmin (sgn=+1) resp. argmax (sgn=-1) of f,
                # as (A, B) of the achieving entry; cross-mult compare
                suf_ext = [None] * (m + 1)
                for i in range(m - 1, -1, -1):
                    A, B = sub[i][3], sub[i][4]
                    cur = suf_ext[i + 1]
                    if cur is None:
                        suf_ext[i] = (A, B)
                    else:
                        if sgn > 0:
                            if A * cur[1] < cur[0] * B:
                                suf_ext[i] = (A, B)
                            else:
                                suf_ext[i] = cur
                        else:
                            if A * cur[1] > cur[0] * B:
                                suf_ext[i] = (A, B)
                            else:
                                suf_ext[i] = cur
                exts = [(e[3], e[4]) for e in sub]
                for i in range(m):
                    a4min = sub[i][0] - d2
                    if a4min <= 0:
                        continue
                    bmax = suf_absB[i]
                    for (A_e, B_e) in exts:
                        if sgn < 0:
                            fin = 4 * A_e * bmax <= -a4min * B_e
                        else:
                            fin = 4 * A_e * bmax <= a4min * B_e
                        if not fin:
                            continue
                        cur = suf_ext[i]
                        if sgn > 0:
                            beats = A_e * cur[1] > cur[0] * B_e
                        else:
                            beats = A_e * cur[1] < cur[0] * B_e
                        check(not beats,
                              "A5 per-side final sufficiency")
                        n["perside_final"] += 1
    # A5.5 closure cross-mult law: closed iff f(hi) <= f(lo) iff
    #     A_hi*B_lo >= A_lo*B_hi (B_hi > 0 > B_lo), Fraction grid.
    for hiA in range(-3, 4):
        for hiB in (1, 2, 3):
            for loA in range(-3, 4):
                for loB in (-3, -2, -1):
                    fhi = F(hiA, 2 * hiB)
                    flo = F(loA, 2 * loB)
                    check((fhi <= flo) == (hiA * loB >= loA * hiB),
                          "A5 closure cross-mult law")
                    n["closure_law"] += 1
    return n

# ---------------------------------------------------------------- parts B/C
def f_of(ext):
    """f value of an extreme (A, B, pt) as a Fraction."""
    return F(ext[0], 2 * ext[1])




def measure_position(fam, n_occ, seed, D):
    Dset = set(D)
    occ = occ_grid(D)
    dm2 = max(0, len(D) - 2)
    st = {"family": fam, "n_occ": n_occ, "seed": seed, "dsize": len(D),
          "pairs": 0, "rej_midrow": 0, "rej_blocker": 0, "avail_unit": 0,
          "unresolved": 0, "unres_empty": 0, "unres_nonempty": 0,
          "tests": 0, "brute_evals": 0, "certs_verified": 0,
          "false_reject": 0, "false_avail": 0,
          # walk R replication counters (published l2p semantics:
          # in-window closures only; band pairs at the window snapshot)
          "walk_closed": 0, "walk_closed_in_window": 0,
          "probes_close_sum": 0, "evals_close_sum": 0,
          "win_probes_sum": 0, "win_evals_sum": 0,
          "shell_found_hist": {}, "probe_hist": {},
          "closed_at_k": [0] * (len(K_GRID) + 1),
          "cost_at_k": [0] * (len(K_GRID) + 1),
          # GEN-THIGH law counters (pins from K2381)
          "lat_checked": 0, "lat_binder_in_D": 0, "lat_refl_in_D": 0,
          "lat_both_in_D": 0, "lat_both_in_D_empty": 0,
          "lat_hi_equal": 0, "lat_lo_equal": 0,
          # routing census
          "btests": 0,
          "route_both": 0, "route_hionly": 0, "route_loonly": 0,
          "route_none": 0,
          "route_both_empty": 0,
          "route_hionly_empty": 0, "route_hionly_band": 0,
          "route_loonly_empty": 0, "route_loonly_band": 0,
          "route_none_empty": 0, "route_none_band": 0,
          # diversion accounting (what the published K16 scan paid on
          # the pairs each route now handles)
          "div_probes_close_sum": 0, "div_evals_close_sum": 0,
          "div_cost_at_k16": 0,
          "one_cost_at_k16": 0, "none_cost_at_k16": 0,
          # routed walk (ONE route)
          "routed_probes_sum": 0, "routed_evals_sum": 0,
          "routed_bchecks_sum": 0,
          "routed_band_probes_sum": 0, "routed_band_evals_sum": 0,
          "routed_band_bchecks_sum": 0,
          "routed_closed_probes_sum": 0, "routed_closed_evals_sum": 0,
          "routed_closed_bchecks_sum": 0,
          "routed_closed": 0, "routed_band": 0,
          "routed_certified": 0, "routed_exhaust": 0,
          "routed_certified_in_window": 0,
          "routed_cert_shell_hist": {},
          "routed_close_shell_hist": {},
          # full walk (NONE route)
          "fw_probes_sum": 0, "fw_evals_sum": 0, "fw_bchecks_sum": 0,
          "fw_band_probes_sum": 0, "fw_band_evals_sum": 0,
          "fw_band_bchecks_sum": 0,
          "fw_closed_probes_sum": 0, "fw_closed_evals_sum": 0,
          "fw_closed_bchecks_sum": 0,
          "fw_closed": 0, "fw_band": 0,
          "fw_certified": 0, "fw_exhaust": 0,
          "fw_certified_in_window": 0,
          "fw_cert_shell_hist": {},
          # band statistics over ALL band pairs (f-based, pinned)
          "band_pairs": 0, "witness_verified": 0,
          "hi_none": 0, "lo_none": 0,
          "lam0_in_band": 0,
          "width_lt_half": 0, "width_lt_1": 0, "width_lt_2": 0,
          "width_lt_4": 0, "width_lt_8": 0, "width_ge_8": 0,
          "hi_in_disk": 0, "lo_in_disk": 0,
          # band candidate classes for the coordinator
          "cand_hio1_lam0": 0, "cand_hio1_nolam0": 0,
          "cand_loo1_lam0": 0, "cand_loo1_nolam0": 0,
          "cand_noo1_lam0": 0, "cand_noo1_nolam0": 0,
          "cand_hio1": 0, "cand_loo1": 0, "cand_noo1": 0,
          # K2387: per-route per-K scan accounting
          "div_closed_at_k": [0] * (len(K_GRID) + 1),
          "one_closed_at_k": [0] * (len(K_GRID) + 1),
          "none_closed_at_k": [0] * (len(K_GRID) + 1),
          "div_cost_at_k": [0] * (len(K_GRID) + 1),
          "one_cost_at_k": [0] * (len(K_GRID) + 1),
          "none_cost_at_k": [0] * (len(K_GRID) + 1),
          "one_unclosed_dm2_at_k": [0] * (len(K_GRID) + 1),
          "none_unclosed_dm2_at_k": [0] * (len(K_GRID) + 1),
          "nondiv_empty_unclosed_at_k": [0] * (len(K_GRID) + 1),
          # K2387: residue / ordering / oracle counters
          "nonempty_dm2_sum": 0,
          "n_g1_nonunit": 0, "n_g2": 0,
          "blocker_tests_g1": 0, "midrow_tests_g2": 0,
          "both_g1": 0, "both_g2": 0,
          "blocker_tests_both_g1": 0, "midrow_tests_both_g2": 0,
          "unres_g1": 0, "unres_g2": 0,
          "one_oracle": 0, "one_oracle3": 0,
          "none_oracle": 0, "none_oracle3": 0,
          # K2387: (dm2, walk-units) histograms per route
          "one_dm_walk_hist": {}, "none_dm_walk_hist": {},
          "both_dm_hist": {}}
    samples = []
    for q1, q2 in combinations(D, 2):
        st["pairs"] += 1
        verdict, cert, tests = prune1(Dset, q1, q2)
        st["tests"] += tests
        # K2387: level-1 ordering census (category x paid tests)
        _dx, _dy, _v, _d2, _g = pair_geom(q1, q2)
        if _d2 == 1:
            pass
        elif _g >= 2:
            st["n_g2"] += 1
            st["midrow_tests_g2"] += tests
        else:
            st["n_g1_nonunit"] += 1
            st["blocker_tests_g1"] += tests
        band = brute_band(q1, q2, D)
        st["brute_evals"] += band["evals"]
        dx, dy, v, d2, g = pair_geom(q1, q2)
        if verdict == REJ_MIDROW or verdict == REJ_BLOCKER:
            if verdict == REJ_MIDROW:
                st["rej_midrow"] += 1
            else:
                st["rej_blocker"] += 1
            check(verify_cert(Dset, q1, q2, cert), "C l1 cert verify")
            st["certs_verified"] += 1
            if band["nonempty"]:
                st["false_reject"] += 1
                check(False, "C l1 no false reject")
        elif verdict == AVAIL_UNIT:
            st["avail_unit"] += 1
            if not band["nonempty"]:
                st["false_avail"] += 1
                check(False, "C l1 no false available")
        else:
            st["unresolved"] += 1
            nonempty = band["nonempty"]
            check(band["killer"] is None, "C unresolved killer-free")
            if nonempty:
                st["unres_nonempty"] += 1
                st["nonempty_dm2_sum"] += dm2
            else:
                st["unres_empty"] += 1
            # ---- GEN-THIGH binder routing (2 btest units) ----
            info = lat_band(dx, dy)
            st["lat_checked"] += 1
            st["btests"] += 2
            st["unres_g2" if g >= 2 else "unres_g1"] += 1
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in:
                st["lat_binder_in_D"] += 1
            if refl_in:
                st["lat_refl_in_D"] += 1
            # GEN-THIGH equality laws (pins)
            t_hi = info["t_hi"]
            if band["hi"] is None:
                check(not bind_in, "C hi None -> binder not in D")
            else:
                f_hi = f_of(band["hi"])
                check(f_hi >= t_hi, "C T_hi(D) >= T_hi^lat")
                check((f_hi == t_hi) == bind_in,
                      "C T_hi equality iff binder in D")
                if f_hi == t_hi:
                    st["lat_hi_equal"] += 1
            if band["lo"] is None:
                check(not refl_in, "C lo None -> refl not in D")
            else:
                f_lo = f_of(band["lo"])
                check(f_lo <= -t_hi, "C T_lo(D) <= T_lo^lat")
                check((f_lo == -t_hi) == refl_in,
                      "C T_lo equality iff refl in D")
                if f_lo == -t_hi:
                    st["lat_lo_equal"] += 1
            # ---- walk R (replication of the published l2p scan,
            #      full-board, no early termination) ----
            wR = band_walk(occ, q1, q2, False)
            # K-budget accounting from wR (published formula; W and R
            # agree on closures - machine-checked wherever W runs)
            for ki, K in enumerate(K_GRID + [K_FULL]):
                if wR["closed"]:
                    if (wR["closed_in_window"]
                            and wR["probes_close"] <= K):
                        st["closed_at_k"][ki] += 1
                        st["cost_at_k"][ki] += (wR["probes_close"]
                                                + wR["evals_close"])
                    elif wR["closed_in_window"]:
                        st["cost_at_k"][ki] += (min(wR["probes_close"], K)
                                                + min(wR["evals_close"], K))
                    else:
                        st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                                + min(wR["win_evals"], K))
                else:
                    st["cost_at_k"][ki] += (min(wR["win_probes"], K)
                                            + min(wR["win_evals"], K))
            # published l2p replication counters
            if wR["closed"]:
                st["walk_closed"] += 1
                check(not nonempty, "C wR closed -> brute empty")
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", wR["cert"][0],
                                   wR["cert"][1])),
                      "C wR cert verify")
                if wR["closed_in_window"]:
                    st["walk_closed_in_window"] += 1
                    st["probes_close_sum"] += wR["probes_close"]
                    st["evals_close_sum"] += wR["evals_close"]
                    sh_key = str(wR["shell_found"])
                    st["shell_found_hist"][sh_key] = \
                        st["shell_found_hist"].get(sh_key, 0) + 1
                    pk = str(min(wR["probes_close"], 64))
                    st["probe_hist"][pk] = \
                        st["probe_hist"].get(pk, 0) + 1
            else:
                st["win_probes_sum"] += wR["win_probes"]
                st["win_evals_sum"] += wR["win_evals"]
            # per-route K16 scan-cost attribution (diversion accounting)
            k16 = 2
            if wR["closed"]:
                if (wR["closed_in_window"]
                        and wR["probes_close"] <= K_GRID[k16]):
                    ck = wR["probes_close"] + wR["evals_close"]
                elif wR["closed_in_window"]:
                    ck = (min(wR["probes_close"], K_GRID[k16])
                          + min(wR["evals_close"], K_GRID[k16]))
                else:
                    ck = (min(wR["win_probes"], K_GRID[k16])
                          + min(wR["win_evals"], K_GRID[k16]))
            else:
                ck = (min(wR["win_probes"], K_GRID[k16])
                      + min(wR["win_evals"], K_GRID[k16]))
            # ---- route dispatch ----
            if bind_in and refl_in:
                route = "both"
            elif bind_in:
                route = "hionly"
            elif refl_in:
                route = "loonly"
            else:
                route = "none"
            st["route_" + route] += 1
            # K2387: per-route per-K scan accounting (hybrid
            # soundness audit + route K-curves)
            for ki in range(len(K_GRID) + 1):
                Kk = K_GRID[ki] if ki < len(K_GRID) else K_FULL
                closedK = (wR["closed"] and wR["closed_in_window"]
                           and wR["probes_close"] <= Kk)
                if wR["closed"] and wR["closed_in_window"]:
                    if wR["probes_close"] <= Kk:
                        ckK = (wR["probes_close"]
                               + wR["evals_close"])
                    else:
                        ckK = (min(wR["probes_close"], Kk)
                               + min(wR["evals_close"], Kk))
                else:
                    ckK = (min(wR["win_probes"], Kk)
                           + min(wR["win_evals"], Kk))
                if route == "both":
                    st["div_cost_at_k"][ki] += ckK
                    if closedK:
                        st["div_closed_at_k"][ki] += 1
                elif route == "none":
                    st["none_cost_at_k"][ki] += ckK
                    if closedK:
                        st["none_closed_at_k"][ki] += 1
                    else:
                        st["none_unclosed_dm2_at_k"][ki] += dm2
                else:
                    st["one_cost_at_k"][ki] += ckK
                    if closedK:
                        st["one_closed_at_k"][ki] += 1
                    else:
                        st["one_unclosed_dm2_at_k"][ki] += dm2
                if route != "both" and not nonempty and not closedK:
                    st["nondiv_empty_unclosed_at_k"][ki] += 1
            if route == "both":
                st["route_both_empty"] += 1
                st["div_cost_at_k16"] += ck
                if wR["closed_in_window"]:
                    st["div_probes_close_sum"] += wR["probes_close"]
                    st["div_evals_close_sum"] += wR["evals_close"]
                # ---- O(1) BOTH-BINDER-EMPTY certificate ----
                check(not nonempty,
                      "C both-binder -> brute empty (BOTH-BINDER-EMPTY)")
                check(wR["closed"], "C both-route wR closed")
                check(t_hi <= 0, "C both-route t_hi <= 0 (LAT-NONPOS)")
                hb = next(p for p in hi_pts if p in Dset)
                lb = next(p for p in lo_pts if p in Dset)
                check(hb != q1 and hb != q2 and lb != q1 and lb != q2,
                      "C both-route binders off pair")
                Ah = A_of(q1, q2, hb)
                Bh = B_of(q1, v, hb)
                Al = A_of(q1, q2, lb)
                Bl = B_of(q1, v, lb)
                check(Bh == g and Bl == -g, "C both-route binder B=+-g")
                check(F(Ah, 2 * g) == t_hi,
                      "C both-route hi binder achieves t_hi")
                check(F(Al, 2 * Bl) == -t_hi,
                      "C both-route lo binder achieves -t_hi")
                st["lat_both_in_D"] += 1
                st["lat_both_in_D_empty"] += 1
                st["both_dm_hist"][(dm2, 0)] = \
                    st["both_dm_hist"].get((dm2, 0), 0) + 1
                if g >= 2:
                    st["both_g2"] += 1
                else:
                    st["both_g1"] += 1
            elif route in ("hionly", "loonly"):
                if route == "hionly":
                    st["one_cost_at_k16"] += ck
                else:
                    st["one_cost_at_k16"] += ck
                # ---- ONE route: O(1) known side + sublist walk ----
                if route == "hionly":
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                known_ext = (kA, kB, kp)
                check(kp != q1 and kp != q2, "C one-route binder off pair")
                if known == "hi":
                    check(kB == g, "C one-route hi binder B=g")
                    check(F(kA, 2 * kB) == t_hi,
                          "C one-route hi binder achieves t_hi")
                else:
                    check(kB == -g, "C one-route lo binder B=-g")
                    check(F(kA, 2 * kB) == -t_hi,
                          "C one-route lo binder achieves -t_hi")
                rw = routed_walk(occ, q1, q2, known, known_ext)
                st["routed_probes_sum"] += rw["probes"]
                st["routed_evals_sum"] += rw["evals"]
                st["routed_bchecks_sum"] += rw["bchecks"]
                check(rw["closed"] == wR["closed"],
                      "C routed/wR closure agreement")
                check(rw["closed"] == (not nonempty),
                      "C routed closure == brute empty")
                if rw["closed"]:
                    st["routed_closed"] += 1
                    st["routed_closed_probes_sum"] += rw["probes"]
                    st["routed_closed_evals_sum"] += rw["evals"]
                    st["routed_closed_bchecks_sum"] += rw["bchecks"]
                    st["route_" + route + "_empty"] += 1
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", rw["cert"][0],
                                       rw["cert"][1])),
                          "C routed closure cert verify")
                    check(rw["probes_close"] <= wR["probes_close"],
                          "C routed closure probes <= wR")
                    csh = rw["shell_found"]
                    key = str(csh)
                    st["routed_close_shell_hist"][key] = \
                        st["routed_close_shell_hist"].get(key, 0) + 1
                else:
                    st["routed_band"] += 1
                    st["routed_band_probes_sum"] += rw["probes"]
                    st["routed_band_evals_sum"] += rw["evals"]
                    st["routed_band_bchecks_sum"] += rw["bchecks"]
                    st["route_" + route + "_band"] += 1
                    # endpoint agreement with brute
                    if known == "hi":
                        kext_f = f_of(known_ext)
                        check(band["hi"] is not None,
                              "C one-route hi known -> brute hi")
                        check(kext_f == f_of(band["hi"]),
                              "C one-route known hi == brute hi")
                        uext = rw["ext"]
                        u_side = "lo"
                    else:
                        kext_f = f_of(known_ext)
                        check(band["lo"] is not None,
                              "C one-route lo known -> brute lo")
                        check(kext_f == f_of(band["lo"]),
                              "C one-route known lo == brute lo")
                        uext = rw["ext"]
                        u_side = "hi"
                    if (uext is None) != (band[u_side] is None):
                        check(False,
                              "C one-route unknown %s None agreement"
                              % u_side)
                    elif uext is not None:
                        check(f_of(uext) == f_of(band[u_side]),
                              "C one-route unknown %s == brute" % u_side)
                        check(f_of(uext) == f_of(wR[u_side]),
                              "C one-route unknown %s == wR" % u_side)
                        pt = uext[2]
                        check(pt in Dset and pt != q1 and pt != q2,
                              "C one-route achiever in D")
                        check(A_of(q1, q2, pt) == uext[0]
                              and B_of(q1, v, pt) == uext[1],
                              "C one-route achiever A/B consistent")
                        check(uext[1] * (1 if u_side == "hi" else -1) > 0,
                              "C one-route achiever B side")
                    # witness lambda* (O(|D|) verification layer)
                    if uext is None:
                        if known == "hi":
                            lam = kext_f - 1
                            width = None
                        else:
                            lam = kext_f + 1
                            width = None
                    else:
                        lam = (kext_f + f_of(uext)) / 2
                        width = abs(kext_f - f_of(uext))
                    ok = True
                    for p in D:
                        if p == q1 or p == q2:
                            continue
                        Ap = A_of(q1, q2, p)
                        Bp = B_of(q1, v, p)
                        if Ap - 2 * lam * Bp <= 0:
                            ok = False
                            break
                    check(ok, "C one-route witness lambda* positivity")
                    st["witness_verified"] += 1
                    if rw["certified"]:
                        st["routed_certified"] += 1
                        if rw["certified_in_window"]:
                            st["routed_certified_in_window"] += 1
                        csh = shell_of(rw["certified_r4"], d2,
                                       ceil_sqrt(d2))
                        key = str(csh)
                        st["routed_cert_shell_hist"][key] = \
                            st["routed_cert_shell_hist"].get(key, 0) + 1
                    else:
                        st["routed_exhaust"] += 1
                    # band statistics (f-based, over all band pairs)
                    st["band_pairs"] += 1
                    hi_f = kext_f if known == "hi" else (
                        f_of(uext) if uext is not None else None)
                    lo_f = f_of(uext) if (known == "hi"
                                          and uext is not None) else (
                        kext_f if known == "lo" else None)
                    if known == "lo" and uext is not None:
                        hi_f = f_of(uext)
                    _band_stats(st, band, hi_f, lo_f, width)
                    # candidate class
                    lam0 = (hi_f is not None and lo_f is not None
                            and lo_f < 0 < hi_f)
                    if route == "hionly":
                        st["cand_hio1"] += 1
                        if lam0:
                            st["cand_hio1_lam0"] += 1
                        else:
                            st["cand_hio1_nolam0"] += 1
                    else:
                        st["cand_loo1"] += 1
                        if lam0:
                            st["cand_loo1_lam0"] += 1
                        else:
                            st["cand_loo1_nolam0"] += 1
                    if len(samples) < 2:
                        samples.append({
                            "family": fam, "n_occ": n_occ, "seed": seed,
                            "route": route, "q1": list(q1),
                            "q2": list(q2), "d2": d2, "g": g,
                            "T_hi": [hi_f.numerator, hi_f.denominator]
                            if hi_f is not None else None,
                            "T_lo": [lo_f.numerator, lo_f.denominator]
                            if lo_f is not None else None,
                            "lam_star": [lam.numerator, lam.denominator],
                            "width": [width.numerator, width.denominator]
                            if width is not None else None,
                            "probes": rw["probes"],
                            "evals": rw["evals"],
                            "bchecks": rw["bchecks"],
                            "certified": rw["certified"],
                            "win_probes": wR["win_probes"]})
                # K2387: budget/guard histogram + strategy oracle
                rwu = rw["probes"] + rw["evals"] + rw["bchecks"]
                _hk = (dm2, rwu)
                st["one_dm_walk_hist"][_hk] = \
                    st["one_dm_walk_hist"].get(_hk, 0) + 1
                _cl16 = (wR["closed"] and wR["closed_in_window"]
                         and wR["probes_close"] <= K_GRID[2])
                st["one_oracle"] += min(dm2, rwu)
                st["one_oracle3"] += min(dm2, rwu,
                                         ck + (0 if _cl16 else dm2))
            else:
                st["none_cost_at_k16"] += ck
                # ---- NONE route: K2381 full two-sided walk ----
                wW = band_walk(occ, q1, q2, True)
                st["fw_probes_sum"] += wW["probes"]
                st["fw_evals_sum"] += wW["evals"]
                st["fw_bchecks_sum"] += wW["bchecks"]
                check(wW["closed"] == wR["closed"],
                      "C wW/wR closure agreement")
                if wW["closed"]:
                    st["fw_closed"] += 1
                    st["fw_closed_probes_sum"] += wW["probes"]
                    st["fw_closed_evals_sum"] += wW["evals"]
                    st["fw_closed_bchecks_sum"] += wW["bchecks"]
                    st["route_none_empty"] += 1
                    check(not nonempty, "C none-route closed -> empty")
                    check(wW["probes_close"] == wR["probes_close"],
                          "C none-route wW/wR probes_close agreement")
                    check(wW["cert"] == wR["cert"],
                          "C none-route wW/wR cert agreement")
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", wW["cert"][0],
                                       wW["cert"][1])),
                          "C none-route walk cert verify")
                else:
                    st["fw_band"] += 1
                    st["fw_band_probes_sum"] += wW["probes"]
                    st["fw_band_evals_sum"] += wW["evals"]
                    st["fw_band_bchecks_sum"] += wW["bchecks"]
                    st["route_none_band"] += 1
                    check(nonempty, "C none-route unclosed -> nonempty")
                    for side in ("hi", "lo"):
                        if (wW[side] is None) != (wR[side] is None):
                            check(False,
                                  "C none-route wW/wR %s None" % side)
                        elif (wW[side] is None) != (band[side] is None):
                            check(False,
                                  "C none-route wW/brute %s None" % side)
                        elif wW[side] is not None:
                            check(f_of(wW[side]) == f_of(wR[side]),
                                  "C none-route wW/wR %s equal" % side)
                            check(f_of(wW[side]) == f_of(band[side]),
                                  "C none-route wW/brute %s equal" % side)
                    hi_f = f_of(wW["hi"]) if wW["hi"] is not None else None
                    lo_f = f_of(wW["lo"]) if wW["lo"] is not None else None
                    if hi_f is not None and lo_f is not None:
                        lam = (hi_f + lo_f) / 2
                        width = hi_f - lo_f
                    elif hi_f is not None:
                        lam = hi_f - 1
                        width = None
                    elif lo_f is not None:
                        lam = lo_f + 1
                        width = None
                    else:
                        lam = F(0)
                        width = None
                    ok = True
                    for p in D:
                        if p == q1 or p == q2:
                            continue
                        Ap = A_of(q1, q2, p)
                        Bp = B_of(q1, v, p)
                        if Ap - 2 * lam * Bp <= 0:
                            ok = False
                            break
                    check(ok, "C none-route witness lambda* positivity")
                    st["witness_verified"] += 1
                    st["band_pairs"] += 1
                    _band_stats(st, band, hi_f, lo_f, width)
                    if wW["certified"]:
                        st["fw_certified"] += 1
                        if wW["certified_in_window"]:
                            st["fw_certified_in_window"] += 1
                        csh = shell_of(wW["certified_r4"], d2,
                                       ceil_sqrt(d2))
                        key = str(csh)
                        st["fw_cert_shell_hist"][key] = \
                            st["fw_cert_shell_hist"].get(key, 0) + 1
                    else:
                        st["fw_exhaust"] += 1
                    lam0 = (hi_f is not None and lo_f is not None
                            and lo_f < 0 < hi_f)
                    st["cand_noo1"] += 1
                    if lam0:
                        st["cand_noo1_lam0"] += 1
                    else:
                        st["cand_noo1_nolam0"] += 1
                    if len(samples) < 2:
                        samples.append({
                            "family": fam, "n_occ": n_occ, "seed": seed,
                            "route": route, "q1": list(q1),
                            "q2": list(q2), "d2": d2, "g": g,
                            "T_hi": [hi_f.numerator, hi_f.denominator]
                            if hi_f is not None else None,
                            "T_lo": [lo_f.numerator, lo_f.denominator]
                            if lo_f is not None else None,
                            "lam_star": [lam.numerator, lam.denominator],
                            "width": [width.numerator, width.denominator]
                            if width is not None else None,
                            "probes": wW["probes"],
                            "evals": wW["evals"],
                            "bchecks": wW["bchecks"],
                            "certified": wW["certified"],
                            "win_probes": wR["win_probes"]})
                # K2387: budget/guard histogram + strategy oracle
                wWu = wW["probes"] + wW["evals"] + wW["bchecks"]
                _hk = (dm2, wWu)
                st["none_dm_walk_hist"][_hk] = \
                    st["none_dm_walk_hist"].get(_hk, 0) + 1
                _cl16 = (wR["closed"] and wR["closed_in_window"]
                         and wR["probes_close"] <= K_GRID[2])
                st["none_oracle"] += min(dm2, wWu)
                st["none_oracle3"] += min(dm2, wWu,
                                          ck + (0 if _cl16 else dm2))
    st["naive_evals"] = st["pairs"] * dm2
    st["pipeline1_evals"] = st["tests"] + st["unresolved"] * dm2
    return st, samples


def _band_stats(st, band, hi_f, lo_f, width):
    """f-based band statistics over all band pairs (pins: K2381)."""
    if band["hi"] is None:
        st["hi_none"] += 1
    if band["lo"] is None:
        st["lo_none"] += 1
    # in-disk flags from the BRUTE achievers (ground truth; K2381
    # used the walk achievers - tie cases may pick different points
    # with equal f, so these two counters are NOT pinned)
    if band["hi"] is not None and band["hi"][0] <= 0:
        st["hi_in_disk"] += 1
    if band["lo"] is not None and band["lo"][0] <= 0:
        st["lo_in_disk"] += 1
    if hi_f is not None and lo_f is not None:
        if lo_f < 0 < hi_f:
            st["lam0_in_band"] += 1
        if width < F(1, 2):
            st["width_lt_half"] += 1
        elif width < 1:
            st["width_lt_1"] += 1
        elif width < 2:
            st["width_lt_2"] += 1
        elif width < 4:
            st["width_lt_4"] += 1
        elif width < 8:
            st["width_lt_8"] += 1
        else:
            st["width_ge_8"] += 1


AGG_KEYS = ["pairs", "rej_midrow", "rej_blocker", "avail_unit",
            "unresolved", "unres_empty", "unres_nonempty", "tests",
            "brute_evals", "naive_evals", "pipeline1_evals",
            "certs_verified", "false_reject", "false_avail",
            "walk_closed", "walk_closed_in_window",
            "probes_close_sum", "evals_close_sum",
            "win_probes_sum", "win_evals_sum",
            "lat_checked", "lat_binder_in_D", "lat_refl_in_D",
            "lat_both_in_D", "lat_both_in_D_empty",
            "lat_hi_equal", "lat_lo_equal",
            "btests",
            "route_both", "route_hionly", "route_loonly", "route_none",
            "route_both_empty", "route_hionly_empty", "route_hionly_band",
            "route_loonly_empty", "route_loonly_band",
            "route_none_empty", "route_none_band",
            "div_probes_close_sum", "div_evals_close_sum",
            "div_cost_at_k16", "one_cost_at_k16", "none_cost_at_k16",
            "routed_probes_sum", "routed_evals_sum", "routed_bchecks_sum",
            "routed_band_probes_sum", "routed_band_evals_sum",
            "routed_band_bchecks_sum",
            "routed_closed_probes_sum", "routed_closed_evals_sum",
            "routed_closed_bchecks_sum",
            "routed_closed", "routed_band",
            "routed_certified", "routed_exhaust",
            "routed_certified_in_window",
            "fw_probes_sum", "fw_evals_sum", "fw_bchecks_sum",
            "fw_band_probes_sum", "fw_band_evals_sum",
            "fw_band_bchecks_sum",
            "fw_closed_probes_sum", "fw_closed_evals_sum",
            "fw_closed_bchecks_sum",
            "fw_closed", "fw_band",
            "fw_certified", "fw_exhaust", "fw_certified_in_window",
            "band_pairs", "witness_verified",
            "hi_none", "lo_none", "lam0_in_band",
            "width_lt_half", "width_lt_1", "width_lt_2",
            "width_lt_4", "width_lt_8", "width_ge_8",
            "hi_in_disk", "lo_in_disk",
            "cand_hio1_lam0", "cand_hio1_nolam0",
            "cand_loo1_lam0", "cand_loo1_nolam0",
            "cand_noo1_lam0", "cand_noo1_nolam0",
            "cand_hio1", "cand_loo1", "cand_noo1",
            "nonempty_dm2_sum",
            "n_g1_nonunit", "n_g2",
            "blocker_tests_g1", "midrow_tests_g2",
            "both_g1", "both_g2",
            "blocker_tests_both_g1", "midrow_tests_both_g2",
            "unres_g1", "unres_g2",
            "one_oracle", "one_oracle3",
            "none_oracle", "none_oracle3"]

HIST_KEYS = ["shell_found_hist", "probe_hist", "routed_cert_shell_hist",
             "routed_close_shell_hist", "fw_cert_shell_hist"]

PIN_WIDTH = {"width_lt_half": 2612, "width_lt_1": 5272,
             "width_lt_2": 2283, "width_lt_4": 289,
             "width_lt_8": 61, "width_ge_8": 30}


def aggregate(rows):
    agg = {"positions": len(rows)}
    dsizes = set(r["dsize"] for r in rows)
    agg["dsizes"] = sorted(dsizes)
    for key in AGG_KEYS:
        agg[key] = sum(r[key] for r in rows)
    for key in HIST_KEYS:
        h = {}
        for r in rows:
            for k, v in r[key].items():
                h[k] = h.get(k, 0) + v
        agg[key] = h
    agg["closed_at_k"] = [sum(r["closed_at_k"][i] for r in rows)
                         for i in range(len(K_GRID) + 1)]
    agg["cost_at_k"] = [sum(r["cost_at_k"][i] for r in rows)
                        for i in range(len(K_GRID) + 1)]
    # K2387: per-route per-K lists
    for key in ("div_closed_at_k", "one_closed_at_k",
                "none_closed_at_k", "div_cost_at_k",
                "one_cost_at_k", "none_cost_at_k",
                "one_unclosed_dm2_at_k", "none_unclosed_dm2_at_k",
                "nondiv_empty_unclosed_at_k"):
        agg[key] = [sum(r[key][i] for r in rows)
                    for i in range(len(K_GRID) + 1)]
    # K2387: (dm2, units) histograms as sorted [d, u, count] lists
    for key in ("one_dm_walk_hist", "none_dm_walk_hist",
                "both_dm_hist"):
        h = {}
        for r in rows:
            for k, v in r[key].items():
                h[k] = h.get(k, 0) + v
        agg[key] = [[k[0], k[1], v] for k, v in sorted(h.items())]
    return agg


def part_bc():
    positions = []
    samples = []
    for n_occ in FILLS:
        for seed in range(1, 21):
            D = uniform_position(BOARD, n_occ, seed)
            st, smp = measure_position("uniform", n_occ, seed, D)
            positions.append(st)
            samples.extend(smp)
        print("part B/C fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER), ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            st, smp = measure_position(name, n_occ, 0, D)
            positions.append(st)
            samples.extend(smp)
        print("part B/C family %s done" % name, flush=True)
    ov = aggregate(positions)
    # ---- pins (part B: published level-1/brute baseline) ----
    for key, val in PIN_OVERALL.items():
        check(ov[key] == val, "B pin overall %s" % key)
    by_fill = {}
    for r in positions:
        if r["family"] == "uniform":
            by_fill.setdefault(str(r["n_occ"]), []).append(r)
    for f, val in PIN_UNRES_EMPTY_BY_FILL.items():
        got = sum(r["unres_empty"] for r in by_fill[f])
        check(got == val, "B pin unres_empty fill %s" % f)
    by_fam = {}
    for r in positions:
        if r["family"] != "uniform":
            by_fam.setdefault(r["family"], []).append(r)
    for fam, val in PIN_UNRES_EMPTY_BY_FAMILY.items():
        got = sum(r["unres_empty"] for r in by_fam[fam])
        check(got == val, "B pin unres_empty family %s" % fam)
    check(ov["pipeline1_evals"] == PIN_PIPELINE1, "B pin pipeline1")
    # ---- pins (part C: published l2p walk replication) ----
    check(ov["walk_closed"] == PIN_OVERALL["unres_empty"],
          "C pin walk closed == unres_empty")
    check(ov["walk_closed_in_window"] == PIN_OVERALL["unres_empty"],
          "C pin all closures within window")
    check(ov["probes_close_sum"] == PIN_L2P_PROBES_CLOSED,
          "C pin l2p probes_closed")
    check(ov["evals_close_sum"] == PIN_L2P_EVALS_CLOSED,
          "C pin l2p evals_closed")
    check(ov["win_probes_sum"] == PIN_L2P_PROBES_FULL,
          "C pin l2p probes_full (window)")
    check(ov["win_evals_sum"] == PIN_L2P_EVALS_FULL,
          "C pin l2p evals_full (window)")
    check(ov["shell_found_hist"] == PIN_SHELL_HIST,
          "C pin shell_found_hist")
    check(ov["probe_hist"] == PIN_PROBE_HIST, "C pin probe_hist")
    check(ov["closed_at_k"] == PIN_CLOSED_AT_K, "C pin closed_at_k")
    check(ov["cost_at_k"] == PIN_COST_AT_K, "C pin cost_at_k")
    # ---- pins (part C: K2381 GEN-THIGH binder statistics) ----
    for key, val in PIN_K2381_LAT.items():
        check(ov[key] == val, "C pin K2381 %s" % key)
    for key, val in PIN_ROUTE.items():
        check(ov["route_" + key] == val, "C pin route %s" % key)
    for key, val in PIN_ROUTE_EMPTY.items():
        check(ov["route_" + key + "_empty"] == val,
              "C pin route %s empty" % key)
    for key, val in PIN_ROUTE_BAND.items():
        check(ov["route_" + key + "_band"] == val,
              "C pin route %s band" % key)
    check(ov["band_pairs"] == PIN_BAND_PAIRS, "C pin band pairs")
    check(ov["witness_verified"] == PIN_BAND_PAIRS,
          "C pin witness verified")
    check(ov["hi_none"] == 770, "C pin hi_none")
    check(ov["lo_none"] == 892, "C pin lo_none")
    check(ov["lam0_in_band"] == PIN_LAM0_IN_BAND, "C pin lam0 in band")
    for key, val in PIN_WIDTH.items():
        check(ov[key] == val, "C pin %s" % key)
    # route split consistency
    check(ov["route_both"] + ov["route_hionly"] + ov["route_loonly"]
          + ov["route_none"] == ov["unresolved"],
          "C route census sums to unresolved")
    check(ov["routed_closed"] + ov["routed_band"]
          == ov["route_hionly"] + ov["route_loonly"],
          "C one-route walk covers its pairs")
    check(ov["fw_closed"] + ov["fw_band"] == ov["route_none"],
          "C none-route walk covers its pairs")
    check(ov["routed_band"] + ov["fw_band"] == ov["band_pairs"],
          "C band pairs all routed")
    return {"positions": positions, "overall": ov, "samples": samples}


# ---------------------------------------------------------------- part D
def part_d(bc):
    ov = bc["overall"]
    positions = bc["positions"]
    d = {}
    tot_naive = 0
    tot_pipe1 = 0
    tot_p2p = [0] * (len(K_GRID) + 1)
    tot_guarded16 = 0
    tot_btests = 0
    tot_routed = 0
    tot_fw = 0
    tot_hybrid2p = 0
    tot_routed_guarded16 = 0
    tot_best = 0
    for r in positions:
        dm2 = max(0, r["dsize"] - 2)
        tot_naive += r["naive_evals"]
        tot_pipe1 += r["pipeline1_evals"]
        for ki in range(len(K_GRID) + 1):
            unclosed_k = r["unresolved"] - r["closed_at_k"][ki]
            tot_p2p[ki] += (r["tests"] + r["cost_at_k"][ki]
                            + unclosed_k * dm2)
        if dm2 <= 16:
            tot_guarded16 += r["pipeline1_evals"]
        else:
            tot_guarded16 += (r["tests"] + r["cost_at_k"][2]
                              + (r["unresolved"]
                                 - r["closed_at_k"][2]) * dm2)
        # ---- new binder-routed pipeline: level-1 tests + 2 btest per
        #      unresolved pair + routed walks (ONE) + full walks (NONE);
        #      BOTH pairs pay btest only (O(1) certificate) ----
        tot_btests += r["btests"]
        routed_cost = (r["routed_probes_sum"] + r["routed_evals_sum"]
                       + r["routed_bchecks_sum"])
        fw_cost = (r["fw_probes_sum"] + r["fw_evals_sum"]
                   + r["fw_bchecks_sum"])
        tot_routed += routed_cost
        tot_fw += fw_cost
        rp = r["tests"] + r["btests"] + routed_cost + fw_cost
        # binder-diverted pipeline2p hybrid: the published K16 scan
        # minus the diverted BOTH pairs' scan cost, plus btest on all
        # unresolved pairs, plus the residue brute
        tot_hybrid2p += (r["tests"] + r["btests"]
                         + (r["cost_at_k"][2] - r["div_cost_at_k16"])
                         + r["unres_nonempty"] * dm2)
        tot_best += min(r["pipeline1_evals"], rp)
        if dm2 <= 16:
            tot_routed_guarded16 += r["pipeline1_evals"]
        else:
            tot_routed_guarded16 += rp
    d["naive"] = tot_naive
    d["pipeline1"] = tot_pipe1
    d["pipeline2p_at_k"] = tot_p2p
    d["pipeline2p_K16"] = tot_p2p[2]
    d["pipeline2p_guarded_K16"] = tot_guarded16
    # published K2381 band-walk pipeline (NOT re-derived here: the
    # ONE-route pairs are not re-walked full; pinned to the published
    # bandwalk-log.json value)
    d["bandwalk_pipeline_published"] = PIN_BANDWALK_PIPELINE
    # new pipeline
    d["btests"] = tot_btests
    d["routed_walk_cost"] = tot_routed
    d["fw_walk_cost"] = tot_fw
    d["routed_pipeline"] = ov["tests"] + tot_btests + tot_routed + tot_fw
    d["routed_pipeline_guarded16"] = tot_routed_guarded16
    d["routed_pipeline_best"] = tot_best
    d["hybrid2p_diverted_K16"] = tot_hybrid2p
    # diversion accounting
    d["diverted_pairs"] = ov["route_both"]
    d["diverted_k16_scan_cost"] = ov["div_cost_at_k16"]
    d["diverted_close_probes"] = ov["div_probes_close_sum"]
    d["diverted_close_evals"] = ov["div_evals_close_sum"]
    d["one_route_k16_scan_cost"] = ov["one_cost_at_k16"]
    d["none_route_k16_scan_cost"] = ov["none_cost_at_k16"]
    # pins
    check(tot_naive == PIN_NAIVE, "D pin naive")
    check(tot_pipe1 == PIN_PIPELINE1, "D pin pipeline1")
    check(tot_p2p[2] == PIN_PIPELINE2P_K16, "D pin pipeline2p K16")
    check(tot_guarded16 == PIN_PIPELINE2P_GUARDED_K16,
          "D pin pipeline2p guarded K16")
    check(tot_btests == 2 * ov["unresolved"], "D btest == 2*unresolved")
    # residue accounting (band pairs only: the 12,209 non-empty pairs)
    routed_band_cost = (ov["routed_band_probes_sum"]
                        + ov["routed_band_evals_sum"]
                        + ov["routed_band_bchecks_sum"])
    d["residue_routed_band_cost"] = routed_band_cost
    d["residue_fw_band_cost"] = (ov["fw_band_probes_sum"]
                                 + ov["fw_band_evals_sum"]
                                 + ov["fw_band_bchecks_sum"])
    new_residue = routed_band_cost + d["residue_fw_band_cost"]
    d["residue_new_walk_cost"] = new_residue
    d["residue_walk_cost_published"] = PIN_RESIDUE_WALK
    d["residue_brute_cost_published"] = PIN_RESIDUE_BRUTE
    if ov["band_pairs"]:
        d["mean_new_residue_per_pair"] = [new_residue,
                                          ov["band_pairs"]]
        d["mean_routed_band_per_pair"] = [routed_band_cost,
                                          ov["routed_band"]]
        d["mean_fw_band_per_pair"] = [d["residue_fw_band_cost"],
                                      ov["fw_band"]]
    # routed closing-pair accounting (ONE-route empties)
    d["one_route_closed"] = ov["routed_closed"]
    d["routed_closed_cost"] = (ov["routed_closed_probes_sum"]
                               + ov["routed_closed_evals_sum"]
                               + ov["routed_closed_bchecks_sum"])
    d["fw_closed_cost"] = (ov["fw_closed_probes_sum"]
                           + ov["fw_closed_evals_sum"]
                           + ov["fw_closed_bchecks_sum"])
    return d


# ---------------------------------------------------------------- E
def part_e(bc, pd):
    """K2387: hybrid soundness audit, front curves, adaptive sweeps.

    All configurations here are SOUND (complete: every one of the
    126,518 unresolved pairs ends resolved - O(1) certificate, walk
    closure, walk endpoints, or brute ground truth).
    """
    ov = bc["overall"]
    e = {}
    nk = len(K_GRID) + 1
    tests = ov["tests"]
    btests = ov["btests"]
    unres = ov["unresolved"]
    routed_total = (ov["routed_probes_sum"] + ov["routed_evals_sum"]
                    + ov["routed_bchecks_sum"])
    fw_total = (ov["fw_probes_sum"] + ov["fw_evals_sum"]
                + ov["fw_bchecks_sum"])

    # ---- E1: soundness audit of the K2384 hybrid residue formula ----
    for ki in range(nk):
        tot = (ov["div_closed_at_k"][ki] + ov["one_closed_at_k"][ki]
               + ov["none_closed_at_k"][ki])
        check(tot == ov["closed_at_k"][ki],
              "E closed_at_k route decomposition k%d" % ki)
        nondiv_empty = ov["unres_empty"] - ov["route_both"]
        unc = (nondiv_empty - ov["one_closed_at_k"][ki]
               - ov["none_closed_at_k"][ki])
        check(unc == ov["nondiv_empty_unclosed_at_k"][ki],
              "E nondiv empty unclosed identity k%d" % ki)
    check(ov["one_closed_at_k"][nk - 1] == ov["routed_closed"],
          "E one closed at full == routed_closed")
    check(ov["none_closed_at_k"][nk - 1] == ov["fw_closed"],
          "E none closed at full == fw_closed")
    check(ov["div_closed_at_k"][nk - 1] == ov["route_both"],
          "E div closed at full == route_both")
    check(ov["nondiv_empty_unclosed_at_k"][nk - 1] == 0,
          "E nondiv empty unclosed at full == 0")
    check(ov["nondiv_empty_unclosed_at_k"][2]
          == PIN_NONDIV_EMPTY_UNCLOSED_K16,
          "E pin nondiv empty unclosed K16")
    check(ov["one_unclosed_dm2_at_k"][2] == PIN_ONE_UNCLOSED_DM2_K16,
          "E pin one unclosed dm2 K16")
    check(ov["none_unclosed_dm2_at_k"][2] == PIN_NONE_UNCLOSED_DM2_K16,
          "E pin none unclosed dm2 K16")
    check(ov["one_unclosed_dm2_at_k"][nk - 1]
          == PIN_ONE_UNCLOSED_DM2_FULL,
          "E pin one unclosed dm2 full")
    check(ov["none_unclosed_dm2_at_k"][nk - 1]
          == PIN_NONE_UNCLOSED_DM2_FULL,
          "E pin none unclosed dm2 full")
    check(ov["one_cost_at_k"][2] == ov["one_cost_at_k16"],
          "E one cost K16 == published attribution")
    check(ov["none_cost_at_k"][2] == ov["none_cost_at_k16"],
          "E none cost K16 == published attribution")
    check(ov["div_cost_at_k"][2] == ov["div_cost_at_k16"],
          "E div cost K16 == published attribution")
    check(ov["nonempty_dm2_sum"] == PIN_RESIDUE_BRUTE,
          "E pin nonempty dm2 sum == published residue brute")
    # band pairs are never closed at any K (they have no closure)
    for ki in range(nk):
        check(ov["one_closed_at_k"][ki]
              <= ov["route_hionly_empty"] + ov["route_loonly_empty"],
              "E one closed subset of one empty k%d" % ki)
        check(ov["none_closed_at_k"][ki] <= ov["route_none_empty"],
              "E none closed subset of none empty k%d" % ki)
    e["nondiv_empty_unclosed_at_k"] = ov["nondiv_empty_unclosed_at_k"]
    e["div_closed_at_k"] = ov["div_closed_at_k"]
    e["one_closed_at_k"] = ov["one_closed_at_k"]
    e["none_closed_at_k"] = ov["none_closed_at_k"]

    # ---- E2: hybrid curves (published formula vs sound) ----
    hyb_pub = []
    hyb_snd = []
    for ki in range(nk):
        scan_nondiv = ov["cost_at_k"][ki] - ov["div_cost_at_k"][ki]
        hyb_pub.append(tests + btests + scan_nondiv
                       + ov["nonempty_dm2_sum"])
        hyb_snd.append(tests + btests + scan_nondiv
                       + ov["one_unclosed_dm2_at_k"][ki]
                       + ov["none_unclosed_dm2_at_k"][ki])
    check(hyb_pub[2] == PIN_HYBRID_PUBLISHED,
          "E pin hybrid published formula K16")
    check(hyb_pub[2] == pd["hybrid2p_diverted_K16"],
          "E hybrid formula matches part D")
    missing16 = hyb_snd[2] - hyb_pub[2]
    check(missing16 == (ov["one_unclosed_dm2_at_k"][2]
                        + ov["none_unclosed_dm2_at_k"][2]
                        - ov["nonempty_dm2_sum"]),
          "E missing16 identity")
    e["hybrid_published_formula"] = hyb_pub
    e["hybrid_sound"] = hyb_snd
    e["hybrid_missing"] = [hyb_snd[i] - hyb_pub[i] for i in range(nk)]
    e["hybrid_sound_beats_guarded16"] = [
        hyb_snd[i] < PIN_PIPELINE2P_GUARDED_K16 for i in range(nk)]
    e["correction"] = {
        "published_hybrid_K16": PIN_HYBRID_PUBLISHED,
        "sound_hybrid_K16": hyb_snd[2],
        "missing_units": missing16,
        "nondiv_empty_unclosed_K16":
            ov["nondiv_empty_unclosed_at_k"][2],
        "guarded_K16": PIN_PIPELINE2P_GUARDED_K16,
        "sound_hybrid_beats_guarded16":
            hyb_snd[2] < PIN_PIPELINE2P_GUARDED_K16}

    # ---- E3: front curve (ONE direct sublist walk + NONE scan) ----
    front = []
    for ki in range(nk):
        front.append(tests + btests + routed_total
                     + ov["none_cost_at_k"][ki]
                     + ov["none_unclosed_dm2_at_k"][ki])
    check(routed_total + fw_total == pd["routed_walk_cost"]
          + pd["fw_walk_cost"], "E walk totals match part D")
    check(ov["routed_closed"] + ov["routed_band"]
          == ov["route_hionly"] + ov["route_loonly"],
          "E ONE route fully resolved by the sublist walk")
    e["front"] = front
    e["front_beats_guarded16"] = [front[i]
                                  < PIN_PIPELINE2P_GUARDED_K16
                                  for i in range(nk)]
    e["routed_total"] = routed_total
    e["fw_total"] = fw_total

    # ---- E4: adaptive (guarded G, budget B) sweeps per route ----
    one_hist = ov["one_dm_walk_hist"]
    none_hist = ov["none_dm_walk_hist"]
    both_hist = ov["both_dm_hist"]
    check(sum(c for _, _, c in one_hist)
          == ov["route_hionly"] + ov["route_loonly"],
          "E one hist count")
    check(sum(c for _, _, c in none_hist) == ov["route_none"],
          "E none hist count")
    check(sum(c for _, _, c in both_hist) == ov["route_both"],
          "E both hist count")
    check(sum(d * c for d, _, c in one_hist)
          + sum(d * c for d, _, c in none_hist)
          + sum(d * c for d, _, c in both_hist)
          == pd["pipeline1"] - tests,
          "E brute dm2 total == pipeline1 residue")
    check(sum(u * c for _, u, c in one_hist) == routed_total,
          "E one hist units == routed total")
    check(sum(u * c for _, u, c in none_hist) == fw_total,
          "E none hist units == fw total")

    def sweep(hist):
        """guarded G (brute if dm2<=G) x budget B (abandon walk)"""
        out = {}
        for G in G_GRID:
            brute_part = 0
            rest = []
            for d, u, c in hist:
                if d <= G:
                    brute_part += d * c
                else:
                    rest.append((d, u, c))
            row = []
            for B in B_GRID:
                tot = 0
                for d, u, c in rest:
                    if u > B:
                        tot += (B + d) * c
                    else:
                        tot += u * c
                row.append(tot)
            out[str(G)] = {"brute": brute_part, "walk": row}
        return out

    sw_one = sweep(one_hist)
    sw_none = sweep(none_hist)
    # consistency: G=0 (no guard), B=inf -> full walk; G=inf -> brute
    check(sw_one["0"]["walk"][-1] == routed_total,
          "E sweep one full walk")
    check(sw_none["0"]["walk"][-1] == fw_total,
          "E sweep none full walk")
    one_brute = sum(d * c for d, _, c in one_hist)
    none_brute = sum(d * c for d, _, c in none_hist)
    check(sw_one[str(G_GRID[-1])]["brute"] == one_brute,
          "E sweep one brute")
    check(sw_none[str(G_GRID[-1])]["brute"] == none_brute,
          "E sweep none brute")
    check(all(v == 0 for v in sw_one[str(G_GRID[-1])]["walk"]),
          "E sweep one brute walk row zero")
    check(all(v == 0 for v in sw_none[str(G_GRID[-1])]["walk"]),
          "E sweep none brute walk row zero")
    e["sweep_one"] = sw_one
    e["sweep_none"] = sw_none
    e["b_grid"] = B_GRID[:-1] + ["inf"]
    e["g_grid"] = G_GRID[:-1] + ["inf"]

    def best_of(sw):
        best = None
        arg = None
        for G in G_GRID:
            ent = sw[str(G)]
            for bi in range(len(B_GRID)):
                cost = ent["brute"] + ent["walk"][bi]
                if best is None or cost < best:
                    best = cost
                    arg = [G, B_GRID[bi]]
        return best, arg

    # scan16+brute strategies (for comparison)
    one_scan16 = (ov["one_cost_at_k"][2]
                  + ov["one_unclosed_dm2_at_k"][2])
    none_scan16 = (ov["none_cost_at_k"][2]
                   + ov["none_unclosed_dm2_at_k"][2])
    e["one_strategies"] = {
        "full_walk": routed_total,
        "scan16_brute": one_scan16,
        "brute": one_brute,
        "guarded_budget_best": list(best_of(sw_one))}
    e["none_strategies"] = {
        "full_walk": fw_total,
        "scan16_brute": none_scan16,
        "brute": none_brute,
        "guarded_budget_best": list(best_of(sw_none))}
    best_one = min(routed_total, one_scan16, one_brute,
                   best_of(sw_one)[0])
    best_none = min(fw_total, none_scan16, none_brute,
                    best_of(sw_none)[0])
    e["best_one"] = best_one
    e["best_none"] = best_none

    # ---- E5: global early-brute threshold (before the 2 btest) ----
    gcur = {}
    for G in G_GRID:
        brute_all = 0
        cnt_rest = 0
        for hist in (one_hist, none_hist, both_hist):
            for d, _, c in hist:
                if d <= G:
                    brute_all += d * c
                else:
                    cnt_rest += c
        row1 = sw_one[str(G)]["walk"]
        row2 = sw_none[str(G)]["walk"]
        b1 = min(range(len(B_GRID)), key=lambda i: row1[i])
        b2 = min(range(len(B_GRID)), key=lambda i: row2[i])
        gcur[str(G)] = {
            "total": (brute_all + 2 * cnt_rest + row1[b1] + row2[b2]),
            "B1": B_GRID[b1], "B2": B_GRID[b2]}
    check(gcur[str(G_GRID[-1])]["total"] == pd["pipeline1"] - tests,
          "E early brute G=inf == brute-only residue")
    e["early_brute_sweep"] = gcur
    best_g = min(G_GRID, key=lambda G: gcur[str(G)]["total"])
    e["early_brute_best"] = {
        "G": best_g, "total": tests + gcur[str(best_g)]["total"],
        "route_total": gcur[str(best_g)]["total"],
        "B1": gcur[str(best_g)]["B1"], "B2": gcur[str(best_g)]["B2"]}

    # ---- E6: per-pair oracle lower bound (strategy oracle) ----
    e["oracle"] = {
        "one_min_brute_walk": ov["one_oracle"],
        "one_min_brute_walk_scan16": ov["one_oracle3"],
        "none_min_brute_walk": ov["none_oracle"],
        "none_min_brute_walk_scan16": ov["none_oracle3"]}
    oracle_total = (tests + btests + ov["one_oracle3"]
                    + ov["none_oracle3"])
    e["oracle_total_with_btest"] = oracle_total

    # ---- E7: level-1 ordering census (K2384 next-task (b)) ----
    check(ov["midrow_tests_g2"] + ov["blocker_tests_g1"] == tests,
          "E ordering tests split == tests")
    check(ov["n_g1_nonunit"] + ov["n_g2"] + ov["avail_unit"]
          == ov["pairs"], "E category counts == pairs")
    check(ov["both_g1"] + ov["both_g2"] == ov["route_both"],
          "E both g split == route_both")
    check(ov["unres_g1"] + ov["unres_g2"] == unres,
          "E unres g split == unresolved")
    cur = tests + 2 * unres
    b1 = (ov["midrow_tests_g2"] + 2 * ov["n_g1_nonunit"]
          + (ov["blocker_tests_g1"] - ov["blocker_tests_both_g1"])
          + 2 * ov["unres_g2"])
    b2 = (2 * ov["n_g2"]
          + (ov["midrow_tests_g2"] - ov["midrow_tests_both_g2"])
          + ov["blocker_tests_g1"] + 2 * ov["unres_g1"])
    check(cur <= b1 and cur <= b2,
          "E current ordering optimal among the three")
    e["ordering"] = {
        "current_after_tests": cur,
        "binder_before_blocker_g1": b1,
        "binder_before_midrow_g2": b2,
        "verdict_columns": {
            "REJ_MIDROW": ov["rej_midrow"],
            "REJ_BLOCKER": ov["rej_blocker"],
            "AVAIL_UNIT": ov["avail_unit"],
            "REJECT_BOTH": ov["route_both"],
            "ONE": ov["route_hionly"] + ov["route_loonly"],
            "NONE": ov["route_none"]}}

    # ---- headline configuration table ----
    best_total = tests + btests + best_one + best_none
    check(best_total >= tests + btests + ov["one_oracle3"]
          + ov["none_oracle3"],
          "E best static >= per-pair oracle")
    # NOTE: the early-brute configuration may legitimately go below
    # the btest-always oracle (pairs with dm2 <= G0 skip the 2 btest
    # units), so no oracle check applies to it.  The btest-always
    # oracle lower-bounds only configurations that always pay btest.
    e["config_table"] = {
        "naive": pd["naive"],
        "pipeline1": pd["pipeline1"],
        "pipeline2p_K16": pd["pipeline2p_K16"],
        "pipeline2p_guarded_K16": pd["pipeline2p_guarded_K16"],
        "routed_pipeline": pd["routed_pipeline"],
        "hybrid_published_K16_RETRACTED": PIN_HYBRID_PUBLISHED,
        "hybrid_sound_K16": hyb_snd[2],
        "front_K16": front[2],
        "front_best_static": best_total,
        "early_brute_best": e["early_brute_best"]["total"],
        "oracle_with_btest": oracle_total}
    e["best_sound_configuration"] = {
        "total": min(best_total, e["early_brute_best"]["total"]),
        "pct_of_naive": None}
    bt = min(best_total, e["early_brute_best"]["total"])
    e["best_sound_configuration"]["pct_of_naive"] = [
        bt, pd["naive"]]
    return e


# ---------------------------------------------------------------- F
# K2388 (provisional): staged D-point budgets, per-dm2 adaptive
# configuration, tightened oracles.  Closes K2387 next-tasks (b) and
# (c).  All configurations here are SOUND: every one of the 126,518
# unresolved pairs ends resolved (O(1) BOTH certificate, walk
# closure, walk certification/exhaustion, or brute ground truth).
#
# Staged-k rule (K2387(c)): walk until the k-th D point on the
# walked side(s); if the walk resolves (closure / BAND-FINAL
# certification / list exhaustion) at or before the k-th D point,
# take that resolution; otherwise abandon and brute.  Sound because
# the brute is the ground truth and no unresolved pair is ever
# given a verdict by the abandoned walk.
#
# Per-dm2 adaptive rule (K2387(b)): dm2 = |D| - 2 is constant within
# a position and known a priori, so a configuration may choose, for
# each dm2 value v, between brute-all (skip the 2 btest units, brute
# every unresolved pair of the position) and btest + per-route
# strategy (route brute / staged-k / unit-budget B).  This family
# contains the K2387 early-brute configuration (G0=24, B1=64,
# B2=24) as the special case "brute-all for v <= 24, (64, 24) for
# v > 24", so its measured optimum is <= 2,848,753 by construction.
K_D_GRID = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
# a-priori d^2 buckets for the per-(dm2, bucket) adaptive rule
D2_BUCKETS = [4, 8, 16, 32, 64, 128, 10 ** 9]


def d2_bucket(d2):
    for bi in range(len(D2_BUCKETS)):
        if d2 <= D2_BUCKETS[bi]:
            return bi
    return len(D2_BUCKETS) - 1


def routed_walk_trace(occ, q1, q2, known, known_ext):
    """Identical walk to routed_walk, plus a per-eval cumulative-cost
    trace.  Returns (trace, walk) where walk has the same keys as
    routed_walk's output and trace has:
      events: cumulative probes+evals+bchecks after each eval
      closed_at: 1-based event index of the closure, or None
      term_type: 'closed' / 'certified' / 'exhausted'
      term_cost: cumulative cost at termination
      term_after: number of events seen before termination
    """
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    if known == "hi":
        sgn = -1
    else:
        sgn = 1
    sub, suf_absB = side_list(dx, dy, sgn)
    kA, kB, kpt = known_ext
    ext = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(sub)
    r4 = None
    events = []
    closed_at = None
    term_type = None
    term_cost = None
    term_after = None
    for i in range(n):
        (r4, ux, uy, A, B) = sub[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0 and ext is not None:
                bmax = suf_absB[i]
                if sgn < 0:
                    fin = 4 * ext[0] * bmax <= -a4min * ext[1]
                else:
                    fin = 4 * ext[0] * bmax <= a4min * ext[1]
                if fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
                    term_type = "certified"
                    term_cost = probes + evals + bchecks
                    term_after = len(events)
                    break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if sgn < 0:
            if ext is None or A * ext[1] > ext[0] * B:
                ext = (A, B, (px, py))
        else:
            if ext is None or A * ext[1] < ext[0] * B:
                ext = (A, B, (px, py))
        events.append(probes + evals + bchecks)
        if sgn < 0:
            if kA * ext[1] >= ext[0] * kB:
                closed = True
                cert = (kpt, ext[2])
                closed_at = len(events)
                term_type = "closed"
                term_cost = probes + evals + bchecks
                term_after = len(events)
                break
        else:
            if ext[0] * kB >= kA * ext[1]:
                closed = True
                cert = (ext[2], kpt)
                closed_at = len(events)
                term_type = "closed"
                term_cost = probes + evals + bchecks
                term_after = len(events)
                break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
        term_after = len(events)
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks}
    if closed:
        walk["closed"] = True
        walk["cert"] = cert
        walk["shell_found"] = 0 if r4 <= d2 else shell_of(r4, d2, s)
        walk["probes_close"] = probes
        walk["evals_close"] = evals
        walk["closed_in_window"] = r4 <= win_lim
    else:
        walk["closed"] = False
        walk["cert"] = None
        walk["ext"] = ext
        walk["certified"] = certified
        walk["certified_r4"] = certified_r4
        walk["certified_in_window"] = certified_in_window
    trace = {"events": events, "closed_at": closed_at,
             "term_type": term_type, "term_cost": term_cost,
             "term_after": term_after}
    return trace, walk


def band_walk_trace(occ, q1, q2):
    """Identical walk to band_walk(occ, q1, q2, use_final=True), plus
    a per-eval cumulative-cost trace (same keys as
    routed_walk_trace)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    events = []
    closed_at = None
    term_type = None
    term_cost = None
    term_after = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0:
                bmax = suf_absB[i]
                if hi is None:
                    hi_fin = not suf_pos[i]
                else:
                    hi_fin = 4 * hi[0] * bmax <= a4min * hi[1]
                if lo is None:
                    lo_fin = not suf_neg[i]
                else:
                    lo_fin = 4 * lo[0] * bmax <= -a4min * lo[1]
                if hi_fin and lo_fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
                    term_type = "certified"
                    term_cost = probes + evals + bchecks
                    term_after = len(events)
                    break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        events.append(probes + evals + bchecks)
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            closed = True
            cert = (hi[2], lo[2])
            closed_at = len(events)
            term_type = "closed"
            term_cost = probes + evals + bchecks
            term_after = len(events)
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
        term_after = len(events)
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks}
    if closed:
        walk["closed"] = True
        walk["cert"] = cert
        walk["shell_found"] = 0 if r4 <= d2 else shell_of(r4, d2, s)
        walk["probes_close"] = probes
        walk["evals_close"] = evals
        walk["closed_in_window"] = r4 <= win_lim
    else:
        walk["closed"] = False
        walk["cert"] = None
        walk["hi"] = hi
        walk["lo"] = lo
        walk["certified"] = certified
        walk["certified_r4"] = certified_r4
        walk["certified_in_window"] = certified_in_window
    trace = {"events": events, "closed_at": closed_at,
             "term_type": term_type, "term_cost": term_cost,
             "term_after": term_after}
    return trace, walk


def staged_k_cost(trace, dm2, k):
    """Cost of the staged-k rule on one pair (no guard).
    k may be None for infinity (full walk)."""
    if k is None:
        return trace["term_cost"]
    ca = trace["closed_at"]
    if ca is not None and ca <= k:
        return trace["events"][ca - 1]
    if trace["term_after"] < k:
        return trace["term_cost"]
    return trace["events"][k - 1] + dm2


def scan16_pair_cost(wR, dm2):
    """Per-pair cost of the K16 window scan + brute-on-unclosed
    (published closes-at-K criterion)."""
    k16 = K_GRID[2]
    if wR["closed"]:
        if (wR["closed_in_window"]
                and wR["probes_close"] <= k16):
            sc = wR["probes_close"] + wR["evals_close"]
            return sc, True
        if wR["closed_in_window"]:
            sc = (min(wR["probes_close"], k16)
                  + min(wR["evals_close"], k16))
            return sc + dm2, False
        sc = (min(wR["win_probes"], k16)
              + min(wR["win_evals"], k16))
        return sc + dm2, False
    sc = (min(wR["win_probes"], k16) + min(wR["win_evals"], k16))
    return sc + dm2, False


def part_f(bc, pd, pe):
    ov = bc["overall"]
    f = {}
    tests = ov["tests"]
    btests = ov["btests"]
    nk = len(K_D_GRID)

    # accumulators
    acc = {}
    for rt in ("one", "none"):
        acc[rt] = {
            "cnt": 0, "sum_u": 0, "sum_dm2": 0,
            "sum_stagedk": [0] * nk,
            # per-dm2 dicts
            "dm_cnt": {}, "dm_sum_u": {}, "dm_sum_dm2": {},
            "dm_stagedk": {}, "dm_budgetB": {},
            "dm_scan16": {}, "dm_scan16_full": {},
            "dm_min_k": {}, "dm_min_B": {}, "dm_min_all": {},
            "dm_oracle_eb": {},
            # per-(dm2, d2bucket) accumulators (part G)
            "db_cnt": {}, "db_sum_u": {}, "db_sum_dm2": {},
            "db_stagedk": {}, "db_budgetB": {},
            "db_scan16_full": {},
            # census
            "close_ev_hist": {}, "term_after_hist": {},
            "term_type_cnt": {"closed": 0, "certified": 0,
                              "exhausted": 0},
            "ev1_cost_sum": 0, "close_ev1_cnt": 0}
    both_dm_cnt = {}
    both_dm_sum = {}
    both_db_cnt = {}
    both_db_sum = {}
    pos_rows = []
    samples = []
    # per-pair tightened oracle sums (btest-always family)
    sum_min_all = {"one": 0, "none": 0}
    # early-brute per-pair oracle (btest optional)
    sum_oracle_eb = {"one": 0, "none": 0}
    per_pos_oracle = 0

    def f_pos(fam, n_occ, seed, D):
        nonlocal per_pos_oracle
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        prow = {"family": fam, "n_occ": n_occ, "seed": seed,
                "dsize": len(D), "unres": 0, "both": 0, "one": 0,
                "none": 0}
        pacc = {"one": {"cnt": 0, "u": 0, "s16f": 0,
                        "k": [0] * nk, "b": [0] * len(B_GRID),
                        "brute": 0},
                "none": {"cnt": 0, "u": 0, "s16f": 0,
                         "k": [0] * nk, "b": [0] * len(B_GRID),
                         "brute": 0}}
        for q1, q2 in combinations(D, 2):
            verdict, cert, tcount = prune1(Dset, q1, q2)
            if verdict != UNRESOLVED:
                continue
            prow["unres"] += 1
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in and refl_in:
                route = "both"
            elif bind_in or refl_in:
                route = "one"
            else:
                route = "none"
            if route == "both":
                prow["both"] += 1
                both_dm_cnt[dm2] = both_dm_cnt.get(dm2, 0) + 1
                both_dm_sum[dm2] = both_dm_sum.get(dm2, 0) + dm2
                bk = d2_bucket(d2)
                gk = (dm2, bk)
                both_db_cnt[gk] = both_db_cnt.get(gk, 0) + 1
                both_db_sum[gk] = both_db_sum.get(gk, 0) + dm2
                continue
            if route == "one":
                if bind_in:
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                trace, walk = routed_walk_trace(
                    occ, q1, q2, known, (kA, kB, kp))
            else:
                trace, walk = band_walk_trace(occ, q1, q2)
            wR = band_walk(occ, q1, q2, False)
            s16, s16_closed = scan16_pair_cost(wR, dm2)
            s16_full = s16  # scan16_pair_cost already adds dm2 when
            # the scan does not close the pair
            u = walk["probes"] + walk["evals"] + walk["bchecks"]
            check(trace["term_cost"] == u, "F term cost == walk cost")
            check(walk["closed"] == (trace["term_type"] == "closed"),
                  "F closed flag agreement")
            check(walk["closed"] == wR["closed"],
                  "F trace/wR closure agreement")
            # staged-k costs
            ks = [staged_k_cost(trace, dm2, k) for k in K_D_GRID]
            kinf = staged_k_cost(trace, dm2, None)
            check(kinf == u, "F staged inf == full walk")
            # budget-B costs
            bs = [u if u <= B else B + dm2 for B in B_GRID]
            # per-pair minima
            min_k = min(ks)
            min_b = min(bs)
            min_all = min(dm2, u, s16_full, min_k, min_b)
            oracle_eb = min(dm2, 2 + min(dm2, u, s16_full,
                                        min_k, min_b))
            a = acc[route]
            a["cnt"] += 1
            a["sum_u"] += u
            a["sum_dm2"] += dm2
            for ki in range(nk):
                a["sum_stagedk"][ki] += ks[ki]
            a["dm_cnt"][dm2] = a["dm_cnt"].get(dm2, 0) + 1
            a["dm_sum_u"][dm2] = a["dm_sum_u"].get(dm2, 0) + u
            a["dm_sum_dm2"][dm2] = a["dm_sum_dm2"].get(dm2, 0) + dm2
            dk = a["dm_stagedk"].setdefault(dm2, [0] * nk)
            for ki in range(nk):
                dk[ki] += ks[ki]
            db = a["dm_budgetB"].setdefault(
                dm2, [0] * len(B_GRID))
            for bi in range(len(B_GRID)):
                db[bi] += bs[bi]
            a["dm_scan16"][dm2] = a["dm_scan16"].get(dm2, 0) + \
                (s16_full - (dm2 if not s16_closed else 0))
            a["dm_scan16_full"][dm2] = \
                a["dm_scan16_full"].get(dm2, 0) + s16_full
            a["dm_min_k"][dm2] = a["dm_min_k"].get(dm2, 0) + min_k
            a["dm_min_B"][dm2] = a["dm_min_B"].get(dm2, 0) + min_b
            a["dm_min_all"][dm2] = a["dm_min_all"].get(dm2, 0) \
                + min_all
            a["dm_oracle_eb"][dm2] = a["dm_oracle_eb"].get(dm2, 0) \
                + oracle_eb
            # per-(dm2, bucket) accumulators
            bk = d2_bucket(d2)
            gk = (dm2, bk)
            a["db_cnt"][gk] = a["db_cnt"].get(gk, 0) + 1
            a["db_sum_u"][gk] = a["db_sum_u"].get(gk, 0) + u
            a["db_sum_dm2"][gk] = a["db_sum_dm2"].get(gk, 0) + dm2
            dk2 = a["db_stagedk"].setdefault(gk, [0] * nk)
            for ki2 in range(nk):
                dk2[ki2] += ks[ki2]
            db2 = a["db_budgetB"].setdefault(gk, [0] * len(B_GRID))
            for bi2 in range(len(B_GRID)):
                db2[bi2] += bs[bi2]
            a["db_scan16_full"][gk] = \
                a["db_scan16_full"].get(gk, 0) + s16_full
            # census
            tt = trace["term_type"]
            a["term_type_cnt"][tt] = a["term_type_cnt"].get(tt, 0) + 1
            if trace["closed_at"] is not None:
                key = str(min(trace["closed_at"], 65))
                a["close_ev_hist"][key] = \
                    a["close_ev_hist"].get(key, 0) + 1
                if trace["closed_at"] == 1:
                    a["ev1_cost_sum"] += trace["events"][0]
                    a["close_ev1_cnt"] += 1
            key = str(min(trace["term_after"], 65))
            a["term_after_hist"][key] = \
                a["term_after_hist"].get(key, 0) + 1
            # per-position
            pa = pacc[route]
            pa["cnt"] += 1
            pa["u"] += u
            pa["s16f"] += s16_full
            pa["brute"] += dm2
            for ki in range(nk):
                pa["k"][ki] += ks[ki]
            for bi in range(len(B_GRID)):
                pa["b"][bi] += bs[bi]
            if route == "one":
                prow["one"] += 1
            else:
                prow["none"] += 1
            sum_min_all[route] += min_all
            sum_oracle_eb[route] += oracle_eb
            if len(samples) < 40:
                samples.append({
                    "family": fam, "n_occ": n_occ, "seed": seed,
                    "q1": list(q1), "q2": list(q2), "route": route,
                    "dm2": dm2, "trace": {
                        "events": trace["events"][:65],
                        "closed_at": trace["closed_at"],
                        "term_type": trace["term_type"],
                        "term_cost": trace["term_cost"],
                        "term_after": trace["term_after"]},
                    "u": u,
                    "scan16_full": s16_full,
                    "stagedk": ks, "budgetB": bs})
        # per-position oracle
        opts = [prow["unres"] * dm2]
        routed = 2 * prow["unres"]
        for rt in ("one", "none"):
            pa = pacc[rt]
            best_rt = pa["brute"]
            if pa["cnt"]:
                best_rt = min(best_rt, min(pa["k"]),
                              min(pa["b"]), pa["s16f"])
            else:
                best_rt = 0
            routed += best_rt
        opts.append(routed)
        per_pos_oracle += min(opts)
        prow["one_cost"] = {"cnt": pacc["one"]["cnt"],
                            "stagedk": pacc["one"]["k"],
                            "budgetB": pacc["one"]["b"],
                            "brute": pacc["one"]["brute"],
                            "u": pacc["one"]["u"],
                            "s16_full": pacc["one"]["s16f"]}
        prow["none_cost"] = {"cnt": pacc["none"]["cnt"],
                             "stagedk": pacc["none"]["k"],
                             "budgetB": pacc["none"]["b"],
                             "brute": pacc["none"]["brute"],
                             "u": pacc["none"]["u"],
                             "s16_full": pacc["none"]["s16f"]}
        prow["pos_oracle"] = min(opts)
        pos_rows.append(prow)

    for n_occ in FILLS:
        for seed in range(1, 21):
            D = uniform_position(BOARD, n_occ, seed)
            f_pos("uniform", n_occ, seed, D)
        print("part F fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER), ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            f_pos(name, n_occ, 0, D)
        print("part F family %s done" % name, flush=True)

    # ---- cross-checks against parts B/C (published walks) ----
    check(acc["one"]["cnt"] == ov["route_hionly"] + ov["route_loonly"],
          "F one count == published")
    check(acc["none"]["cnt"] == ov["route_none"],
          "F none count == published")
    check(acc["one"]["sum_u"] == ov["routed_probes_sum"]
          + ov["routed_evals_sum"] + ov["routed_bchecks_sum"],
          "F one walk units == published")
    check(acc["none"]["sum_u"] == ov["fw_probes_sum"]
          + ov["fw_evals_sum"] + ov["fw_bchecks_sum"],
          "F none walk units == published")
    check(acc["one"]["term_type_cnt"]["closed"] == ov["routed_closed"],
          "F one closed == published")
    check(acc["none"]["term_type_cnt"]["closed"] == ov["fw_closed"],
          "F none closed == published")
    check(acc["one"]["term_type_cnt"]["certified"]
          == ov["routed_certified"], "F one certified == published")
    check(acc["none"]["term_type_cnt"]["certified"]
          == ov["fw_certified"], "F none certified == published")
    check(acc["one"]["term_type_cnt"]["exhausted"]
          == ov["routed_exhaust"], "F one exhausted == published")
    check(acc["none"]["term_type_cnt"]["exhausted"]
          == ov["fw_exhaust"], "F none exhausted == published")
    # scan16 reproduction
    for rt, cost_key, dm_key in (
            ("one", "one_cost_at_k", "one_unclosed_dm2_at_k"),
            ("none", "none_cost_at_k", "none_unclosed_dm2_at_k")):
        sc16 = sum(acc[rt]["dm_scan16"].values())
        sc16f = sum(acc[rt]["dm_scan16_full"].values())
        check(sc16 == ov[cost_key][2], "F %s scan16 == published" % rt)
        check(sc16f == ov[cost_key][2] + ov[dm_key][2],
              "F %s scan16+brute == published" % rt)

    # ---- F1: staged-k curves (no guard) ----
    for rt in ("one", "none"):
        f["staged_k_" + rt] = {
            "k_grid": K_D_GRID + ["inf"],
            "cost": acc[rt]["sum_stagedk"] + [acc[rt]["sum_u"]],
            "brute": acc[rt]["sum_dm2"],
            "full_walk": acc[rt]["sum_u"]}
        f["census_" + rt] = {
            "term_type_cnt": acc[rt]["term_type_cnt"],
            "close_event_hist": acc[rt]["close_ev_hist"],
            "term_after_hist": acc[rt]["term_after_hist"],
            "close_ev1_cnt": acc[rt]["close_ev1_cnt"],
            "close_ev1_mean_cost": [
                acc[rt]["ev1_cost_sum"], acc[rt]["close_ev1_cnt"]]}

    # ---- F2: static (G, k) sweep per route ----
    def gk_sweep(rt):
        a = acc[rt]
        out = {}
        for G in G_GRID:
            brute_part = 0
            for v in a["dm_cnt"]:
                if v <= G:
                    brute_part += a["dm_sum_dm2"][v]
            row = []
            for ki in range(nk):
                tot = 0
                for v in a["dm_cnt"]:
                    if v > G:
                        tot += a["dm_stagedk"][v][ki]
                row.append(brute_part + tot)
            out[str(G)] = row
        return out

    def gb_sweep(rt):
        """reproduce the E4 (G, B) sweep from the per-dm2 budgetB
        accumulators (independent cross-check)."""
        a = acc[rt]
        out = {}
        for G in G_GRID:
            brute_part = 0
            for v in a["dm_cnt"]:
                if v <= G:
                    brute_part += a["dm_sum_dm2"][v]
            row = []
            for bi in range(len(B_GRID)):
                tot = 0
                for v in a["dm_cnt"]:
                    if v > G:
                        tot += a["dm_budgetB"][v][bi]
                row.append(brute_part + tot)
            out[str(G)] = row
        return out

    sw_k = {"one": gk_sweep("one"), "none": gk_sweep("none")}
    sw_b = {"one": gb_sweep("one"), "none": gb_sweep("none")}
    # pins: reproduce the published E4 best values
    gi10 = str(10)
    gi24 = str(24)
    b64 = B_GRID.index(64)
    b24 = B_GRID.index(24)
    check(sw_b["one"][gi10][b64] == pe["one_strategies"]
          ["guarded_budget_best"][0],
          "F pin (G=10,B=64) ONE == published best")
    check(sw_b["none"][gi24][b24] == pe["none_strategies"]
          ["guarded_budget_best"][0],
          "F pin (G=24,B=24) NONE == published best")
    f["sweep_gk"] = sw_k
    f["sweep_gb_reproduction"] = sw_b

    def best_gk(rt):
        best = None
        arg = None
        for G in G_GRID:
            row = sw_k[rt][str(G)]
            for ki in range(nk):
                if best is None or row[ki] < best:
                    best = row[ki]
                    arg = [G, K_D_GRID[ki]]
        return best, arg

    bk_one = best_gk("one")
    bk_none = best_gk("none")
    f["best_gk"] = {"one": list(bk_one), "none": list(bk_none)}
    static_staged = tests + btests + bk_one[0] + bk_none[0]
    f["static_staged_best"] = static_staged

    # ---- F3: early-brute G0 sweep with staged-k ----
    g0_curve = {}
    for G0 in G_GRID:
        brute_all = 0
        cnt_rest = 0
        for v in both_dm_cnt:
            if v <= G0:
                brute_all += both_dm_sum[v]
            else:
                cnt_rest += both_dm_cnt[v]
        best_one = None
        best_none = None
        for rt in ("one", "none"):
            a = acc[rt]
            b = None
            for v in a["dm_cnt"]:
                if v <= G0:
                    brute_all += a["dm_sum_dm2"][v]
                else:
                    cnt_rest += a["dm_cnt"][v]
            tots = [0] * nk
            any_rest = False
            for v in a["dm_cnt"]:
                if v > G0:
                    any_rest = True
                    for ki in range(nk):
                        tots[ki] += a["dm_stagedk"][v][ki]
            if any_rest:
                b = min(tots)
            if rt == "one":
                best_one = b
            else:
                best_none = b
        g0_curve[str(G0)] = {
            "total_route": brute_all + 2 * cnt_rest
            + (best_one or 0) + (best_none or 0),
            "best_one": best_one, "best_none": best_none}
    # pin: G0=24 with B budgets reproduces the published early-brute
    # best route total (independent check via sw_b restricted)
    # (computed below in the per-dm2 section)
    # pin: reproduce the published E5 early-brute best (G0=24,
    # B1=64, B2=24) from the per-dm2 budgetB accumulators
    eb24 = 0
    cnt_rest24 = 0
    for v in both_dm_cnt:
        if v <= 24:
            eb24 += both_dm_sum[v]
        else:
            cnt_rest24 += both_dm_cnt[v]
    for rt in ("one", "none"):
        a = acc[rt]
        for v in a["dm_cnt"]:
            if v <= 24:
                eb24 += a["dm_sum_dm2"][v]
            else:
                cnt_rest24 += a["dm_cnt"][v]
    b_one24 = sum(a["dm_budgetB"][v][b64]
                  for a in [acc["one"]] for v in a["dm_cnt"]
                  if v > 24)
    b_none24 = sum(acc["none"]["dm_budgetB"][v][b24]
                   for v in acc["none"]["dm_cnt"] if v > 24)
    check(eb24 + 2 * cnt_rest24 + b_one24 + b_none24
          == pe["early_brute_best"]["route_total"],
          "F pin early-brute G0=24 (B 64/24) == published")
    check(g0_curve[str(G_GRID[-1])]["total_route"]
          == pd["pipeline1"] - tests,
          "F pin early-brute G=inf == brute-only residue")
    f["early_brute_g0_staged"] = g0_curve
    best_g0 = min(G_GRID, key=lambda G: g0_curve[str(G)]["total_route"])
    f["early_brute_staged_best"] = {
        "G0": best_g0,
        "total": tests + g0_curve[str(best_g0)]["total_route"],
        "route_total": g0_curve[str(best_g0)]["total_route"],
        "best_one": g0_curve[str(best_g0)]["best_one"],
        "best_none": g0_curve[str(best_g0)]["best_none"]}

    # ---- F4: per-dm2 adaptive rule (a-priori: dm2 only) ----
    dm_values = sorted(set(list(acc["one"]["dm_cnt"].keys())
                           + list(acc["none"]["dm_cnt"].keys())
                           + list(both_dm_cnt.keys())))
    per_dm = {}
    total_per_dm = 0
    for v in dm_values:
        cnt_all = (acc["one"]["dm_cnt"].get(v, 0)
                   + acc["none"]["dm_cnt"].get(v, 0)
                   + both_dm_cnt.get(v, 0))
        brute_all_v = (acc["one"]["dm_sum_dm2"].get(v, 0)
                       + acc["none"]["dm_sum_dm2"].get(v, 0)
                       + both_dm_sum.get(v, 0))
        opt_btest = 2 * cnt_all
        detail = {}
        for rt in ("one", "none"):
            a = acc[rt]
            cnt_rt = a["dm_cnt"].get(v, 0)
            if cnt_rt == 0:
                detail[rt] = {"strategy": "none", "cost": 0}
                continue
            cands = {"brute": a["dm_sum_dm2"][v],
                     "scan16_brute": a["dm_scan16_full"][v]}
            for ki in range(nk):
                cands["k=%d" % K_D_GRID[ki]] = \
                    a["dm_stagedk"][v][ki]
            for bi in range(len(B_GRID)):
                cands["B=%d" % B_GRID[bi]] = \
                    a["dm_budgetB"][v][bi]
            cands["full_walk"] = a["dm_sum_u"][v]
            best_s = min(cands, key=cands.get)
            detail[rt] = {"strategy": best_s,
                          "cost": cands[best_s],
                          "cnt": cnt_rt}
            opt_btest += cands[best_s]
        best_v = min(brute_all_v, opt_btest)
        per_dm[str(v)] = {"brute_all": brute_all_v,
                          "btest_routed": opt_btest,
                          "chosen": "brute_all" if brute_all_v
                          <= opt_btest else "btest_routed",
                          "cost": best_v, "detail": detail}
        total_per_dm += best_v
    f["per_dm2"] = per_dm
    f["per_dm2_total_route"] = total_per_dm
    f["per_dm2_total"] = tests + total_per_dm
    # the per-dm2 family contains the published early-brute best
    # (brute-all for v <= 24, B=(64, 24) beyond): assert <=
    check(f["per_dm2_total"] <= pe["early_brute_best"]["total"],
          "F per-dm2 adaptive <= published early-brute best")

    # ---- F5: per-position oracle (hindsight position strategy) ----
    f["per_position_oracle_total"] = tests + per_pos_oracle
    check(f["per_position_oracle_total"] <= f["per_dm2_total"],
          "F per-position oracle <= per-dm2 adaptive")

    # ---- F6: tightened per-pair oracles ----
    oracle_tight = tests + btests + sum_min_all["one"] \
        + sum_min_all["none"]
    f["oracle_pair_tightened"] = oracle_tight
    check(oracle_tight <= pe["oracle_total_with_btest"],
          "F tightened oracle <= published oracle")
    oracle_eb = tests + sum_oracle_eb["one"] + sum_oracle_eb["none"]
    f["oracle_pair_early_brute"] = oracle_eb
    check(oracle_eb <= oracle_tight,
          "F early-brute oracle <= btest-always oracle")

    # ---- G: per-(dm2, d2bucket) adaptive rule (a-priori pair
    #      feature: dm2 and d^2 are both known before any walk) ----
    groups = sorted(set(list(acc["one"]["db_cnt"].keys())
                       + list(acc["none"]["db_cnt"].keys())
                       + list(both_db_cnt.keys())))
    per_db = {}
    total_per_db = 0
    for gk in groups:
        dm2v, bk = gk
        cnt_all = (acc["one"]["db_cnt"].get(gk, 0)
                   + acc["none"]["db_cnt"].get(gk, 0)
                   + both_db_cnt.get(gk, 0))
        if cnt_all == 0:
            continue
        brute_all_g = (acc["one"]["db_sum_dm2"].get(gk, 0)
                       + acc["none"]["db_sum_dm2"].get(gk, 0)
                       + both_db_sum.get(gk, 0))
        opt_btest = 2 * cnt_all
        detail = {}
        for rt in ("one", "none"):
            a = acc[rt]
            cnt_rt = a["db_cnt"].get(gk, 0)
            if cnt_rt == 0:
                detail[rt] = {"strategy": "none", "cost": 0}
                continue
            cands = {"brute": a["db_sum_dm2"][gk],
                     "scan16_brute": a["db_scan16_full"][gk],
                     "full_walk": a["db_sum_u"][gk]}
            for ki in range(nk):
                cands["k=%d" % K_D_GRID[ki]] = a["db_stagedk"][gk][ki]
            for bi in range(len(B_GRID)):
                cands["B=%d" % B_GRID[bi]] = a["db_budgetB"][gk][bi]
            best_s = min(cands, key=cands.get)
            detail[rt] = {"strategy": best_s,
                          "cost": cands[best_s], "cnt": cnt_rt}
            opt_btest += cands[best_s]
        best_g = min(brute_all_g, opt_btest)
        per_db["%d/%d" % (dm2v, bk)] = {
            "dm2": dm2v, "bucket": bk, "cnt": cnt_all,
            "brute_all": brute_all_g, "btest_routed": opt_btest,
            "chosen": "brute_all" if brute_all_g <= opt_btest
            else "btest_routed", "cost": best_g, "detail": detail}
        total_per_db += best_g
    f["per_dm2_bucket"] = per_db
    f["per_dm2_bucket_total_route"] = total_per_db
    f["per_dm2_bucket_total"] = tests + total_per_db
    check(f["per_dm2_bucket_total"] <= f["per_dm2_total"],
          "G per-(dm2,bucket) adaptive <= per-dm2 adaptive")
    # consistency: group counts sum to the route counts
    gcnt = sum(e["cnt"] for e in per_db.values())
    check(gcnt == ov["unresolved"], "G group counts == unresolved")

    # ---- F7: config table ----
    best_total = min(static_staged,
                     f["early_brute_staged_best"]["total"],
                     f["per_dm2_total"],
                     f["per_dm2_bucket_total"])
    f["config_table"] = {
        "naive": pd["naive"],
        "published_best_early_brute":
            pe["early_brute_best"]["total"],
        "static_staged_best": static_staged,
        "early_brute_staged_best":
            f["early_brute_staged_best"]["total"],
        "per_dm2_adaptive": f["per_dm2_total"],
        "per_dm2_bucket_adaptive": f["per_dm2_bucket_total"],
        "per_position_oracle": f["per_position_oracle_total"],
        "oracle_pair_tightened": oracle_tight,
        "oracle_pair_early_brute": oracle_eb}
    f["best_sound_configuration"] = {
        "total": best_total,
        "pct_of_naive": [best_total, pd["naive"]]}
    f["positions"] = pos_rows
    f["samples"] = samples
    return f




# ------------------------------------------------------------- part H
# Sign-split NONE-route walk (K2388 next-task (c)): design and
# measurement.  The full-board probe list is split by the sign of
# B into pos (B>0, hi side) and neg (B<0, lo side) sublists, each
# in the same (r4, ux, uy) order, with per-side suffix max|B|
# arrays.  SS-NF walks the neg sublist until the first lo extreme
# is established (or the side exhausts), then the pos sublist
# until closure / certification, then resumes neg if needed;
# SS-PF is symmetric.  Soundness rests on the same monotonicity
# as the merged walk: running hi only increases over walked pos
# probes and running lo only decreases over walked neg probes,
# so a crossing of running extremes certifies the band empty.
# BAND-FINAL style certification uses per-side suffix bounds
# (tighter than the merged suffix bound): hi is final iff no pos
# probes remain or 4*hi[0]*sufB_pos[ip] <= a4min_pos*hi[1] with
# a4min_pos = (next remaining pos r4) - d2; symmetric for lo.
# All term types resolve the pair: closed = empty-band blocker
# certificate; certified = exact band endpoints established
# early; exhausting both sides always fires the certified check
# first (both extremes final), so "exhausted" never occurs - the
# resolution and final extremes equal the merged walk's
# (machine-checked per pair).
SPLIT_MEMO = {}


def split_lists(dx, dy):
    """Memoized per-side sublists + suffix max|B| arrays."""
    key = (dx, dy)
    cached = SPLIT_MEMO.get(key)
    if cached is not None:
        return cached
    lst = probe_list_full(dx, dy)[0]
    pos = [e for e in lst if e[4] > 0]
    neg = [e for e in lst if e[4] < 0]
    npos, nneg = len(pos), len(neg)
    sufB_pos = [0] * (npos + 1)
    for i in range(npos - 1, -1, -1):
        sufB_pos[i] = max(sufB_pos[i + 1], abs(pos[i][4]))
    sufB_neg = [0] * (nneg + 1)
    for i in range(nneg - 1, -1, -1):
        sufB_neg[i] = max(sufB_neg[i + 1], abs(neg[i][4]))
    cached = (pos, neg, sufB_pos, sufB_neg)
    SPLIT_MEMO[key] = cached
    return cached


def split_walk_trace(occ, q1, q2, first):
    """Sign-split walk; returns (trace, walk) like band_walk_trace.

    first in {"neg", "pos"} selects the side walked first (until
    its first extreme update, or side exhaustion)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def try_cert(r4):
        if hi_fin() and lo_fin():
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_side(side, until_first):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    return "term"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        if until_first:
                            return "first"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        if until_first:
                            return "first"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side(first, True)
    if r != "term":
        fr = L[first]
        fi = state["idx"][first]
        if try_cert(fr[fi][0] if fi < len(fr) else d2):
            r = "term"
    if r != "term":
        r = walk_side(second, False)
    if r != "term":
        r = walk_side(first, False)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk




# ------------------------------------------------------------- part I
# Phase-1-extended sign-split NONE walk (K2389 next-task (b)):
# design and measurement.  The split walk's certified-term loss
# (+123.7% vs merged) comes from phase 1 stopping at the first
# extreme update, which leaves the first side's running extreme
# shallow, so the per-side suffix bound cannot fire and the
# second side's certification is delayed.  The hybrid extends
# phase 1 to the first side's bound firing point: the first side
# is walked until its per-side suffix bound certifies its
# extreme as final (or the side exhausts, which also finalizes
# it), then the second side is walked to closure / certification,
# then the first side is resumed if needed.  Fin checks run at
# r4-class boundaries (free, inside the existing bcheck unit)
# and immediately after an extreme update (accounted as one
# bcheck unit - the same unit merged and split walks pay for
# bound evaluations).  Soundness is identical to the split walk:
# the fin condition is the same per-side suffix bound (all
# remaining probes on the side have r4 >= the next probe's r4,
# so A >= a4min/4 for every remaining probe), running extremes
# are monotone, a crossing certifies the band empty, and the
# resolution and final extremes equal the merged walk's
# (machine-checked per pair: closed-flag agreement, final-extreme
# equality on every non-closed pair, independent O(1)
# blocker-certificate verification of every hybrid closure,
# term-type validity).  Exhausting a side finalizes its extreme,
# so "exhausted" never occurs in the hybrid walk either.
# K2389 published pins (part H extended menus / oracles)
# phase-1 cap grid (cost units) for the capped hybrid walks
CAP_GRID = [8, 16, 24, 32, 48, 64, 96]
PIN_PH_EXT_DM2 = 2712834
PIN_PH_EXT_DB = 2561658
PIN_PH_ORACLE_TIGHT_EXT = 2406976
PIN_PH_ORACLE_EB_EXT = 2320339


def hybrid_walk_trace(occ, q1, q2, first, cap=None):
    """Phase-1-extended sign-split walk; returns (trace, walk)
    like split_walk_trace.  first in {"neg", "pos"} selects the
    side walked first (until its per-side suffix bound fires,
    or the side exhausts).  cap (cost units) optionally stops
    phase 1 early once the accumulated cost reaches the cap;
    the cap only moves the switch point, so soundness and the
    final resolution are unchanged."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def fin(side):
        return hi_fin() if side == "pos" else lo_fin()

    def try_cert(r4):
        if hi_fin() and lo_fin():
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_side_fin(side):
        """Phase 1: walk the side until fin(side) fires (class
        boundary: free inside the bcheck; extreme update: one
        bcheck unit), or closure / certification, or exhaustion
        (which finalizes the extreme)."""
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    return "term"
                if fin(side):
                    return "fin"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if hi_fin():
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if lo_fin():
                            return "fin"
            if cap is not None and (state["probes"]
                                    + state["evals"]
                                    + state["bchecks"]) >= cap:
                return "cap"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return "fin"

    def walk_side(side):
        """Phase 2/3: identical to the split walk's full-side walk
        (closure / certification only; no fin checks)."""
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    return "term"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"] + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side_fin(first)
    if r != "term":
        r = walk_side(second)
    if r != "term":
        r = walk_side(first)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk



# TIGHT-MERGED walk (K2389 next-task (b), second design): the
# merged (r4, ux, uy)-order walk with the certification check
# strengthened from the global suffix bound to the per-side
# suffix bounds.  At every r4-class boundary (the same bcheck
# unit the published merged walk pays), hi is final iff no pos
# probes remain or 4*hi[0]*sufB_pos_at[i] <= (next_pos_r4_at[i]
# - d2)*hi[1], where sufB_pos_at[i] is max|B| over pos probes at
# merged index >= i and next_pos_r4_at[i] is the r4 of the first
# pos probe at index >= i; symmetric for lo.  Soundness: the
# list is r4-sorted, so every remaining pos probe has r4 >=
# next_pos_r4_at[i] >= the boundary r4 > d2, hence A >= a4min/4
# for every remaining pos probe (the same per-side suffix-bound
# argument the split walk uses).  Tightness: sufB_pos_at[i] <=
# suf_absB[i] and next_pos_r4_at[i] - d2 >= boundary r4 - d2,
# so the per-side condition is implied by nothing but implies
# the global one whenever the global check runs: the
# tight-merged walk certifies no LATER than the published merged
# walk, walks the identical probe order (same closure points,
# same closed-pair cost), and pays the same bcheck units, so its
# blanket total is constructively <= the published merged walk's
# (machine-checked per pair).
TIGHT_MEMO = {}


def tight_lists(dx, dy):
    """Memoized per-side suffix arrays over the merged list."""
    key = (dx, dy)
    cached = TIGHT_MEMO.get(key)
    if cached is not None:
        return cached
    lst = probe_list_full(dx, dy)[0]
    n = len(lst)
    sufB_pos_at = [0] * (n + 1)
    next_pos_r4_at = [None] * (n + 1)
    sufB_neg_at = [0] * (n + 1)
    next_neg_r4_at = [None] * (n + 1)
    for i in range(n - 1, -1, -1):
        (r4, ux, uy, A, B) = lst[i]
        sufB_pos_at[i] = sufB_pos_at[i + 1]
        next_pos_r4_at[i] = next_pos_r4_at[i + 1]
        sufB_neg_at[i] = sufB_neg_at[i + 1]
        next_neg_r4_at[i] = next_neg_r4_at[i + 1]
        if B > 0:
            sufB_pos_at[i] = max(sufB_pos_at[i], abs(B))
            next_pos_r4_at[i] = r4
        elif B < 0:
            sufB_neg_at[i] = max(sufB_neg_at[i], abs(B))
            next_neg_r4_at[i] = r4
    cached = (sufB_pos_at, next_pos_r4_at,
              sufB_neg_at, next_neg_r4_at)
    TIGHT_MEMO[key] = cached
    return cached


def tight_band_walk_trace(occ, q1, q2):
    """Merged-order walk with per-side (tight) certification.
    Same probe order, closure check, and bcheck timing as
    band_walk_trace; only the certification bound differs."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    (sufB_pos_at, next_pos_r4_at,
     sufB_neg_at, next_neg_r4_at) = tight_lists(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    events = []
    closed_at = None
    term_type = None
    term_cost = None
    term_after = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            a4min = r4 - d2
            if a4min > 0:
                npr = next_pos_r4_at[i]
                nnr = next_neg_r4_at[i]
                if hi is None:
                    hi_fin = npr is None
                elif npr is None:
                    hi_fin = True
                else:
                    hi_fin = (4 * hi[0] * sufB_pos_at[i]
                              <= (npr - d2) * hi[1])
                if lo is None:
                    lo_fin = nnr is None
                elif nnr is None:
                    lo_fin = True
                else:
                    lo_fin = (4 * lo[0] * sufB_neg_at[i]
                              <= -(nnr - d2) * lo[1])
                if hi_fin and lo_fin:
                    certified = True
                    certified_r4 = r4
                    certified_in_window = r4 <= win_lim
                    term_type = "certified"
                    term_cost = probes + evals + bchecks
                    term_after = len(events)
                    break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        events.append(probes + evals + bchecks)
        if hi is not None and lo is not None and hi[0] * lo[1] >= lo[0] * hi[1]:
            closed = True
            cert = (hi[2], lo[2])
            closed_at = len(events)
            term_type = "closed"
            term_cost = probes + evals + bchecks
            term_after = len(events)
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
        term_after = len(events)
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks,
            "closed": closed, "cert": cert, "hi": hi, "lo": lo,
            "certified": certified, "certified_r4": certified_r4,
            "certified_in_window": certified_in_window}
    trace = {"events": events, "closed_at": closed_at,
             "term_type": term_type, "term_cost": term_cost,
             "term_after": term_after}
    return trace, walk

def part_i(bc, pd, pe, pf):
    """Part I: measure the phase-1-extended (hybrid) sign-split
    NONE walk (K2389 next-task (b)) against the merged and split
    walks on the same census, add it to the per-dm2 / per-(dm2,
    d2bucket) adaptive menus, and re-derive the per-pair oracles.
    Reproduces every part-H pin (split blanket totals, extended
    menus, extended oracles) and extends the menus with the
    uncapped and cap-grid hybrid candidates."""
    ov = bc["overall"]
    tests = ov["tests"]
    btests = 2 * ov["unresolved"]
    nk = len(K_D_GRID)
    nb = len(B_GRID)
    h = {}
    # route-level walk comparison (NONE only)
    ncap = len(CAP_GRID)
    tot = {"u": 0, "u_nf": 0, "u_pf": 0, "u_best": 0,
           "u_hnf": 0, "u_hpf": 0, "u_hbest": 0, "cnt": 0,
           "u_hcnf": [0] * ncap, "u_hcpf": [0] * ncap,
           "u_tight": 0}
    tt_m = {}
    tt_nf = {}
    tt_pf = {}
    tt_hnf = {}
    tt_hpf = {}
    tt_cost_m = {}
    tt_cost_nf = {}
    tt_cost_pf = {}
    tt_cost_hnf = {}
    tt_cost_hpf = {}
    tt_cost_hcnf = [{} for _ in range(ncap)]
    tt_cost_hcpf = [{} for _ in range(ncap)]
    tt_cost_tight = {}
    tt_tight = {}
    tt_cnt = {}
    census = {"nf_win": 0, "nf_tie": 0, "nf_loss": 0,
              "pf_win": 0, "pf_tie": 0, "pf_loss": 0,
              "hnf_win": 0, "hnf_tie": 0, "hnf_loss": 0,
              "hpf_win": 0, "hpf_tie": 0, "hpf_loss": 0}
    delta_hist = {}
    delta_hist_h = {}
    # per-pair oracle sums
    sum_min_all = {"one": 0, "none": 0}
    sum_min_all_ext = {"none": 0}
    sum_min_all_ext2 = {"none": 0}
    sum_min_all_ext3 = {"none": 0}
    sum_min_all_ext4 = {"none": 0}
    sum_oracle_eb = {"one": 0, "none": 0}
    sum_oracle_eb_ext = {"none": 0}
    sum_oracle_eb_ext2 = {"none": 0}
    sum_oracle_eb_ext3 = {"none": 0}
    sum_oracle_eb_ext4 = {"none": 0}
    # per-group accumulators: dm2 and (dm2, bucket)
    groups = {"dm": {}, "db": {}}

    def new_g():
        return {"cnt_all": 0, "brute_all": 0,
                "one": {"cnt": 0, "dm2": 0, "u": 0, "s16": 0,
                        "stagedk": [0] * nk, "budgetB": [0] * nb},
                "none": {"cnt": 0, "dm2": 0, "u": 0, "s16": 0,
                         "stagedk": [0] * nk, "budgetB": [0] * nb,
                         "u_nf": 0, "u_pf": 0,
                         "budgetB_nf": [0] * nb,
                         "budgetB_pf": [0] * nb,
                         "u_hnf": 0, "u_hpf": 0,
                         "budgetB_hnf": [0] * nb,
                         "budgetB_hpf": [0] * nb,
                         "hcnf": [0] * ncap,
                         "hcpf": [0] * ncap,
                         "u_tight": 0}}

    def process(fam, n_occ, seed, D):
        Dset = set(D)
        occ = occ_grid(D)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            dm2 = max(0, len(D) - 2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            bk = d2_bucket(d2)
            gk = {"dm": dm2, "db": (dm2, bk)}
            if bind_in and refl_in:
                for key in ("dm", "db"):
                    gr = groups[key].setdefault(gk[key], new_g())
                    gr["cnt_all"] += 1
                    gr["brute_all"] += dm2
                continue
            wR = band_walk(occ, q1, q2, False)
            s16_full, s16_closed = scan16_pair_cost(wR, dm2)
            if bind_in or refl_in:
                if bind_in:
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                trace, walk = routed_walk_trace(
                    occ, q1, q2, known, (kA, kB, kp))
                u = trace["term_cost"]
                ks = [staged_k_cost(trace, dm2, k) for k in K_D_GRID]
                bs = [u if u <= B else B + dm2 for B in B_GRID]
                min_k = min(ks)
                min_b = min(bs)
                min_all = min(dm2, u, s16_full, min_k, min_b)
                sum_min_all["one"] += min_all
                sum_oracle_eb["one"] += min(dm2, 2 + min_all)
                for key in ("dm", "db"):
                    gr = groups[key].setdefault(gk[key], new_g())
                    gr["cnt_all"] += 1
                    gr["brute_all"] += dm2
                    go = gr["one"]
                    go["cnt"] += 1
                    go["dm2"] += dm2
                    go["u"] += u
                    go["s16"] += s16_full
                    for ki in range(nk):
                        go["stagedk"][ki] += ks[ki]
                    for bi in range(nb):
                        go["budgetB"][bi] += bs[bi]
                continue
            # NONE route: merged + split walks
            trace_m, walk_m = band_walk_trace(occ, q1, q2)
            u = trace_m["term_cost"]
            tr_nf, w_nf = split_walk_trace(occ, q1, q2, "neg")
            tr_pf, w_pf = split_walk_trace(occ, q1, q2, "pos")
            u_nf = tr_nf["term_cost"]
            u_pf = tr_pf["term_cost"]
            # soundness: same resolution as the merged walk
            check(w_nf["closed"] == walk_m["closed"],
                  "I nf closed agreement")
            check(w_pf["closed"] == walk_m["closed"],
                  "I pf closed agreement")
            check(tr_nf["term_type"] in ("closed", "certified"),
                  "I nf term type valid")
            check(tr_pf["term_type"] in ("closed", "certified"),
                  "I pf term type valid")
            if not walk_m["closed"]:
                check(w_nf["hi"] == walk_m["hi"]
                      and w_nf["lo"] == walk_m["lo"],
                      "I nf final extremes agreement")
                check(w_pf["hi"] == walk_m["hi"]
                      and w_pf["lo"] == walk_m["lo"],
                      "I pf final extremes agreement")
            else:
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", w_nf["cert"][0],
                                   w_nf["cert"][1])),
                      "I nf cert verify")
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", w_pf["cert"][0],
                                   w_pf["cert"][1])),
                      "I pf cert verify")
            ks = [staged_k_cost(trace_m, dm2, k) for k in K_D_GRID]
            bs = [u if u <= B else B + dm2 for B in B_GRID]
            bs_nf = [u_nf if u_nf <= B else B + dm2 for B in B_GRID]
            bs_pf = [u_pf if u_pf <= B else B + dm2 for B in B_GRID]
            min_k = min(ks)
            min_b = min(bs)
            tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2, "neg")
            tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2, "pos")
            u_hnf = tr_hnf["term_cost"]
            u_hpf = tr_hpf["term_cost"]
            check(w_hnf["closed"] == walk_m["closed"],
                  "I hnf closed agreement")
            check(w_hpf["closed"] == walk_m["closed"],
                  "I hpf closed agreement")
            check(tr_hnf["term_type"] in ("closed", "certified"),
                  "I hnf term type valid")
            check(tr_hpf["term_type"] in ("closed", "certified"),
                  "I hpf term type valid")
            if not walk_m["closed"]:
                check(w_hnf["hi"] == walk_m["hi"]
                      and w_hnf["lo"] == walk_m["lo"],
                      "I hnf final extremes agreement")
                check(w_hpf["hi"] == walk_m["hi"]
                      and w_hpf["lo"] == walk_m["lo"],
                      "I hpf final extremes agreement")
            else:
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", w_hnf["cert"][0],
                                   w_hnf["cert"][1])),
                      "I hnf cert verify")
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", w_hpf["cert"][0],
                                   w_hpf["cert"][1])),
                      "I hpf cert verify")
            bs_hnf = [u_hnf if u_hnf <= B else B + dm2
                      for B in B_GRID]
            bs_hpf = [u_hpf if u_hpf <= B else B + dm2
                      for B in B_GRID]
            u_hcnf = [0] * ncap
            u_hcpf = [0] * ncap
            for ci in range(ncap):
                C = CAP_GRID[ci]
                tr_c, w_c = hybrid_walk_trace(occ, q1, q2, "neg", C)
                u_hcnf[ci] = tr_c["term_cost"]
                check(w_c["closed"] == walk_m["closed"],
                      "I hcnf closed agreement")
                check(tr_c["term_type"] in ("closed", "certified"),
                      "I hcnf term type valid")
                if not walk_m["closed"]:
                    check(w_c["hi"] == walk_m["hi"]
                          and w_c["lo"] == walk_m["lo"],
                          "I hcnf final extremes agreement")
                else:
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_c["cert"][0],
                                       w_c["cert"][1])),
                          "I hcnf cert verify")
                tr_c, w_c = hybrid_walk_trace(occ, q1, q2, "pos", C)
                u_hcpf[ci] = tr_c["term_cost"]
                check(w_c["closed"] == walk_m["closed"],
                      "I hcpf closed agreement")
                check(tr_c["term_type"] in ("closed", "certified"),
                      "I hcpf term type valid")
                if not walk_m["closed"]:
                    check(w_c["hi"] == walk_m["hi"]
                          and w_c["lo"] == walk_m["lo"],
                          "I hcpf final extremes agreement")
                else:
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_c["cert"][0],
                                       w_c["cert"][1])),
                          "I hcpf cert verify")
            tr_t, w_t = tight_band_walk_trace(occ, q1, q2)
            u_t = tr_t["term_cost"]
            check(w_t["closed"] == walk_m["closed"],
                  "I tight closed agreement")
            check(tr_t["term_type"] in ("closed", "certified",
                                        "exhausted"),
                  "I tight term type valid")
            check(u_t <= u, "I tight cost <= merged")
            if walk_m["closed"]:
                check(w_t["probes"] == walk_m["probes"],
                      "I tight closed probes equal")
                check(verify_cert(Dset, q1, q2,
                                  ("blocker", w_t["cert"][0],
                                   w_t["cert"][1])),
                      "I tight cert verify")
            else:
                check(w_t["hi"] == walk_m["hi"]
                      and w_t["lo"] == walk_m["lo"],
                      "I tight final extremes agreement")
                if walk_m["certified"]:
                    check(w_t["certified_r4"]
                          <= walk_m["certified_r4"],
                          "I tight certifies no later")
            min_all = min(dm2, u, s16_full, min_k, min_b)
            min_all_ext = min(min_all, u_nf, u_pf,
                              min(bs_nf), min(bs_pf))
            min_all_ext2 = min(min_all_ext, u_hnf, u_hpf,
                               min(bs_hnf), min(bs_hpf))
            min_all_ext3 = min(min_all_ext2, min(u_hcnf),
                               min(u_hcpf))
            min_all_ext4 = min(min_all_ext3, u_t)
            sum_min_all["none"] += min_all
            sum_min_all_ext["none"] += min_all_ext
            sum_min_all_ext2["none"] += min_all_ext2
            sum_min_all_ext3["none"] += min_all_ext3
            sum_min_all_ext4["none"] += min_all_ext4
            sum_oracle_eb["none"] += min(dm2, 2 + min_all)
            sum_oracle_eb_ext["none"] += min(dm2, 2 + min_all_ext)
            sum_oracle_eb_ext2["none"] += min(dm2, 2 + min_all_ext2)
            sum_oracle_eb_ext3["none"] += min(dm2, 2 + min_all_ext3)
            sum_oracle_eb_ext4["none"] += min(dm2, 2 + min_all_ext4)
            # walk comparison census
            tot["u"] += u
            tot["u_nf"] += u_nf
            tot["u_pf"] += u_pf
            tot["u_best"] += min(u_nf, u_pf)
            tot["u_hnf"] += u_hnf
            tot["u_hpf"] += u_hpf
            tot["u_hbest"] += min(u_hnf, u_hpf)
            for ci in range(ncap):
                tot["u_hcnf"][ci] += u_hcnf[ci]
                tot["u_hcpf"][ci] += u_hcpf[ci]
            tot["u_tight"] += u_t
            tot["cnt"] += 1
            tt = trace_m["term_type"]
            tt_m[tt] = tt_m.get(tt, 0) + 1
            tt_nf[tr_nf["term_type"]] = \
                tt_nf.get(tr_nf["term_type"], 0) + 1
            tt_pf[tr_pf["term_type"]] = \
                tt_pf.get(tr_pf["term_type"], 0) + 1
            tt_hnf[tr_hnf["term_type"]] = \
                tt_hnf.get(tr_hnf["term_type"], 0) + 1
            tt_hpf[tr_hpf["term_type"]] = \
                tt_hpf.get(tr_hpf["term_type"], 0) + 1
            tt_cnt[tt] = tt_cnt.get(tt, 0) + 1
            tt_cost_m[tt] = tt_cost_m.get(tt, 0) + u
            tt_cost_nf[tt] = tt_cost_nf.get(tt, 0) + u_nf
            tt_cost_pf[tt] = tt_cost_pf.get(tt, 0) + u_pf
            tt_cost_hnf[tt] = tt_cost_hnf.get(tt, 0) + u_hnf
            tt_cost_hpf[tt] = tt_cost_hpf.get(tt, 0) + u_hpf
            for ci in range(ncap):
                tt_cost_hcnf[ci][tt] = \
                    tt_cost_hcnf[ci].get(tt, 0) + u_hcnf[ci]
                tt_cost_hcpf[ci][tt] = \
                    tt_cost_hcpf[ci].get(tt, 0) + u_hcpf[ci]
            tt_cost_tight[tt] = tt_cost_tight.get(tt, 0) + u_t
            tt_tight[tr_t["term_type"]] = \
                tt_tight.get(tr_t["term_type"], 0) + 1
            if u_nf < u:
                census["nf_win"] += 1
            elif u_nf == u:
                census["nf_tie"] += 1
            else:
                census["nf_loss"] += 1
            if u_pf < u:
                census["pf_win"] += 1
            elif u_pf == u:
                census["pf_tie"] += 1
            else:
                census["pf_loss"] += 1
            if u_hnf < u:
                census["hnf_win"] += 1
            elif u_hnf == u:
                census["hnf_tie"] += 1
            else:
                census["hnf_loss"] += 1
            if u_hpf < u:
                census["hpf_win"] += 1
            elif u_hpf == u:
                census["hpf_tie"] += 1
            else:
                census["hpf_loss"] += 1
            d = u - min(u_nf, u_pf)
            delta_hist[d] = delta_hist.get(d, 0) + 1
            dh = u - min(u_hnf, u_hpf)
            delta_hist_h[dh] = delta_hist_h.get(dh, 0) + 1
            for key in ("dm", "db"):
                gr = groups[key].setdefault(gk[key], new_g())
                gr["cnt_all"] += 1
                gr["brute_all"] += dm2
                gn = gr["none"]
                gn["cnt"] += 1
                gn["dm2"] += dm2
                gn["u"] += u
                gn["s16"] += s16_full
                gn["u_nf"] += u_nf
                gn["u_pf"] += u_pf
                gn["u_hnf"] += u_hnf
                gn["u_hpf"] += u_hpf
                for ci in range(ncap):
                    gn["hcnf"][ci] += u_hcnf[ci]
                    gn["hcpf"][ci] += u_hcpf[ci]
                gn["u_tight"] += u_t
                for ki in range(nk):
                    gn["stagedk"][ki] += ks[ki]
                for bi in range(nb):
                    gn["budgetB"][bi] += bs[bi]
                    gn["budgetB_nf"][bi] += bs_nf[bi]
                    gn["budgetB_pf"][bi] += bs_pf[bi]
                    gn["budgetB_hnf"][bi] += bs_hnf[bi]
                    gn["budgetB_hpf"][bi] += bs_hpf[bi]

    for n_occ in FILLS:
        for seed in range(1, 21):
            D = uniform_position(BOARD, n_occ, seed)
            process("uniform", n_occ, seed, D)
        print("part H fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                        ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            D = ordered_position(order, n_occ)
            process(name, n_occ, 0, D)
        print("part H family %s done" % name, flush=True)

    # ---- pins against parts B/C and part F ----
    check(tot["cnt"] == ov["route_none"], "I none count pin")
    check(tot["u"] == 1541607, "I merged blanket pin")
    check(tot["u_nf"] == 2253473, "I SS-NF blanket pin")
    check(tot["u_pf"] == 2281690, "I SS-PF blanket pin")
    check(tot["u_tight"] <= 1541607, "I tight blanket <= merged")
    check(tot["u"] == ov["fw_probes_sum"] + ov["fw_evals_sum"]
          + ov["fw_bchecks_sum"], "I merged walk pin")
    check(pf["staged_k_none"]["full_walk"] == tot["u"],
          "I staged-k inf pin")
    # ---- walk comparison ----
    h["walk_comparison"] = {
        "cnt": tot["cnt"], "merged_total": tot["u"],
        "split_nf_total": tot["u_nf"],
        "split_pf_total": tot["u_pf"],
        "split_hindsight_best_total": tot["u_best"],
        "term_types": {"merged": tt_m, "nf": tt_nf, "pf": tt_pf},
        "term_type_costs": {"merged": tt_cost_m, "nf": tt_cost_nf,
                            "pf": tt_cost_pf, "cnt": tt_cnt},
        "census": census,
        "delta_hist": {str(k): v for k, v in
                       sorted(delta_hist.items())}}
    h["hybrid_comparison"] = {
        "cnt": tot["cnt"], "merged_total": tot["u"],
        "hyb_nf_total": tot["u_hnf"],
        "hyb_pf_total": tot["u_hpf"],
        "hyb_hindsight_best_total": tot["u_hbest"],
        "term_types": {"merged": tt_m, "hnf": tt_hnf,
                       "hpf": tt_hpf},
        "term_type_costs": {"merged": tt_cost_m, "hnf": tt_cost_hnf,
                            "hpf": tt_cost_hpf, "cnt": tt_cnt},
        "census": {"hnf_win": census["hnf_win"],
                   "hnf_tie": census["hnf_tie"],
                   "hnf_loss": census["hnf_loss"],
                   "hpf_win": census["hpf_win"],
                   "hpf_tie": census["hpf_tie"],
                   "hpf_loss": census["hpf_loss"]},
        "delta_hist": {str(k): v for k, v in
                       sorted(delta_hist_h.items())},
        "cap_grid": CAP_GRID,
        "cap_nf_totals": tot["u_hcnf"],
        "cap_pf_totals": tot["u_hcpf"],
        "cap_nf_cost_by_merged_tt": [
            {str(k): v for k, v in sorted(d.items())}
            for d in tt_cost_hcnf],
        "cap_pf_cost_by_merged_tt": [
            {str(k): v for k, v in sorted(d.items())}
            for d in tt_cost_hcpf],
        "tight_total": tot["u_tight"],
        "tight_term_types": tt_tight,
        "tight_cost_by_merged_tt": {str(k): v for k, v in
                                    sorted(tt_cost_tight.items())}}

    # ---- per-group adaptive configs (combined choice) ----
    def group_config(gr, ext):
        one = gr["one"]
        none = gr["none"]
        opt = 2 * gr["cnt_all"]
        detail = {}
        for rt, acc2 in (("one", one), ("none", none)):
            if acc2["cnt"] == 0:
                detail[rt] = {"strategy": "none", "cost": 0}
                continue
            cands = {"brute": acc2["dm2"],
                     "scan16_brute": acc2["s16"]}
            for ki in range(nk):
                cands["k=%d" % K_D_GRID[ki]] = acc2["stagedk"][ki]
            for bi in range(nb):
                cands["B=%d" % B_GRID[bi]] = acc2["budgetB"][bi]
            cands["full_walk"] = acc2["u"]
            if rt == "none" and ext >= 1:
                cands["split_nf_walk"] = acc2["u_nf"]
                cands["split_pf_walk"] = acc2["u_pf"]
                for bi in range(nb):
                    cands["Bnf=%d" % B_GRID[bi]] = \
                        acc2["budgetB_nf"][bi]
                    cands["Bpf=%d" % B_GRID[bi]] = \
                        acc2["budgetB_pf"][bi]
            if rt == "none" and ext >= 2:
                cands["hyb_nf_walk"] = acc2["u_hnf"]
                cands["hyb_pf_walk"] = acc2["u_hpf"]
                for bi in range(nb):
                    cands["Bhnf=%d" % B_GRID[bi]] = \
                        acc2["budgetB_hnf"][bi]
                    cands["Bhpf=%d" % B_GRID[bi]] = \
                        acc2["budgetB_hpf"][bi]
            if rt == "none" and ext >= 3:
                for ci in range(ncap):
                    cands["Hcnf=%d" % CAP_GRID[ci]] = \
                        acc2["hcnf"][ci]
                    cands["Hcpf=%d" % CAP_GRID[ci]] = \
                        acc2["hcpf"][ci]
            if rt == "none" and ext >= 4:
                cands["tight_walk"] = acc2["u_tight"]
            best_s = min(cands, key=cands.get)
            detail[rt] = {"strategy": best_s,
                          "cost": cands[best_s],
                          "cnt": acc2["cnt"]}
            opt += cands[best_s]
        best = min(gr["brute_all"], opt)
        return {"brute_all": gr["brute_all"],
                "btest_routed": opt,
                "chosen": "brute_all" if gr["brute_all"] <= opt
                else "btest_routed",
                "cost": best, "detail": detail}

    for key, label in (("dm", "per_dm2"), ("db", "per_dm2_bucket")):
        table_base = {}
        table_ext = {}
        table_ext2 = {}
        table_ext3 = {}
        table_ext4 = {}
        total_base = 0
        total_ext = 0
        total_ext2 = 0
        total_ext3 = 0
        total_ext4 = 0
        for gk in sorted(groups[key], key=lambda t: t
                         if isinstance(t, int) else (t[0], t[1])):
            gr = groups[key][gk]
            cb = group_config(gr, 0)
            ce = group_config(gr, 1)
            c2 = group_config(gr, 2)
            c3 = group_config(gr, 3)
            c4 = group_config(gr, 4)
            gname = str(gk[0]) if key == "db" else str(gk)
            if key == "db":
                gname = "%d/%d" % (gk[0], gk[1])
            table_base[gname] = cb
            table_ext[gname] = ce
            table_ext2[gname] = c2
            table_ext3[gname] = c3
            table_ext4[gname] = c4
            total_base += cb["cost"]
            total_ext += ce["cost"]
            total_ext2 += c2["cost"]
            total_ext3 += c3["cost"]
            total_ext4 += c4["cost"]
        h[label] = {
            "baseline": table_base, "extended": table_ext,
            "extended2": table_ext2, "extended3": table_ext3,
            "baseline_total": tests + total_base,
            "baseline_route_total": total_base,
            "extended_total": tests + total_ext,
            "extended_route_total": total_ext,
            "extended2_total": tests + total_ext2,
            "extended2_route_total": total_ext2,
            "extended3_total": tests + total_ext3,
            "extended3_route_total": total_ext3,
            "extended4_total": tests + total_ext4,
            "extended4_route_total": total_ext4}
    # pins: baseline configs reproduce part F exactly
    check(h["per_dm2"]["baseline_total"]
          == pf["per_dm2_total"], "I per-dm2 baseline pin")
    check(h["per_dm2_bucket"]["baseline_total"]
          == pf["per_dm2_bucket_total"], "I per-db baseline pin")
    # extended configs are never worse (menu superset)
    check(h["per_dm2"]["extended_total"]
          <= h["per_dm2"]["baseline_total"],
          "I per-dm2 extended <= baseline")
    check(h["per_dm2_bucket"]["extended_total"]
          <= h["per_dm2_bucket"]["baseline_total"],
          "I per-db extended <= baseline")
    # part-H published pins (K2389): ext=1 menus reproduce the
    # published extended tables exactly
    check(h["per_dm2"]["extended_total"] == PIN_PH_EXT_DM2,
          "I part-H ext per-dm2 pin")
    check(h["per_dm2_bucket"]["extended_total"] == PIN_PH_EXT_DB,
          "I part-H ext per-db pin")
    # hybrid menus are never worse (menu superset)
    check(h["per_dm2"]["extended2_total"]
          <= h["per_dm2"]["extended_total"],
          "I per-dm2 extended2 <= extended")
    check(h["per_dm2_bucket"]["extended2_total"]
          <= h["per_dm2_bucket"]["extended_total"],
          "I per-db extended2 <= extended")
    check(h["per_dm2"]["extended3_total"]
          <= h["per_dm2"]["extended2_total"],
          "I per-dm2 extended3 <= extended2")
    check(h["per_dm2_bucket"]["extended3_total"]
          <= h["per_dm2_bucket"]["extended2_total"],
          "I per-db extended3 <= extended2")
    check(h["per_dm2"]["extended4_total"]
          <= h["per_dm2"]["extended3_total"],
          "I per-dm2 extended4 <= extended3")
    check(h["per_dm2_bucket"]["extended4_total"]
          <= h["per_dm2_bucket"]["extended3_total"],
          "I per-db extended4 <= extended3")

    # ---- per-pair oracles ----
    oracle_tight = tests + btests + sum_min_all["one"] \
        + sum_min_all["none"]
    oracle_tight_ext = tests + btests + sum_min_all["one"] \
        + sum_min_all_ext["none"]
    oracle_tight_ext2 = tests + btests + sum_min_all["one"] \
        + sum_min_all_ext2["none"]
    oracle_tight_ext3 = tests + btests + sum_min_all["one"] \
        + sum_min_all_ext3["none"]
    oracle_tight_ext4 = tests + btests + sum_min_all["one"] \
        + sum_min_all_ext4["none"]
    oracle_eb = tests + sum_oracle_eb["one"] + sum_oracle_eb["none"]
    oracle_eb_ext = tests + sum_oracle_eb["one"] \
        + sum_oracle_eb_ext["none"]
    oracle_eb_ext2 = tests + sum_oracle_eb["one"] \
        + sum_oracle_eb_ext2["none"]
    oracle_eb_ext3 = tests + sum_oracle_eb["one"] \
        + sum_oracle_eb_ext3["none"]
    oracle_eb_ext4 = tests + sum_oracle_eb["one"] \
        + sum_oracle_eb_ext4["none"]
    check(oracle_tight == pf["oracle_pair_tightened"],
          "I tightened oracle pin")
    check(oracle_eb == pf["oracle_pair_early_brute"],
          "I early-brute oracle pin")
    check(oracle_tight_ext <= oracle_tight,
          "I extended oracle <= published")
    check(oracle_eb_ext <= oracle_eb,
          "I extended eb oracle <= published")
    check(oracle_tight_ext == PIN_PH_ORACLE_TIGHT_EXT,
          "I part-H ext oracle pin")
    check(oracle_eb_ext == PIN_PH_ORACLE_EB_EXT,
          "I part-H ext eb oracle pin")
    check(oracle_tight_ext2 <= oracle_tight_ext,
          "I extended2 oracle <= extended")
    check(oracle_eb_ext2 <= oracle_eb_ext,
          "I extended2 eb oracle <= extended")
    check(oracle_tight_ext3 <= oracle_tight_ext2,
          "I extended3 oracle <= extended2")
    check(oracle_eb_ext3 <= oracle_eb_ext2,
          "I extended3 eb oracle <= extended2")
    check(oracle_tight_ext4 <= oracle_tight_ext3,
          "I extended4 oracle <= extended3")
    check(oracle_eb_ext4 <= oracle_eb_ext3,
          "I extended4 eb oracle <= extended3")
    h["oracles"] = {
        "tightened_published": oracle_tight,
        "tightened_extended": oracle_tight_ext,
        "tightened_extended2": oracle_tight_ext2,
        "tightened_extended3": oracle_tight_ext3,
        "tightened_extended4": oracle_tight_ext4,
        "early_brute_published": oracle_eb,
        "early_brute_extended": oracle_eb_ext,
        "early_brute_extended2": oracle_eb_ext2,
        "early_brute_extended3": oracle_eb_ext3,
        "early_brute_extended4": oracle_eb_ext4}
    return h


# ---------------------------------------------------------------- part J
# A-priori pair features beyond d2 (K2390 next-task (c)).  The
# per-(dm2, d2bucket) ext4 menu leaves 147,563 units to the per-pair
# tight oracle and 234,155 to the early-brute oracle.  This part
# measures how much of that gap finer a-priori grouping recovers,
# using features that are pure O(1) functions of the pair (dx, dy)
# (memoized per d-class; the btest stage computes them already, and
# for brute-all groups they are memoized lookups, counted as 0 units
# - disclosed):
#   g    = gcd(|dx|, |dy|)         (pair geometry)
#   wk   = sign+magnitude bucket of T_hi^lat  (GEN-THIGH closed form,
#          the lattice band half-width; W_THRESH grid below)
#   nbd  = number of binders (1 or 2; tie vs non-tie of s*)
#   d2   = exact squared displacement
#   dcls = sign-canonical displacement class (the finest possible
#          a-priori pair key: walk probes/bchecks are translation
#          invariant given (dx, dy), so the residual of dcls against
#          the per-pair oracle is exactly the D-content heterogeneity
#          that NO a-priori pair feature can see - it is what the
#          coordinator's runtime certificate-candidate selection
#          observes).
# Group keys (all a-priori):
#   db    (dm2, d2bucket)                 [pin: part I ext4]
#   dbg   (dm2, d2bucket, g)
#   dbw   (dm2, d2bucket, wk)
#   dbgw  (dm2, d2bucket, g, wk)
#   dbd   (dm2, d2 exact)
#   full  (dm2, d2, g, wk, nbd)           [complete cheap signature]
#   dcls  (dm2, sign-canonical (dx, dy))  [finest a-priori pair key]
# Every candidate strategy is sound on every pair (resolutions are
# machine-checked against the merged walk; brute is the ground
# truth), so any per-group selection is sound; the tables are census
# fits, not universal constants (disclosed).
W_THRESH = [F(-8), F(-4), F(-2), F(-1), F(-1, 2), F(-1, 4),
            F(0), F(1, 4), F(1, 2), F(1), F(2), F(4), F(8)]


def w_bucket(t_hi):
    """Sign+magnitude bucket of the lattice band half-width T_hi."""
    for wi in range(len(W_THRESH)):
        if t_hi <= W_THRESH[wi]:
            return wi
    return len(W_THRESH)


def cand_family(name):
    if name == "brute":
        return "brute"
    if name == "scan16_brute":
        return "scan16"
    if name.startswith("k="):
        return "staged_k"
    if name.startswith("Bnf=") or name.startswith("Bpf=") \
            or name.startswith("Bhnf=") or name.startswith("Bhpf=") \
            or name.startswith("B="):
        return "budget"
    if name.startswith("Hcnf=") or name.startswith("Hcpf="):
        return "cap"
    return "walk"


# fixed candidate orders (per route); index into the cost vectors
JC_ONE = (["brute", "scan16_brute"]
          + ["k=%d" % k for k in K_D_GRID]
          + ["B=%d" % B for B in B_GRID]
          + ["full_walk"])
JC_NONE = (JC_ONE
           + ["split_nf_walk", "split_pf_walk"]
           + ["Bnf=%d" % B for B in B_GRID]
           + ["Bpf=%d" % B for B in B_GRID]
           + ["hyb_nf_walk", "hyb_pf_walk"]
           + ["Bhnf=%d" % B for B in B_GRID]
           + ["Bhpf=%d" % B for B in B_GRID]
           + ["Hcnf=%d" % C for C in CAP_GRID]
           + ["Hcpf=%d" % C for C in CAP_GRID]
           + ["tight_walk"])
JC_NONE_IDX = {n: i for i, n in enumerate(JC_NONE)}
JC_ONE_IDX = {n: i for i, n in enumerate(JC_ONE)}
assert len(JC_ONE) == 29 and len(JC_NONE) == 104


def part_j(bc, pi):
    """Part J: re-runs the part-I census loop (same walks, same
    soundness checks, J-prefixed labels) and accumulates per-group
    candidate sums for seven a-priori group keys, then measures the
    menu totals, the residual gaps to the per-pair oracles, the
    best-candidate census by feature, and where the residual
    concentrates (per-pair early-brute gap, non-negative by
    construction, machine-checked)."""
    ov = bc["overall"]
    tests = ov["tests"]
    btests = 2 * ov["unresolved"]
    nk = len(K_D_GRID)
    nbg = len(B_GRID)
    ncap = len(CAP_GRID)
    keys = ["db", "dbg", "dbw", "dbgw", "dbd", "full", "dcls"]

    def keyfn(key, dm2, bk, d2, g, wk, nbd, cx, cy):
        if key == "db":
            return (dm2, bk)
        if key == "dbg":
            return (dm2, bk, g)
        if key == "dbw":
            return (dm2, bk, wk)
        if key == "dbgw":
            return (dm2, bk, g, wk)
        if key == "dbd":
            return (dm2, d2)
        if key == "full":
            return (dm2, d2, g, wk, nbd)
        return (dm2, cx, cy)

    groups = {key: {} for key in keys}
    recs = []
    sum_min_one = 0
    sum_min_none = 0
    sum_eb_one = 0
    sum_eb_none = 0
    cnt_both = 0
    cnt_one = 0
    cnt_none = 0
    best_census = {}
    best_wk = {}
    best_g = {}
    best_name = {}
    feat_census = {"g": {}, "wk": {}, "nbd": {}}

    def process(D):
        nonlocal sum_min_one, sum_min_none, sum_eb_one, \
            sum_eb_none, cnt_both, cnt_one, cnt_none
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            wk = w_bucket(info["t_hi"])
            nbd = len(info["binders"])
            bk = d2_bucket(d2)
            if dx > 0 or (dx == 0 and dy > 0):
                cx, cy = dx, dy
            else:
                cx, cy = -dx, -dy
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            feat_census["g"][g] = feat_census["g"].get(g, 0) + 1
            feat_census["wk"][wk] = feat_census["wk"].get(wk, 0) + 1
            feat_census["nbd"][nbd] = \
                feat_census["nbd"].get(nbd, 0) + 1
            if bind_in and refl_in:
                cnt_both += 1
                for key in keys:
                    gk = keyfn(key, dm2, bk, d2, g, wk, nbd,
                               cx, cy)
                    gr = groups[key].setdefault(
                        gk, {"cnt": 0, "brute": 0,
                             "one": [0] * len(JC_ONE),
                             "none": [0] * len(JC_NONE)})
                    gr["cnt"] += 1
                    gr["brute"] += dm2
                recs.append(("both", dm2, d2, bk, g, wk, nbd,
                             cx, cy, 0, None))
                continue
            wR = band_walk(occ, q1, q2, False)
            s16_full, s16_closed = scan16_pair_cost(wR, dm2)
            if bind_in or refl_in:
                if bind_in:
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                trace, walk = routed_walk_trace(
                    occ, q1, q2, known, (kA, kB, kp))
                u = trace["term_cost"]
                ks = [staged_k_cost(trace, dm2, k) for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                check(len(costs) == len(JC_ONE),
                      "J one cost vector length")
                minv = min(costs)
                sum_min_one += minv
                sum_eb_one += min(dm2, 2 + minv)
                cnt_one += 1
                route = "one"
                names = JC_ONE
            else:
                trace_m, walk_m = band_walk_trace(occ, q1, q2)
                u = trace_m["term_cost"]
                tr_nf, w_nf = split_walk_trace(occ, q1, q2, "neg")
                tr_pf, w_pf = split_walk_trace(occ, q1, q2, "pos")
                u_nf = tr_nf["term_cost"]
                u_pf = tr_pf["term_cost"]
                check(w_nf["closed"] == walk_m["closed"],
                      "J nf closed agreement")
                check(w_pf["closed"] == walk_m["closed"],
                      "J pf closed agreement")
                check(tr_nf["term_type"] in ("closed", "certified"),
                      "J nf term type valid")
                check(tr_pf["term_type"] in ("closed", "certified"),
                      "J pf term type valid")
                if not walk_m["closed"]:
                    check(w_nf["hi"] == walk_m["hi"]
                          and w_nf["lo"] == walk_m["lo"],
                          "J nf final extremes agreement")
                    check(w_pf["hi"] == walk_m["hi"]
                          and w_pf["lo"] == walk_m["lo"],
                          "J pf final extremes agreement")
                else:
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_nf["cert"][0],
                                       w_nf["cert"][1])),
                          "J nf cert verify")
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_pf["cert"][0],
                                       w_pf["cert"][1])),
                          "J pf cert verify")
                tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2, "neg")
                tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2, "pos")
                u_hnf = tr_hnf["term_cost"]
                u_hpf = tr_hpf["term_cost"]
                check(w_hnf["closed"] == walk_m["closed"],
                      "J hnf closed agreement")
                check(w_hpf["closed"] == walk_m["closed"],
                      "J hpf closed agreement")
                check(tr_hnf["term_type"] in ("closed", "certified"),
                      "J hnf term type valid")
                check(tr_hpf["term_type"] in ("closed", "certified"),
                      "J hpf term type valid")
                if not walk_m["closed"]:
                    check(w_hnf["hi"] == walk_m["hi"]
                          and w_hnf["lo"] == walk_m["lo"],
                          "J hnf final extremes agreement")
                    check(w_hpf["hi"] == walk_m["hi"]
                          and w_hpf["lo"] == walk_m["lo"],
                          "J hpf final extremes agreement")
                else:
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_hnf["cert"][0],
                                       w_hnf["cert"][1])),
                          "J hnf cert verify")
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_hpf["cert"][0],
                                       w_hpf["cert"][1])),
                          "J hpf cert verify")
                u_hcnf = [0] * ncap
                u_hcpf = [0] * ncap
                for ci in range(ncap):
                    C = CAP_GRID[ci]
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "neg", C)
                    u_hcnf[ci] = tr_c["term_cost"]
                    check(w_c["closed"] == walk_m["closed"],
                          "J hcnf closed agreement")
                    check(tr_c["term_type"] in ("closed",
                                               "certified"),
                          "J hcnf term type valid")
                    if not walk_m["closed"]:
                        check(w_c["hi"] == walk_m["hi"]
                              and w_c["lo"] == walk_m["lo"],
                              "J hcnf final extremes agreement")
                    else:
                        check(verify_cert(Dset, q1, q2,
                                          ("blocker",
                                           w_c["cert"][0],
                                           w_c["cert"][1])),
                              "J hcnf cert verify")
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "pos", C)
                    u_hcpf[ci] = tr_c["term_cost"]
                    check(w_c["closed"] == walk_m["closed"],
                          "J hcpf closed agreement")
                    check(tr_c["term_type"] in ("closed",
                                               "certified"),
                          "J hcpf term type valid")
                    if not walk_m["closed"]:
                        check(w_c["hi"] == walk_m["hi"]
                              and w_c["lo"] == walk_m["lo"],
                              "J hcpf final extremes agreement")
                    else:
                        check(verify_cert(Dset, q1, q2,
                                          ("blocker",
                                           w_c["cert"][0],
                                           w_c["cert"][1])),
                              "J hcpf cert verify")
                tr_t, w_t = tight_band_walk_trace(occ, q1, q2)
                u_t = tr_t["term_cost"]
                check(w_t["closed"] == walk_m["closed"],
                      "J tight closed agreement")
                check(tr_t["term_type"] in ("closed", "certified",
                                            "exhausted"),
                      "J tight term type valid")
                check(u_t <= u, "J tight cost <= merged")
                if walk_m["closed"]:
                    check(w_t["probes"] == walk_m["probes"],
                          "J tight closed probes equal")
                    check(verify_cert(Dset, q1, q2,
                                      ("blocker", w_t["cert"][0],
                                       w_t["cert"][1])),
                          "J tight cert verify")
                else:
                    check(w_t["hi"] == walk_m["hi"]
                          and w_t["lo"] == walk_m["lo"],
                          "J tight final extremes agreement")
                    if walk_m["certified"]:
                        check(w_t["certified_r4"]
                              <= walk_m["certified_r4"],
                              "J tight certifies no later")
                ks = [staged_k_cost(trace_m, dm2, k)
                      for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                costs.append(u_nf)
                costs.append(u_pf)
                costs.extend(u_nf if u_nf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_pf if u_pf <= B else B + dm2
                             for B in B_GRID)
                costs.append(u_hnf)
                costs.append(u_hpf)
                costs.extend(u_hnf if u_hnf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hpf if u_hpf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hcnf)
                costs.extend(u_hcpf)
                costs.append(u_t)
                check(len(costs) == len(JC_NONE),
                      "J none cost vector length")
                minv = min(costs)
                sum_min_none += minv
                sum_eb_none += min(dm2, 2 + minv)
                cnt_none += 1
                route = "none"
                names = JC_NONE
            for key in keys:
                gk = keyfn(key, dm2, bk, d2, g, wk, nbd, cx, cy)
                gr = groups[key].setdefault(
                    gk, {"cnt": 0, "brute": 0,
                         "one": [0] * len(JC_ONE),
                         "none": [0] * len(JC_NONE)})
                gr["cnt"] += 1
                gr["brute"] += dm2
                acc = gr[route]
                for ci2 in range(len(costs)):
                    acc[ci2] += costs[ci2]
            bi2 = min(range(len(costs)),
                      key=lambda i: (costs[i], names[i]))
            bname = names[bi2]
            fam = cand_family(bname)
            best_census[(route, fam)] = \
                best_census.get((route, fam), 0) + 1
            best_wk[(route, fam, wk)] = \
                best_wk.get((route, fam, wk), 0) + 1
            best_g[(route, fam, g)] = \
                best_g.get((route, fam, g), 0) + 1
            best_name[(route, bname)] = \
                best_name.get((route, bname), 0) + 1
            recs.append((route, dm2, d2, bk, g, wk, nbd,
                         cx, cy, minv, costs))

    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed))
        print("part J fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                        ("rows", ROW_ORDER),
                        ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ))
        print("part J family %s done" % name, flush=True)

    # ---- pins against part I ----
    check(cnt_both == ov["route_both"], "J both count pin")
    check(cnt_one == ov["route_hionly"] + ov["route_loonly"],
          "J one count pin")
    check(cnt_none == ov["route_none"], "J none count pin")
    oracle_t = tests + btests + sum_min_one + sum_min_none
    oracle_ebv = tests + sum_eb_one + sum_eb_none
    check(oracle_t == pi["oracles"]["tightened_extended4"],
          "J tight ext4 oracle pin")
    check(oracle_ebv == pi["oracles"]["early_brute_extended4"],
          "J eb ext4 oracle pin")

    # ---- menus per key ----
    menus = {}
    chosen_all = {}
    for key in keys:
        gs = groups[key]
        total = 0
        brute_groups = 0
        brute_pairs = 0
        strat_hist = {}
        sizes = []
        chosen = {}
        for gk in sorted(gs, key=repr):
            gr = gs[gk]
            opt = 2 * gr["cnt"]
            pick = {}
            for rt, names in (("one", JC_ONE), ("none", JC_NONE)):
                acc = gr[rt]
                if any(acc):
                    bi3 = min(range(len(acc)),
                              key=lambda i: (acc[i], names[i]))
                    pick[rt] = (names[bi3], acc[bi3], bi3)
                    opt += acc[bi3]
                    strat_hist[names[bi3]] = \
                        strat_hist.get(names[bi3], 0) + 1
            if gr["brute"] <= opt:
                total += gr["brute"]
                brute_groups += 1
                brute_pairs += gr["cnt"]
                strat_hist["<brute_all>"] = \
                    strat_hist.get("<brute_all>", 0) + 1
                chosen[gk] = None
            else:
                total += opt
                chosen[gk] = pick
            sizes.append(gr["cnt"])
        sizes.sort()
        menus[key] = {
            "groups": len(gs), "route_total": total,
            "total": tests + total,
            "brute_groups": brute_groups,
            "brute_pairs": brute_pairs,
            "median_size": sizes[len(sizes) // 2],
            "min_size": sizes[0],
            "strategy_hist": strat_hist}
        chosen_all[key] = chosen
    check(menus["db"]["total"]
          == pi["per_dm2_bucket"]["extended4_total"],
          "J db menu pin")
    check(menus["db"]["route_total"]
          == pi["per_dm2_bucket"]["extended4_route_total"],
          "J db route pin")
    for key in keys:
        check(menus[key]["total"] <= menus["db"]["total"],
              "J %s <= db" % key)
    check(menus["full"]["total"] <= menus["dbd"]["total"],
          "J full <= dbd")
    check(menus["dcls"]["total"] <= menus["full"]["total"],
          "J dcls <= full")

    # ---- gaps ----
    # The published early-brute oracle (part F / part I ext*)
    # charges NOTHING for BOTH pairs (sum_oracle_eb has routes
    # one/none only), so it is a valid but BOTH-exclusive lower
    # bound; the BOTH-inclusive early-brute lower bound charges
    # each BOTH pair min(dm2, 2) = 2 (btest + O(1) BOTH-BINDER-
    # EMPTY certificate).  The tight oracle is already inclusive
    # (btests = 2 * unresolved covers ALL unresolved pairs).
    oracle_eb_incl = oracle_ebv + 2 * cnt_both
    gaps = {}
    for key in keys:
        gaps[key] = {
            "to_tight": menus[key]["total"] - oracle_t,
            "to_eb": menus[key]["total"] - oracle_ebv,
            "to_eb_incl": menus[key]["total"] - oracle_eb_incl}

    # ---- residual decomposition (early-brute gap, per pair >= 0)----
    def gap_decomp(key):
        gs = groups[key]
        chosen = chosen_all[key]
        agg_route = {}
        agg_wk = {}
        agg_g = {}
        agg_fam = {}
        for rec in recs:
            (route, dm2, d2, bk, g, wk, nbd, cx, cy, minv,
             costs) = rec
            gk = keyfn(key, dm2, bk, d2, g, wk, nbd, cx, cy)
            pick = chosen[gk]
            if pick is None:
                cost = dm2
                fam = "<brute_all>"
            elif route == "both":
                cost = 2
                fam = "<both>"
            else:
                bname, _, bidx = pick[route]
                cost = 2 + costs[bidx]
                fam = cand_family(bname)
            gap = cost - min(dm2, 2 + minv)
            check(gap >= 0, "J eb gap nonneg")
            agg_route[route] = agg_route.get(route, 0) + gap
            agg_wk[wk] = agg_wk.get(wk, 0) + gap
            agg_g[g] = agg_g.get(g, 0) + gap
            agg_fam[fam] = agg_fam.get(fam, 0) + gap
        res = {"by_route": {str(k): v for k, v in
                            sorted(agg_route.items())},
               "by_wk": {str(k): v for k, v in
                         sorted(agg_wk.items())},
               "by_g": {str(k): v for k, v in
                        sorted(agg_g.items())},
               "by_family": {str(k): v for k, v in
                             sorted(agg_fam.items())},
               "sum": sum(agg_route.values())}
        check(res["sum"] == menus[key]["route_total"]
              - (oracle_eb_incl - tests),
              "J %s decomp sum pin" % key)
        return res

    decomp = {"db": gap_decomp("db"), "full": gap_decomp("full"),
              "dcls": gap_decomp("dcls")}

    # ---- output ----
    j = {"counts": {"both": cnt_both, "one": cnt_one,
                    "none": cnt_none},
         "oracles_recheck": {"tight_ext4": oracle_t,
                             "eb_ext4": oracle_ebv,
                             "eb_ext4_incl": oracle_eb_incl,
                             "note": ("published eb oracle charges "
                                      "no BOTH pairs; inclusive "
                                      "adds 2*route_both")},
         "reference": {
             "per_dm2_ext4": pi["per_dm2"]["extended4_total"],
             "tight_oracle": oracle_t,
             "eb_oracle": oracle_ebv},
         "menus": menus,
         "gaps": gaps,
         "gap_decomp_eb": decomp,
         "best_census": {
             "route_fam": {"%s/%s" % (r, f): c
                           for (r, f), c in
                           sorted(best_census.items())},
             "route_fam_wk": {"%s/%s/%d" % (r, f, w): c
                              for (r, f, w), c in
                              sorted(best_wk.items())},
             "route_fam_g": {"%s/%s/%d" % (r, f, gg): c
                             for (r, f, gg), c in
                             sorted(best_g.items())},
             "route_name": {"%s/%s" % (r, n): c
                            for (r, n), c in
                            sorted(best_name.items())}},
         "feature_census": {
             "g": {str(k): v for k, v in
                   sorted(feat_census["g"].items())},
             "wk": {str(k): v for k, v in
                    sorted(feat_census["wk"].items())},
             "nbd": {str(k): v for k, v in
                     sorted(feat_census["nbd"].items())}}}
    return j


# ---------------------------------------------------------------- part K
# FOLDBACK: dcls-table compression (K2392 next-task (b)).  The
# dcls menu (2,143 groups, 2,509,448) is the finest a-priori
# sound configuration but a heavy census fit (median group size
# 26).  Part K measures the size-vs-effect trade-off of
# deploying it in compressed form: the re-fit lattice of 14
# a-priori keys between (dm2) and dcls (K1), fold-back tables
# derived from the dcls decisions by pair-weighted per-route
# plurality vote (K2), fold-back + top-K dcls-override
# exception lists (K3), and deterministic position-split
# cross-validation with a family -> (dm2) -> global fallback
# chain (K4).  Every candidate strategy is sound on every pair
# (part-J verification on the same pairs), so every table
# constructed here is sound; part K re-runs the same census
# loop and pins its aggregates against part J instead of
# repeating the per-pair soundness checks (disclosed).
K_BRUTE = ("brute", None)
K_CERT = ("cert", None)

K_FAMILIES = [
    ("dm2", ("dm2",)),
    ("db", ("dm2", "bk")),
    ("dg", ("dm2", "g")),
    ("dw", ("dm2", "wk")),
    ("dgw", ("dm2", "g", "wk")),
    ("dbg", ("dm2", "bk", "g")),
    ("dbw", ("dm2", "bk", "wk")),
    ("dbgw", ("dm2", "bk", "g", "wk")),
    ("dbd", ("dm2", "d2")),
    ("ddg", ("dm2", "d2", "g")),
    ("ddw", ("dm2", "d2", "wk")),
    ("ddgw", ("dm2", "d2", "g", "wk")),
    ("full", ("dm2", "d2", "g", "wk", "nbd")),
    ("dcls", ("dm2", "cx", "cy")),
]
K_FAM_FEATS = dict(K_FAMILIES)
# refinement partial order (finer, coarser) - machine-checked
K_REFINES = [
    ("db", "dm2"), ("dg", "dm2"), ("dw", "dm2"),
    ("dbg", "db"), ("dbg", "dg"), ("dbw", "db"), ("dbw", "dw"),
    ("dgw", "dg"), ("dgw", "dw"),
    ("dbgw", "dbg"), ("dbgw", "dbw"), ("dbgw", "dgw"),
    ("dbd", "db"),
    ("ddg", "dbd"), ("ddg", "dg"),
    ("ddw", "dbd"), ("ddw", "dw"),
    ("ddgw", "ddg"), ("ddgw", "ddw"), ("ddgw", "dgw"),
    ("full", "ddgw"),
    ("dcls", "full"),
]
# exception-list bases and the K grid (dcls-group overrides)
K_EXC_BASES = ["db", "dbg", "dbgw", "dbd"]
K_EXC_KS = [0, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 1500,
            2143]
# position-split CV: mod2 on seven families, mod5 on five
K_CV_MOD2 = ["dm2", "db", "dbg", "dbgw", "dbd", "full", "dcls"]
K_CV_MOD5 = ["db", "dbg", "dbd", "full", "dcls"]


def k_keyfn(feats, dm2, bk, d2, g, wk, nbd, cx, cy):
    vals = {"dm2": dm2, "bk": bk, "d2": d2, "g": g,
            "wk": wk, "nbd": nbd, "cx": cx, "cy": cy}
    out = []
    for f in feats:
        out.append(vals[f])
    return tuple(out)


def k_rec_key(feats, rec):
    # rec = (pid, route, dm2, d2, bk, g, wk, nbd, cx, cy,
    #        costs, minv)
    return k_keyfn(feats, rec[2], rec[4], rec[3], rec[5],
                   rec[6], rec[7], rec[8], rec[9])


def k_group_decision(gr):
    """Decision dict route -> (name, idx) from a group
    accumulator {cnt, brute, one[29], none[104]}; brute_all
    semantics identical to the part-J menu accounting (opt =
    2*cnt + per-route argmin sums over routes with any(acc);
    brute iff brute <= opt).  A non-brute decision covers
    exactly the routes the group has pairs of (a route with
    pairs always has costs[0] = dm2 >= 1 > 0 in its acc, so
    any(acc) is True); both-route pairs pay 2 via the O(1)
    BOTH-BINDER-EMPTY certificate."""
    opt = 2 * gr["cnt"]
    dec = {}
    for rt, names in (("one", JC_ONE), ("none", JC_NONE)):
        acc = gr[rt]
        if any(acc):
            bi = min(range(len(acc)),
                    key=lambda i: (acc[i], names[i]))
            dec[rt] = (names[bi], bi)
            opt += acc[bi]
    if gr["brute"] <= opt:
        return {"one": K_BRUTE, "none": K_BRUTE,
                "both": K_BRUTE}
    dec["both"] = K_CERT
    return dec


def k_pair_cost(rec, dec):
    """Cost of one pair under a decision dict (part-J menu
    accounting: brute pays dm2; otherwise 2 (btest) per pair
    plus the config cost; both-route pairs pay 2).  The route
    must be covered by the decision (caller-checked)."""
    d = dec.get(rec[1])
    if d is None:
        return 2
    name = d[0]
    if name == "brute":
        return rec[2]
    if name == "cert":
        return 2
    return 2 + rec[10][d[1]]


def part_k(bc, pj):
    """Part K: fold-back compression of the dcls table, the
    exception-list curves, and position-split cross-validation
    (K2392 next-task (b))."""
    ov = bc["overall"]
    tests = ov["tests"]
    btests = 2 * ov["unresolved"]
    nk_one = len(JC_ONE)
    nk_none = len(JC_NONE)

    # ---- census loop (same walks as part J, aggregates pinned)----
    k_recs = []
    k_cnt = {"both": 0, "one": 0, "none": 0}
    k_sum_min = {"one": 0, "none": 0}
    k_sum_eb = {"one": 0, "none": 0}

    def process(D, pid):
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            wk = w_bucket(info["t_hi"])
            nbd = len(info["binders"])
            bk = d2_bucket(d2)
            if dx > 0 or (dx == 0 and dy > 0):
                cx, cy = dx, dy
            else:
                cx, cy = -dx, -dy
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in and refl_in:
                k_cnt["both"] += 1
                k_recs.append((pid, "both", dm2, d2, bk, g, wk,
                               nbd, cx, cy, None, 0))
                continue
            wR = band_walk(occ, q1, q2, False)
            s16_full, s16_closed = scan16_pair_cost(wR, dm2)
            if bind_in or refl_in:
                if bind_in:
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                trace, walk = routed_walk_trace(
                    occ, q1, q2, known, (kA, kB, kp))
                u = trace["term_cost"]
                ks = [staged_k_cost(trace, dm2, k)
                      for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                check(len(costs) == nk_one,
                      "K one cost vector length")
                minv = min(costs)
                k_sum_min["one"] += minv
                k_sum_eb["one"] += min(dm2, 2 + minv)
                k_cnt["one"] += 1
                route = "one"
            else:
                trace_m, walk_m = band_walk_trace(occ, q1, q2)
                u = trace_m["term_cost"]
                tr_nf, w_nf = split_walk_trace(occ, q1, q2,
                                               "neg")
                tr_pf, w_pf = split_walk_trace(occ, q1, q2,
                                               "pos")
                u_nf = tr_nf["term_cost"]
                u_pf = tr_pf["term_cost"]
                tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2,
                                                   "neg")
                tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2,
                                                   "pos")
                u_hnf = tr_hnf["term_cost"]
                u_hpf = tr_hpf["term_cost"]
                u_hcnf = [0] * len(CAP_GRID)
                u_hcpf = [0] * len(CAP_GRID)
                for ci in range(len(CAP_GRID)):
                    C = CAP_GRID[ci]
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "neg", C)
                    u_hcnf[ci] = tr_c["term_cost"]
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "pos", C)
                    u_hcpf[ci] = tr_c["term_cost"]
                tr_t, w_t = tight_band_walk_trace(occ, q1, q2)
                u_t = tr_t["term_cost"]
                ks = [staged_k_cost(trace_m, dm2, k)
                      for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                costs.append(u_nf)
                costs.append(u_pf)
                costs.extend(u_nf if u_nf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_pf if u_pf <= B else B + dm2
                             for B in B_GRID)
                costs.append(u_hnf)
                costs.append(u_hpf)
                costs.extend(u_hnf if u_hnf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hpf if u_hpf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hcnf)
                costs.extend(u_hcpf)
                costs.append(u_t)
                check(len(costs) == nk_none,
                      "K none cost vector length")
                minv = min(costs)
                k_sum_min["none"] += minv
                k_sum_eb["none"] += min(dm2, 2 + minv)
                k_cnt["none"] += 1
                route = "none"
            k_recs.append((pid, route, dm2, d2, bk, g, wk,
                           nbd, cx, cy, costs, minv))

    pid = 0
    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed), pid)
            pid += 1
        print("part K fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ), pid)
            pid += 1
        print("part K family %s done" % name, flush=True)
    check(pid == 229, "K position count 229")
    check(k_cnt["both"] == pj["counts"]["both"], "K both pin")
    check(k_cnt["one"] == pj["counts"]["one"], "K one pin")
    check(k_cnt["none"] == pj["counts"]["none"], "K none pin")
    check(tests + btests + k_sum_min["one"] + k_sum_min["none"]
          == pj["oracles_recheck"]["tight_ext4"],
          "K tight oracle pin")
    check(tests + k_sum_eb["one"] + k_sum_eb["none"]
          == pj["oracles_recheck"]["eb_ext4"],
          "K eb oracle pin")

    # ---- K1: re-fit lattice ----
    def build_groups(feats):
        groups = {}
        for rec in k_recs:
            gk = k_rec_key(feats, rec)
            gr = groups.setdefault(gk, {"cnt": 0, "brute": 0,
                                        "one": [0] * nk_one,
                                        "none": [0] * nk_none})
            gr["cnt"] += 1
            gr["brute"] += rec[2]
            rt = rec[1]
            if rt != "both":
                acc = gr[rt]
                cs = rec[10]
                for i in range(len(cs)):
                    acc[i] += cs[i]
        return groups

    lattice = {}
    dcls_decs = None
    for fam, feats in K_FAMILIES:
        groups = build_groups(feats)
        decisions = {}
        for gk in sorted(groups, key=repr):
            decisions[gk] = k_group_decision(groups[gk])
        route_total = 0
        for rec in k_recs:
            dec = decisions[k_rec_key(feats, rec)]
            check(rec[1] in dec, "K %s route covered" % fam)
            route_total += k_pair_cost(rec, dec)
        sizes = sorted(gr["cnt"] for gr in groups.values())
        brute_groups = sum(1 for dec in decisions.values()
                           if dec["both"] == K_BRUTE)
        lattice[fam] = {
            "groups": len(groups),
            "median_size": sizes[len(sizes) // 2],
            "route_total": route_total,
            "total": tests + route_total,
            "brute_groups": brute_groups}
        if fam == "dcls":
            dcls_decs = decisions
    for key in ("db", "dbg", "dbw", "dbgw", "dbd", "full",
                "dcls"):
        check(lattice[key]["total"] == pj["menus"][key]["total"],
              "K %s menu total pin" % key)
        check(lattice[key]["groups"]
              == pj["menus"][key]["groups"],
              "K %s groups pin" % key)
        check(lattice[key]["median_size"]
              == pj["menus"][key]["median_size"],
              "K %s median pin" % key)
        check(lattice[key]["brute_groups"]
              == pj["menus"][key]["brute_groups"],
              "K %s brute groups pin" % key)
    for fin, coa in K_REFINES:
        check(lattice[fin]["total"] <= lattice[coa]["total"],
              "K refit %s <= %s" % (fin, coa))

    # ---- K2: fold-back from the dcls decisions ----
    def foldback(feats):
        votes = {}
        for rec in k_recs:
            dgk = (rec[2], rec[8], rec[9])
            name = dcls_decs[dgk][rec[1]][0]
            fk = k_rec_key(feats, rec)
            rv = votes.setdefault(fk, {})
            w = rv.setdefault(rec[1], {})
            w[name] = w.get(name, 0) + 1
        fb = {}
        for fk in sorted(votes, key=repr):
            rv = votes[fk]
            dec = {}
            for rt in sorted(rv):
                cnts = rv[rt]
                name = min(cnts.items(),
                           key=lambda kv: (-kv[1], kv[0]))[0]
                if name == "brute":
                    dec[rt] = K_BRUTE
                elif name == "cert":
                    dec[rt] = K_CERT
                else:
                    idx = (JC_ONE_IDX if rt == "one"
                           else JC_NONE_IDX)[name]
                    dec[rt] = (name, idx)
            fb[fk] = dec
        return fb

    foldbacks = {}
    fb_tables = {}
    for fam, feats in K_FAMILIES:
        fb = foldback(feats)
        fb_tables[fam] = fb
        route_total = 0
        for rec in k_recs:
            dec = fb[k_rec_key(feats, rec)]
            check(rec[1] in dec, "K fb %s route covered" % fam)
            route_total += k_pair_cost(rec, dec)
        foldbacks[fam] = {
            "entries": len(fb),
            "route_total": route_total,
            "total": tests + route_total}
        check(len(fb) == lattice[fam]["groups"],
              "K fb %s entries == groups" % fam)
        check(route_total >= lattice[fam]["route_total"],
              "K foldback %s >= refit" % fam)
    check(foldbacks["dcls"]["route_total"]
          == lattice["dcls"]["route_total"],
          "K foldback dcls == refit dcls")

    # ---- dcls strategy vocabulary ----
    vocab_one = {}
    vocab_none = {}
    brute_all_groups = 0
    for gk in sorted(dcls_decs, key=repr):
        dec = dcls_decs[gk]
        if dec["both"] == K_BRUTE:
            brute_all_groups += 1
            continue
        if "one" in dec:
            n = dec["one"][0]
            vocab_one[n] = vocab_one.get(n, 0) + 1
        if "none" in dec:
            n = dec["none"][0]
            vocab_none[n] = vocab_none.get(n, 0) + 1

    # ---- K3: fold-back + top-K dcls overrides ----
    def k_for_frac(items, total_saving, frac_num, frac_den):
        if total_saving <= 0:
            return 0
        target = total_saving * frac_num
        acc = 0
        for i, t in enumerate(items):
            acc += t[0]
            if acc * frac_den >= target:
                return i + 1
        return len(items)

    exceptions = {}
    for base in K_EXC_BASES:
        feats = K_FAM_FEATS[base]
        fb = fb_tables[base]
        sav = {}
        for rec in k_recs:
            dgk = (rec[2], rec[8], rec[9])
            s = sav.setdefault(dgk, [0, 0])
            s[0] += k_pair_cost(rec, fb[k_rec_key(feats, rec)])
            s[1] += k_pair_cost(rec, dcls_decs[dgk])
        items = [(s[0] - s[1], dgk)
                 for dgk, s in sav.items()]
        items.sort(key=lambda t: (-t[0], repr(t[1])))
        total_saving = sum(t[0] for t in items)
        check(total_saving >= 0,
              "K exc %s total saving nonneg" % base)
        check(foldbacks[base]["route_total"] - total_saving
              == lattice["dcls"]["route_total"],
              "K exc %s full-override pin" % base)
        pos = sum(1 for t in items if t[0] > 0)
        curve = []
        run = 0
        Ki = 0
        for K in K_EXC_KS:
            if K > len(items):
                K = len(items)
            while Ki < K:
                run += items[Ki][0]
                Ki += 1
            curve.append({
                "K": K,
                "route_total":
                    foldbacks[base]["route_total"] - run,
                "entries": len(fb) + K})
        for i in range(1, len(curve)):
            if curve[i]["K"] <= pos:
                check(curve[i]["route_total"]
                      <= curve[i - 1]["route_total"],
                      "K exc %s curve monotone" % base)
        exceptions[base] = {
            "base_entries": len(fb),
            "foldback_route_total":
                foldbacks[base]["route_total"],
            "dcls_route_total":
                lattice["dcls"]["route_total"],
            "total_saving": total_saving,
            "positive_groups": pos,
            "k_for_50pct": k_for_frac(items, total_saving,
                                      1, 2),
            "k_for_90pct": k_for_frac(items, total_saving,
                                      9, 10),
            "curve": curve}

    # ---- K4: position-split cross-validation ----
    def bucket_groups(feats, m):
        acc = {}
        for rec in k_recs:
            gk = k_rec_key(feats, rec)
            key = (rec[0] % m, gk)
            gr = acc.setdefault(key, {"cnt": 0, "brute": 0,
                                      "one": [0] * nk_one,
                                      "none": [0] * nk_none})
            gr["cnt"] += 1
            gr["brute"] += rec[2]
            rt = rec[1]
            if rt != "both":
                a = gr[rt]
                cs = rec[10]
                for i in range(len(cs)):
                    a[i] += cs[i]
        return acc

    def groups_total(acc):
        tot = {}
        for (hh, gk), gr in acc.items():
            o = tot.setdefault(gk, {"cnt": 0, "brute": 0,
                                    "one": [0] * nk_one,
                                    "none": [0] * nk_none})
            o["cnt"] += gr["cnt"]
            o["brute"] += gr["brute"]
            for i in range(nk_one):
                o["one"][i] += gr["one"][i]
            for i in range(nk_none):
                o["none"][i] += gr["none"][i]
        return tot

    def train_from_total(tot, acc, h):
        """Train groups for fold h = total minus bucket h."""
        train = {}
        for gk, o in tot.items():
            gr = acc.get((h, gk))
            if gr is None:
                train[gk] = o
                continue
            t = {"cnt": o["cnt"] - gr["cnt"],
                 "brute": o["brute"] - gr["brute"],
                 "one": [a - b for a, b in zip(o["one"],
                                               gr["one"])],
                 "none": [a - b for a, b in zip(o["none"],
                                                gr["none"])]}
            if t["cnt"] > 0:
                train[gk] = t
        return train

    def decisions_of(groups):
        return {gk: k_group_decision(gr)
                for gk, gr in groups.items()}

    cv = {}
    for split, m, fams in (("mod2", 2, K_CV_MOD2),
                           ("mod5", 5, K_CV_MOD5)):
        acc_dm2 = bucket_groups(("dm2",), m)
        tot_dm2 = groups_total(acc_dm2)
        acc_glob = {}
        for rec in k_recs:
            h = rec[0] % m
            gr = acc_glob.setdefault(
                h, {"cnt": 0, "brute": 0,
                    "one": [0] * nk_one,
                    "none": [0] * nk_none})
            gr["cnt"] += 1
            gr["brute"] += rec[2]
            rt = rec[1]
            if rt != "both":
                a = gr[rt]
                cs = rec[10]
                for i in range(len(cs)):
                    a[i] += cs[i]
        glob_tot = {"cnt": 0, "brute": 0,
                    "one": [0] * nk_one,
                    "none": [0] * nk_none}
        for h, gr in acc_glob.items():
            glob_tot["cnt"] += gr["cnt"]
            glob_tot["brute"] += gr["brute"]
            for i in range(nk_one):
                glob_tot["one"][i] += gr["one"][i]
            for i in range(nk_none):
                glob_tot["none"][i] += gr["none"][i]
        split_out = {}
        for fam in fams:
            feats = K_FAM_FEATS[fam]
            acc = bucket_groups(feats, m)
            tot = groups_total(acc)
            folds = []
            cost_sum = 0
            refit_sum = 0
            for h in range(m):
                dec_fam = decisions_of(
                    train_from_total(tot, acc, h))
                dec_dm2 = decisions_of(
                    train_from_total(tot_dm2, acc_dm2, h))
                gr_h = acc_glob.get(h)
                gt = {"cnt": glob_tot["cnt"],
                      "brute": glob_tot["brute"],
                      "one": list(glob_tot["one"]),
                      "none": list(glob_tot["none"])}
                if gr_h is not None:
                    gt["cnt"] -= gr_h["cnt"]
                    gt["brute"] -= gr_h["brute"]
                    for i in range(nk_one):
                        gt["one"][i] -= gr_h["one"][i]
                    for i in range(nk_none):
                        gt["none"][i] -= gr_h["none"][i]
                dec_glob = k_group_decision(gt)
                cost = 0
                pairs = 0
                fb_usage = [0, 0, 0]
                test_groups = {gk: gr for (hh, gk), gr
                               in acc.items() if hh == h}
                dec_test = decisions_of(test_groups)
                rcost = 0
                for rec in k_recs:
                    if rec[0] % m != h:
                        continue
                    pairs += 1
                    rt = rec[1]
                    dec = dec_fam.get(k_rec_key(feats, rec))
                    lvl = 0
                    if dec is None or rt not in dec:
                        dec = dec_dm2.get(rec[2])
                        lvl = 1
                        if dec is None or rt not in dec:
                            dec = dec_glob
                            lvl = 2
                    check(rt in dec,
                          "K cv %s/%s/%d covered"
                          % (split, fam, h))
                    cost += k_pair_cost(rec, dec)
                    fb_usage[lvl] += 1
                    dt = dec_test[k_rec_key(feats, rec)]
                    check(rt in dt,
                          "K cv %s/%s/%d refit covered"
                          % (split, fam, h))
                    rcost += k_pair_cost(rec, dt)
                check(cost >= rcost,
                      "K cv %s/%s/%d lower bound"
                      % (split, fam, h))
                folds.append({"fold": h, "test_pairs": pairs,
                              "test_cost": cost,
                              "refit_test_cost": rcost,
                              "fallback": fb_usage})
                cost_sum += cost
                refit_sum += rcost
            split_out[fam] = {
                "test_cost_sum": cost_sum,
                "refit_test_sum": refit_sum,
                "generalization_loss": cost_sum - refit_sum,
                "folds": folds}
        cv[split] = split_out

    # ---- output ----
    k = {"lattice": lattice,
         "foldback": foldbacks,
         "dcls_vocabulary": {
             "brute_all_groups": brute_all_groups,
             "one": {n: c for n, c in sorted(vocab_one.items())},
             "none": {n: c for n, c
                      in sorted(vocab_none.items())},
             "distinct_one": len(vocab_one),
             "distinct_none": len(vocab_none)},
         "exceptions": exceptions,
         "cv": cv,
         "reference": {
             "tests": tests,
             "tight_oracle":
                 pj["oracles_recheck"]["tight_ext4"],
             "db_route_total": lattice["db"]["route_total"],
             "dcls_route_total":
                 lattice["dcls"]["route_total"],
             "db_minus_dcls":
                 lattice["db"]["route_total"]
                 - lattice["dcls"]["route_total"]}}
    return k


# ---------------------------------------------------------------- part L
# EXC-RULE: non-hindsight selection of the exception list
# (K2394 next-task (c)).  The K2394 exception list ranks dcls
# groups by their MEASURED pair-weighted saving s(G) = fb cost
# minus dcls cost (hindsight: a census fit).  Part L measures
# which A-PRIORI features of a dcls group predict s(G) > 0,
# how much of the hindsight saving a non-hindsight selection
# rule recovers, and - the honest question - whether exception
# deployment generalizes out-of-sample:
#
#   L1 SAVINGS CENSUS: per-dcls-group saving for the four
#      exception bases, pinned against the part-K exception
#      curves (total saving, positive groups, full-override
#      identity, K50/K90, the whole curve).
#
#   L2 FEATURE DECOMPOSITION: exact-Fraction one-way
#      between-group SS decomposition of the saving on the
#      a-priori features of the dcls key (dm2, d2 exact,
#      d2bucket, g, wk, nbd; wk/nbd aggregated as pair-weighted
#      modes because t_hi is sign-sensitive while the dcls key
#      is sign-canonical) plus census-shape features (group
#      size, route mix, dcls brute flag); per-value strata
#      tables; deterministic greedy forward selection.
#
#   L3 RULE CURVES: exception curves for non-hindsight
#      rankings (feature cell means, single features, group
#      size) against the hindsight curve: value at the
#      hindsight entry count, argmin over the K grid, and the
#      predicted-positive (pred > 0) deployment.
#
#   L4 POSITION-SPLIT CV: full train-fit pipeline evaluated on
#      held-out positions.  L4A: fold-back base (train dcls
#      decisions -> train fold-back -> train savings ->
#      selection rule).  L4B: re-fit base (train re-fit
#      coarse table instead of the fold-back), whose base-only
#      fold costs pin against the part-K CV folds.  Every
#      variant is checked against the test-fold re-fit dcls
#      lower bound per fold (any fb+override or re-fit+override
#      pipeline defines a dcls-keyed table, so test re-fit dcls
#      is a per-fold lower bound).
#
# Every candidate strategy is sound on every pair (part-J
# verification on the same pairs), so every table constructed
# here is sound; CV measures cost only, never correctness.
L_BASES = ["db", "dbg", "dbgw", "dbd"]
L_CV_BASES = ["db", "dbg"]
L_CV_SPLITS = (("mod2", 2), ("mod5", 5))
L_KS = K_EXC_KS
L_ONEWAY_FEATS = ["dm2", "d2", "bk", "g", "wk", "nbd", "cnt",
                  "brute"]
L_STRATA_FEATS = ["g", "wk", "bk", "nbd", "brute"]
L_FWD_CANDS = ["dm2", "d2", "bk", "g", "wk", "nbd", "cnt"]
L_RANK_FEATS = ["cnt", "dm2", "d2", "g", "wk"]
L_MEAN_SETS = [("dm2", "bk"), ("dm2",), ("bk",), ("g",),
               ("wk",), ("dm2", "g"), ("bk", "g"), ("g", "wk")]
L_CV_MEAN_SETS = [("dm2", "bk"), ("dm2",), ("bk",), ("g",),
                  ("wk",)]


def l_frac_str(fr):
    """Exact Fraction serialization for the JSON log."""
    return "%d/%d" % (fr.numerator, fr.denominator)


def l_build_groups(feats, rs):
    groups = {}
    for rec in rs:
        gk = k_rec_key(feats, rec)
        gr = groups.setdefault(gk, {"cnt": 0, "brute": 0,
                                    "one": [0] * len(JC_ONE),
                                    "none": [0] * len(JC_NONE)})
        gr["cnt"] += 1
        gr["brute"] += rec[2]
        rt = rec[1]
        if rt != "both":
            acc = gr[rt]
            cs = rec[10]
            for i in range(len(cs)):
                acc[i] += cs[i]
    return groups


def l_decisions_of(groups):
    return {gk: k_group_decision(gr) for gk, gr in groups.items()}


def l_foldback(feats, rs, dcls_decs):
    """Pair-weighted per-route plurality fold-back (part-K
    semantics, parameterized by the record set)."""
    votes = {}
    for rec in rs:
        dgk = (rec[2], rec[8], rec[9])
        name = dcls_decs[dgk][rec[1]][0]
        fk = k_rec_key(feats, rec)
        rv = votes.setdefault(fk, {})
        w = rv.setdefault(rec[1], {})
        w[name] = w.get(name, 0) + 1
    fb = {}
    for fk in sorted(votes, key=repr):
        rv = votes[fk]
        dec = {}
        for rt in sorted(rv):
            cnts = rv[rt]
            name = min(cnts.items(),
                       key=lambda kv: (-kv[1], kv[0]))[0]
            if name == "brute":
                dec[rt] = K_BRUTE
            elif name == "cert":
                dec[rt] = K_CERT
            else:
                idx = (JC_ONE_IDX if rt == "one"
                       else JC_NONE_IDX)[name]
                dec[rt] = (name, idx)
        fb[fk] = dec
    return fb


def l_table_cost(rs, feats, table):
    tot = 0
    for rec in rs:
        tot += k_pair_cost(rec, table[k_rec_key(feats, rec)])
    return tot


def l_pair_agg(rs):
    """Per-dcls-group pair-weighted aggregates (wk/nbd modes
    and route mix)."""
    agg = {}
    for rec in rs:
        dgk = (rec[2], rec[8], rec[9])
        a = agg.setdefault(dgk, {"wk": {}, "nbd": {}, "one": 0,
                                 "none": 0, "both": 0})
        a["wk"][rec[6]] = a["wk"].get(rec[6], 0) + 1
        a["nbd"][rec[7]] = a["nbd"].get(rec[7], 0) + 1
        a[rec[1]] += 1
    return agg


def l_group_feats(dgk, agg, dcls_decs):
    """A-priori + census-shape features of one dcls group."""
    dm2, cx, cy = dgk
    d2 = cx * cx + cy * cy
    a = agg.get(dgk)
    out = {"dm2": dm2, "d2": d2, "bk": d2_bucket(d2),
           "g": gcd(cx, cy)}
    if a is None:
        out["wk"] = -1
        out["nbd"] = -1
        out["cnt"] = 0
        out["one"] = 0
        out["none"] = 0
        out["both"] = 0
    else:
        out["wk"] = min(a["wk"].items(),
                        key=lambda kv: (-kv[1], kv[0]))[0]
        out["nbd"] = min(a["nbd"].items(),
                         key=lambda kv: (-kv[1], kv[0]))[0]
        out["cnt"] = a["one"] + a["none"] + a["both"]
        out["one"] = a["one"]
        out["none"] = a["none"]
        out["both"] = a["both"]
    out["brute"] = 1 if (dgk in dcls_decs
                         and dcls_decs[dgk]["both"] == K_BRUTE) \
        else 0
    return out


def part_l(bc, pj, pk):
    """Part L: non-hindsight exception selection (K2394
    next-task (c))."""
    ov = bc["overall"]
    tests = ov["tests"]
    btests = 2 * ov["unresolved"]
    nk_one = len(JC_ONE)
    nk_none = len(JC_NONE)

    # ---- census loop (same walks as part K, aggregates
    # pinned against part J / part K) ----
    l_recs = []
    l_cnt = {"both": 0, "one": 0, "none": 0}
    l_sum_min = {"one": 0, "none": 0}
    l_sum_eb = {"one": 0, "none": 0}

    def process(D, pid):
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            wk = w_bucket(info["t_hi"])
            nbd = len(info["binders"])
            bk = d2_bucket(d2)
            if dx > 0 or (dx == 0 and dy > 0):
                cx, cy = dx, dy
            else:
                cx, cy = -dx, -dy
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in and refl_in:
                l_cnt["both"] += 1
                l_recs.append((pid, "both", dm2, d2, bk, g, wk,
                               nbd, cx, cy, None, 0))
                continue
            wR = band_walk(occ, q1, q2, False)
            s16_full, s16_closed = scan16_pair_cost(wR, dm2)
            if bind_in or refl_in:
                if bind_in:
                    known = "hi"
                    kp = next(p for p in hi_pts if p in Dset)
                else:
                    known = "lo"
                    kp = next(p for p in lo_pts if p in Dset)
                kA = A_of(q1, q2, kp)
                kB = B_of(q1, v, kp)
                trace, walk = routed_walk_trace(
                    occ, q1, q2, known, (kA, kB, kp))
                u = trace["term_cost"]
                ks = [staged_k_cost(trace, dm2, k)
                      for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                check(len(costs) == nk_one,
                      "L one cost vector length")
                minv = min(costs)
                l_sum_min["one"] += minv
                l_sum_eb["one"] += min(dm2, 2 + minv)
                l_cnt["one"] += 1
                route = "one"
            else:
                trace_m, walk_m = band_walk_trace(occ, q1, q2)
                u = trace_m["term_cost"]
                tr_nf, w_nf = split_walk_trace(occ, q1, q2,
                                               "neg")
                tr_pf, w_pf = split_walk_trace(occ, q1, q2,
                                               "pos")
                u_nf = tr_nf["term_cost"]
                u_pf = tr_pf["term_cost"]
                tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2,
                                                   "neg")
                tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2,
                                                   "pos")
                u_hnf = tr_hnf["term_cost"]
                u_hpf = tr_hpf["term_cost"]
                u_hcnf = [0] * len(CAP_GRID)
                u_hcpf = [0] * len(CAP_GRID)
                for ci in range(len(CAP_GRID)):
                    C = CAP_GRID[ci]
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "neg", C)
                    u_hcnf[ci] = tr_c["term_cost"]
                    tr_c, w_c = hybrid_walk_trace(
                        occ, q1, q2, "pos", C)
                    u_hcpf[ci] = tr_c["term_cost"]
                tr_t, w_t = tight_band_walk_trace(occ, q1, q2)
                u_t = tr_t["term_cost"]
                ks = [staged_k_cost(trace_m, dm2, k)
                      for k in K_D_GRID]
                costs = [dm2, s16_full]
                costs.extend(ks)
                costs.extend(u if u <= B else B + dm2
                             for B in B_GRID)
                costs.append(u)
                costs.append(u_nf)
                costs.append(u_pf)
                costs.extend(u_nf if u_nf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_pf if u_pf <= B else B + dm2
                             for B in B_GRID)
                costs.append(u_hnf)
                costs.append(u_hpf)
                costs.extend(u_hnf if u_hnf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hpf if u_hpf <= B else B + dm2
                             for B in B_GRID)
                costs.extend(u_hcnf)
                costs.extend(u_hcpf)
                costs.append(u_t)
                check(len(costs) == nk_none,
                      "L none cost vector length")
                minv = min(costs)
                l_sum_min["none"] += minv
                l_sum_eb["none"] += min(dm2, 2 + minv)
                l_cnt["none"] += 1
                route = "none"
            l_recs.append((pid, route, dm2, d2, bk, g, wk,
                           nbd, cx, cy, costs, minv))

    pid = 0
    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed), pid)
            pid += 1
        print("part L fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ), pid)
            pid += 1
        print("part L family %s done" % name, flush=True)
    check(pid == 229, "L position count 229")
    check(l_cnt["both"] == pj["counts"]["both"], "L both pin")
    check(l_cnt["one"] == pj["counts"]["one"], "L one pin")
    check(l_cnt["none"] == pj["counts"]["none"], "L none pin")
    check(tests + btests + l_sum_min["one"] + l_sum_min["none"]
          == pk["reference"]["tight_oracle"], "L tight oracle pin")
    check(tests + l_sum_eb["one"] + l_sum_eb["none"]
          == pj["oracles_recheck"]["eb_ext4"], "L eb oracle pin")

    # ---- L1: savings census per base ----
    dcls_groups = l_build_groups(("dm2", "cx", "cy"), l_recs)
    dcls_decs = l_decisions_of(dcls_groups)
    dcls_rt = l_table_cost(l_recs, ("dm2", "cx", "cy"), dcls_decs)
    check(dcls_rt == pk["lattice"]["dcls"]["route_total"],
          "L1 dcls route_total pin")
    l_agg = l_pair_agg(l_recs)
    l_gfeat = {dgk: l_group_feats(dgk, l_agg, dcls_decs)
               for dgk in dcls_groups}

    l1 = {}
    l_sav = {}
    l_fb = {}
    for base in L_BASES:
        feats = K_FAM_FEATS[base]
        fb = l_foldback(feats, l_recs, dcls_decs)
        l_fb[base] = fb
        fb_rt = l_table_cost(l_recs, feats, fb)
        check(fb_rt == pk["foldback"][base]["route_total"],
              "L1 fb %s route_total pin" % base)
        sav = {}
        for rec in l_recs:
            dgk = (rec[2], rec[8], rec[9])
            s = sav.setdefault(dgk, [0, 0])
            s[0] += k_pair_cost(rec, fb[k_rec_key(feats, rec)])
            s[1] += k_pair_cost(rec, dcls_decs[dgk])
        l_sav[base] = sav
        total_saving = sum(s[0] - s[1] for s in sav.values())
        pos = sum(1 for s in sav.values() if s[0] - s[1] > 0)
        exc = pk["exceptions"][base]
        check(total_saving == exc["total_saving"],
              "L1 %s total saving pin" % base)
        check(pos == exc["positive_groups"],
              "L1 %s positive groups pin" % base)
        check(fb_rt - total_saving == dcls_rt,
              "L1 %s full-override pin" % base)
        # hindsight curve reproduction (part-K pin)
        items = sorted(((s[0] - s[1], dgk)
                        for dgk, s in sav.items()),
                       key=lambda t: (-t[0], repr(t[1])))
        curve = []
        run = 0
        Ki = 0
        for K in L_KS:
            KK = K if K <= len(items) else len(items)
            while Ki < KK:
                run += items[Ki][0]
                Ki += 1
            curve.append({"K": KK,
                          "route_total": fb_rt - run,
                          "entries": len(fb) + KK})
        for i, c in enumerate(curve):
            check(c["route_total"]
                  == exc["curve"][i]["route_total"],
                  "L1 %s curve pin %d" % (base, i))
            check(c["entries"] == exc["curve"][i]["entries"],
                  "L1 %s curve entries pin %d" % (base, i))
        # K50 / K90 reproduction (part-K semantics)
        def k_for_frac(fnum, fden):
            if total_saving <= 0:
                return 0
            target = total_saving * fnum
            acc = 0
            for i, t in enumerate(items):
                acc += t[0]
                if acc * fden >= target:
                    return i + 1
            return len(items)
        check(k_for_frac(1, 2) == exc["k_for_50pct"],
              "L1 %s K50 pin" % base)
        check(k_for_frac(9, 10) == exc["k_for_90pct"],
              "L1 %s K90 pin" % base)
        l1[base] = {
            "fb_route_total": fb_rt,
            "dcls_route_total": dcls_rt,
            "total_saving": total_saving,
            "positive_groups": pos,
            "fb_entries": len(fb),
            "negative_sum": total_saving
            - sum(t[0] for t in items[:pos])}

    # ---- L2: feature decomposition of the saving ----
    def oneway(sav, feat):
        cells = {}
        for dgk, s in sav.items():
            sv = s[0] - s[1]
            c = cells.setdefault(l_gfeat[dgk][feat],
                                 [0, 0, 0, 0])
            c[0] += 1
            c[1] += sv
            c[2] += sv * sv
            c[3] += 1 if sv > 0 else 0
        N = sum(c[0] for c in cells.values())
        S = sum(c[1] for c in cells.values())
        Q = sum(c[2] for c in cells.values())
        tot_ss = F(Q) - F(S * S, N)
        bet = sum(F(c[1] * c[1], c[0])
                  for c in cells.values()) - F(S * S, N)
        return cells, N, S, tot_ss, bet

    l2 = {"bases": {}}
    for base in L_BASES:
        sav = l_sav[base]
        decomp = {}
        for feat in L_ONEWAY_FEATS:
            cells, N, S, tot_ss, bet = oneway(sav, feat)
            decomp[feat] = {
                "cells": len(cells),
                "total_ss": l_frac_str(tot_ss),
                "between_ss": l_frac_str(bet),
                "between_over_total":
                    l_frac_str(bet / tot_ss)}
        l2["bases"][base] = decomp
    # strata tables (db base)
    strata = {}
    for feat in L_STRATA_FEATS:
        cells, N, S, tot_ss, bet = oneway(l_sav["db"], feat)
        rows = []
        for v in sorted(cells):
            c = cells[v]
            rows.append({
                "value": v, "groups": c[0], "sum": c[1],
                "positive": c[3],
                "mean": l_frac_str(F(c[1], c[0]))})
        strata[feat] = {"rows": rows,
                        "between_over_total":
                            l_frac_str(bet / tot_ss)}
    l2["strata_db"] = strata
    # forward selection (db base)
    def joint_between(sav, feats_tuple):
        cells = {}
        for dgk, s in sav.items():
            sv = s[0] - s[1]
            key = tuple(l_gfeat[dgk][f] for f in feats_tuple)
            c = cells.setdefault(key, [0, 0])
            c[0] += 1
            c[1] += sv
        N = sum(c[0] for c in cells.values())
        S = sum(c[1] for c in cells.values())
        return sum(F(c[1] * c[1], c[0])
                   for c in cells.values()) \
            - F(S * S, N), len(cells)

    cellsN, cellsS, cellsQ, tot_ss_db, _ = oneway(
        l_sav["db"], "dm2")
    cands = list(L_FWD_CANDS)
    sel = []
    cur = F(0)
    steps = []
    while cands:
        best = None
        for f in cands:
            b, nc = joint_between(l_sav["db"], tuple(sel + [f]))
            if best is None or b > best[1] \
                    or (b == best[1] and f < best[0]):
                best = (f, b, nc)
        if best[1] <= cur:
            break
        sel.append(best[0])
        cands.remove(best[0])
        cur = best[1]
        steps.append({"added": best[0],
                      "between_ss": l_frac_str(cur),
                      "cells": best[2],
                      "between_over_total":
                          l_frac_str(cur / tot_ss_db)})
        check(cur >= F(0), "L2 forward between nonneg")
    for i in range(1, len(steps)):
        check(F(steps[i]["between_ss"])
              >= F(steps[i - 1]["between_ss"]),
              "L2 forward monotone")
    l2["forward_db"] = {"steps": steps, "selected": sel,
                        "total_ss": l_frac_str(tot_ss_db)}

    # ---- L3: rule curves ----
    def rule_curve(base, rank_key, label):
        sav = l_sav[base]
        fb_rt = l1[base]["fb_route_total"]
        n_groups = len(sav)
        order = sorted(sav.keys(),
                       key=lambda gk: (-rank_key(gk), repr(gk)))
        curve = []
        run = 0
        Ki = 0
        for K in L_KS:
            KK = K if K <= n_groups else n_groups
            while Ki < KK:
                run += sav[order[Ki]][0] - sav[order[Ki]][1]
                Ki += 1
            curve.append({"K": KK,
                          "route_total": fb_rt - run,
                          "entries": l1[base]["fb_entries"] + KK})
        nontriv = [c for c in curve if c["K"] < n_groups]
        argmin = min(nontriv,
                     key=lambda c: (c["route_total"], c["K"])) \
            if nontriv else None
        pos = l1[base]["positive_groups"]
        at_pos = None
        for c in curve:
            if c["K"] >= pos:
                at_pos = c["route_total"]
                break
        return {"label": label, "curve": curve,
                "argmin": argmin, "at_pos": at_pos}

    def mean_pred(base, feats_tuple):
        sav = l_sav[base]
        cells = {}
        for dgk, s in sav.items():
            key = tuple(l_gfeat[dgk][f] for f in feats_tuple)
            c = cells.setdefault(key, [0, 0])
            c[0] += 1
            c[1] += s[0] - s[1]
        pred = {}
        for dgk in sav:
            key = tuple(l_gfeat[dgk][f] for f in feats_tuple)
            c = cells.get(key)
            pred[dgk] = F(c[1], c[0]) if c else F(0)
        return pred

    l3 = {"bases": {}}
    for base in L_BASES:
        sav = l_sav[base]
        rules = {}
        rules["hindsight"] = rule_curve(
            base, lambda gk: sav[gk][0] - sav[gk][1],
            "hindsight")
        for f in L_RANK_FEATS:
            rules["rank_" + f] = rule_curve(
                base, lambda gk, f=f: l_gfeat[gk][f], "rank_" + f)
        for fs in L_MEAN_SETS:
            pred = mean_pred(base, fs)
            name = "mean_" + "+".join(fs)
            rc = rule_curve(base, lambda gk, p=pred: p[gk], name)
            # predicted-positive deployment
            sel = [gk for gk in sav if pred[gk] > 0]
            rc["pred_pos"] = {
                "overrides": len(sel),
                "entries": l1[base]["fb_entries"] + len(sel),
                "route_total": l1[base]["fb_route_total"]
                - sum(sav[gk][0] - sav[gk][1] for gk in sel)}
            rules[name] = rc
        l3["bases"][base] = rules

    # ---- L4: position-split CV of exception deployment ----
    def cv_run(m, base, use_foldback):
        feats = K_FAM_FEATS[base]
        variants = ["base"] \
            + ["hindsight"] \
            + ["mean_" + "+".join(fs)
               for fs in L_CV_MEAN_SETS]
        out = {"folds": [], "variants": {}}
        acc = {v: 0 for v in variants}
        over = {v: 0 for v in variants if v != "base"}
        refit_sum = 0
        for h in range(m):
            train = [r for r in l_recs if r[0] % m != h]
            test = [r for r in l_recs if r[0] % m == h]
            # train tables
            dgroups = l_build_groups(("dm2", "cx", "cy"), train)
            ddecs = l_decisions_of(dgroups)
            if use_foldback:
                base_table = l_foldback(feats, train, ddecs)
            else:
                base_table = l_decisions_of(
                    l_build_groups(feats, train))
            dm2_decs = l_decisions_of(
                l_build_groups(("dm2",), train))
            glob = {"cnt": 0, "brute": 0,
                    "one": [0] * nk_one, "none": [0] * nk_none}
            for rec in train:
                glob["cnt"] += 1
                glob["brute"] += rec[2]
                if rec[1] != "both":
                    for i in range(len(rec[10])):
                        glob[rec[1]][i] += rec[10][i]
            glob_dec = k_group_decision(glob)
            # train savings per dcls group
            sav = {}
            for rec in train:
                dgk = (rec[2], rec[8], rec[9])
                s = sav.setdefault(dgk, [0, 0])
                bt = base_table.get(k_rec_key(feats, rec))
                if bt is None or rec[1] not in bt:
                    bt = dm2_decs.get(rec[2])
                if bt is None or rec[1] not in bt:
                    bt = glob_dec
                s[0] += k_pair_cost(rec, bt)
                s[1] += k_pair_cost(rec, ddecs[dgk])
            tagg = l_pair_agg(train)
            # selection rules fitted on train
            sel = {"hindsight": {dgk for dgk, s in sav.items()
                                if s[0] - s[1] > 0}}
            for fs in L_CV_MEAN_SETS:
                cells = {}
                for dgk, s in sav.items():
                    gf = l_group_feats(dgk, tagg, ddecs)
                    key = tuple(gf[f] for f in fs)
                    c = cells.setdefault(key, [0, 0])
                    c[0] += 1
                    c[1] += s[0] - s[1]
                chosen = set()
                for dgk, s in sav.items():
                    gf = l_group_feats(dgk, tagg, ddecs)
                    key = tuple(gf[f] for f in fs)
                    c = cells.get(key)
                    if c and F(c[1], c[0]) > 0:
                        chosen.add(dgk)
                sel["mean_" + "+".join(fs)] = chosen
            # test re-fit dcls lower bound
            tdecs = l_decisions_of(
                l_build_groups(("dm2", "cx", "cy"), test))
            rcost = sum(k_pair_cost(r, tdecs[(r[2], r[8], r[9])])
                        for r in test)
            refit_sum += rcost
            fold = {"fold": h, "test_pairs": len(test),
                    "refit_lb": rcost}
            for v in variants:
                fold[v] = 0
            for rec in test:
                dgk = (rec[2], rec[8], rec[9])
                bt = base_table.get(k_rec_key(feats, rec))
                if bt is None or rec[1] not in bt:
                    bt = dm2_decs.get(rec[2])
                    if bt is None or rec[1] not in bt:
                        bt = glob_dec
                acc["base"] += k_pair_cost(rec, bt)
                fold["base"] += k_pair_cost(rec, bt)
                for v in variants:
                    if v == "base":
                        continue
                    dec = bt
                    if dgk in sel[v] and rec[1] in ddecs[dgk]:
                        dec = ddecs[dgk]
                        over[v] += 1
                    c = k_pair_cost(rec, dec)
                    acc[v] += c
                    fold[v] += c
            for v in variants:
                check(fold[v] >= rcost,
                      "L4 lb %s/%s/%d/%s"
                      % (m, base, h, v))
            out["folds"].append(fold)
        for v in variants:
            out["variants"][v] = {
                "test_cost_sum": acc[v],
                "generalization_loss": acc[v] - refit_sum,
                "override_pairs": over.get(v, 0)}
        out["refit_lb_sum"] = refit_sum
        return out

    l4 = {"foldback_base": {}, "refit_base": {}}
    for split, m in L_CV_SPLITS:
        for base in L_CV_BASES:
            r = cv_run(m, base, True)
            l4["foldback_base"]["%s/%s" % (split, base)] = r
            r2 = cv_run(m, base, False)
            # pin: re-fit base-only fold costs equal part-K CV
            pkf = pk["cv"][split][base]["folds"]
            for i, f in enumerate(r2["folds"]):
                check(f["base"] == pkf[i]["test_cost"],
                      "L4B %s/%s fold %d base pin"
                      % (split, base, i))
            l4["refit_base"]["%s/%s" % (split, base)] = r2

    # ---- output ----
    return {
        "l1": l1,
        "l2": l2,
        "l3": l3,
        "l4": l4,
        "reference": {
            "tests": tests,
            "tight_oracle": pk["reference"]["tight_oracle"],
            "dcls_route_total": dcls_rt,
            "db_minus_dcls":
                pk["reference"]["db_minus_dcls"]}}

# ---------------------------------------------------------------- part M
# Interleave family + closed over-walk structure (K2390
# next-task (d) = K2396 next-task (d)): design and measurement.
#
# The phase-1-extended hybrid (part I) recovers the certified-term
# loss of the sign-split walk (certified 733,096 -> 571,475) but
# over-walks closed pairs (closed 406,255 -> 1,051,558): closure
# needs both running extremes, and a phase-ordered walk cannot
# close before phase 1 finishes the first side.  Part M measures
# the structure of that over-walk and sweeps the design space
# between the balanced merged order (best closed cost) and the
# depth-first hybrid order (best certified cost): the INTERLEAVE-k
# walk alternates sides every k entered r4 classes, with the same
# per-side suffix fin bounds as the split/hybrid walks (checked at
# class boundaries, free inside the boundary bcheck unit, and
# immediately after an extreme update, one bcheck unit - the same
# units the hybrid pays), certification as soon as both sides are
# final, closure on the crossing of running extremes, and a final
# side never walked again.  k=1 is class-synchronized alternation
# (the balanced end); k -> infinity is the hybrid (the depth-first
# end).  Each side is scanned in its own (r4, ux, uy) order, so the
# per-side suffix bounds and the closure monotonicity argument of
# the split walk apply unchanged: the interleave walk is sound and
# its resolution equals the merged walk's (machine-checked per
# pair: closed agreement, final-extreme equality on non-closed
# pairs, independent O(1) verification of every closure, term
# type validity).
#
# A turn switch at a class boundary registers the boundary
# (prevr4 updated, one bcheck unit) without probing the fetched
# probe, so a resumed side never pays the same boundary twice and
# no probe is skipped except after its side is final (sound: a
# final side's remaining probes cannot improve its extreme, and
# closure fires at the other side's updates).
K_GRID_M = [1, 2, 4, 8, 16, 32]


def inter_walk_trace(occ, q1, q2, first, k):
    """Interleave-k sign-split walk; returns (trace, walk) like
    hybrid_walk_trace.  first in {"neg", "pos"} selects the side
    of the first turn; k (>= 1) is the per-turn budget of entered
    r4 classes."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}
    NS = {"pos": npos, "neg": nneg}
    OTHER = {"neg": "pos", "pos": "neg"}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def fin(side):
        return hi_fin() if side == "pos" else lo_fin()

    def try_cert(r4):
        if hi_fin() and lo_fin():
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_turn(side):
        """Walk side until k new r4 classes are entered, or the
        side exhausts, or closure / certification / finality
        fires.  Returns "term" | "fin" | "switch" | "done"."""
        classes = 0
        nS = NS[side]
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = L[side][state["idx"][side]]
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                classes += 1
                if try_cert(r4):
                    return "term"
                if fin(side):
                    return "fin"
                if classes >= k:
                    # register the boundary without probing
                    state["prevr4"][side] = r4
                    return "switch"
            state["idx"][side] += 1
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if try_cert(r4):
                            return "term"
                        if hi_fin():
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if try_cert(r4):
                            return "term"
                        if lo_fin():
                            return "fin"
        last_r4 = L[side][-1][0] if L[side] else d2
        if try_cert(last_r4):
            return "term"
        return "done"

    fin_flag = {"pos": False, "neg": False}
    cur = first
    while True:
        r = walk_turn(cur)
        if r == "term":
            break
        if r == "fin":
            # try_cert was checked at the same accounting point,
            # so the other side is not final; walk it next and
            # never walk this side again.
            fin_flag[cur] = True
            cur = OTHER[cur]
            continue
        if r == "switch":
            nxt = OTHER[cur]
            if not fin_flag[nxt]:
                cur = nxt
            continue
        # r == "done": side exhausted without term; try_cert at
        # its exhaustion did not fire, so the other side is not
        # final; switch to it (an exhausted side is final).
        fin_flag[cur] = True
        cur = OTHER[cur]
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"term_type": term_type[0], "term_cost": u}
    return trace, walk


def hyb_phase1_cost(occ, q1, q2, first):
    """Mirror of hybrid_walk_trace's phase 1 (walk_side_fin(first),
    uncapped): returns (cost, reason) at the phase-1 return point,
    reason in {"term", "fin"}.  Counter placement follows
    walk_side_fin exactly (boundary bcheck with the try_cert and
    fin checks; post-update bcheck with the fin check only; a
    probe fetched at a boundary whose fin check fires is consumed
    unprobed).  Prefix property (machine-checked per pair): with
    reason "fin" the cost is <= the hybrid walk's total cost, and
    with reason "term" it is equal."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    L = {"pos": pos, "neg": neg}
    NS = {"pos": npos, "neg": nneg}

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def fin(side):
        return hi_fin() if side == "pos" else lo_fin()

    def try_cert():
        return hi_fin() and lo_fin()

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def cost():
        return (state["probes"] + state["evals"]
                + state["bchecks"])

    side = first
    lstS = L[side]
    nS = NS[side]
    while state["idx"][side] < nS:
        (r4, ux, uy, A, B) = lstS[state["idx"][side]]
        state["idx"][side] += 1
        if (state["prevr4"][side] is not None
                and r4 != state["prevr4"][side]):
            state["bchecks"] += 1
            if try_cert():
                return cost(), "term"
            if fin(side):
                return cost(), "fin"
        state["prevr4"][side] = r4
        state["probes"] += 1
        px = q1x + ux
        py = q1y + uy
        if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
            state["evals"] += 1
            if side == "pos":
                hi = state["hi"]
                if hi is None or A * hi[1] < hi[0] * B:
                    state["hi"] = (A, B, (px, py))
                    if crossed():
                        return cost(), "term"
                    state["bchecks"] += 1
                    if hi_fin():
                        return cost(), "fin"
            else:
                lo = state["lo"]
                if lo is None or A * lo[1] > lo[0] * B:
                    state["lo"] = (A, B, (px, py))
                    if crossed():
                        return cost(), "term"
                    state["bchecks"] += 1
                    if lo_fin():
                        return cost(), "fin"
    if try_cert():
        return cost(), "term"
    return cost(), "fin"


def part_m(bc, pi):
    """Part M: interleave family sweep + closed over-walk
    structure (K2390 next-task (d) / K2396 next-task (d))."""
    ov = bc["overall"]
    tests = ov["tests"]
    nk = len(K_GRID_M)
    nvar = 2 * nk
    wc = pi["walk_comparison"]
    hc = pi["hybrid_comparison"]

    tot = {"u": 0, "u_nf": 0, "u_pf": 0, "u_hnf": 0, "u_hpf": 0,
           "cnt": 0}
    inter_tot = {}
    inter_tt_cost = {}
    inter_own_tt = {}
    inter_census = {}
    inter_best = 0
    fam_floor = 0
    cl = {"cnt": 0, "u": 0, "u_hnf": 0, "u_hpf": 0, "u_hbest": 0,
          "ph1_nf": 0, "ph1_pf": 0, "ph1_gt_u_nf": 0,
          "ph1_gt_u_pf": 0}
    ce = {"cnt": 0, "u": 0, "u_hnf": 0, "u_hpf": 0, "u_hbest": 0,
          "ph1_nf": 0, "ph1_pf": 0}
    ex = {"cnt": 0, "u": 0, "u_hnf": 0, "u_hpf": 0}
    ow_hist = {}
    ow_nf_hist = {}
    ft_dm = {}
    ft_db = {}
    ft_g = {}
    ft_wk = {}
    g_dm = {}
    g_db = {}

    def process(D):
        nonlocal inter_best, fam_floor
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in or refl_in:
                continue
            bk = d2_bucket(d2)
            wk = w_bucket(info["t_hi"])
            trace_m, walk_m = band_walk_trace(occ, q1, q2)
            u = trace_m["term_cost"]
            tr_nf, w_nf = split_walk_trace(occ, q1, q2, "neg")
            tr_pf, w_pf = split_walk_trace(occ, q1, q2, "pos")
            tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2, "neg")
            tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2, "pos")
            u_nf = tr_nf["term_cost"]
            u_pf = tr_pf["term_cost"]
            u_hnf = tr_hnf["term_cost"]
            u_hpf = tr_hpf["term_cost"]
            ph1_nf, rsn_nf = hyb_phase1_cost(occ, q1, q2, "neg")
            ph1_pf, rsn_pf = hyb_phase1_cost(occ, q1, q2, "pos")
            check((rsn_nf == "fin" and ph1_nf <= u_hnf)
                  or (rsn_nf == "term" and ph1_nf == u_hnf),
                  "M ph1 nf prefix")
            check((rsn_pf == "fin" and ph1_pf <= u_hpf)
                  or (rsn_pf == "term" and ph1_pf == u_hpf),
                  "M ph1 pf prefix")
            u_ik = []
            for first in ("neg", "pos"):
                for k in K_GRID_M:
                    tr_i, w_i = inter_walk_trace(occ, q1, q2,
                                                 first, k)
                    ui = tr_i["term_cost"]
                    u_ik.append(ui)
                    check(w_i["closed"] == walk_m["closed"],
                          "M inter closed agreement")
                    check(tr_i["term_type"]
                          in ("closed", "certified"),
                          "M inter term type valid")
                    if walk_m["closed"]:
                        check(verify_cert(
                            Dset, q1, q2,
                            ("blocker", w_i["cert"][0],
                             w_i["cert"][1])),
                            "M inter cert verify")
                    else:
                        check(w_i["hi"] == walk_m["hi"]
                              and w_i["lo"] == walk_m["lo"],
                              "M inter extremes agreement")
                    key = (first, k)
                    inter_tot[key] = inter_tot.get(key, 0) + ui
                    tt = trace_m["term_type"]
                    d_ = inter_tt_cost.setdefault(key, {})
                    d_[tt] = d_.get(tt, 0) + ui
                    o_ = inter_own_tt.setdefault(key, {})
                    o_[tr_i["term_type"]] = \
                        o_.get(tr_i["term_type"], 0) + 1
                    c_ = inter_census.setdefault(key, [0, 0, 0])
                    if ui < u:
                        c_[0] += 1
                    elif ui == u:
                        c_[1] += 1
                    else:
                        c_[2] += 1
            tot["u"] += u
            tot["u_nf"] += u_nf
            tot["u_pf"] += u_pf
            tot["u_hnf"] += u_hnf
            tot["u_hpf"] += u_hpf
            tot["cnt"] += 1
            inter_best += min(u_ik)
            fam_floor += min(u, u_nf, u_pf, u_hnf, u_hpf,
                             min(u_ik))
            tt = trace_m["term_type"]
            if tt == "closed":
                cl["cnt"] += 1
                cl["u"] += u
                cl["u_hnf"] += u_hnf
                cl["u_hpf"] += u_hpf
                cl["u_hbest"] += min(u_hnf, u_hpf)
                cl["ph1_nf"] += ph1_nf
                cl["ph1_pf"] += ph1_pf
                if ph1_nf > u:
                    cl["ph1_gt_u_nf"] += 1
                if ph1_pf > u:
                    cl["ph1_gt_u_pf"] += 1
                ow = min(u_hnf, u_hpf) - u
                ow_hist[ow] = ow_hist.get(ow, 0) + 1
                dnf = u_hnf - u
                ow_nf_hist[dnf] = ow_nf_hist.get(dnf, 0) + 1
                for ftd, keyv in ((ft_dm, dm2),
                                  (ft_db, (dm2, bk)),
                                  (ft_g, g), (ft_wk, wk)):
                    e = ftd.setdefault(keyv, [0, 0, 0])
                    e[0] += 1
                    e[1] += u
                    e[2] += ow
            elif tt == "certified":
                ce["cnt"] += 1
                ce["u"] += u
                ce["u_hnf"] += u_hnf
                ce["u_hpf"] += u_hpf
                ce["u_hbest"] += min(u_hnf, u_hpf)
                ce["ph1_nf"] += ph1_nf
                ce["ph1_pf"] += ph1_pf
            else:
                ex["cnt"] += 1
                ex["u"] += u
                ex["u_hnf"] += u_hnf
                ex["u_hpf"] += u_hpf
            for gdict, keyv in ((g_dm, dm2), (g_db, (dm2, bk))):
                e = gdict.get(keyv)
                if e is None:
                    e = [0, [0] * nvar]
                    gdict[keyv] = e
                e[0] += 1
                for vi in range(nvar):
                    e[1][vi] += u_ik[vi]

    pid = 0
    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed))
            pid += 1
        print("part M fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ))
            pid += 1
        print("part M family %s done" % name, flush=True)
    check(pid == 229, "M position count 229")

    # ---- pins against part I (same run, same walks) ----
    check(tot["cnt"] == wc["cnt"], "M none count pin")
    check(tot["u"] == wc["merged_total"], "M merged total pin")
    check(tot["u_nf"] == wc["split_nf_total"], "M SS-NF total pin")
    check(tot["u_pf"] == wc["split_pf_total"], "M SS-PF total pin")
    check(tot["u_hnf"] == hc["hyb_nf_total"], "M HYB-NF total pin")
    check(tot["u_hpf"] == hc["hyb_pf_total"], "M HYB-PF total pin")
    ttc_m = wc["term_type_costs"]["merged"]
    ttc_hnf = hc["term_type_costs"]["hnf"]
    ttc_hpf = hc["term_type_costs"]["hpf"]
    check(cl["cnt"] == wc["term_types"]["merged"].get("closed", 0),
          "M closed count pin")
    check(ce["cnt"]
          == wc["term_types"]["merged"].get("certified", 0),
          "M certified count pin")
    check(ex["cnt"]
          == wc["term_types"]["merged"].get("exhausted", 0),
          "M exhausted count pin")
    check(cl["u"] == ttc_m.get("closed", 0), "M closed cost pin")
    check(ce["u"] == ttc_m.get("certified", 0),
          "M certified cost pin")
    check(ex["u"] == ttc_m.get("exhausted", 0),
          "M exhausted cost pin")
    check(cl["u_hnf"] == ttc_hnf.get("closed", 0),
          "M hnf closed cost pin")
    check(ce["u_hnf"] == ttc_hnf.get("certified", 0),
          "M hnf certified cost pin")
    check(ex["u_hnf"] == ttc_hnf.get("exhausted", 0),
          "M hnf exhausted cost pin")
    check(cl["u_hpf"] == ttc_hpf.get("closed", 0),
          "M hpf closed cost pin")
    check(ce["u_hpf"] == ttc_hpf.get("certified", 0),
          "M hpf certified cost pin")
    check(ex["u_hpf"] == ttc_hpf.get("exhausted", 0),
          "M hpf exhausted cost pin")

    # ---- M5: ext5 menus (interleave candidates added) ----
    def ext5_menu(table4, gsums, fmt, label):
        inter_min = {}
        for keyv, (cnt, sums) in gsums.items():
            gname = fmt(keyv)
            e4 = table4.get(gname)
            check(e4 is not None,
                  "M ext5 group present " + label + " " + gname)
            dn = e4["detail"].get("none")
            check(dn is not None and dn["cnt"] == cnt,
                  "M ext5 group cnt pin " + label + " " + gname)
            inter_min[gname] = min(sums)
        total = 0
        flips = []
        for gname, e4 in table4.items():
            cost = e4["cost"]
            if gname in inter_min:
                dn = e4["detail"]["none"]
                new_none = min(dn["cost"], inter_min[gname])
                opt = (e4["btest_routed"] - dn["cost"]
                       + new_none)
                cost = min(e4["brute_all"], opt)
                if cost < e4["cost"]:
                    flips.append(gname)
            total += cost
        return total, flips

    # part I stores only the totals of the extended4 menu (cap/tight
    # candidates), not its per-group table.  The published ext4 menu chose
    # no cap/tight candidate, so the extended2 table (stored) is cost-equal
    # to the extended4 menu; that equality is machine-checked here from the
    # stored totals before the ext2 table is used as the ext4 base.
    check(pi["per_dm2"]["extended2_total"]
          == pi["per_dm2"]["extended3_total"]
          == pi["per_dm2"]["extended4_total"],
          "M ext2==ext3==ext4 totals per-dm2")
    check(pi["per_dm2_bucket"]["extended2_total"]
          == pi["per_dm2_bucket"]["extended3_total"]
          == pi["per_dm2_bucket"]["extended4_total"],
          "M ext2==ext3==ext4 totals per-db")
    tot_dm5, flips_dm = ext5_menu(
        pi["per_dm2"]["extended2"], g_dm,
        lambda t: str(t), "dm")
    tot_db5, flips_db = ext5_menu(
        pi["per_dm2_bucket"]["extended2"], g_db,
        lambda t: "%d/%d" % (t[0], t[1]), "db")
    ext5_dm_total = tests + tot_dm5
    ext5_db_total = tests + tot_db5
    check(ext5_dm_total <= pi["per_dm2"]["extended4_total"],
          "M ext5 per-dm2 <= ext4")
    check(ext5_db_total
          <= pi["per_dm2_bucket"]["extended4_total"],
          "M ext5 per-db <= ext4")

    def feat_table(ftd, fmt):
        return {fmt(kv): {"cnt": e[0], "merged_cost": e[1],
                          "overwalk_best": e[2]}
                for kv, e in sorted(
                    ftd.items(),
                    key=lambda t: t[0]
                    if isinstance(t[0], int) else t[0])}

    return {
        "k_grid": K_GRID_M,
        "cnt": tot["cnt"],
        "walk_totals": {"merged": tot["u"],
                        "ss_nf": tot["u_nf"],
                        "ss_pf": tot["u_pf"],
                        "hyb_nf": tot["u_hnf"],
                        "hyb_pf": tot["u_hpf"]},
        "interleave_totals": {"%s/%d" % kv: inter_tot[kv]
                              for kv in sorted(inter_tot)},
        "interleave_census": {"%s/%d" % kv: inter_census[kv]
                              for kv in sorted(inter_census)},
        "interleave_cost_by_merged_tt": {
            "%s/%d" % kv: {str(t): c
                           for t, c in sorted(d.items())}
            for kv, d in sorted(inter_tt_cost.items())},
        "interleave_own_term_types": {
            "%s/%d" % kv: {str(t): c
                          for t, c in sorted(d.items())}
            for kv, d in sorted(inter_own_tt.items())},
        "interleave_hindsight_best": inter_best,
        "walk_family_floor": fam_floor,
        "closed_structure": {
            "cnt": cl["cnt"], "merged_cost": cl["u"],
            "hyb_nf_cost": cl["u_hnf"], "hyb_pf_cost": cl["u_hpf"],
            "hyb_best_cost": cl["u_hbest"],
            "phase1_nf_cost": cl["ph1_nf"],
            "phase1_pf_cost": cl["ph1_pf"],
            "phase1_gt_merged_nf": cl["ph1_gt_u_nf"],
            "phase1_gt_merged_pf": cl["ph1_gt_u_pf"],
            "overwalk_best_hist": {str(k): v for k, v
                                   in sorted(ow_hist.items())},
            "overwalk_nf_hist": {str(k): v for k, v
                                 in sorted(ow_nf_hist.items())},
            "by_dm2": feat_table(ft_dm, lambda t: str(t)),
            "by_dm2_bucket": feat_table(
                ft_db, lambda t: "%d/%d" % (t[0], t[1])),
            "by_g": feat_table(ft_g, lambda t: str(t)),
            "by_wk": feat_table(ft_wk, lambda t: str(t))},
        "certified_structure": {
            "cnt": ce["cnt"], "merged_cost": ce["u"],
            "hyb_nf_cost": ce["u_hnf"], "hyb_pf_cost": ce["u_hpf"],
            "hyb_best_cost": ce["u_hbest"],
            "phase1_nf_cost": ce["ph1_nf"],
            "phase1_pf_cost": ce["ph1_pf"]},
        "exhausted_structure": {
            "cnt": ex["cnt"], "merged_cost": ex["u"],
            "hyb_nf_cost": ex["u_hnf"], "hyb_pf_cost": ex["u_hpf"]},
        "menu_ext5": {
            "per_dm2": {
                "ext4_total": pi["per_dm2"]["extended4_total"],
                "ext5_total": ext5_dm_total,
                "flips": flips_dm},
            "per_dm2_bucket": {
                "ext4_total":
                    pi["per_dm2_bucket"]["extended4_total"],
                "ext5_total": ext5_db_total,
                "flips": flips_db}}}

# ---------------------------------------------------------------- part N
# TSM (tight suffix-min/max) fin bounds + sound boundary structure
# + blanket walk-order menus (K2398 next-task (b)).
#
# 1. SOUND-BOUNDARY AUDIT (a latent proof gap in the published
#    SS/HYB walks, never manifested on this census): the
#    published split/hybrid walks (split_walk_trace /
#    hybrid_walk_trace, K2389/K2390/K2398) fetch a probe, CONSUME
#    it (idx += 1) and only then run the boundary try_cert / fin
#    checks, whose suffix bounds start at the post-consume index,
#    so the fetched probe is excluded from the very bound that
#    justifies skipping it ("consumed unprobed").  A fetched probe
#    p with |B_p| above the remaining suffix max (or A_p below the
#    next class's a4min) can be occupied and improve the running
#    extreme, so the published early-stop claims are not covered
#    by the bound as written.  The published merged walk
#    (band_walk_trace) checks at the boundary BEFORE probing with
#    a suffix INCLUDING the boundary entry, and the published
#    interleave walk (inter_walk_trace) peeks before consuming, so
#    both are sound.  The census machine checks (closed agreement,
#    final-extreme equality, verify_cert) would catch any
#    manifestation, and the published failures=0 runs show none
#    occurred on this census; part N audits the gap directly
#    (instrumented published-hybrid replicas record every
#    consumed-unprobed probe and check on-board / occupied /
#    improving-at-skip / improving-vs-final) and measures the sound
#    fix (HYB-S: the same geometric bound evaluated at the fetched
#    probe's index, so every consumed-unprobed probe is inside the
#    bound).
#
# 2. TSM fin bound (per-side suffix fin bound, tighter): the
#    published bound hi <= a4min/(4*sufB) is the geometric lower
#    bound minA/sufB of every remaining A/B (A = (r4 - d2)/4
#    exactly, so a4min/4 is the next entry's A); the TSM bound is
#    the EXACT suffix min of A/B (sufMin_pos[i] = min A/B over
#    pos[i:]), which is >= the geometric bound at the same index,
#    so it fires no later and is sound (occupied probes are a
#    subset of the listed probes; the suffix min over all listed
#    remaining probes lower-bounds the min over the occupied
#    ones).  TSM walks evaluate the bound at the fetched probe's
#    index (the sound boundary structure).  Constructive
#    dominance (machine-checked per pair): tsm_hyb <= hybs (same
#    structure, tighter bound at the same index) and tsm_merged <=
#    merged (exact per-side bounds at the same boundary dominate
#    the published global BAND-FINAL bound; closed pairs close at
#    identical points, so their costs are equal).
#
# 3. Blanket walk-order menus: per-group hindsight-best walk
#    selection over 22 variants (5 published + 12 interleave +
#    2 sound-geometric hybrid + 2 TSM hybrid + 1 TSM merged) at
#    a-priori group keys (dm2, (dm2, d2bucket), g, wk, (g, wk)),
#    decomposing the merged-to-floor gap (published 17-variant
#    floor: 1,541,607 -> 1,122,179 = 419,428) into the
#    per-group-recoverable part (deployable a-priori walk-order
#    selection, in-sample hindsight like the published menus) and
#    the per-pair-only residual.  The sound-18 menu excludes the
#    four published walks with the latent boundary gap (ss_nf,
#    ss_pf, hyb_nf, hyb_pf); the all-22 menu is the full family.
#    Per-group selection is hindsight (census fit); the floors are
#    per-pair hindsight upper bounds of the family.

PIN_NM_WALK = {"merged": 1541607, "ss_nf": 2253473,
               "ss_pf": 2281690, "hyb_nf": 1869703,
               "hyb_pf": 1872787}
PIN_NM_INTER = {"neg/1": 1329521, "neg/2": 1344642,
                "neg/4": 1445568, "neg/8": 1660938,
                "neg/16": 1845193, "neg/32": 1899035,
                "pos/1": 1328980, "pos/2": 1342450,
                "pos/4": 1442251, "pos/8": 1658212,
                "pos/16": 1844895, "pos/32": 1900656}
PIN_NM_HINDSIGHT_INTER = 1248120
PIN_NM_FLOOR17 = 1122179
PIN_NM_CLOSED = {"cnt": 22999, "merged": 406255, "hyb_best": 955314,
                 "hyb_nf": 1051558, "hyb_pf": 1054139,
                 "ph1_nf": 885876, "ph1_pf": 890605,
                 "ph1_gt_nf": 18159, "ph1_gt_pf": 18194}
PIN_NM_CERT = {"cnt": 4944, "merged": 733096, "hyb_best": 570235,
               "hyb_nf": 571475, "hyb_pf": 571951}
PIN_NM_TT = {"certified": 4944, "closed": 22999, "exhausted": 739}
PIN_NM_TT_COSTS = {"certified": 733096, "closed": 406255,
                   "exhausted": 402256}
PIN_NM_TIGHT_MERGED = 1541012

N_VARIANTS = ["merged", "ss_nf", "ss_pf", "hyb_nf", "hyb_pf",
              "neg/1", "neg/2", "neg/4", "neg/8", "neg/16",
              "neg/32", "pos/1", "pos/2", "pos/4", "pos/8",
              "pos/16", "pos/32", "hybs_nf", "hybs_pf", "tsm_nf",
              "tsm_pf", "tsm_merged"]
N_PUB17 = list(N_VARIANTS[:17])
N_SOUND18 = (["merged"] + list(N_VARIANTS[5:17])
             + ["hybs_nf", "hybs_pf", "tsm_nf", "tsm_pf",
                "tsm_merged"])

TSM_MEMO = {}


def tsm_lists(dx, dy):
    """Memoized per-side EXACT suffix min/max of A/B values.
    sufMin_pos[i] = (A, B) attaining min A/B over pos[j:], j >= i
    (None past the end; B > 0); sufMax_neg[i] likewise max A/B
    (B < 0).  Exact: the suffix min of the listed A/B values is
    >= the geometric minA/sufB bound at the same index, so a TSM
    fin check fires no later than the published geometric one over
    the same suffix, and it is sound because the occupied probes
    are a subset of the listed probes."""
    key = (dx, dy)
    cached = TSM_MEMO.get(key)
    if cached is not None:
        return cached
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    sufMin_pos = [None] * (npos + 1)
    for i in range(npos - 1, -1, -1):
        A, B = pos[i][3], pos[i][4]
        cur = sufMin_pos[i + 1]
        if cur is None or A * cur[1] < cur[0] * B:
            sufMin_pos[i] = (A, B)
        else:
            sufMin_pos[i] = cur
    sufMax_neg = [None] * (nneg + 1)
    for i in range(nneg - 1, -1, -1):
        A, B = neg[i][3], neg[i][4]
        cur = sufMax_neg[i + 1]
        if cur is None or A * cur[1] > cur[0] * B:
            sufMax_neg[i] = (A, B)
        else:
            sufMax_neg[i] = cur
    cached = (sufMin_pos, sufMax_neg)
    TSM_MEMO[key] = cached
    return cached


def sound_hybrid_walk_trace(occ, q1, q2, first, bound):
    """Sound-boundary phase-1-extended sign-split walk; returns
    (trace, walk) like hybrid_walk_trace.  bound in {"geo", "tsm"}
    selects the per-side suffix fin bound (the published geometric
    bound, or the exact TSM suffix min/max).  Identical to
    hybrid_walk_trace except that the boundary try_cert / fin
    checks evaluate their suffix bounds AT THE FETCHED PROBE'S
    index (base = idx - 1 after the consume), so a probe consumed
    unprobed at a firing boundary is inside the bound (sound
    skip); the other side's fin check uses its own unchanged
    index.  Post-update fin checks use the current index (the
    update's probe was probed).  Soundness otherwise identical to
    the published hybrid walk; the resolution and final extremes
    equal the merged walk's (machine-checked per pair in part N).
    With bound="tsm" the walk is constructively <= the bound="geo"
    walk per pair (same structure, tighter bound at the same
    index; machine-checked)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    sufMin_pos, sufMax_neg = tsm_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    events = []
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}

    def hi_fin_at(ip):
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        if bound == "geo":
            a4min = pos[ip][0] - d2
            if a4min <= 0:
                return False
            return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]
        sm = sufMin_pos[ip]
        return sm[0] * hi[1] >= hi[0] * sm[1]

    def lo_fin_at(in_):
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        if bound == "geo":
            a4min = neg[in_][0] - d2
            if a4min <= 0:
                return False
            return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]
        sm = sufMax_neg[in_]
        return sm[0] * lo[1] <= lo[0] * sm[1]

    def try_cert_at(r4, side, base):
        ip = base if side == "pos" else state["idx"]["pos"]
        in_ = base if side == "neg" else state["idx"]["neg"]
        if hi_fin_at(ip) and lo_fin_at(in_):
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def fin_at(side, base):
        if side == "pos":
            return hi_fin_at(base)
        return lo_fin_at(base)

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def walk_side_fin(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                base = state["idx"][side] - 1
                if try_cert_at(r4, side, base):
                    return "term"
                if fin_at(side, base):
                    return "fin"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if fin_at(side, state["idx"][side]):
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if fin_at(side, state["idx"][side]):
                            return "fin"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert_at(last_r4, side, state["idx"][side]):
            return "term"
        return "fin"

    def walk_side(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                base = state["idx"][side] - 1
                if try_cert_at(r4, side, base):
                    return "term"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        events.append(state["probes"]
                                      + state["evals"]
                                      + state["bchecks"])
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert_at(last_r4, side, state["idx"][side]):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side_fin(first)
    if r != "term":
        r = walk_side(second)
    if r != "term":
        r = walk_side(first)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": state["hi"], "lo": state["lo"],
            "certified": certified["v"], "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"]}
    trace = {"events": events, "term_type": term_type[0],
             "term_cost": u}
    return trace, walk


def hybs_walk_trace(occ, q1, q2, first):
    """Sound-boundary hybrid walk, geometric fin bound."""
    return sound_hybrid_walk_trace(occ, q1, q2, first, "geo")


def tsmhyb_walk_trace(occ, q1, q2, first):
    """Sound-boundary hybrid walk, exact TSM fin bound."""
    return sound_hybrid_walk_trace(occ, q1, q2, first, "tsm")


def sound_phase1_cost(occ, q1, q2, first, bound):
    """Mirror of sound_hybrid_walk_trace's phase 1
    (walk_side_fin(first), uncapped): returns (cost, reason) at
    the phase-1 return point, reason in {"term", "fin"}.
    Counter placement follows walk_side_fin exactly (boundary
    bcheck with the try_cert and fin checks evaluated at the
    fetched probe's index; post-update bcheck with the fin check
    only; a probe fetched at a boundary whose fin check fires is
    consumed unprobed, inside the bound).  Prefix property
    (machine-checked per pair): with reason "fin" the cost is <=
    the walk's total cost, and with reason "term" it is equal."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    sufMin_pos, sufMax_neg = tsm_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    L = {"pos": pos, "neg": neg}
    NS = {"pos": npos, "neg": nneg}

    def hi_fin_at(ip):
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        if bound == "geo":
            a4min = pos[ip][0] - d2
            if a4min <= 0:
                return False
            return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]
        sm = sufMin_pos[ip]
        return sm[0] * hi[1] >= hi[0] * sm[1]

    def lo_fin_at(in_):
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        if bound == "geo":
            a4min = neg[in_][0] - d2
            if a4min <= 0:
                return False
            return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]
        sm = sufMax_neg[in_]
        return sm[0] * lo[1] <= lo[0] * sm[1]

    def try_cert_at(side, base):
        ip = base if side == "pos" else state["idx"]["pos"]
        in_ = base if side == "neg" else state["idx"]["neg"]
        return hi_fin_at(ip) and lo_fin_at(in_)

    def fin_at(side, base):
        if side == "pos":
            return hi_fin_at(base)
        return lo_fin_at(base)

    def cost():
        return (state["probes"] + state["evals"]
                + state["bchecks"])

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    side = first
    lstS = L[side]
    nS = NS[side]
    while state["idx"][side] < nS:
        (r4, ux, uy, A, B) = lstS[state["idx"][side]]
        state["idx"][side] += 1
        if (state["prevr4"][side] is not None
                and r4 != state["prevr4"][side]):
            state["bchecks"] += 1
            base = state["idx"][side] - 1
            if try_cert_at(side, base):
                return cost(), "term"
            if fin_at(side, base):
                return cost(), "fin"
        state["prevr4"][side] = r4
        state["probes"] += 1
        px = q1x + ux
        py = q1y + uy
        if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
            state["evals"] += 1
            if side == "pos":
                hi = state["hi"]
                if hi is None or A * hi[1] < hi[0] * B:
                    state["hi"] = (A, B)
                    if crossed():
                        return cost(), "term"
                    state["bchecks"] += 1
                    if hi_fin_at(state["idx"]["pos"]):
                        return cost(), "fin"
            else:
                lo = state["lo"]
                if lo is None or A * lo[1] > lo[0] * B:
                    state["lo"] = (A, B)
                    if crossed():
                        return cost(), "term"
                    state["bchecks"] += 1
                    if lo_fin_at(state["idx"]["neg"]):
                        return cost(), "fin"
    last_r4 = lstS[-1][0] if lstS else d2
    if try_cert_at(side, state["idx"][side]):
        return cost(), "term"
    return cost(), "fin"


TSMM_MEMO = {}


def tsm_merged_lists(dx, dy):
    """Memoized per-side EXACT suffix min/max of A/B over the
    merged (r4, ux, uy) list: sufMinP[i] = (A, B) attaining min A/B
    over pos entries at merged index >= i (None if none);
    sufMaxN[i] likewise max A/B over neg entries."""
    key = (dx, dy)
    cached = TSMM_MEMO.get(key)
    if cached is not None:
        return cached
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    n = len(lst)
    sufMinP = [None] * (n + 1)
    sufMaxN = [None] * (n + 1)
    for i in range(n - 1, -1, -1):
        A, B = lst[i][3], lst[i][4]
        cp = sufMinP[i + 1]
        cn = sufMaxN[i + 1]
        if B > 0:
            if cp is None or A * cp[1] < cp[0] * B:
                sufMinP[i] = (A, B)
            else:
                sufMinP[i] = cp
            sufMaxN[i] = cn
        else:
            if cn is None or A * cn[1] > cn[0] * B:
                sufMaxN[i] = (A, B)
            else:
                sufMaxN[i] = cn
            sufMinP[i] = cp
    cached = (sufMinP, sufMaxN)
    TSMM_MEMO[key] = cached
    return cached


def tsm_merged_walk_trace(occ, q1, q2):
    """Merged-order walk with the certification check
    strengthened from the published global BAND-FINAL bound to
    the per-side EXACT suffix bounds (TSM).  Identical probe
    order; the boundary check runs before probing entry i with a
    suffix INCLUDING entry i (the published merged walk's sound
    structure), so closed pairs close at identical points
    (machine-checked per pair) and certification fires no later
    than the published merged walk (the global bound implies the
    exact per-side bound at the same index), so the walk's cost is
    constructively <= the published merged walk's per pair."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    lst, suf_absB, suf_pos, suf_neg, suf_arg = probe_list_full(dx, dy)
    sufMinP, sufMaxN = tsm_merged_lists(dx, dy)
    hi = None
    lo = None
    probes = 0
    evals = 0
    bchecks = 0
    closed = False
    cert = None
    certified = False
    certified_r4 = None
    certified_in_window = False
    prev_r4 = None
    n = len(lst)
    r4 = None
    term_type = None
    term_cost = None
    for i in range(n):
        (r4, ux, uy, A, B) = lst[i]
        if prev_r4 is not None and r4 != prev_r4:
            bchecks += 1
            if hi is None:
                hi_fin = not suf_pos[i]
            else:
                sm = sufMinP[i]
                hi_fin = (sm is None
                          or sm[0] * hi[1] >= hi[0] * sm[1])
            if lo is None:
                lo_fin = not suf_neg[i]
            else:
                sm = sufMaxN[i]
                lo_fin = (sm is None
                          or sm[0] * lo[1] <= lo[0] * sm[1])
            if hi_fin and lo_fin:
                certified = True
                certified_r4 = r4
                certified_in_window = r4 <= win_lim
                term_type = "certified"
                term_cost = probes + evals + bchecks
                break
        prev_r4 = r4
        probes += 1
        px = q1x + ux
        py = q1y + uy
        if px < 0 or px > N or py < 0 or py > N:
            continue
        if not occ[px][py]:
            continue
        evals += 1
        if B > 0:
            if hi is None or A * hi[1] < hi[0] * B:
                hi = (A, B, (px, py))
        else:
            if lo is None or A * lo[1] > lo[0] * B:
                lo = (A, B, (px, py))
        if (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1]):
            closed = True
            cert = (hi[2], lo[2])
            term_type = "closed"
            term_cost = probes + evals + bchecks
            break
    if term_type is None:
        term_type = "exhausted"
        term_cost = probes + evals + bchecks
    walk = {"probes": probes, "evals": evals, "bchecks": bchecks,
            "closed": closed, "cert": cert, "hi": hi, "lo": lo,
            "certified": certified, "certified_r4": certified_r4,
            "certified_in_window": certified_in_window}
    trace = {"term_type": term_type, "term_cost": term_cost}
    return trace, walk


def hyb_gap_audit(occ, q1, q2, first):
    """Instrumented replica of the published hybrid_walk_trace
    (identical walk and counters) that records every probe
    consumed unprobed at a boundary try_cert / fin firing and
    audits it: on-board / occupied / improving vs the running
    extreme at the skip / improving vs the walk's final extreme.
    Returns the walk dict plus the skip stats.  The published
    census machine checks (closed agreement, final-extreme
    equality, verify_cert) catch any improving-final skip, so
    improving_final must be 0 on this census (machine-checked in
    part N); the audit measures how close the gap came (skipped,
    on-board, occupied, improving-at-skip counts)."""
    q1x, q1y = q1
    dx = q2[0] - q1x
    dy = q2[1] - q1y
    d2 = dx * dx + dy * dy
    s = ceil_sqrt(d2)
    win_lim = (s + 2 * H_MAX) ** 2
    pos, neg, sufB_pos, sufB_neg = split_lists(dx, dy)
    npos, nneg = len(pos), len(neg)
    state = {"hi": None, "lo": None, "probes": 0, "evals": 0,
             "bchecks": 0, "idx": {"pos": 0, "neg": 0},
             "prevr4": {"pos": None, "neg": None}}
    closed = {"v": False}
    cert_pair = [None]
    certified = {"v": False, "r4": None, "in_win": False}
    term_type = [None]
    L = {"pos": pos, "neg": neg}
    skips = []

    def hi_fin():
        ip = state["idx"]["pos"]
        if ip >= npos:
            return True
        hi = state["hi"]
        if hi is None:
            return False
        a4min = pos[ip][0] - d2
        if a4min <= 0:
            return False
        return 4 * hi[0] * sufB_pos[ip] <= a4min * hi[1]

    def lo_fin():
        in_ = state["idx"]["neg"]
        if in_ >= nneg:
            return True
        lo = state["lo"]
        if lo is None:
            return False
        a4min = neg[in_][0] - d2
        if a4min <= 0:
            return False
        return 4 * lo[0] * sufB_neg[in_] <= -a4min * lo[1]

    def fin(side):
        return hi_fin() if side == "pos" else lo_fin()

    def try_cert(r4):
        if hi_fin() and lo_fin():
            certified["v"] = True
            certified["r4"] = r4
            certified["in_win"] = r4 <= win_lim
            term_type[0] = "certified"
            return True
        return False

    def crossed():
        hi = state["hi"]
        lo = state["lo"]
        return (hi is not None and lo is not None
                and hi[0] * lo[1] >= lo[0] * hi[1])

    def record_skip(side, A, B, ux, uy, reason):
        px = q1x + ux
        py = q1y + uy
        on_board = 0 <= px <= N and 0 <= py <= N
        occupied = on_board and occ[px][py]
        if side == "pos":
            hi = state["hi"]
            imp_skip = occupied and (hi is None
                                     or A * hi[1] < hi[0] * B)
        else:
            lo = state["lo"]
            imp_skip = occupied and (lo is None
                                     or A * lo[1] > lo[0] * B)
        skips.append((side, A, B, on_board, occupied, imp_skip,
                      reason))

    def walk_side_fin(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    record_skip(side, A, B, ux, uy, "cert")
                    return "term"
                if fin(side):
                    record_skip(side, A, B, ux, uy, "fin")
                    return "fin"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if hi_fin():
                            return "fin"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                        state["bchecks"] += 1
                        if lo_fin():
                            return "fin"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return "fin"

    def walk_side(side):
        lstS = L[side]
        nS = len(lstS)
        while state["idx"][side] < nS:
            (r4, ux, uy, A, B) = lstS[state["idx"][side]]
            state["idx"][side] += 1
            if (state["prevr4"][side] is not None
                    and r4 != state["prevr4"][side]):
                state["bchecks"] += 1
                if try_cert(r4):
                    record_skip(side, A, B, ux, uy, "cert")
                    return "term"
            state["prevr4"][side] = r4
            state["probes"] += 1
            px = q1x + ux
            py = q1y + uy
            if 0 <= px <= N and 0 <= py <= N and occ[px][py]:
                state["evals"] += 1
                if side == "pos":
                    hi = state["hi"]
                    if hi is None or A * hi[1] < hi[0] * B:
                        state["hi"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
                else:
                    lo = state["lo"]
                    if lo is None or A * lo[1] > lo[0] * B:
                        state["lo"] = (A, B, (px, py))
                        if crossed():
                            closed["v"] = True
                            cert_pair[0] = (state["hi"][2],
                                            state["lo"][2])
                            term_type[0] = "closed"
                            return "term"
        last_r4 = lstS[-1][0] if lstS else d2
        if try_cert(last_r4):
            return "term"
        return None

    second = {"neg": "pos", "pos": "neg"}[first]
    r = walk_side_fin(first)
    if r != "term":
        r = walk_side(second)
    if r != "term":
        r = walk_side(first)
    if term_type[0] is None:
        term_type[0] = "exhausted"
    u = state["probes"] + state["evals"] + state["bchecks"]
    hi_f = state["hi"]
    lo_f = state["lo"]
    imp_final = 0
    for (side, A, B, on_board, occupied, imp_skip,
         reason) in skips:
        if not occupied:
            continue
        if side == "pos":
            if hi_f is None or A * hi_f[1] < hi_f[0] * B:
                imp_final += 1
        else:
            if lo_f is None or A * lo_f[1] > lo_f[0] * B:
                imp_final += 1
    walk = {"probes": state["probes"], "evals": state["evals"],
            "bchecks": state["bchecks"], "closed": closed["v"],
            "cert": cert_pair[0], "hi": hi_f, "lo": lo_f,
            "certified": certified["v"],
            "certified_r4": certified["r4"],
            "certified_in_window": certified["in_win"],
            "term_type": term_type[0], "term_cost": u}
    stats = {"skips": len(skips),
             "onboard": sum(1 for s_ in skips if s_[3]),
             "occupied": sum(1 for s_ in skips if s_[4]),
             "improving_at_skip":
                 sum(1 for s_ in skips if s_[5]),
             "improving_final": imp_final,
             "by_reason": {
                 "fin": sum(1 for s_ in skips
                            if s_[6] == "fin"),
                 "cert": sum(1 for s_ in skips
                             if s_[6] == "cert")}}
    return walk, stats


def part_n(bc):
    """Part N: TSM fin bounds + sound boundary structure +
    blanket walk-order menus (K2398 next-task (b))."""
    nv = len(N_VARIANTS)
    vidx = {name: i for i, name in enumerate(N_VARIANTS)}
    pub17_idx = list(range(17))
    sound18_idx = ([vidx["merged"]]
                   + [vidx["%s/%d" % (f, k)]
                      for f in ("neg", "pos")
                      for k in K_GRID_M]
                   + [vidx[v] for v in ("hybs_nf", "hybs_pf",
                                        "tsm_nf", "tsm_pf",
                                        "tsm_merged")])
    all22_idx = list(range(nv))
    check(len(pub17_idx) == 17, "N pub17 size")
    check(len(sound18_idx) == 18, "N sound18 size")
    check(len(all22_idx) == 22, "N all22 size")

    tot = [0] * nv
    cnt = 0
    tt_cnt = {"closed": 0, "certified": 0, "exhausted": 0}
    tt_cost = {t: [0] * nv for t in tt_cnt}
    floor17 = 0
    floor18 = 0
    floor22 = 0
    hind_inter = 0
    pair_argmin = {}
    pair_argmin_tt = {t: {} for t in tt_cnt}
    g_dm2 = {}
    g_db = {}
    g_g = {}
    g_wk = {}
    g_gwk = {}
    cl = {"cnt": 0, "merged": 0, "hyb_nf": 0, "hyb_pf": 0,
          "hyb_best": 0, "hybs_nf": 0, "hybs_pf": 0,
          "hybs_best": 0, "tsm_nf": 0, "tsm_pf": 0,
          "tsm_best": 0, "tsm_merged": 0, "sph1_nf": 0,
          "sph1_pf": 0, "tph1_nf": 0, "tph1_pf": 0,
          "tsm_gt_merged": 0, "hybs_gt_merged": 0}
    ce = {"cnt": 0, "merged": 0, "hyb_nf": 0, "hyb_pf": 0,
          "hyb_best": 0, "hybs_nf": 0, "hybs_pf": 0,
          "hybs_best": 0, "tsm_nf": 0, "tsm_pf": 0,
          "tsm_best": 0, "tsm_merged": 0, "sph1_nf": 0,
          "sph1_pf": 0, "tph1_nf": 0, "tph1_pf": 0}
    ex = {"cnt": 0, "merged": 0, "hyb_nf": 0, "hyb_pf": 0,
          "tsm_merged": 0}
    audit = {"walks": 0, "skips": 0, "onboard": 0, "occupied": 0,
             "improving_at_skip": 0, "improving_final": 0,
             "by_reason": {"fin": 0, "cert": 0},
             "pairs_with_skips": 0}
    dom = {"tsm_vs_hybs": [0, 0, 0], "tsm_vs_hyb": [0, 0, 0],
           "hybs_vs_hyb": [0, 0, 0],
           "tsm_merged_vs_merged": [0, 0, 0]}
    tm_tt = {"closed": 0, "certified": 0, "exhausted": 0}
    tm_conv = {"exhausted_to_certified": 0,
               "certified_stay": 0, "exhausted_stay": 0}

    def process(D):
        nonlocal cnt, floor17, floor18, floor22, hind_inter
        Dset = set(D)
        occ = occ_grid(D)
        dm2 = max(0, len(D) - 2)
        for q1, q2 in combinations(D, 2):
            if prune1(Dset, q1, q2)[0] != UNRESOLVED:
                continue
            dx, dy, v, d2, g = pair_geom(q1, q2)
            info = lat_band(dx, dy)
            hi_pts = [(q1[0] + bx, q1[1] + by)
                      for (bx, by) in info["binders"]]
            lo_pts = [(q1[0] + dx - bx, q1[1] + dy - by)
                      for (bx, by) in info["binders"]]
            bind_in = any(p in Dset for p in hi_pts)
            refl_in = any(p in Dset for p in lo_pts)
            if bind_in or refl_in:
                continue
            bk = d2_bucket(d2)
            wk = w_bucket(info["t_hi"])
            trace_m, walk_m = band_walk_trace(occ, q1, q2)
            u = trace_m["term_cost"]
            tt = trace_m["term_type"]
            tr_nf, w_nf = split_walk_trace(occ, q1, q2, "neg")
            tr_pf, w_pf = split_walk_trace(occ, q1, q2, "pos")
            tr_hnf, w_hnf = hybrid_walk_trace(occ, q1, q2, "neg")
            tr_hpf, w_hpf = hybrid_walk_trace(occ, q1, q2, "pos")
            u_nf = tr_nf["term_cost"]
            u_pf = tr_pf["term_cost"]
            u_hnf = tr_hnf["term_cost"]
            u_hpf = tr_hpf["term_cost"]
            u_ik = []
            for first in ("neg", "pos"):
                for k in K_GRID_M:
                    tr_i, w_i = inter_walk_trace(occ, q1, q2,
                                                 first, k)
                    ui = tr_i["term_cost"]
                    u_ik.append(ui)
                    check(w_i["closed"] == walk_m["closed"],
                          "N inter closed agreement")
                    check(tr_i["term_type"]
                          in ("closed", "certified"),
                          "N inter term type valid")
                    if walk_m["closed"]:
                        check(verify_cert(
                            Dset, q1, q2,
                            ("blocker", w_i["cert"][0],
                             w_i["cert"][1])),
                            "N inter cert verify")
                    else:
                        check(w_i["hi"] == walk_m["hi"]
                              and w_i["lo"] == walk_m["lo"],
                              "N inter extremes agreement")
            tr_snf, w_snf = hybs_walk_trace(occ, q1, q2, "neg")
            tr_spf, w_spf = hybs_walk_trace(occ, q1, q2, "pos")
            tr_tnf, w_tnf = tsmhyb_walk_trace(occ, q1, q2, "neg")
            tr_tpf, w_tpf = tsmhyb_walk_trace(occ, q1, q2, "pos")
            u_snf = tr_snf["term_cost"]
            u_spf = tr_spf["term_cost"]
            u_tnf = tr_tnf["term_cost"]
            u_tpf = tr_tpf["term_cost"]
            tr_tm, w_tm = tsm_merged_walk_trace(occ, q1, q2)
            u_tm = tr_tm["term_cost"]
            # soundness checks: sound walks agree with merged
            for name, w_s, tr_s, u_s in (
                    ("hybs_nf", w_snf, tr_snf, u_snf),
                    ("hybs_pf", w_spf, tr_spf, u_spf),
                    ("tsm_nf", w_tnf, tr_tnf, u_tnf),
                    ("tsm_pf", w_tpf, tr_tpf, u_tpf)):
                check(w_s["closed"] == walk_m["closed"],
                      "N %s closed agreement" % name)
                check(tr_s["term_type"]
                      in ("closed", "certified"),
                      "N %s term type valid" % name)
                if walk_m["closed"]:
                    check(verify_cert(
                        Dset, q1, q2,
                        ("blocker", w_s["cert"][0],
                         w_s["cert"][1])),
                        "N %s cert verify" % name)
                else:
                    check(w_s["hi"] == walk_m["hi"]
                          and w_s["lo"] == walk_m["lo"],
                          "N %s extremes agreement" % name)
            check(w_tm["closed"] == walk_m["closed"],
                  "N tsm_merged closed agreement")
            check(tr_tm["term_type"] in ("closed", "certified",
                                          "exhausted"),
                  "N tsm_merged term type valid")
            if walk_m["closed"]:
                check(u_tm == u, "N tsm_merged closed cost equal")
                check(verify_cert(
                    Dset, q1, q2,
                    ("blocker", w_tm["cert"][0],
                     w_tm["cert"][1])),
                    "N tsm_merged cert verify")
            else:
                check(w_tm["hi"] == walk_m["hi"]
                      and w_tm["lo"] == walk_m["lo"],
                      "N tsm_merged extremes agreement")
                check(u_tm <= u,
                      "N tsm_merged dominance")
            # constructive dominances
            check(u_tnf <= u_snf, "N tsm<=hybs nf")
            check(u_tpf <= u_spf, "N tsm<=hybs pf")
            for u_a, u_b, key3 in ((u_tnf, u_snf,
                                    dom["tsm_vs_hybs"]),
                                   (u_tnf, u_hnf,
                                    dom["tsm_vs_hyb"]),
                                   (u_snf, u_hnf,
                                    dom["hybs_vs_hyb"])):
                if u_a < u_b:
                    key3[0] += 1
                elif u_a == u_b:
                    key3[1] += 1
                else:
                    key3[2] += 1
            if not walk_m["closed"]:
                if u_tm < u:
                    dom["tsm_merged_vs_merged"][0] += 1
                elif u_tm == u:
                    dom["tsm_merged_vs_merged"][1] += 1
                else:
                    dom["tsm_merged_vs_merged"][2] += 1
            # phase-1 mirrors + prefix property
            sph1_nf, rsn_nf = sound_phase1_cost(occ, q1, q2,
                                                "neg", "geo")
            sph1_pf, rsn_pf = sound_phase1_cost(occ, q1, q2,
                                                "pos", "geo")
            tph1_nf, trsn_nf = sound_phase1_cost(occ, q1, q2,
                                                 "neg", "tsm")
            tph1_pf, trsn_pf = sound_phase1_cost(occ, q1, q2,
                                                 "pos", "tsm")
            check((rsn_nf == "fin" and sph1_nf <= u_snf)
                  or (rsn_nf == "term" and sph1_nf == u_snf),
                  "N sph1 nf prefix")
            check((rsn_pf == "fin" and sph1_pf <= u_spf)
                  or (rsn_pf == "term" and sph1_pf == u_spf),
                  "N sph1 pf prefix")
            check((trsn_nf == "fin" and tph1_nf <= u_tnf)
                  or (trsn_nf == "term" and tph1_nf == u_tnf),
                  "N tph1 nf prefix")
            check((trsn_pf == "fin" and tph1_pf <= u_tpf)
                  or (trsn_pf == "term" and tph1_pf == u_tpf),
                  "N tph1 pf prefix")
            check(tph1_nf <= sph1_nf, "N tph1<=sph1 nf")
            check(tph1_pf <= sph1_pf, "N tph1<=sph1 pf")
            # boundary gap audit (published hybrid replica)
            for first in ("neg", "pos"):
                w_a, st_a = hyb_gap_audit(occ, q1, q2, first)
                audit["walks"] += 1
                audit["skips"] += st_a["skips"]
                audit["onboard"] += st_a["onboard"]
                audit["occupied"] += st_a["occupied"]
                audit["improving_at_skip"] += \
                    st_a["improving_at_skip"]
                audit["improving_final"] += \
                    st_a["improving_final"]
                audit["by_reason"]["fin"] += \
                    st_a["by_reason"]["fin"]
                audit["by_reason"]["cert"] += \
                    st_a["by_reason"]["cert"]
                if st_a["skips"]:
                    audit["pairs_with_skips"] += 1
                check(st_a["improving_final"] == 0,
                      "N audit improving_final zero")
                check(w_a["closed"] == walk_m["closed"],
                      "N audit closed agreement")
                if not walk_m["closed"]:
                    check(w_a["hi"] == walk_m["hi"]
                          and w_a["lo"] == walk_m["lo"],
                          "N audit extremes agreement")
            # aggregation
            costs = ([u, u_nf, u_pf, u_hnf, u_hpf] + u_ik
                     + [u_snf, u_spf, u_tnf, u_tpf, u_tm])
            check(len(costs) == nv, "N cost vector size")
            for i, c in enumerate(costs):
                tot[i] += c
                tt_cost[tt][i] += c
            cnt += 1
            tt_cnt[tt] += 1
            floor17 += min(costs[i] for i in pub17_idx)
            floor18 += min(costs[i] for i in sound18_idx)
            floor22 += min(costs)
            hind_inter += min(u_ik)
            am = min(range(nv), key=lambda i: costs[i])
            pair_argmin[N_VARIANTS[am]] = \
                pair_argmin.get(N_VARIANTS[am], 0) + 1
            pair_argmin_tt[tt][N_VARIANTS[am]] = \
                pair_argmin_tt[tt].get(N_VARIANTS[am], 0) + 1
            for gdict, keyv in ((g_dm2, dm2),
                                (g_db, (dm2, bk)), (g_g, g),
                                (g_wk, wk), (g_gwk, (g, wk))):
                e = gdict.get(keyv)
                if e is None:
                    e = [0] * nv
                    gdict[keyv] = e
                for i, c in enumerate(costs):
                    e[i] += c
            if tt == "closed":
                cl["cnt"] += 1
                cl["merged"] += u
                cl["hyb_nf"] += u_hnf
                cl["hyb_pf"] += u_hpf
                cl["hyb_best"] += min(u_hnf, u_hpf)
                cl["hybs_nf"] += u_snf
                cl["hybs_pf"] += u_spf
                cl["hybs_best"] += min(u_snf, u_spf)
                cl["tsm_nf"] += u_tnf
                cl["tsm_pf"] += u_tpf
                cl["tsm_best"] += min(u_tnf, u_tpf)
                cl["tsm_merged"] += u_tm
                cl["sph1_nf"] += sph1_nf
                cl["sph1_pf"] += sph1_pf
                cl["tph1_nf"] += tph1_nf
                cl["tph1_pf"] += tph1_pf
                if min(u_snf, u_spf) > u:
                    cl["hybs_gt_merged"] += 1
                if min(u_tnf, u_tpf) > u:
                    cl["tsm_gt_merged"] += 1
            elif tt == "certified":
                ce["cnt"] += 1
                ce["merged"] += u
                ce["hyb_nf"] += u_hnf
                ce["hyb_pf"] += u_hpf
                ce["hyb_best"] += min(u_hnf, u_hpf)
                ce["hybs_nf"] += u_snf
                ce["hybs_pf"] += u_spf
                ce["hybs_best"] += min(u_snf, u_spf)
                ce["tsm_nf"] += u_tnf
                ce["tsm_pf"] += u_tpf
                ce["tsm_best"] += min(u_tnf, u_tpf)
                ce["tsm_merged"] += u_tm
                ce["sph1_nf"] += sph1_nf
                ce["sph1_pf"] += sph1_pf
                ce["tph1_nf"] += tph1_nf
                ce["tph1_pf"] += tph1_pf
            else:
                ex["cnt"] += 1
                ex["merged"] += u
                ex["hyb_nf"] += u_hnf
                ex["hyb_pf"] += u_hpf
                ex["tsm_merged"] += u_tm
            tm_tt_key = tr_tm["term_type"]
            tm_tt[tm_tt_key] += 1
            if tt == "exhausted" and tm_tt_key == "certified":
                tm_conv["exhausted_to_certified"] += 1
            elif tt == "exhausted":
                tm_conv["exhausted_stay"] += 1
            elif tt == "certified":
                tm_conv["certified_stay"] += 1

    pid = 0
    for n_occ in FILLS:
        for seed in range(1, 21):
            process(uniform_position(BOARD, n_occ, seed))
            pid += 1
        print("part N fill %d done" % n_occ, flush=True)
    for name, order in (("cluster", CLUSTER_ORDER),
                       ("rows", ROW_ORDER),
                       ("checker", CHECKER_ORDER)):
        for n_occ in (24, 48, 73):
            process(ordered_position(order, n_occ))
            pid += 1
        print("part N family %s done" % name, flush=True)
    check(pid == 229, "N position count 229")

    # ---- pins against the published K2398 constants ----
    check(cnt == 28682, "N none count pin")
    for name, val in PIN_NM_WALK.items():
        check(tot[vidx[name]] == val,
              "N %s total pin" % name)
    for name, val in PIN_NM_INTER.items():
        check(tot[vidx[name]] == val,
              "N inter %s total pin" % name)
    check(hind_inter == PIN_NM_HINDSIGHT_INTER,
          "N inter hindsight pin")
    check(floor17 == PIN_NM_FLOOR17, "N floor17 pin")
    for t, val in PIN_NM_TT.items():
        check(tt_cnt[t] == val, "N tt cnt pin %s" % t)
    for t, val in PIN_NM_TT_COSTS.items():
        check(tt_cost[t][vidx["merged"]] == val,
              "N tt cost pin %s" % t)
    check(cl["cnt"] == PIN_NM_CLOSED["cnt"], "N closed cnt pin")
    check(cl["merged"] == PIN_NM_CLOSED["merged"],
          "N closed merged pin")
    check(cl["hyb_best"] == PIN_NM_CLOSED["hyb_best"],
          "N closed hyb_best pin")
    check(cl["hyb_nf"] == PIN_NM_CLOSED["hyb_nf"],
          "N closed hyb_nf pin")
    check(cl["hyb_pf"] == PIN_NM_CLOSED["hyb_pf"],
          "N closed hyb_pf pin")
    check(ce["cnt"] == PIN_NM_CERT["cnt"], "N cert cnt pin")
    check(ce["merged"] == PIN_NM_CERT["merged"],
          "N cert merged pin")
    check(ce["hyb_best"] == PIN_NM_CERT["hyb_best"],
          "N cert hyb_best pin")
    check(ce["hyb_nf"] == PIN_NM_CERT["hyb_nf"],
          "N cert hyb_nf pin")
    check(ce["hyb_pf"] == PIN_NM_CERT["hyb_pf"],
          "N cert hyb_pf pin")
    check(tt_cost["closed"][vidx["hyb_nf"]]
          == PIN_NM_CLOSED["hyb_nf"],
          "N closed hyb_nf tt pin")
    check(tt_cost["closed"][vidx["hyb_pf"]]
          == PIN_NM_CLOSED["hyb_pf"],
          "N closed hyb_pf tt pin")
    check(tt_cost["certified"][vidx["hyb_nf"]]
          == PIN_NM_CERT["hyb_nf"],
          "N cert hyb_nf tt pin")
    check(tt_cost["certified"][vidx["hyb_pf"]]
          == PIN_NM_CERT["hyb_pf"],
          "N cert hyb_pf tt pin")
    check(tot[vidx["tsm_merged"]] <= PIN_NM_WALK["merged"],
          "N tsm_merged <= merged")
    check(tot[vidx["tsm_merged"]] <= PIN_NM_TIGHT_MERGED,
          "N tsm_merged <= tight-merged")

    # ---- menus (per-group hindsight-best single variant) ----
    def menu(gdict, idxs):
        total = 0
        hist = {}
        for keyv, sums in gdict.items():
            best = min(idxs, key=lambda i: sums[i])
            total += sums[best]
            name = N_VARIANTS[best]
            hist[name] = hist.get(name, 0) + 1
        return total, hist

    keys = (("dm2", g_dm2, lambda t: str(t)),
            ("dm2_bucket", g_db,
             lambda t: "%d/%d" % (t[0], t[1])),
            ("g", g_g, lambda t: str(t)),
            ("wk", g_wk, lambda t: str(t)),
            ("g_wk", g_gwk, lambda t: "%d/%d" % (t[0], t[1])))
    menus = {}
    for kname, gdict, fmt in keys:
        m17, h17 = menu(gdict, pub17_idx)
        m18, h18 = menu(gdict, sound18_idx)
        m22, h22 = menu(gdict, all22_idx)
        menus[kname] = {
            "groups": len(gdict),
            "pub17": m17, "sound18": m18, "all22": m22,
            "argmin_hist_all22": h22}
    merged_total = tot[vidx["merged"]]

    def menu_out(m):
        return {"menu_total": m,
                "recoverable": merged_total - m,
                "per_pair_residual": m - floor22}

    return {
        "variants": N_VARIANTS,
        "cnt": cnt,
        "walk_totals": {name: tot[i]
                        for i, name in enumerate(N_VARIANTS)},
        "term_type_counts": tt_cnt,
        "term_type_costs": {
            t: {name: tt_cost[t][i]
                for i, name in enumerate(N_VARIANTS)}
            for t in tt_cost},
        "floors": {"pub17": floor17, "sound18": floor18,
                   "all22": floor22,
                   "interleave12": hind_inter},
        "pair_argmin_all22": pair_argmin,
        "pair_argmin_by_merged_tt": pair_argmin_tt,
        "menus": menus,
        "menu_decomposition": {
            kname: {"pub17": menu_out(menus[kname]["pub17"]),
                    "sound18": menu_out(
                        menus[kname]["sound18"]),
                    "all22": menu_out(menus[kname]["all22"])}
            for kname, _, _ in keys},
        "closed_structure": cl,
        "certified_structure": ce,
        "exhausted_structure": ex,
        "tsm_merged": {
            "total": tot[vidx["tsm_merged"]],
            "term_types": tm_tt,
            "conversion_vs_merged": tm_conv,
            "vs_merged": dom["tsm_merged_vs_merged"]},
        "dominance_census": dom,
        "phase1_depth": {
            "published_closed": {
                "nf": PIN_NM_CLOSED["ph1_nf"],
                "pf": PIN_NM_CLOSED["ph1_pf"]},
            "hybs_closed": {"nf": cl["sph1_nf"],
                            "pf": cl["sph1_pf"]},
            "tsm_closed": {"nf": cl["tph1_nf"],
                           "pf": cl["tph1_pf"]},
            "hybs_certified": {"nf": ce["sph1_nf"],
                               "pf": ce["sph1_pf"]},
            "tsm_certified": {"nf": ce["tph1_nf"],
                              "pf": ce["tph1_pf"]}},
        "boundary_gap_audit": audit,
    }

# ---------------------------------------------------------------- main
def main():
    os.makedirs("output", exist_ok=True)
    log = {}
    print("part A: theory (verbatim K2381: identities, laws, "
          "BAND-FINAL, witness, GEN-THIGH)", flush=True)
    log["part_a"] = part_a()
    print("part A done: %s" % json.dumps(log["part_a"], sort_keys=True),
          flush=True)
    print("part A5: routing theory (LAT-NONPOS, BOTH-BINDER-EMPTY "
          "laws, sublist integrity, per-side final)", flush=True)
    log["part_a5"] = part_a5()
    print("part A5 done: %s" % json.dumps(log["part_a5"], sort_keys=True),
          flush=True)
    print("part B/C: baseline replication + binder routing measurement",
          flush=True)
    log["part_bc"] = part_bc()
    ov = log["part_bc"]["overall"]
    print("part B/C done: both=%d one=%d none=%d band=%d "
          "routed_band=%d fw_band=%d"
          % (ov["route_both"], ov["route_hionly"] + ov["route_loonly"],
             ov["route_none"], ov["band_pairs"], ov["routed_band"],
             ov["fw_band"]), flush=True)
    print("part D: pipeline accounting", flush=True)
    log["part_d"] = part_d(log["part_bc"])
    print("part E: route-front audit + adaptive sweeps", flush=True)
    log["part_e"] = part_e(log["part_bc"], log["part_d"])
    print("part F: staged D-point budgets + per-dm2 adaptation",
          flush=True)
    log["part_f"] = part_f(log["part_bc"], log["part_d"],
                           log["part_e"])
    print("part I: phase-1-extended hybrid sign-split NONE walk "
          "(K2389 next-task (b))", flush=True)
    log["part_i"] = part_i(log["part_bc"], log["part_d"],
                           log["part_e"], log["part_f"])
    print("part I done", flush=True)
    print("part J: a-priori pair features beyond d2 "
          "(K2390 next-task (c))", flush=True)
    log["part_j"] = part_j(log["part_bc"], log["part_i"])
    print("part J done", flush=True)
    print("part K: dcls-table fold-back compression "
          "(K2392 next-task (b))", flush=True)
    log["part_k"] = part_k(log["part_bc"], log["part_j"])
    print("part K done", flush=True)
    print("part L: non-hindsight exception selection "
          "(K2394 next-task (c))", flush=True)
    log["part_l"] = part_l(log["part_bc"], log["part_j"],
                           log["part_k"])
    print("part L done", flush=True)
    print("part M: interleave family + closed over-walk structure "
          "(K2390 (d) / K2396 (d))", flush=True)
    log["part_m"] = part_m(log["part_bc"], log["part_i"])
    print("part M done", flush=True)
    print("part N: TSM fin bounds + sound boundary structure + "
          "blanket walk-order menus (K2398 (b))", flush=True)
    log["part_n"] = part_n(log["part_bc"])
    print("part N done", flush=True)
    log["checks"] = CHECKS
    log["failures"] = len(FAILS)
    rows = []
    for r in log["part_bc"]["positions"]:
        rows.append({k: r[k] for k in (
            "family", "n_occ", "seed", "dsize", "pairs", "unresolved",
            "unres_empty", "unres_nonempty", "tests", "btests",
            "route_both", "route_hionly", "route_loonly", "route_none",
            "routed_closed", "routed_band", "fw_closed", "fw_band",
            "routed_probes_sum", "routed_evals_sum",
            "routed_bchecks_sum", "fw_probes_sum", "fw_evals_sum",
            "fw_bchecks_sum", "div_cost_at_k16", "one_cost_at_k16",
            "none_cost_at_k16", "closed_at_k", "cost_at_k",
            "pipeline1_evals", "naive_evals", "band_pairs")})
    log["positions"] = rows
    log["samples"] = log["part_bc"]["samples"][:40]
    ov_out = {k: ov[k] for k in AGG_KEYS}
    for key in HIST_KEYS:
        ov_out[key] = ov[key]
    ov_out["closed_at_k"] = ov["closed_at_k"]
    ov_out["cost_at_k"] = ov["cost_at_k"]
    for key in ("div_closed_at_k", "one_closed_at_k",
                "none_closed_at_k", "div_cost_at_k",
                "one_cost_at_k", "none_cost_at_k",
                "one_unclosed_dm2_at_k", "none_unclosed_dm2_at_k",
                "nondiv_empty_unclosed_at_k",
                "one_dm_walk_hist", "none_dm_walk_hist",
                "both_dm_hist"):
        ov_out[key] = ov[key]
    ov_out["positions"] = ov["positions"]
    ov_out["dsizes"] = ov["dsizes"]
    log["overall"] = ov_out
    del log["part_bc"]["positions"]
    del log["part_bc"]["samples"]
    with open("output/tsmwalk-log.json", "w",
              encoding="utf-8") as fh:
        json.dump(log, fh, sort_keys=True, indent=1)
        fh.write("\n")
    pd = log["part_d"]
    print("routed pipeline %d (btest %d + routed %d + fw %d + tests %d)"
          % (pd["routed_pipeline"], pd["btests"], pd["routed_walk_cost"],
             pd["fw_walk_cost"], ov["tests"]), flush=True)
    print("vs pipeline2p K16 %d guarded %d bandwalk %d naive %d"
          % (pd["pipeline2p_K16"], pd["pipeline2p_guarded_K16"],
             pd["bandwalk_pipeline_published"], pd["naive"]), flush=True)
    print("hybrid2p diverted K16 %d" % pd["hybrid2p_diverted_K16"],
          flush=True)
    if "mean_new_residue_per_pair" in pd:
        mn = pd["mean_new_residue_per_pair"]
        print("new residue walk %d = %.2f/pair vs published walk %d "
              "brute %d" % (mn[0], mn[0] / mn[1],
                            pd["residue_walk_cost_published"],
                            pd["residue_brute_cost_published"]),
              flush=True)
    pe = log["part_e"]
    cor = pe["correction"]
    print("E1 correction: published hybrid K16 %d is UNSOUND: "
          "%d empty non-diverted pairs unclosed at K16; sound %d "
          "(+%d) vs guarded K16 %d -> claim retracted"
          % (cor["published_hybrid_K16"],
             cor["nondiv_empty_unclosed_K16"],
             cor["sound_hybrid_K16"], cor["missing_units"],
             cor["guarded_K16"]), flush=True)
    print("E3 front K16 %d = %.2f%% of naive (vs guarded K16 %d)"
          % (pe["front"][2], 100.0 * pe["front"][2] / pd["naive"],
             PIN_PIPELINE2P_GUARDED_K16), flush=True)
    bs = pe["best_sound_configuration"]
    print("E4/E5 best sound config %d = %.2f%% of naive "
          "(oracle %d)"
          % (bs["total"], 100.0 * bs["total"] / pd["naive"],
             pe["oracle_total_with_btest"]), flush=True)
    print("E7 ordering: current %d vs binder-front g1 %d g2 %d"
          % (pe["ordering"]["current_after_tests"],
             pe["ordering"]["binder_before_blocker_g1"],
             pe["ordering"]["binder_before_midrow_g2"]), flush=True)
    pf = log["part_f"]
    print("F2 static staged best %d | F3 early-brute staged %d "
          "(G0=%d)" % (pf["static_staged_best"],
                       pf["early_brute_staged_best"]["total"],
                       pf["early_brute_staged_best"]["G0"]), flush=True)
    print("F4 per-dm2 adaptive %d = %.2f%% of naive (vs published "
          "best %d)" % (pf["per_dm2_total"],
                        100.0 * pf["per_dm2_total"] / pd["naive"],
                        pe["early_brute_best"]["total"]), flush=True)
    print("G per-(dm2,bucket) adaptive %d = %.2f%% of naive"
          % (pf["per_dm2_bucket_total"],
             100.0 * pf["per_dm2_bucket_total"] / pd["naive"]),
          flush=True)
    print("F5 per-position oracle %d | F6 oracles: tightened %d "
          "early-brute %d" % (pf["per_position_oracle_total"],
                              pf["oracle_pair_tightened"],
                              pf["oracle_pair_early_brute"]),
          flush=True)
    pi_out = log["part_i"]
    wc = pi_out["walk_comparison"]
    print("I walk comparison: merged %d vs split-nf %d split-pf %d "
          "hindsight-best %d (cnt %d)"
          % (wc["merged_total"], wc["split_nf_total"],
             wc["split_pf_total"], wc["split_hindsight_best_total"],
             wc["cnt"]), flush=True)
    hc = pi_out["hybrid_comparison"]
    print("I hybrid comparison: merged %d vs hyb-nf %d hyb-pf %d "
          "hindsight-best %d"
          % (hc["merged_total"], hc["hyb_nf_total"],
             hc["hyb_pf_total"], hc["hyb_hindsight_best_total"]),
          flush=True)
    print("I hybrid term types: merged %s | hnf %s | hpf %s"
          % (json.dumps(hc["term_types"]["merged"], sort_keys=True),
             json.dumps(hc["term_types"]["hnf"], sort_keys=True),
             json.dumps(hc["term_types"]["hpf"], sort_keys=True)),
          flush=True)
    print("I hybrid term-type costs (merged-keyed): %s"
          % json.dumps(hc["term_type_costs"], sort_keys=True),
          flush=True)
    print("I capped hybrid blanket (cap: nf pf): %s"
          % json.dumps(
              {str(C): [hc["cap_nf_totals"][i],
                        hc["cap_pf_totals"][i]]
               for i, C in enumerate(hc["cap_grid"])},
              sort_keys=True), flush=True)
    print("I capped hybrid cost by merged tt (nf): %s"
          % json.dumps(
              {str(C): hc["cap_nf_cost_by_merged_tt"][i]
               for i, C in enumerate(hc["cap_grid"])},
              sort_keys=True), flush=True)
    print("I tight-merged walk: blanket %d (merged %d) | term "
          "types %s | cost by merged tt %s"
          % (hc["tight_total"], hc["merged_total"],
             json.dumps(hc["tight_term_types"], sort_keys=True),
             json.dumps(hc["tight_cost_by_merged_tt"],
                        sort_keys=True)), flush=True)
    print("I per-dm2: baseline %d ext %d ext2 %d ext3 %d ext4 %d"
          " | per-(dm2,bucket): baseline %d ext %d ext2 %d ext3 %d"
          " ext4 %d"
          % (pi_out["per_dm2"]["baseline_total"],
             pi_out["per_dm2"]["extended_total"],
             pi_out["per_dm2"]["extended2_total"],
             pi_out["per_dm2"]["extended3_total"],
             pi_out["per_dm2"]["extended4_total"],
             pi_out["per_dm2_bucket"]["baseline_total"],
             pi_out["per_dm2_bucket"]["extended_total"],
             pi_out["per_dm2_bucket"]["extended2_total"],
             pi_out["per_dm2_bucket"]["extended3_total"],
             pi_out["per_dm2_bucket"]["extended4_total"]), flush=True)
    print("I oracles: tight %d -> %d -> %d -> %d -> %d | "
          "early-brute %d -> %d -> %d -> %d -> %d"
          % (pi_out["oracles"]["tightened_published"],
             pi_out["oracles"]["tightened_extended"],
             pi_out["oracles"]["tightened_extended2"],
             pi_out["oracles"]["tightened_extended3"],
             pi_out["oracles"]["tightened_extended4"],
             pi_out["oracles"]["early_brute_published"],
             pi_out["oracles"]["early_brute_extended"],
             pi_out["oracles"]["early_brute_extended2"],
             pi_out["oracles"]["early_brute_extended3"],
             pi_out["oracles"]["early_brute_extended4"]), flush=True)
    pj = log["part_j"]
    print("J counts: both %d one %d none %d | oracle pins "
          "tight %d eb %d"
          % (pj["counts"]["both"], pj["counts"]["one"],
             pj["counts"]["none"],
             pj["oracles_recheck"]["tight_ext4"],
             pj["oracles_recheck"]["eb_ext4"]), flush=True)
    print("J menus: db %d (pin) dbg %d dbw %d dbgw %d dbd %d "
          "full %d dcls %d"
          % (pj["menus"]["db"]["total"],
             pj["menus"]["dbg"]["total"],
             pj["menus"]["dbw"]["total"],
             pj["menus"]["dbgw"]["total"],
             pj["menus"]["dbd"]["total"],
             pj["menus"]["full"]["total"],
             pj["menus"]["dcls"]["total"]), flush=True)
    print("J groups: db %d dbg %d dbw %d dbgw %d dbd %d full %d"
          " dcls %d | median sizes %d %d %d %d %d %d %d"
          % (pj["menus"]["db"]["groups"],
             pj["menus"]["dbg"]["groups"],
             pj["menus"]["dbw"]["groups"],
             pj["menus"]["dbgw"]["groups"],
             pj["menus"]["dbd"]["groups"],
             pj["menus"]["full"]["groups"],
             pj["menus"]["dcls"]["groups"],
             pj["menus"]["db"]["median_size"],
             pj["menus"]["dbg"]["median_size"],
             pj["menus"]["dbw"]["median_size"],
             pj["menus"]["dbgw"]["median_size"],
             pj["menus"]["dbd"]["median_size"],
             pj["menus"]["full"]["median_size"],
             pj["menus"]["dcls"]["median_size"]), flush=True)
    print("J gaps to tight/eb: db %d/%d dbg %d/%d dbw %d/%d "
          "dbgw %d/%d dbd %d/%d full %d/%d dcls %d/%d"
          % (pj["gaps"]["db"]["to_tight"],
             pj["gaps"]["db"]["to_eb"],
             pj["gaps"]["dbg"]["to_tight"],
             pj["gaps"]["dbg"]["to_eb"],
             pj["gaps"]["dbw"]["to_tight"],
             pj["gaps"]["dbw"]["to_eb"],
             pj["gaps"]["dbgw"]["to_tight"],
             pj["gaps"]["dbgw"]["to_eb"],
             pj["gaps"]["dbd"]["to_tight"],
             pj["gaps"]["dbd"]["to_eb"],
             pj["gaps"]["full"]["to_tight"],
             pj["gaps"]["full"]["to_eb"],
             pj["gaps"]["dcls"]["to_tight"],
             pj["gaps"]["dcls"]["to_eb"]), flush=True)
    print("J best-census (route/fam): %s"
          % json.dumps(pj["best_census"]["route_fam"],
                       sort_keys=True), flush=True)
    print("J eb-gap decomp by route db/full/dcls: %s | %s | %s"
          % (json.dumps(
              pj["gap_decomp_eb"]["db"]["by_route"],
              sort_keys=True),
             json.dumps(
                 pj["gap_decomp_eb"]["full"]["by_route"],
                 sort_keys=True),
             json.dumps(
                 pj["gap_decomp_eb"]["dcls"]["by_route"],
                 sort_keys=True)), flush=True)
    print("J dcls-key eb-gap by fam: %s | by wk: %s"
          % (json.dumps(
                 pj["gap_decomp_eb"]["dcls"]["by_family"],
                 sort_keys=True),
             json.dumps(
                 pj["gap_decomp_eb"]["dcls"]["by_wk"],
                 sort_keys=True)), flush=True)
    pk = log["part_k"]
    print("K lattice refit totals: dm2 %d db %d(pin) dg %d "
          "dw %d dgw %d dbg %d(pin) dbw %d(pin) dbgw %d(pin) "
          "dbd %d(pin) ddg %d ddw %d ddgw %d full %d(pin) "
          "dcls %d(pin)"
          % (pk["lattice"]["dm2"]["total"],
             pk["lattice"]["db"]["total"],
             pk["lattice"]["dg"]["total"],
             pk["lattice"]["dw"]["total"],
             pk["lattice"]["dgw"]["total"],
             pk["lattice"]["dbg"]["total"],
             pk["lattice"]["dbw"]["total"],
             pk["lattice"]["dbgw"]["total"],
             pk["lattice"]["dbd"]["total"],
             pk["lattice"]["ddg"]["total"],
             pk["lattice"]["ddw"]["total"],
             pk["lattice"]["ddgw"]["total"],
             pk["lattice"]["full"]["total"],
             pk["lattice"]["dcls"]["total"]), flush=True)
    print("K foldback totals: dm2 %d db %d dg %d dw %d dgw %d "
          "dbg %d dbw %d dbgw %d dbd %d ddg %d ddw %d ddgw %d "
          "full %d dcls %d (== refit)"
          % (pk["foldback"]["dm2"]["total"],
             pk["foldback"]["db"]["total"],
             pk["foldback"]["dg"]["total"],
             pk["foldback"]["dw"]["total"],
             pk["foldback"]["dgw"]["total"],
             pk["foldback"]["dbg"]["total"],
             pk["foldback"]["dbw"]["total"],
             pk["foldback"]["dbgw"]["total"],
             pk["foldback"]["dbd"]["total"],
             pk["foldback"]["ddg"]["total"],
             pk["foldback"]["ddw"]["total"],
             pk["foldback"]["ddgw"]["total"],
             pk["foldback"]["full"]["total"],
             pk["foldback"]["dcls"]["total"]), flush=True)
    print("K dcls vocabulary: brute_all groups %d | distinct "
          "one %d none %d"
          % (pk["dcls_vocabulary"]["brute_all_groups"],
             pk["dcls_vocabulary"]["distinct_one"],
             pk["dcls_vocabulary"]["distinct_none"]),
          flush=True)
    print("K exceptions (K50/K90/positive of %d groups): %s"
          % (pk["lattice"]["dcls"]["groups"],
             json.dumps(
                 {b: [pk["exceptions"][b]["k_for_50pct"],
                      pk["exceptions"][b]["k_for_90pct"],
                      pk["exceptions"][b]["positive_groups"],
                      pk["exceptions"][b]["total_saving"]]
                  for b in sorted(pk["exceptions"])},
                 sort_keys=True)), flush=True)
    print("K cv mod2 test-cost sums: %s"
          % json.dumps(
              {f: pk["cv"]["mod2"][f]["test_cost_sum"]
               for f in sorted(pk["cv"]["mod2"])},
              sort_keys=True), flush=True)
    print("K cv mod2 generalization loss: %s"
          % json.dumps(
              {f: pk["cv"]["mod2"][f]["generalization_loss"]
               for f in sorted(pk["cv"]["mod2"])},
              sort_keys=True), flush=True)
    print("K cv mod5 test-cost sums: %s"
          % json.dumps(
              {f: pk["cv"]["mod5"][f]["test_cost_sum"]
               for f in sorted(pk["cv"]["mod5"])},
              sort_keys=True), flush=True)
    print("K cv mod5 generalization loss: %s"
          % json.dumps(
              {f: pk["cv"]["mod5"][f]["generalization_loss"]
               for f in sorted(pk["cv"]["mod5"])},
              sort_keys=True), flush=True)
    if FAILS:
        print("FOLDBACK_FAIL checks=%d failures=%d"
              % (CHECKS, len(FAILS)))
        for lab in FAILS[:50]:
            print("  " + lab)
        sys.exit(1)
    pl = log["part_l"]
    print("L1 savings (total/positive/neg-sum): %s"
          % json.dumps(
              {b: [pl["l1"][b]["total_saving"],
                   pl["l1"][b]["positive_groups"],
                   pl["l1"][b]["negative_sum"]]
               for b in sorted(pl["l1"])}, sort_keys=True),
          flush=True)
    print("L2 between/total (db): %s"
          % json.dumps(
              {f: pl["l2"]["bases"]["db"][f]
               ["between_over_total"]
               for f in sorted(pl["l2"]["bases"]["db"])},
              sort_keys=True), flush=True)
    print("L2 forward selection: %s"
          % json.dumps(pl["l2"]["forward_db"]["selected"],
                       sort_keys=True), flush=True)
    print("L3 db at-pos/argmin: %s"
          % json.dumps(
              {r: [pl["l3"]["bases"]["db"][r]["at_pos"],
                   pl["l3"]["bases"]["db"][r]["argmin"]
                   ["route_total"]]
               for r in sorted(pl["l3"]["bases"]["db"])},
              sort_keys=True), flush=True)
    print("L4A fb-base test sums (mod2): %s"
          % json.dumps(
              {"%s/%s" % (s, b):
               pl["l4"]["foldback_base"]["%s/%s" % (s, b)]
               ["variants"]["base"]["test_cost_sum"]
               for s, b in (("mod2", "db"), ("mod2", "dbg"))},
              sort_keys=True), flush=True)
    print("L4A fb-base hindsight vs mean_dm2+bk (mod2/db): %s"
          % json.dumps(
              {v: pl["l4"]["foldback_base"]["mod2/db"]
               ["variants"][v]["test_cost_sum"]
               for v in ("base", "hindsight", "mean_dm2+bk")},
              sort_keys=True), flush=True)
    print("L4B refit-base hindsight vs base (mod2): %s"
          % json.dumps(
              {"%s/%s" % (s, b):
               [pl["l4"]["refit_base"]["%s/%s" % (s, b)]
                ["variants"][v]["test_cost_sum"]
                for v in ("base", "hindsight")]
               for s, b in (("mod2", "db"), ("mod2", "dbg"))},
              sort_keys=True), flush=True)
    pm = log["part_m"]
    print("M walk totals (merged/ss_nf/ss_pf/hyb_nf/hyb_pf): "
          "%d/%d/%d/%d/%d"
          % (pm["walk_totals"]["merged"],
             pm["walk_totals"]["ss_nf"],
             pm["walk_totals"]["ss_pf"],
             pm["walk_totals"]["hyb_nf"],
             pm["walk_totals"]["hyb_pf"]), flush=True)
    print("M interleave curve (first/k: total): %s"
          % json.dumps(pm["interleave_totals"], sort_keys=True),
          flush=True)
    print("M interleave census vs merged (win/tie/loss): %s"
          % json.dumps(pm["interleave_census"], sort_keys=True),
          flush=True)
    print("M interleave hindsight best / walk-family floor: "
          "%d / %d (merged %d)"
          % (pm["interleave_hindsight_best"],
             pm["walk_family_floor"],
             pm["walk_totals"]["merged"]), flush=True)
    pcs = pm["closed_structure"]
    print("M closed structure: cnt=%d merged=%d hyb_best=%d "
          "ph1_nf=%d ph1_pf=%d ph1>merged nf/pf=%d/%d"
          % (pcs["cnt"], pcs["merged_cost"], pcs["hyb_best_cost"],
             pcs["phase1_nf_cost"], pcs["phase1_pf_cost"],
             pcs["phase1_gt_merged_nf"],
             pcs["phase1_gt_merged_pf"]), flush=True)
    print("M certified structure: cnt=%d merged=%d hyb_best=%d"
          % (pm["certified_structure"]["cnt"],
             pm["certified_structure"]["merged_cost"],
             pm["certified_structure"]["hyb_best_cost"]),
          flush=True)
    print("M menu ext5 per-db: %d (ext4 %d, flips %d)"
          % (pm["menu_ext5"]["per_dm2_bucket"]["ext5_total"],
             pm["menu_ext5"]["per_dm2_bucket"]["ext4_total"],
             len(pm["menu_ext5"]["per_dm2_bucket"]["flips"])),
          flush=True)
    print("M menu ext5 per-dm2: %d (ext4 %d, flips %d)"
          % (pm["menu_ext5"]["per_dm2"]["ext5_total"],
             pm["menu_ext5"]["per_dm2"]["ext4_total"],
             len(pm["menu_ext5"]["per_dm2"]["flips"])),
          flush=True)
    pn = log["part_n"]
    print("N walk totals (merged/ss/hyb pinned, new: "
          "hybs_nf/hybs_pf/tsm_nf/tsm_pf/tsm_merged): "
          "%d/%d/%d/%d/%d | %d/%d/%d/%d/%d"
          % (pn["walk_totals"]["merged"],
             pn["walk_totals"]["ss_nf"],
             pn["walk_totals"]["ss_pf"],
             pn["walk_totals"]["hyb_nf"],
             pn["walk_totals"]["hyb_pf"],
             pn["walk_totals"]["hybs_nf"],
             pn["walk_totals"]["hybs_pf"],
             pn["walk_totals"]["tsm_nf"],
             pn["walk_totals"]["tsm_pf"],
             pn["walk_totals"]["tsm_merged"]), flush=True)
    print("N floors: pub17 %d (pin) | sound18 %d | all22 %d | "
          "inter12 %d (pin)"
          % (pn["floors"]["pub17"], pn["floors"]["sound18"],
             pn["floors"]["all22"], pn["floors"]["interleave12"]),
          flush=True)
    print("N menus (merged %d): %s"
          % (pn["walk_totals"]["merged"],
             json.dumps({k: {"groups": v["groups"],
                             "pub17": v["pub17"],
                             "sound18": v["sound18"],
                             "all22": v["all22"]}
                         for k, v in pn["menus"].items()},
                        sort_keys=True)), flush=True)
    print("N gap decomposition (all22): %s"
          % json.dumps({k: v["all22"]
                        for k, v in
                        pn["menu_decomposition"].items()},
                        sort_keys=True), flush=True)
    print("N closed structure: merged %d | hyb_best %d | "
          "hybs_best %d | tsm_best %d | tsm_merged %d | "
          "ph1 pub/sph1/tsm nf %d/%d/%d pf %d/%d/%d"
          % (pn["closed_structure"]["merged"],
             pn["closed_structure"]["hyb_best"],
             pn["closed_structure"]["hybs_best"],
             pn["closed_structure"]["tsm_best"],
             pn["closed_structure"]["tsm_merged"],
             pn["phase1_depth"]["published_closed"]["nf"],
             pn["phase1_depth"]["hybs_closed"]["nf"],
             pn["phase1_depth"]["tsm_closed"]["nf"],
             pn["phase1_depth"]["published_closed"]["pf"],
             pn["phase1_depth"]["hybs_closed"]["pf"],
             pn["phase1_depth"]["tsm_closed"]["pf"]), flush=True)
    print("N certified structure: merged %d | hyb_best %d | "
          "hybs_best %d | tsm_best %d | tsm_merged %d"
          % (pn["certified_structure"]["merged"],
             pn["certified_structure"]["hyb_best"],
             pn["certified_structure"]["hybs_best"],
             pn["certified_structure"]["tsm_best"],
             pn["certified_structure"]["tsm_merged"]),
          flush=True)
    print("N tsm-merged: total %d (merged %d, tight %d) | "
          "term types %s | conversion %s"
          % (pn["tsm_merged"]["total"],
             pn["walk_totals"]["merged"], PIN_NM_TIGHT_MERGED,
             json.dumps(pn["tsm_merged"]["term_types"],
                       sort_keys=True),
             json.dumps(pn["tsm_merged"]["conversion_vs_merged"],
                       sort_keys=True)), flush=True)
    print("N dominance census (win/tie/loss): tsm_vs_hybs %s "
          "tsm_vs_hyb %s hybs_vs_hyb %s tsm_merged_vs_merged %s"
          % (pn["dominance_census"]["tsm_vs_hybs"],
             pn["dominance_census"]["tsm_vs_hyb"],
             pn["dominance_census"]["hybs_vs_hyb"],
             pn["dominance_census"]["tsm_merged_vs_merged"]),
          flush=True)
    print("N boundary gap audit: walks %d skips %d onboard %d "
          "occupied %d improving_at_skip %d improving_final %d "
          "(pairs with skips %d)"
          % (pn["boundary_gap_audit"]["walks"],
             pn["boundary_gap_audit"]["skips"],
             pn["boundary_gap_audit"]["onboard"],
             pn["boundary_gap_audit"]["occupied"],
             pn["boundary_gap_audit"]["improving_at_skip"],
             pn["boundary_gap_audit"]["improving_final"],
             pn["boundary_gap_audit"]["pairs_with_skips"]),
          flush=True)
    print("TSMWALK_OK checks=%d failures=0" % CHECKS)


if __name__ == "__main__":
    main()
