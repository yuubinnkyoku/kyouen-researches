"""Collinearity edge-isoperimetry of W(3,q).

Objects
-------
Omega      : the (q+1)(q^2+1) points (= all points of PG(3,q), q odd).
lines      : the (q+1)(q^2+1) isotropic lines, q+1 points each.
e(S)       : number of *collinear pairs* inside S, i.e. pairs of points of S
             that lie on a common isotropic line.  Equivalently the edge count
             of the induced subgraph W[S] of the collinearity graph.

Two exact identities (proved in README.md):

  (A)  V(S) := sum_L (|S cap L| - (q+1)k/v)^2
             = (q+1)k + 2 e(S) - (q+1)^2 k^2 / v
             = 2q * || E_r (x - (k/v)1) ||^2 ,
       where E_r is the primitive idempotent of the collinearity graph on its
       eigenvalue r = q-1, and v = (q+1)(q^2+1), k = |S|.

  (B)  if k = m(q^2+1) (the size of an m-ovoid) then
             V(S) = 2 ( e(S) - L C(m,2) ),   L = (q+1)(q^2+1) = v,
       so V >= 0 is exactly e(S) >= L C(m,2), with equality iff S is an
       m-ovoid.

Consequences verified here
--------------------------
  * the window  e_min(k) <= e(S) <= e_max(k)  for every k-subset, with
      e_min(k) = ( (q+1)^2 k^2/v - (q+1)k ) / 2                       (from V>=0)
      e_max(k) = e_min(k) + q k (1 - k/v)                            (from V<=2q k(1-k/v))
  * attainment of e_min at k = m(q^2+1) is *equivalent* to "W(3,q) has an
    m-ovoid" -- so the whole m-ovoid ladder (Thas m=1, BLP even m and
    (q+1)/2, Q9.1 m=3 for q=7) is one family of isoperimetric attainment
    questions;
  * every stored witness attains its window bottom exactly.

Run:  python iso.py
"""

import json
import os
import random
import sys
import time
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom import W, is_m_ovoid, points_first_seen  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
W37 = os.path.join(REPO, "research", "experiments", "w37-k53-20261202")

WITNESSES = [
    (7, 2, os.path.join(W37, "independent_m3_partitions", "partition_2ovoids.json"), "parts"),
    (7, 4, os.path.join(W37, "independent_audit109", "ovoid_q7_m4.json"), "points"),
    (5, 3, os.path.join(W37, "independent_audit109", "ovoid_q5_m3.json"), "points"),
    (5, 2, os.path.join(W37, "independent_audit109", "ovoid_q5_m2.json"), "points"),
    (3, 2, os.path.join(W37, "independent_audit109", "ovoid_q3_m2.json"), "points"),
]

_CACHE = {}


def geo(q):
    if q not in _CACHE:
        _CACHE[q] = W(q)
    return _CACHE[q]


def recover(w, q, m, indices):
    """Stored witnesses are index lists from another script; do not assume the
    numbering -- accept only the enumeration under which the set is an m-ovoid."""
    for name, pts in (("lex", w.pts), ("first_seen", points_first_seen(q))):
        if max(indices) >= len(pts):
            continue
        S = {w.idx[pts[i]] for i in indices}
        if is_m_ovoid(w, S, m):
            return name, S
    return None, None


def line_loads(w, S):
    S = set(S)
    return [len(L & S) for L in w.iso_idx]


def window(q, k):
    """Exact rational window for e(S), |S| = k."""
    v = (q + 1) * (q * q + 1)
    e_min = (Fraction((q + 1) ** 2 * k * k, v) - (q + 1) * k) / 2
    # V = 2q ||w_r||^2 <= 2q ||w||^2 = 2q k (v-k)/v, and e = e_min + V/2
    e_max = e_min + Fraction(q * k * (v - k), v)
    return e_min, e_max


