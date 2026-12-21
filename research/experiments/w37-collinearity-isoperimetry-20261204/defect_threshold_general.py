"""The defect threshold of W(3,q) is q -- for every q and every m.

K1650 proved, for (q,m,k) = (7,3,150), that Delta in {0} u [7,inf) by
enumerating line-load profiles and the clique structure of W(3,7).  This
script records the *general* theorem, which needs neither of those:

  Theorem A (threshold, all q and m).
    Let S be a k-subset of W(3,q) with k = m(q^2+1), L = (q+1)(q^2+1),
        d_L = |S cap L| - m,   Delta(S) = e(S) - L C(m,2) = (1/2) sum_L d_L^2
    (K1647).  If Delta > 0 then Delta >= q.  Hence

        Delta(S) in {0} u [q, inf)      for every q and every m.

    Proof.  Put u := sum_{d>0} d = sum_{d<0} |d| (the two sums agree because
    sum_L d_L = 0) and s_P := sum_{d>0} d^2, s_N := sum_{d<0} d^2.  For every
    non-zero integer d we have d^2 >= d and d^2 >= |d|, so s_P >= u and
    s_N >= u; with 2 Delta = s_P + s_N this gives

        u <= Delta.                                                    (i)

    T1 of K1648/K1650, proved from the concurrency identity
    (q-1)Delta = [PP] + [NN] + [PN] with [PN] <= 0, says

        q Delta <= u^2.                                                (ii)

    Combining (i) and (ii): q Delta <= u^2 <= Delta^2, and Delta > 0 gives
    Delta >= q.                                                            []

    So the q=7 case analysis of K1650 was unnecessary: the threshold is q,
    uniformly.  In particular no 150-set of W(3,7) has Delta = 1..6 for the
    structural reason that u <= Delta always.

  Theorem B (swap defect formula).
    Let S be an m-ovoid of W(3,q) and let P subset S, Q subset complement(S)
    with |P| = |Q| = k.  Then S' = (S \\ P) cup Q satisfies

        Delta(S') = (q+1) k + A + B - C ,
        A = #collinear pairs inside P,  B = #collinear pairs inside Q,
        C = #collinear pairs in P x Q.

    Proof.  For a point p let a_p be its incidence vector over the L lines.
    ||a_p||^2 = q+1 (q+1 lines through p) and a_p . a_q = 1 iff p != q are
    collinear, 0 otherwise.  Since S is an m-ovoid, d = sum_Q a_q - sum_P a_p
    and

        2 Delta = ||d||^2 = 2(q+1)k + 2A + 2B - 2C.                     []

    Corollary B1 (k = 1).  Delta = q+1 - [p collinear q].  So *every*
    collinear swap of a point of an m-ovoid produces exactly Delta = q, and a
    non-collinear swap produces q+1: the bound of Theorem A is attained
    whenever W(3,q) has an m-ovoid.  Hemisystems (m = (q+1)/2) exist for all
    odd q, and the stored m-ovoids of q = 3, 5, 7 give explicit q = 3, 5, 7
    witnesses; for (q,m) = (7,3) the separate integer-programming witness of
    K1650 attains Delta = 7 as well.

Checks performed here (all assertions, exit 0 on success):
  1. profile algebra: for Delta = 1..20 enumerate every multiset of non-zero
     integers with sum 0 and sum of squares 2 Delta, and verify u <= Delta and
     u^2 <= Delta^2 (the two steps of Theorem A).
  2. k = 1 swap of each stored m-ovoid (q=3 m=2, q=5 m=2,3, q=7 m=2,4):
     collinear swap has Delta = q, non-collinear has Delta = q+1, measured
     directly from the line loads (e(S) - L C(m,2)) and cross-checked against
     the four isoperimetry representations of K1647.
  3. k = 2,3 random swaps of the q=5 3-ovoid: measured Delta equals
     (q+1)k + A + B - C.
  4. the q=7 Delta = 7 witness of K1650 (m = 3) is re-read and its Delta is 7.

Run:  python defect_threshold_general.py      (exit 0 == every assertion passed)
"""

import itertools
import json
import os
import random
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom import is_m_ovoid  # noqa: E402
from iso import WITNESSES, geo, line_loads, measure, recover  # noqa: E402


# ------------------------------------------------------------------ algebra


def deviation_profiles(delta):
    """Every multiset of non-zero integers with sum 0 and sum of squares 2*delta.

    These are exactly the possible deviation profiles d_L (independently of q
    and m): sum_L d_L = 0 and sum_L d_L^2 = 2 Delta by K1647.
    """
    target = 2 * delta
    root = int(target ** 0.5) + 1
    vals = [v for v in range(-root, root + 1) if v]
    vals.sort(key=lambda v: (-abs(v), v))
    out = []

    def rec(i, s1, s2, mult):
        if s2 == 0:
            if s1 == 0:
                out.append(dict(mult))
            return
        if i == len(vals):
            return
        d = vals[i]
        c = 0
        while c * d * d <= s2:
            mult[d] = c
            rec(i + 1, s1 + c * d, s2 - c * d * d, mult)
            c += 1
        mult.pop(d, None)

    rec(0, 0, target, {})
    return out


def profile_quantities(prof):
    pos = {d: c for d, c in prof.items() if d > 0}
    neg = {d: c for d, c in prof.items() if d < 0}
    delta = sum(d * d * c for d, c in prof.items()) // 2
    u = sum(d * c for d, c in pos.items())
    return delta, u, sum(-d * c for d, c in neg.items())


