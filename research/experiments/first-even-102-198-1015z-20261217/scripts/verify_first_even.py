#!/usr/bin/env python3
"""Independent verification of first(Q) for even Q=102..198 (fast lane session).

Vantage: pure Python, no code shared with the JS enumerator.
For each target Q with published-from-this-session winner circle g (|g|^2=M,
minSpan5 from the chunked enumeration):
  V1  denominator exactness: gcd(gx mod Q, gy mod Q, Q) == 1
  V2  on-circle check (Fraction arithmetic): every point of the winning
      5-subset satisfies |z - g/Q|^2 == |g|^2/Q^2 exactly
  V3  class analysis: reps of M grouped mod Q; the class with w0 = g mod Q
      must have ncut5 == first(Q) (brute-force combinations over the FULL
      unbounded class); every other class of M with >=5 points must have
      ncut5 >= first(Q)  (a completeness probe: a smaller class ncut5 would
      mean the enumeration missed a circle)
  V4  doubling cross-check: classes of 2*witnessM(Q/2) mod Q (witnessM from
      the published K2561/K2557 census), min ncut5 over classes with >=5
      points; must be >= first(Q); report vs census minNcut5D
  V5  span recomputation: minSpan5 of the winning subset recomputed from
      the raw points
Usage: verify_first_even.py results.json census.json
"""
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def reps(M):
    r = isqrt(M)
    out = []
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = isqrt(y2)
        if y * y == y2:
            out.append((x, y))
            if y != 0:
                out.append((x, -y))
    return sorted(set(out))


def ncut5_of(pts):
    best = None
    for T in combinations(range(len(pts)), 5):
        tx = [pts[i][0] for i in T]
        ty = [pts[i][1] for i in T]
        sp = max(max(tx) - min(tx), max(ty) - min(ty))
        if best is None or sp < best:
            best = sp
    return None if best is None else best + 1


def class_table(M, Q):
    """All classes of M mod Q: dict residue -> list of reps."""
    groups = {}
    for z in reps(M):
        groups.setdefault((z[0] % Q, z[1] % Q), []).append(z)
    return groups


def class_ncut5(gz, Q):
    """ncut5 of a class in the standard picture: pts = (z + w0)/Q with
    w0 = (-r) mod Q (class_check.py convention). Points are exact integers."""
    r = gz[0]
    w0 = ((-r[0]) % Q, (-r[1]) % Q)
    pts = [((z[0] + w0[0]) // Q, (z[1] + w0[1]) // Q) for z in gz[1]]
    return ncut5_of(pts)


def main():
    results_path, census_path = sys.argv[1], sys.argv[2]
    # results.json: [{Q, s, minSpan5, first, g:[gx,gy], M, subset:[[x,y]..]}]
    results = json.load(open(results_path))
    census = json.load(open(census_path))
    wit = {w["q0"]: w for w in census["witnesses"]}

    all_ok = True
    out = {"targets": [], "allPass": None}
    for rec in results:
        Q = rec["Q"]
        g = tuple(rec["g"])
        M = rec["M"]
        first = rec["first"]
        ms5 = rec["minSpan5"]
        subset = [tuple(p) for p in rec["subset"]]
        checks = {}

        # V1 denominator exact
        checks["v1_denomExact"] = gcd(gcd(g[0] % Q, g[1] % Q), Q) == 1

        # V2 on-circle (Fraction)
        cx, cy = Fraction(g[0], Q), Fraction(g[1], Q)
        R2 = Fraction(g[0] * g[0] + g[1] * g[1], Q * Q)
        ok2 = True
        for (x, y) in subset:
            dx, dy = x - cx, y - cy
            if dx * dx + dy * dy != R2:
                ok2 = False
                break
        checks["v2_onCircleFraction"] = ok2

        # V5 span of winning subset
        tx = [p[0] for p in subset]
        ty = [p[1] for p in subset]
        checks["v5_subsetSpan"] = max(max(tx) - min(tx), max(ty) - min(ty))
        checks["v5_spanMatches"] = checks["v5_subsetSpan"] == ms5

        # V3 class analysis
        groups = class_table(M, Q)
        w0 = (g[0] % Q, g[1] % Q)
        # class residue r satisfies w0 = -r mod Q i.e. r = -w0 mod Q
        r_cls = ((-w0[0]) % Q, (-w0[1]) % Q)
        win_class = groups.get(r_cls, [])
        checks["v3_winClassSize"] = len(win_class)
        checks["v3_winClassNcut5"] = class_ncut5((r_cls, win_class), Q) if len(win_class) >= 5 else None
        checks["v3_winClassEqFirst"] = checks["v3_winClassNcut5"] == first
        # translated class points (standard picture) — ncut5 invariant
        others_min = None
        n_other_ge5 = 0
        for r, gz in groups.items():
            if r == r_cls or len(gz) < 5:
                continue
            if gcd(gcd(r[0], r[1]), Q) != 1:
                continue
            n_other_ge5 += 1
            n5 = class_ncut5((r, gz), Q)
            if n5 is not None and (others_min is None or n5 < others_min):
                others_min = n5
        checks["v3_otherPrimClassesGE5"] = n_other_ge5
        checks["v3_otherMinNcut5"] = others_min
        checks["v3_othersGeFirst"] = others_min is None or others_min >= first

        # V4 doubling cross-check
        q0 = Q // 2
        w = wit.get(q0)
        if w is not None:
            M2 = 2 * w["witnessM"]
            g2 = class_table(M2, Q)
            dmin = None
            ncls = 0
            for r, gz in g2.items():
                if len(gz) < 5:
                    continue
                if gcd(gcd(r[0], r[1]), Q) != 1:
                    continue
                ncls += 1
                n5 = class_ncut5((r, gz), Q)
                if n5 is not None and (dmin is None or n5 < dmin):
                    dmin = n5
            checks["v4_q0"] = q0
            checks["v4_doubledWitnessM"] = M2
            checks["v4_numPrimClassesGE5"] = ncls
            checks["v4_minNcut5OverClasses2M"] = dmin
            checks["v4_censusMinNcut5D"] = w["minNcut5D"]
            checks["v4_censusAgree"] = dmin is not None and dmin <= w["minNcut5D"]
            checks["v4_geFirst"] = dmin is not None and dmin >= first
            checks["v4_equalFirst"] = dmin == first
        else:
            checks["v4_q0"] = q0
            checks["v4_skipped"] = True

        keys = [k for k in checks if k.startswith("v")]
        pass_keys = [
            "v1_denomExact", "v2_onCircleFraction", "v5_spanMatches",
            "v3_winClassEqFirst", "v3_othersGeFirst",
        ]
        if "v4_skipped" not in checks:
            pass_keys += ["v4_censusAgree", "v4_geFirst"]
        ok = all(checks[k] for k in pass_keys if k in checks)
        checks["pass"] = ok
        all_ok = all_ok and ok
        out["targets"].append({"Q": Q, "first": first, "checks": checks})
        print(f"Q={Q} first={first} pass={ok} "
              f"winClassNcut5={checks['v3_winClassNcut5']} "
              f"othersMin={checks['v3_otherMinNcut5']} "
              f"v4min={checks.get('v4_minNcut5OverClasses2M')} "
              f"census={checks.get('v4_censusMinNcut5D')} "
              f"eqFirst={checks.get('v4_equalFirst')}")

    out["allPass"] = all_ok
    print("ALL PASS:", all_ok)
    with open("outputs/verify-first-even.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