def defect_profiles(delta, cap=400):
    """All line-load profiles compatible with |S| = m(q^2+1) and defect Delta.

    With d_L = |S cap L| - m (so d in {-3,..,q+1-m}) the profile must satisfy
        sum_L 1 = L,   sum_L d_L = 0,   sum_L d_L^2 = 2 Delta .
    This is only a *necessary* condition (realisability is not checked), but it
    shows how rigid a near-design has to be.
    """
    types = list(range(-3, 6))
    out = []

    def rec(i, count, s1, s2, acc):
        if s2 < 0:
            return
        if i == len(types):
            if s1 == 0 and s2 == 0 and count <= cap:
                prof = {}
                for d, c in acc:
                    if c:
                        prof[d + 3] = c
                if 400 - count:
                    prof[3] = prof.get(3, 0) + (400 - count)
                out.append(dict(sorted(prof.items())))
            return
        d = types[i]
        if d == 0:
            return rec(i + 1, count, s1, s2, acc)
        c = 0
        while c * d * d <= s2 and c <= cap:
            rec(i + 1, count + c, s1 + c * d, s2 - c * d * d, acc + [(d, c)])
            c += 1

    rec(0, 0, 0, 2 * delta, [])
    return out


def spectral_energy(w, S, k):
    """2q * ||E_r (x - (k/v)1)||^2 computed from the adjacency matrix of the
    collinearity graph, independently of any line counting.

    For w perpendicular to 1 and the SRG eigenvalues r (mult f), s (mult g):
        ||E_r w||^2 = (w^T B w - s ||w||^2) / (r - s).
    """
    q = w.q
    v = len(w.pts)
    c = Fraction(k, v)
    wv = [1 - c if p in S else -c for p in range(v)]
    norm = sum(x * x for x in wv)
    quad = Fraction(0)
    for p in range(v):
        for r in w.perp[p]:
            if r != p:
                quad += wv[p] * wv[r]
    r_eig, s_eig = q - 1, -(q + 1)
    return 2 * q * (quad - s_eig * norm) / (r_eig - s_eig)


