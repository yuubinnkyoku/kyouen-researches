"""Delta lower bound for 150-point subsets of W(3,7):  Delta in {0} u [7, inf).

Chain (each step either algebra proved in README.md/K1647-K1649 or an
exhaustive computation performed here):

  step 0  Delta = e(S) - 1200 = (1/2) sum_L d_L^2,  d_L = |S cap L| - 3
          (K1647).  Delta = 0  <=>  S is a 3-ovoid.
  step 1  line-load profiles.  For every Delta the loads must satisfy
          sum_L 1 = 400, sum_L d_L = 0, sum_L d_L^2 = 2 Delta.  The necessary
          conditions applied to every such profile are
             T1  u^2 >= q Delta                   (concurrency identity, K1648)
             T2  u^2 <= p s_P  and  u^2 <= n s_N  (Cauchy-Schwarz)
             T3  2 Delta >= p + n                 (|d| >= 1 off the 3-lines)
             T4  C(p,2)+C(n,2) >= (q-1) Delta     (only when all |d| = 1)
          No profile survives for Delta = 1..6 (T1 alone kills the balanced
          ones), and the single Delta = 3 profile singled out in K1648,
          {2:3, 3:394, 4:3}, fails T1 with u^2 = 9 < 21.  ==>  Delta >= 7.
  step 2  Delta = 7 forces p = n = 7, all |d| = 1: seven lines of load 4 all
          concurrent, seven lines of load 2 all concurrent, every line of the
          first family skew to every line of the second.  That is realisable in
          W(3,7): 7 of the 8 lines through a point x together with the 7 lines
          through a point z of the 8th such line (verified below; the
          concurrency graph has max clique 8, exactly 3200 7-cliques, and all
          of them are 7 of the 8 lines through a point).
  step 3  the bound is *sharp*: an exact integer program (build_delta7.py)
          produces a 150-set with that profile, i.e. e = 1207, Delta = 7,
          V = 14.  The stored witness is re-verified here.
  ==>  Delta in {0} u [7, inf),  Delta = 7 being attained: the defect distance
       of a non-3-ovoid 150-set of W(3,7) is exactly 7.

Also re-verifies the 8 stored m-ovoid witnesses (V = 0 and the isoperimetry
identities of K1647/K1648) and the stored Delta = 7 witness.

Run:  python delta_bound.py        (exit 0 == every assertion passed)
"""

import json
import os
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom import W, is_m_ovoid  # noqa: E402
from iso import (  # noqa: E402  (single source of truth for the identities)
    WITNESSES, defect_profiles, geo, measure, recover, window,
)


# ----------------------------------------------------------------- algebra


def profile_stats(prof):
    """Numbers attached to a line-load profile prof = {load: count}."""
    p = sum(c for j, c in prof.items() if j > 3)
    n = sum(c for j, c in prof.items() if j < 3)
    u = sum((j - 3) * c for j, c in prof.items() if j > 3)      # sum of d over P
    u_neg = sum((3 - j) * c for j, c in prof.items() if j < 3)  # sum |d| over N
    s_p = sum((j - 3) ** 2 * c for j, c in prof.items() if j > 3)
    s_n = sum((3 - j) ** 2 * c for j, c in prof.items() if j < 3)
    all_one = (s_p == p) and (s_n == n)
    return dict(p=p, n=n, u=u, u_neg=u_neg, s_p=s_p, s_n=s_n, all_one=all_one)


def profile_tests(prof, q=7):
    """The list of failed necessary conditions (empty == survives)."""
    st = profile_stats(prof)
    p, n, u, s_p, s_n = st["p"], st["n"], st["u"], st["s_p"], st["s_n"]
    delta = (s_p + s_n) // 2
    fails = []
    if st["u"] != st["u_neg"]:
        fails.append("balance sum_L d_L = 0")
    if (s_p + s_n) % 2:
        fails.append("2Delta odd")
    if u * u < q * delta:
        fails.append("T1 u^2 >= q Delta")
    if u * u > p * s_p or u * u > n * s_n:
        fails.append("T2 u^2 <= p s_P, n s_N")
    if 2 * delta < p + n:
        fails.append("T3 2Delta >= p+n")
    # CONC = (q-1) Delta = [PP]+[NN]+[PN] <= [PP]+[NN] <= C(p,2)+C(n,2) when
    # every |d| = 1 (then each concurrent pair contributes exactly 1).
    if st["all_one"] and comb(p, 2) + comb(n, 2) < (q - 1) * delta:
        fails.append("T4 C(p,2)+C(n,2) >= (q-1) Delta")
    return fails


def survivors(delta, q=7):
    return [pr for pr in defect_profiles(delta) if not profile_tests(pr, q)]


def concurrency_slack(prof, q=7):
    """All-pairs upper bound for [PP]+[NN] vs the value (q-1) Delta it must reach."""
    st = profile_stats(prof)
    u, s_p, s_n = st["u"], st["s_p"], st["s_n"]
    delta = (s_p + s_n) // 2
    bound = u * u - delta                       # = (u^2-s_P)/2 + (u^2-s_N)/2
    return dict(required=(q - 1) * delta, max_attainable=bound,
                slack=bound - (q - 1) * delta)


