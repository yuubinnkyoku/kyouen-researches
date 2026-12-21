#!/usr/bin/env python
"""Independent numerical check of the counting ceiling  |S| <= s(q^2+1)
for the Kyouen game on a generalized quadrangle GQ(q,q), plus the
equality condition "every line carries exactly s points of S".

Boards are rebuilt from scratch (no repo input data is trusted for the
board itself):
  * doily GQ(2,2): points = 2-subsets of a 6-set, lines = partitions of
    the 6-set into 3 pairs.
  * W(3,3): points = 1-dim subspaces of F_3^4, lines = totally isotropic
    2-spaces for the symplectic form  x0y1 - x1y0 + x2y3 - x3y2.

Then, for every (board, s) that has recorded data in the repo, the full
size distribution of s-safe sets is recomputed by exhaustive DFS and
compared against the recorded spectrum, and the ceiling arithmetic is
checked against the recorded maximal size K.
"""
import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))


# ---------------------------------------------------------------- doily ----
def build_doily():
    pts = [frozenset(p) for p in itertools.combinations(range(6), 2)]
    lines = []
    for a in range(6):
        for b in range(a + 1, 6):
            rest = [x for x in range(6) if x not in (a, b)]
            for c in range(len(rest)):
                for d in range(c + 1, len(rest)):
                    p2 = frozenset((rest[c], rest[d]))
                    p3 = frozenset(x for x in rest if x not in (rest[c], rest[d]))
                    lines.append(frozenset((frozenset((a, b)), p2, p3)))
    lines = sorted(set(lines), key=lambda L: sorted(sorted(x) for x in L))
    return pts, lines


# ---------------------------------------------------------------- W(3,3) --
def normalize(v):
    for x in v:
        if x % 3:
            inv = pow(x % 3, -1, 3)
            return tuple((y * inv) % 3 for y in v)
    raise ValueError("zero vector")


def build_w33():
    pts = [normalize(v) for v in itertools.product(range(3), repeat=4)
           if any(v)]
    pts = sorted(set(pts))

    def B(u, v):
        return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3

    lines = set()
    for p, q in itertools.combinations(pts, 2):
        if B(p, q) == 0:
            a = q
            b = normalize(tuple((p[i] + q[i]) % 3 for i in range(4)))
            c = normalize(tuple((p[i] - q[i]) % 3 for i in range(4)))
            lines.add(frozenset((p, a, b, c)))
    return pts, sorted(lines, key=lambda L: sorted(L))


# ---------------------------------------------------------------- checks --
def incidence(pts, lines):
    through = {p: [] for p in pts}
    for i, L in enumerate(lines):
        for p in L:
            through[p].append(i)
    return through


def board_profile(pts, lines):
    through = incidence(pts, lines)
    pair_line = {}
    multi = 0
    for i, L in enumerate(lines):
        for p, q in itertools.combinations(sorted(L), 2):
            if (p, q) in pair_line:
                multi += 1
            pair_line[(p, q)] = i
    return {
        "points": len(pts),
        "lines": len(lines),
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted({len(through[p]) for p in pts}),
        "max_lines_through_point_pair": 1 + multi,
        "collinear_pairs": len(pair_line),
        "collinear_partners": sorted({len({q for q in L if q != p})
                                      for L in lines for p in L}),
    }


def enumerate_safe(pts, lines, s):
    """All S with |S cap L| <= s for every line, by DFS.  Returns
    {size: count} and {size: count of S with |S cap L| == s for all L}."""
    through = incidence(pts, lines)
    order = list(pts)
    counts = [0] * len(lines)
    size_hist = {}
    perfect_hist = {}

    def rec(start, size):
        # record the current safe set: each set is reached exactly once,
        # as the increasing sequence of chosen indices
        size_hist[size] = size_hist.get(size, 0) + 1
        if all(c == s for c in counts):
            perfect_hist[size] = perfect_hist.get(size, 0) + 1
        for i in range(start, len(order)):
            aff = through[order[i]]
            if all(counts[j] < s for j in aff):  # adding it stays s-safe
                for j in aff:
                    counts[j] += 1
                rec(i + 1, size + 1)
                for j in aff:
                    counts[j] -= 1

    rec(0, 0)
    return size_hist, perfect_hist


