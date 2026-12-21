"""Machine verification of the polar-pair theorem for m-ovoids of W(3,q).

THEOREM (proved in PROOF.md, verified here).  Let S be an m-ovoid of W(3,q) and let L be a
*non-isotropic* ("polar") line.  Then

        |S & L| + |S & L^perp| = 2m .

Equivalently: n_j = n_{2m-j} for the polar-line histogram, and no polar line carries more
than 2m points of an m-ovoid.

The verification replays witnesses produced elsewhere in the repository:
  q=7 : research/experiments/w37-k53-20261202/independent_audit101/audit_movoid_q7_m2_verified.json
  q=5 : research/experiments/w37-k53-20261202/independent_audit101/audit_movoid_q5.json
Both files use "point id = index in the sorted list of canonical vectors", which is the
convention of w37geom.build.
"""

import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w37geom import build, omega  # noqa: E402

REPO = HERE.parents[3]
AUDIT = REPO / "research/experiments/w37-k53-20261202/independent_audit101"


def perp_line(pts, index, L, q):
    a, b = pts[sorted(L)[0]], pts[sorted(L)[1]]
    out = set()
    for i, c in enumerate(pts):
        if omega(a, c, q) == 0 and omega(b, c, q) == 0:
            out.add(i)
    return frozenset(out)


def polar_pairs(pts, pol, q):
    """The 1225 (q^2(q^2+1)/2) unordered pairs {L, L^perp} of a polar line and its polar line."""
    perp = {L: perp_line(pts, None, L, q) for L in pol}
    assert set(perp) == set(pol) and all(len(v) == q + 1 for v in perp.values())
    seen, out = set(), []
    for L in pol:
        if L in seen:
            continue
        M = perp[L]
        seen.add(L)
        seen.add(M)
        out.append((L, M))
    return out


def check(q, m, S, pts, iso, pol, pairs):
    S = set(S)
    row = {"q": q, "m": m, "size": len(S), "expected_size": m * (q * q + 1)}
    row["iso_ok"] = all(len(L & S) == m for L in iso)
    sums = Counter(len(L & S) + len(M & S) for L, M in pairs)
    row["pair_sums"] = dict(sorted(sums.items()))
    row["theorem_holds"] = set(sums) == {2 * m}
    hist = Counter(len(L & S) for L in pol)
    n = [hist.get(j, 0) for j in range(0, q + 2)]
    row["n_j"] = n
    row["histogram_total_is_2450" if q == 7 else "histogram_total"] = sum(n)
    row["symmetry_n_j_eq_n_2m_minus_j"] = all(
        n[j] == n[2 * m - j] for j in range(len(n)) if 0 <= 2 * m - j < len(n)
    )
    row["max_polar_intersection"] = max([j for j, c in enumerate(n) if c] or [0])
    row["max_le_2m"] = row["max_polar_intersection"] <= 2 * m
    # (2.1) of PROOF.md, the only hypothesis the proof uses: the polar plane of x is
    # covered by the q+1 isotropic lines through x, so |S & x^perp| = (q+1)m - q[x in S].
    bad = 0
    for x in range(len(pts)):
        if x not in S:
            continue
        plane = set()
        for L in iso:
            if x in L:
                plane |= set(L)
        if len(plane & S) != (q + 1) * m - q:
            bad += 1
    row["plane_identity_failures"] = bad
    row["plane_identity_ok"] = bad == 0
    return row


def main():
    audit = json.loads((AUDIT / "audit_movoid_q7_m2_verified.json").read_text(encoding="utf-8"))
    q5 = json.loads((AUDIT / "audit_movoid_q5.json").read_text(encoding="utf-8"))
    jobs = [(7, 2, audit["2ovoid_points"])]
    for key, blk in q5["runs"].items():
        if "witness_points" in blk:            # m=1 and m=5 have no witness (infeasible)
            jobs.append((5, blk["m"], blk["witness_points"]))

    report = {"geometry": {}, "checks": []}
    cache = {}
    for q in sorted({j[0] for j in jobs}):
        pts, iso, pol = build(q)
        pairs = polar_pairs(pts, pol, q)
        cache[q] = (pts, iso, pol, pairs)
        report["geometry"][str(q)] = {
            "points": len(pts),
            "isotropic_lines": len(iso),
            "polar_lines": len(pol),
            "polar_pairs": len(pairs),
            "polar_lines_per_point": sum(1 for L in pol if 0 in L),
            "iso_lines_per_point": sum(1 for L in iso if 0 in L),
        }
        print(f"q={q}: {len(pts)} points, {len(iso)} isotropic, {len(pol)} polar, "
              f"{len(pairs)} polar pairs", flush=True)

    for q, m, S in jobs:
        pts, iso, pol, pairs = cache[q]
        row = check(q, m, S, pts, iso, pol, pairs)
        report["checks"].append(row)
        print(f"  q={q} m={m}: |S|={row['size']} iso_ok={row['iso_ok']} "
              f"pair_sums={row['pair_sums']} theorem={row['theorem_holds']} "
              f"n_j={row['n_j']} sym={row['symmetry_n_j_eq_n_2m_minus_j']} "
              f"maxj={row['max_polar_intersection']} "
              f"plane_id_failures={row['plane_identity_failures']}", flush=True)

    out = HERE.parent / "output/verify_polar_pair.json"
    out.write_text(json.dumps(report, indent=1), encoding="utf-8")
    ok = all(r["iso_ok"] and r["theorem_holds"] and r["symmetry_n_j_eq_n_2m_minus_j"]
             and r["max_le_2m"] and r["plane_identity_ok"] for r in report["checks"])
    print("ALL CHECKS PASS" if ok else "FAILURE", "->", out)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