# ------------------------------------------------------- concurrency graph


def meet_bitsets(w):
    n = len(w.iso_idx)
    meet = [0] * n
    for p in range(len(w.pts)):
        ls = w.lines_through[p]
        for a in ls:
            for b in ls:
                if a != b:
                    meet[a] |= 1 << b
    return meet


def max_clique_size(meet, n):
    best = [0]

    def bk(size, P):
        if size + bin(P).count("1") <= best[0]:
            return
        while P:
            v = (P & -P).bit_length() - 1
            P &= ~(1 << v)
            bk(size + 1, P & meet[v])
            if size + 1 > best[0]:
                best[0] = size + 1
    bk(0, (1 << n) - 1)
    return best[0]


def has_clique(Z, k, meet):
    """A k-clique inside the vertex set Z, or None."""
    if bin(Z).count("1") < k:
        return None

    def rec(R, P, d):
        if d == k:
            return R
        while P:
            v = (P & -P).bit_length() - 1
            P &= ~(1 << v)
            r = rec(R | (1 << v), P & meet[v] & Z, d + 1)
            if r is not None:
                return r
        return None

    return rec(0, Z, 0)


def cross_skew_seven_cliques(w, meet, K=7):
    """Enumerate the K-cliques and look for one with a cross-skew partner.

    Only the existence question is decided, so a branch is cut as soon as the
    common skew set Z(P) holds fewer than K lines (Z only shrinks as P grows).
    """
    n = len(w.iso_idx)
    full = (1 << n) - 1
    stats = {"cliques": 0, "witness": None, "all_pencils": True}

    def rec(R, cand, Z, depth):
        if depth == K:
            stats["cliques"] += 1
            members = [i for i in range(n) if (R >> i) & 1]
            common = set(w.iso_idx[members[0]])
            for li in members[1:]:
                common &= set(w.iso_idx[li])
            if not common:
                stats["all_pencils"] = False
            if stats["witness"] is None:
                N = has_clique(Z, K, meet)
                if N is not None:
                    stats["witness"] = (R, N)
            return
        while cand:
            if bin(cand).count("1") < K - depth:
                return
            v = (cand & -cand).bit_length() - 1
            cand &= ~(1 << v)
            Zv = Z & ~meet[v] & ~(1 << v)
            if bin(Zv).count("1") < K:
                continue
            rec(R | (1 << v), cand & meet[v], Zv, depth + 1)

    rec(0, full, full, 0)
    return stats


def check_load_configuration(w, meet, P, N):
    """P = lines of load 4, N = lines of load 2: all the structural demands."""
    ok = {
        "P_clique": all((meet[a] >> b) & 1 for a in P for b in P if a != b),
        "N_clique": all((meet[a] >> b) & 1 for a in N for b in N if a != b),
        "cross_skew": all(not ((meet[a] >> b) & 1) for a in P for b in N),
        "sizes": (len(P), len(N)),
    }
    ok["P_common_points"] = sorted(set.intersection(*[set(w.iso_idx[l]) for l in P]))
    ok["N_common_points"] = sorted(set.intersection(*[set(w.iso_idx[l]) for l in N]))
    # load vector: 4 on P, 2 on N, 3 elsewhere  ==>  Delta = sum d^2 / 2 = 7
    ok["delta"] = (len(P) * 1 + len(N) * 1) // 2
    return ok


# --------------------------------------------- sharpness: the Delta = 7 set


def check_delta7_witness(w):
    """Re-verify the stored extremal 150-set (built by build_delta7.py)."""
    from iso import line_loads

    path = os.path.join(HERE, "output", "delta7_witness.json")
    if not os.path.exists(path):
        raise AssertionError("run build_delta7.py first (missing output/delta7_witness.json)")
    d = json.load(open(path, encoding="utf-8"))
    S = {w.idx[w.pts[i]] for i in d["points"]}
    assert len(S) == 150, len(S)
    assert len(d["points"]) == 150, len(d["points"])
    loads = line_loads(w, S)
    prof = {v: loads.count(v) for v in sorted(set(loads))}
    delta = sum((v - 3) ** 2 for v in loads) // 2
    entry = measure(w, S, 3)
    assert prof == {2: 7, 3: 386, 4: 7}, prof
    assert delta == 7, delta
    assert entry["V"] == "14" and 2 * delta == 14, entry["V"]
    assert entry["edges"] == 1200 + delta, (entry["edges"], delta)
    assert entry["V_identity_ok"] and entry["V_spectral_ok"], entry
    assert not entry["attains_minimum"], entry      # V != 0, so not a 3-ovoid
    return dict(size=len(S), profile=prof, delta=delta, V=entry["V"],
                edges=entry["edges"])


# ------------------------------------------------------------------- main