def measure(w, S, m=None):
    q = w.q
    k = len(S)
    loads = line_loads(w, S)
    e = sum(x * (x - 1) // 2 for x in loads)
    c = Fraction((q + 1) * k, len(w.pts))
    V = sum((Fraction(x) - c) ** 2 for x in loads)
    V_formula = (q + 1) * k + 2 * e - Fraction((q + 1) ** 2 * k * k, len(w.pts))
    out = {
        "size": k,
        "edges": e,
        "V": str(V),
        "V_from_edges": str(V_formula),
        "V_identity_ok": V == V_formula,
        "V_spectral": str(spectral_energy(w, S, k)),
        "load_histogram": {str(j): loads.count(j) for j in sorted(set(loads))},
    }
    out["V_spectral_ok"] = out["V_spectral"] == str(V)
    if m is not None:
        L = len(w.iso_idx)
        out["m"] = m
        out["V_design_form"] = str(2 * (e - L * comb(m, 2)))
        out["V_design_ok"] = Fraction(out["V_design_form"]) == V
        e_min, e_max = window(q, k)
        out["e_min"] = str(e_min)
        out["e_max"] = str(e_max)
        out["attains_minimum"] = Fraction(e) == e_min
        out["slack_above_minimum"] = str(Fraction(e) - e_min)
    return out


# ---------------------------------------------------------------- local search


def concurrency_identity(w, S, m=3):
    """Two consequences of the design-defect algebra.

    d_L = |S cap L| - m and dev_p = sum of d_L over the q+1 lines through p.
    Since dev = ((q+1)I + B) w = 2q w_r and 2q w_r has squared norm 4q Delta:

        (i)   sum_p dev_p^2               = 4 q Delta
        (ii)  sum_{concurrent pairs} d d' = (q-1) Delta

    (i) is the norm identity.  (ii) follows by expanding the same sum over pairs
    of lines: sum_p dev_p^2 = (q+1) sum d^2 + 2 sum_{conc} d d' with
    sum d^2 = 2 Delta, so 2 sum_{conc} = 4q Delta - 2(q+1) Delta = 2(q-1) Delta.
    """
    loads = line_loads(w, S)
    d = [x - m for x in loads]
    delta = Fraction(sum(x * x for x in d), 2)
    dev = [0] * len(w.pts)
    for li, L in enumerate(w.iso_idx):
        if d[li]:
            for p in L:
                dev[p] += d[li]
    dev_sq = sum(x * x for x in dev)
    conc = 0
    for p in range(len(w.pts)):
        through = [d[li] for li in w.lines_through[p]]
        for i in range(len(through)):
            for j in range(i + 1, len(through)):
                conc += through[i] * through[j]
    pos = sum(1 for x in d if x > 0)
    neg = sum(1 for x in d if x < 0)
    return {
        "delta": str(delta),
        "sum_dev_sq": dev_sq,
        "sum_dev_sq_expected": int(4 * w.q * delta),
        "point_identity_ok": dev_sq == 4 * w.q * delta,
        "concurrency_sum": conc,
        "concurrency_expected": int((w.q - 1) * delta),
        "concurrency_ok": conc == (w.q - 1) * delta,
        "lines_with_excess": pos,
        "lines_with_deficit": neg,
        "max_abs_dev": max(abs(x) for x in dev),
    }


def profile_filter(delta, min_side=3):
    """Profiles surviving the necessary condition |P| >= 3 and |N| >= 3."""
    keep = []
    for prof in defect_profiles(delta):
        pos = sum(c for j, c in prof.items() if j > 3)
        neg = sum(c for j, c in prof.items() if j < 3)
        if pos >= min_side and neg >= min_side:
            keep.append(prof)
    return keep


def local_extreme(w, k, iters, seed, want="min"):
    """Randomised swap search for min/max of e(S) over k-subsets.

    Incremental: swapping p out and q in touches only the q+1 lines through
    each of them.
    """
    rng = random.Random(seed)
    v = len(w.pts)
    S = set(rng.sample(range(v), k))
    loads = line_loads(w, S)

    def tri(x):
        return x * (x - 1) // 2

    cur = sum(tri(x) for x in loads)
    best = cur
    bestS = set(S)
    members = sorted(S)

    for _ in range(iters):
        p = members[rng.randrange(k)]
        q = rng.randrange(v)
        if q in S:
            continue
        # every line whose load changes contains p or q; a line through both was
        # not handled by summing the two effects separately, so recompute per line
        affected = set(w.lines_through[p]) | set(w.lines_through[q])
        delta = 0
        for li in affected:
            j = loads[li]
            j2 = j - (1 if p in w.iso_idx[li] else 0) + (1 if q in w.iso_idx[li] else 0)
            delta += tri(j2) - tri(j)
        new = cur + delta
        if (want == "min" and new <= cur) or (want == "max" and new >= cur):
            S.discard(p)
            S.add(q)
            members = sorted(S)
            for li in affected:
                loads[li] = loads[li] - (1 if p in w.iso_idx[li] else 0) + (1 if q in w.iso_idx[li] else 0)
            cur = new
            if (want == "min" and cur < best) or (want == "max" and cur > best):
                best, bestS = cur, set(S)
    return best, bestS


def main():
    t_start = time.time()
    report = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S"), "parts": {}}

    # ---- structural sanity of the geometry (independent rebuild)
    for q in (3, 5, 7):
        san = geo(q).sanity()
        report["parts"][f"sanity_q{q}"] = san
        print(f"[sanity q={q}] points={san['points']} iso_lines={san['iso_lines']} "
              f"noniso={san['noniso_lines']} perp={san['perp_size']}", flush=True)

    # ---- (A)+(B) on every stored m-ovoid witness
    for (q, m, path, key) in WITNESSES:
        tag = f"witness_q{q}_m{m}"
        if not os.path.exists(path):
            report["parts"][tag] = {"missing": os.path.relpath(path, REPO)}
            print(f"[{tag}] MISSING {path}", flush=True)
            continue
        d = json.load(open(path, encoding="utf-8"))
        w = geo(q)
        blocks = ([v for _, v in sorted(d["parts"].items())] if key == "parts"
                  else [d["points"]])
        entries = []
        for bi, idx in enumerate(blocks):
            order, S = recover(w, q, m, idx)
            if S is None:
                entries.append({"block": bi, "recovered": False})
                print(f"[{tag} block={bi}] NOT RECOVERED", flush=True)
                continue
            entry = measure(w, S, m)
            entry.update({"block": bi, "order": order})
            entries.append(entry)
            print(f"[{tag} block={bi}] order={order} k={entry['size']} e={entry['edges']} "
                  f"V={entry['V']} id_ok={entry['V_identity_ok']} "
                  f"spec_ok={entry['V_spectral_ok']} design_ok={entry['V_design_ok']} "
                  f"e_min={entry['e_min']} attains={entry['attains_minimum']}", flush=True)
        report["parts"][tag] = {"q": q, "m": m, "path": os.path.relpath(path, REPO),
                                "blocks": entries}

    # ---- the window table: k = m(q^2+1), m = 0..q+1
    for q in (3, 5, 7):
        v = (q + 1) * (q * q + 1)
        L = v
        rows = []
        for m in range(0, q + 2):
            k = m * (q * q + 1)
            e_min, e_max = window(q, k)
            rows.append({
                "m": m, "k": k,
                "e_min": str(e_min),
                "e_min_integer": int(e_min) if e_min.denominator == 1 else None,
                "design_value_L_C_m_2": L * comb(m, 2),
                "e_max": str(e_max),
                "e_max_integer_floor": e_max.numerator // e_max.denominator,
            })
        report["parts"][f"window_q{q}"] = {"v": v, "lines": L, "rows": rows}
        print(f"[window q={q}] " + " ".join(
            f"m={r['m']}:k={r['k']}:e_min={r['e_min']}:e_max<={r['e_max_integer_floor']}"
            for r in rows), flush=True)

    # ---- randomised bound probing at the open sizes (q=7, k=150) and controls
    probes = []
    for (q, k, iters, seeds) in ((7, 150, 120000, 4), (7, 50, 40000, 2), (7, 100, 20000, 1)):
        w = geo(q)
        e_min, e_max = window(q, k)
        for want in ("min", "max"):
            for seed in range(seeds):
                val, S = local_extreme(w, k, iters, seed, want)
                probes.append({"q": q, "k": k, "want": want, "seed": seed,
                               "value": val, "e_min": str(e_min),
                               "e_max": str(e_max),
                               "gap_to_window": (str(Fraction(val) - e_min) if want == "min"
                                                 else str(e_max - Fraction(val)))})
                print(f"[probe q={q} k={k} {want} seed={seed}] e={val} "
                      f"e_min={e_min} e_max={e_max}", flush=True)
    report["parts"]["probes"] = probes

    # ---- preserve the best found 150-set as a concrete witness of the gap
    w = geo(7)
    best_val, best_S = min((local_extreme(w, 150, 200000, s, "min") for s in range(6)),
                           key=lambda t: t[0])
    entry = measure(w, best_S, 3)
    entry["search_value"] = best_val
    entry["delta"] = best_val - 1200
    ci = concurrency_identity(w, best_S, 3)
    entry["concurrency"] = ci
    entry["points"] = sorted(best_S)
    report["parts"]["best_150_min"] = entry
    print(f"[best 150 min] e={best_val} Delta={best_val - 1200} V={entry['V']} "
          f"slack={entry['slack_above_minimum']} histogram={entry['load_histogram']}", flush=True)
    print(f"[concurrency Delta={ci['delta']}] sum_dev_sq={ci['sum_dev_sq']}"
          f"/{ci['sum_dev_sq_expected']} ok={ci['point_identity_ok']} "
          f"conc={ci['concurrency_sum']}/{ci['concurrency_expected']} "
          f"ok={ci['concurrency_ok']} |P|={ci['lines_with_excess']} "
          f"|N|={ci['lines_with_deficit']}", flush=True)

    # ---- the |P| >= 3, |N| >= 3 filter on the small-Delta profiles
    filt = {}
    for delta in range(1, 17):
        allp = defect_profiles(delta)
        keep = profile_filter(delta)
        filt[delta] = {"all": len(allp), "surviving": len(keep)}
        print(f"[filter Delta={delta}] profiles={len(allp)} surviving |P|,|N|>=3: {len(keep)}",
              flush=True)
    report["parts"]["profile_filter"] = filt

    # ---- defect profiles near the design (necessary conditions only)
    prof = {}
    for delta in range(0, 13):
        pf = defect_profiles(delta)
        prof[delta] = {"count": len(pf), "profiles": pf if len(pf) <= 6 else pf[:6]}
        print(f"[profiles Delta={delta}] count={len(pf)} {pf[:3]}", flush=True)
    report["parts"]["defect_profiles_k150_q7"] = prof

    report["seconds"] = round(time.time() - t_start, 1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)
    print(f"\nwrote output/report.json  ({report['seconds']} s)")


if __name__ == "__main__":
    main()