def main():
    out = {}
    doily_pts, doily_lines = build_doily()
    w33_pts, w33_lines = build_w33()
    prof_doily = board_profile(doily_pts, doily_lines)
    prof_w33 = board_profile(w33_pts, w33_lines)
    out["board_profile_doily"] = prof_doily
    out["board_profile_w33"] = prof_w33
    print("doily profile:", prof_doily)
    print("w33   profile:", prof_w33)

    # recorded board data, for cross-check
    d = json.load(open(os.path.join(
        REPO, "research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json")))
    w = json.load(open(os.path.join(
        REPO, "research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json")))
    blk = json.load(open(os.path.join(
        REPO, "research/experiments/w33-blocking-20261201/output/w33_blocking_family.json")))
    print("recorded doily board:", d["board"])
    print("recorded w33   board:", w["board"])

    # ---- double-count identity on random subsets -------------------------
    rng = random.Random(20261201)
    id_ok = True
    for name, pts, lines, q in (("doily", doily_pts, doily_lines, 2),
                                ("w33", w33_pts, w33_lines, 3)):
        through = incidence(pts, lines)
        for _ in range(2000):
            S = {p for p in pts if rng.random() < rng.random()}
            lhs = (q + 1) * len(S)
            rhs = sum(len(S & L) for L in lines)
            rhs2 = sum(len([i for i in through[p]]) for p in S)
            if not (lhs == rhs == rhs2):
                id_ok = False
                print("IDENTITY FAIL", name, lhs, rhs, rhs2)
    out["double_count_identity_ok"] = id_ok
    print("double-count identity (q+1)|S| = sum_L |S cap L| over 2000 random S per board:", id_ok)

    # ---- exhaustive s-safe spectra --------------------------------------
    spectra = {}
    for name, pts, lines, s in (("doily", doily_pts, doily_lines, 1),
                                ("doily", doily_pts, doily_lines, 2),
                                ("w33", w33_pts, w33_lines, 1)):
        hist, perfect = enumerate_safe(pts, lines, s)
        q = 2 if name == "doily" else 3
        ceiling = s * (q * q + 1)
        K = max(hist)
        spectra[f"{name}_s{s}"] = {
            "size_hist": {str(k): hist[k] for k in sorted(hist)},
            "perfect_hist": {str(k): perfect[k] for k in sorted(perfect)},
            "n_safe": sum(hist.values()),
            "K": K,
            "ceiling": ceiling,
            "attained": K == ceiling,
            "ceiling_iff_perfect": (K == ceiling) == (
                perfect.get(ceiling, 0) == hist.get(ceiling, 0)),
        }
        print(f"{name} s={s}: n_safe={sum(hist.values())} K={K} "
              f"ceiling={ceiling} attained={K == ceiling} "
              f"perfect@{ceiling}={perfect.get(ceiling, 0)}")
    out["exhaustive_spectra"] = spectra

    # compare with recorded spectra
    cmp_ok = True
    rec_d1 = {int(k): v for k, v in d["s1"]["N_by_size"].items()}
    rec_d2 = {int(k): v for k, v in d["s2"]["N_by_size"].items()}
    rec_w1 = {int(k): v for k, v in w["N_by_size"].items()}
    for key, rec in (("doily_s1", rec_d1), ("doily_s2", rec_d2), ("w33_s1", rec_w1)):
        mine = {int(k): v for k, v in spectra[key]["size_hist"].items()}
        same = mine == rec
        cmp_ok &= same
        max_rec = max(rec) if rec else None
        print(f"spectrum match {key}: {same}  (mine K={max(mine)}, recorded K={max_rec})")
        if not same:
            print("  mine :", mine)
            print("  recor:", rec)
    out["spectrum_matches_recorded"] = cmp_ok

    # ---- ceiling arithmetic against recorded K --------------------------
    rows = []
    boards = {
        "doily": (2, len(doily_pts), len(doily_lines), 3),
        "w33": (3, len(w33_pts), len(w33_lines), 4),
    }
    recorded = {
        ("doily", 1): (max(rec_d1), "research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json"),
        ("doily", 2): (max(rec_d2), "research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json"),
        ("doily", 3): (None, "research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json"),
        ("w33", 1): (max(rec_w1), "research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json"),
        ("w33", 2): (None, None),
        ("w33", 3): (blk["K"] - 0, "research/experiments/w33-blocking-20261201/output/w33_blocking_family.json"),
    }
    for (name, s), (K, src) in sorted(recorded.items()):
        q, v, b, ls = boards[name]
        ceiling = s * (q * q + 1)
        ok = (K is None) or (K <= ceiling)
        rows.append({"board": name, "q": q, "s": s, "points": v, "lines": b,
                     "line_size": ls, "ceiling": ceiling, "actual_K": K,
                     "K_within_ceiling": ok})
        print(f"  {name} s={s}: ceiling={ceiling} K={K} within={ok}")
        if not ok:
            out["FAIL"] = True
    out["ceiling_rows"] = rows

    # ---- parity of s(q^2+1) for odd/even q ------------------------------
    parity = {}
    for q in range(2, 9):
        half = (q + 1) / 2
        v = (q + 1) * (q * q + 1)
        parity[q] = {
            "v": v, "v_odd": v % 2 == 1,
            "s_half": half, "s_half_integral": half == int(half),
            "half_v_integral": (v / 2) == int(v / 2),
            "q2_plus_1_parity": (q * q + 1) % 2,
        }
        print(f"  q={q}: v={v} v/2={v/2} (q+1)/2={half} "
              f"q^2+1 parity={(q*q+1)%2}")
    out["parity"] = parity

    with open(os.path.join(HERE, "verify_output.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    bad = (not id_ok) or (not cmp_ok) or any(not r["K_within_ceiling"] for r in rows)
    print("ALL CHECKS PASS" if not bad else "SOME CHECK FAILED")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