def main():
    t0 = time.time()
    out = {}
    q = 7

    # ---- step 1: Delta = 3 (the case left open in K1648) and Delta = 1..6
    prof3 = defect_profiles(3)
    assert {2: 3, 3: 394, 4: 3} in prof3, prof3
    base = [pr for pr in prof3
            if sum(c for j, c in pr.items() if j > 3) >= 3
            and sum(c for j, c in pr.items() if j < 3) >= 3]
    assert base == [{2: 3, 3: 394, 4: 3}], base    # the K1648 filter
    assert survivors(3) == [], survivors(3)        # T1 kills it: 9 < 21
    print(f"[Delta=3] profiles={len(prof3)}  filter leaves {base}  "
          f"T1..T4 survivors={survivors(3)}")

    table = {}
    for delta in range(1, 17):
        allp = defect_profiles(delta)
        surv = survivors(delta)
        table[delta] = {"profiles": len(allp), "survivors": surv,
                        "slack": [concurrency_slack(pr) for pr in surv]}
        print(f"[Delta={delta:2d}] profiles={len(allp):3d} "
              f"survivors={len(surv):3d} {surv if len(surv) <= 2 else ''}")
    out["profiles"] = table

    for delta in range(1, 7):
        assert table[delta]["survivors"] == [], (delta, table[delta]["survivors"])
    assert table[7]["survivors"] == [{2: 7, 3: 386, 4: 7}], table[7]["survivors"]
    print("[step 1] no profile survives Delta = 1..6, and Delta = 3 is killed "
          "outright  ==>  Delta >= 7")

    # ---- step 2: the Delta = 7 profile survives; exhibit its line structure
    w = geo(q)
    meet = meet_bitsets(w)
    n = len(w.iso_idx)
    mcs = max_clique_size(meet, n)
    cs = cross_skew_seven_cliques(w, meet, K=7)
    members = lambda B: [i for i in range(n) if (B >> i) & 1]  # noqa: E731
    P, N = (members(cs["witness"][0]), members(cs["witness"][1]))
    cfg = check_load_configuration(w, meet, P, N)
    print(f"[geometry q={q}] lines={n} max_clique={mcs} "
          f"7-cliques={cs['cliques']} all_pencil_subsets={cs['all_pencils']}")
    print(f"[Delta=7] witness P={P} N={N}")
    print(f"[Delta=7] {cfg}")
    assert mcs == 8, mcs
    assert cs["cliques"] == 400 * 8, cs["cliques"]     # 400 pencils x C(8,7)
    assert cs["all_pencils"], "a 7-clique outside every pencil"
    assert cfg["P_clique"] and cfg["N_clique"] and cfg["cross_skew"], cfg
    assert cfg["sizes"] == (7, 7), cfg["sizes"]
    assert cfg["delta"] == 7, cfg["delta"]
    assert len(cfg["P_common_points"]) == 1 and len(cfg["N_common_points"]) == 1, cfg
    out["geometry"] = {"max_clique": mcs, "seven_cliques": cs["cliques"],
                       "all_pencils": cs["all_pencils"],
                       "delta7_P": P, "delta7_N": N,
                       "P_common_points": cfg["P_common_points"],
                       "N_common_points": cfg["N_common_points"]}
    print("[step 2] the Delta = 7 load profile is realisable by a line "
          "configuration")

    # ---- step 3: the bound is sharp, Delta = 7 is attained
    sharp = check_delta7_witness(w)
    out["delta7_witness"] = sharp
    print(f"[step 3] stored Delta = 7 extremal set: {sharp}")
    print("[result] Delta in {0} u [7, inf) and Delta = 7 is attained")
    print("[result] ==> the defect distance of a non-3-ovoid 150-set is exactly 7")

    # ---- witness re-verification (V = 0 and the isoperimetry identities)
    checked = 0
    for (qq, m, path, key) in WITNESSES:
        if not os.path.exists(path):
            raise AssertionError(f"missing witness {path}")
        d = json.load(open(path, encoding="utf-8"))
        if key == "parts":
            blocks = [v for _, v in sorted(d["parts"].items())]
        else:
            blocks = [d["points"]]
        gw = geo(qq)
        for bidx, idx in enumerate(blocks):
            order, S = recover(gw, qq, m, idx)
            assert S is not None, (qq, m, bidx)
            assert is_m_ovoid(gw, S, m), (qq, m, bidx)
            entry = measure(gw, S, m)
            assert entry["V_identity_ok"] and entry["V_spectral_ok"] \
                and entry["V_design_ok"], (qq, m, bidx, entry)
            assert entry["V"] == "0", (qq, m, bidx, entry["V"])
            assert entry["attains_minimum"], (qq, m, bidx, entry)
            e_min, _ = window(qq, len(S))
            assert entry["edges"] == e_min, (qq, m, bidx)
            assert entry["edges"] == len(gw.iso_idx) * comb(m, 2), (qq, m, bidx)
            checked += 1
            print(f"[witness q={qq} m={m} block={bidx}] k={entry['size']} "
                  f"e={entry['edges']}=L*C(m,2) V=0 attains_minimum ok")
    assert checked == 8, checked

    out["seconds"] = round(time.time() - t0, 1)
    out["witnesses_verified"] = checked
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "delta_bound.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(f"\nwrote output/delta_bound.json  ({out['seconds']} s)")
    print("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