def check_profile_algebra(max_delta=20):
    rows = []
    for delta in range(1, max_delta + 1):
        profs = deviation_profiles(delta)
        assert profs, delta
        worst = 0
        for prof in profs:
            got_delta, u, u_neg = profile_quantities(prof)
            assert got_delta == delta, (delta, prof)
            assert u == u_neg, (delta, prof)
            assert u <= delta, (delta, prof, u)          # step (i)
            assert u * u <= delta * delta, (delta, prof, u)
            worst = max(worst, u)
        # the all-+-1 profile attains u = Delta, so the bound is tight
        assert any(u == delta for _, u, _ in
                   [profile_quantities(p) for p in profs]), delta
        rows.append({"delta": delta, "profiles": len(profs), "max_u": worst})
        print(f"[algebra Delta={delta:2d}] profiles={len(profs):6d} "
              f"max u = {worst:2d} = Delta tight: u <= Delta  ==>  q Delta <= "
              f"u^2 only if Delta >= q")
    return rows


# ----------------------------------------------------------------- geometry


def collinear(w, a, b):
    return a != b and b in w.perp[a]


def swap_measured(w, S, P, Q, m):
    """Delta of (S - P) + Q, both from the line loads and from Theorem B."""
    T = (set(S) - set(P)) | set(Q)
    loads = line_loads(w, T)
    delta = sum((x - m) ** 2 for x in loads) // 2
    q = w.q
    P, Q = sorted(P), sorted(Q)
    A = sum(1 for a, b in itertools.combinations(P, 2) if collinear(w, a, b))
    B = sum(1 for a, b in itertools.combinations(Q, 2) if collinear(w, a, b))
    C = sum(1 for a in P for b in Q if collinear(w, a, b))
    assert len(P) == len(Q)
    return delta, len(P), (q + 1) * len(P) + A + B - C, (A, B, C)


def blocks_of(path, key):
    d = json.load(open(path, encoding="utf-8"))
    if key == "parts":
        return [v for _, v in sorted(d["parts"].items())]
    return [d["points"]]


def check_swaps(rng, per_witness_trials=6):
    report = {}
    for (q, m, path, key) in WITNESSES:
        assert os.path.exists(path), path
        w = geo(q)
        L = len(w.iso_idx)
        for bidx, idx in enumerate(blocks_of(path, key)):
            order, S = recover(w, q, m, idx)
            assert S is not None and is_m_ovoid(w, S, m), (q, m, bidx)
            inside, outside = sorted(S), [p for p in range(len(w.pts))
                                          if p not in S]
            # --- k = 1 ---------------------------------------------------
            p = inside[0]
            q_col = next(x for x in outside if collinear(w, p, x))
            q_non = next(x for x in outside if not collinear(w, p, x))

            delta, k, formula, _ = swap_measured(w, S, [p], [q_col], m)
            assert (delta, k, formula) == (q, 1, q), (q, m, delta, formula)
            entry = measure(w, (S - {p}) | {q_col}, m)
            assert entry["V_identity_ok"] and entry["V_spectral_ok"] \
                and entry["V_design_ok"], entry
            assert entry["V"] == str(2 * q), (q, entry["V"])

            delta, k, formula, _ = swap_measured(w, S, [p], [q_non], m)
            assert (delta, k, formula) == (q + 1, 1, q + 1), (q, m, delta)
            print(f"[swap q={q} m={m} block={bidx}] collinear: Delta={delta - 1}"
                  f" + 1 -> Delta={q} (measured = formula = q);  "
                  f"non-collinear: Delta={q + 1}")

            # --- k = 2, 3 random -----------------------------------------
            trials = []
            for k in (2, 3):
                for _ in range(per_witness_trials):
                    P = rng.sample(inside, k)
                    Q = rng.sample(outside, k)
                    delta, kk, formula, abc = swap_measured(w, S, P, Q, m)
                    assert kk == k
                    assert delta == formula, (q, m, k, delta, formula, abc)
                    trials.append(delta)
            print(f"[swap q={q} m={m} block={bidx}] random k=2,3: Delta = "
                  f"min {min(trials)}, max {max(trials)}, all match "
                  f"(q+1)k + A + B - C")
            report.setdefault(f"q{q}_m{m}", []).append(
                {"block": bidx, "k1": q, "random": trials})
    return report


def check_delta7_three_ovoid_scale(w):
    """The (7,3) witness of K1650 really has Delta = 7 (m = 3 scale)."""
    path = os.path.join(HERE, "output", "delta7_witness.json")
    assert os.path.exists(path), "run build_delta7.py first"
    d = json.load(open(path, encoding="utf-8"))
    S = {w.idx[w.pts[i]] for i in d["points"]}
    loads = line_loads(w, S)
    delta = sum((x - 3) ** 2 for x in loads) // 2
    assert delta == 7, delta
    assert delta >= w.q, delta        # Theorem A at (q,m,k) = (7,3,150)
    print(f"[q=7 m=3] stored 150-set: Delta = {delta} = q >= q (threshold "
          f"attained for k = 150 as well)")
    return delta


# --------------------------------------------------------------------- main


def main():
    t0 = time.time()
    out = {}

    print("== Theorem A: Delta in {0} u [q, inf) via u <= Delta and q Delta <= u^2")
    out["profile_algebra"] = check_profile_algebra()

    rng = random.Random(20261204)
    print("\n== Theorem B: swap defect formula on every stored m-ovoid")
    out["swaps"] = check_swaps(rng)

    print("\n== q=7, m=3 scale: the K1650 extremal set")
    out["delta7_m3"] = check_delta7_three_ovoid_scale(geo(7))

    out["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "defect_threshold_general.json"),
              "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(f"\nwrote output/defect_threshold_general.json  ({out['seconds']} s)")
    print("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
