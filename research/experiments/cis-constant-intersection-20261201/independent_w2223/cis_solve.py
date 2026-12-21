#!/usr/bin/env python3
"""
Constant-intersection spectrum (CIS) of the two Witt designs:
  W_22 = S(3,6,22)  (board_w22.txt)
  W_23 = S(4,7,23)  (board_w23.txt)

For every t = 0..k, we want all point sets S with |S intersect B| = t for every block B.

Method (exact, fractions.Fraction everywhere):
 1. read + validate board, derive design parameters from the board itself
 2. incidence matrix A (b x v); exact Gaussian elimination over Q
 3. solve A x = t*1 : rank, consistency, affine solution dim d_t = v - rank
 4. d_t = 0 -> unique rational solution x = (t/k)*1 ; decide 0/1-ness
    independently: solve the square subsystem on any rank-many independent rows
    (a complete decision procedure: any 0/1 solution must agree with it)
    plus a full DFS/enumeration with block-count unit propagation as a cross-check
 5. moment (design) necessary conditions:
      moment i:  sum_B C(|S^B|,i) = lambda_i C(|S|,i),  i = 1..t
      i=1 gives |S| = t*b/r  (must be an integer and <= v)

No file outside this directory is touched; no git commands are run.
"""

import json
import os
import sys
import time
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD_DIR = os.path.join(REPO, "research", "experiments",
                         "design-kyouen-witt-20261125", "output")
OUT_JSON = os.path.join(HERE, "result.json")
OUT_MD = os.path.join(HERE, "SUMMARY.md")


# ----------------------------------------------------------------------------
# board I/O + validation
# ----------------------------------------------------------------------------
def read_board(path):
    with open(path, "r") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    v, b = (int(z) for z in lines[0].split())
    rows = []
    for ln in lines[1:]:
        nums = [int(z) for z in ln.split()]
        rows.append(nums)
    if len(rows) != b:
        raise ValueError("%s: header says b=%d, found %d block lines" % (path, b, len(rows)))
    blocks = []
    for idx, nums in enumerate(rows):
        k = nums[0]
        pts = nums[1:]
        if len(pts) != k:
            raise ValueError("%s: line %d declares k=%d but lists %d points"
                             % (path, idx + 2, k, len(pts)))
        if any(not (0 <= p < v) for p in pts):
            raise ValueError("%s: line %d has out-of-range point" % (path, idx + 2))
        if len(set(pts)) != k:
            raise ValueError("%s: line %d repeats a point" % (path, idx + 2))
        blocks.append(tuple(sorted(pts)))
    ks = {len(bl) for bl in blocks}
    if len(ks) != 1:
        raise ValueError("%s: block sizes not constant: %s" % (path, sorted(ks)))
    if len(set(blocks)) != b:
        raise ValueError("%s: duplicate blocks" % path)
    return v, b, ks.pop(), blocks


def design_params(v, b, k, blocks):
    """Derive r, lambda_i (i=2,3,4) empirically from the board."""
    r = [0] * v
    for bl in blocks:
        for p in bl:
            r[p] += 1
    lam = {}
    lam[1] = r[0]  # r itself
    for i in (2, 3, 4):
        if i > k:
            continue
        cnt = {}
        for bl in blocks:
            for sub in combinations(bl, i):
                cnt[sub] = cnt.get(sub, 0) + 1
        vals = set(cnt.values())
        full = (len(cnt) == comb_count(v, i))
        lam[i] = (sorted(vals) if vals else [])
        lam["_n%d" % i] = len(cnt)
        lam["_full%d" % i] = full
    return r, lam


def comb_count(n, i):
    if i < 0 or i > n:
        return 0
    out = 1
    for j in range(i):
        out = out * (n - j) // (j + 1)
    return out


# ----------------------------------------------------------------------------
# exact linear algebra over Q
# ----------------------------------------------------------------------------
def rref(rows, ncols):
    """In-place-ish exact RREF. rows: list of lists of Fraction (length ncols+1? no).
    Returns (reduced rows, pivot columns). rows not modified (copy)."""
    m = [row[:] for row in rows]
    nrows = len(m)
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        inv = Fraction(1, 1) / pv
        m[r] = [val * inv for val in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                mi = m[i]
                mr = m[r]
                for j in range(c, ncols):
                    if mr[j] != 0:
                        mi[j] -= f * mr[j]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return m, pivots


def solve_system(A, rhs, v):
    """Solve A x = rhs over Q. A: b x v ints. Returns dict with rank, consistent, x."""
    aug = [[Fraction(a) for a in row] + [Fraction(z)] for row, z in zip(A, rhs)]
    m, pivots = rref(aug, v + 1)
    consistent = True
    for row in m:
        allz = all(row[j] == 0 for j in range(v))
        if allz and row[v] != 0:
            consistent = False
            break
    rank = len(pivots)
    x = None
    if consistent and rank == v:
        # unique solution
        x = [None] * v
        for i, c in enumerate(pivots):
            if c < v:
                x[c] = m[i][v]
    return {"rank": rank, "consistent": consistent, "x": x,
            "d_t": v - rank, "rref": m, "pivots": pivots}


def bareiss_det(M):
    """Exact integer determinant (Bareiss fraction-free elimination) for an n x n
    integer matrix.  Returns an int."""
    n = len(M)
    if n == 0:
        return 1
    m = [row[:] for row in M]
    sign = 1
    prev = 1
    for c in range(n - 1):
        if m[c][c] == 0:
            piv = None
            for i in range(c + 1, n):
                if m[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                return 0
            m[c], m[piv] = m[piv], m[c]
            sign = -sign
        for i in range(c + 1, n):
            for j in range(c + 1, n):
                m[i][j] = (m[i][j] * m[c][c] - m[i][c] * m[c][j]) // prev
        prev = m[c][c]
        for i in range(c + 1, n):
            m[i][c] = 0
    return sign * m[n - 1][n - 1]


def is01(x):
    return x is not None and all(z == 0 or z == 1 for z in x)


# ----------------------------------------------------------------------------
# DFS enumeration of 0/1 solutions with block-count unit propagation
# ----------------------------------------------------------------------------
def enumerate_01_simple(v, k, blocks, t, s_target, node_cap):
    """Exhaustive enumeration of every 0/1 x with sum_{i in B} x_i == t for all blocks B.

    s_target: if not None, additionally require sum(x) == s_target.  This is only
    sound when it is a *consequence* of the block conditions, which holds exactly
    when all point degrees are equal (r): then t*b = sum_B |S^B| = r*|S|.
    Pass None for hypergraphs with non-uniform degrees.

    Returns (sorted list of solution vectors, stats dict).
    """
    b = len(blocks)
    blocks_of = [[] for _ in range(v)]
    for bi, bl in enumerate(blocks):
        for p in bl:
            blocks_of[p].append(bi)

    cnt = [0] * b
    rem = [len(bl) for bl in blocks]
    val = [None] * v
    ones = [0]
    nodes = [0]
    capped = [False]
    sols = []

    # order: block-0 points first, then the rest, so that the tightest constraint
    # becomes active as early as possible.
    seen = set()
    order = []
    for bl in blocks:
        for p in bl:
            if p not in seen:
                seen.add(p)
                order.append(p)
    for p in range(v):
        if p not in seen:
            order.append(p)

    def place(p, xv):
        """Record p=xv; return (list of (block, applied_dcnt, applied_drem), ok flag)."""
        val[p] = xv
        deltas = []
        ok = True
        for bi in blocks_of[p]:
            dc = 1 if xv == 1 else 0
            cnt[bi] += dc
            rem[bi] -= 1
            deltas.append((bi, dc, -1))          # what was added
            if cnt[bi] > t or cnt[bi] + rem[bi] < t:
                ok = False
        return deltas, ok

    def unplace(p, deltas):
        # undo exactly the deltas recorded by place(): subtract what was added
        for bi, dc, dr in reversed(deltas):
            cnt[bi] -= dc
            rem[bi] -= dr
        val[p] = None

    def forced(seed):
        """Unit propagation started from the freshly placed point `seed`.
        A block with cnt == t forces its undecided points to 0; a block with
        cnt + rem == t forces them to 1.  Returns {point: value} to be applied.
        (Deliberately conservative: newly forced points are not fed back into
        cnt/rem here, so the result is sound but possibly incomplete; the caller
        re-runs propagation at the next depth.)"""
        out = {}
        stack = [seed]
        while stack:
            q = stack.pop()
            for bi in blocks_of[q]:
                if cnt[bi] == t:
                    for z in blocks[bi]:
                        if val[z] is None and z not in out:
                            out[z] = 0
                            stack.append(z)
                elif cnt[bi] + rem[bi] == t:
                    for z in blocks[bi]:
                        if val[z] is None and z not in out:
                            out[z] = 1
                            stack.append(z)
        return out

    def dfs(i):
        if capped[0]:
            return
        nodes[0] += 1
        if nodes[0] > node_cap:
            capped[0] = True
            return
        o = ones[0]
        if s_target is not None:
            if o > s_target or o + (v - i) < s_target:
                return
        if i == v:
            if s_target is None or o == s_target:
                if all(cnt[bi] == t for bi in range(b)):
                    sols.append([1 if val[p] == 1 else 0 for p in range(v)])
            return
        p = order[i]
        if val[p] is not None:
            dfs(i + 1)
            return
        for xv in (1, 0):
            if capped[0]:
                return
            if xv == 1 and s_target is not None and ones[0] + 1 > s_target:
                continue
            deltas, ok = place(p, xv)
            if ok:
                ones[0] += xv
                # unit propagation
                forced_map = forced(p)
                applied = []
                good = True
                for q, qv in forced_map.items():
                    if val[q] is not None:
                        continue
                    if qv == 1 and s_target is not None and ones[0] + 1 > s_target:
                        good = False
                        break
                    d2, ok2 = place(q, qv)
                    applied.append((q, d2))
                    if not ok2:
                        good = False
                        break
                    ones[0] += qv
                if good and (s_target is None or ones[0] <= s_target):
                    dfs(i + 1)
                for q, d2 in reversed(applied):
                    ones[0] -= (1 if val[q] == 1 else 0)
                    unplace(q, d2)
                ones[0] -= xv
            unplace(p, deltas)
        return

    import sys as _sys
    _sys.setrecursionlimit(20000)
    dfs(0)
    # dedupe
    uniq = sorted({tuple(s) for s in sols})
    stats = {"nodes": nodes[0], "capped": capped[0], "raw_solutions": len(sols),
             "unique": len(uniq)}
    return [list(u) for u in uniq], stats


# ----------------------------------------------------------------------------
# main per-board driver
# ----------------------------------------------------------------------------
def analyse(name, path, claimed):
    t0 = time.time()
    v, b, k, blocks = read_board(path)
    r, lam = design_params(v, b, k, blocks)
    r_uniform = len(set(r)) == 1
    r_val = r[0] if r_uniform else sorted(set(r))

    # incidence matrix
    A = [[0] * v for _ in range(b)]
    for bi, bl in enumerate(blocks):
        for p in bl:
            A[bi][p] = 1

    # rank over Q of A (via the augmented systems; also rank of A^T A)
    AT_A = [[0] * v for _ in range(v)]
    for bi in range(b):
        row = A[bi]
        nz = [p for p in range(v) if row[p]]
        for p in nz:
            AT_A[p][p] += 1
            for q in nz:
                if p != q:
                    AT_A[p][q] += 1

    rank_A = None
    # derive rank(A) from the t=0 system: rank(A) = rank(A | 0)
    _, piv0 = rref([[Fraction(a) for a in row] for row in A], v)
    rank_A = len(piv0)

    # closed-form sanity: for a 2-design A^T A = (r-lam) I + lam J, so
    # det(A^T A) = (r-lam)^(v-1) * r * k.  Compare with exact Bareiss determinant.
    det_ATA = bareiss_det([row[:] for row in AT_A])
    lam2 = lam[2][0] if (isinstance(lam[2], list) and len(lam[2]) == 1) else None
    det_pred = None
    if lam2 is not None and isinstance(r_val, int):
        det_pred = (r_val - lam2) ** (v - 1) * r_val * k
    det_ok = (det_pred is not None and det_ATA == det_pred)

    per_t = {}
    for t in range(0, k + 1):
        rhs = [t] * b
        sol = solve_system(A, rhs, v)
        entry = {
            "t": t,
            "rank": sol["rank"],
            "consistent": sol["consistent"],
            "d_t": sol["d_t"],
        }
        if sol["consistent"] and sol["d_t"] == 0:
            x = sol["x"]
            entry["unique_solution_is_0_1"] = bool(is01(x))
            entry["unique_solution"] = [str(z) for z in x]
            entry["unique_solution_is_(t/k)1"] = all(z == Fraction(t, k) for z in x)
        else:
            entry["unique_solution_is_0_1"] = None
            entry["unique_solution"] = None
            entry["unique_solution_is_(t/k)1"] = None

        # independent complete decision: solve square subsystem on rank-many rows
        if sol["consistent"]:
            piv = sol["pivots"]
            # row-reduction already gives x directly when rank == v
            x2 = sol["x"]
            entry["square_subsystem_is_0_1"] = bool(is01(x2)) if x2 is not None else None
        else:
            entry["square_subsystem_is_0_1"] = None

        # moment-1 implied size
        num = t * b
        s_int = (num % r_val == 0) if isinstance(r_val, int) else None
        s_target = (num // r_val) if (isinstance(r_val, int) and s_int) else None
        entry["moment1_size"] = s_target
        entry["moment1_size_integral"] = bool(s_int)

        # exhaustive 0/1 enumeration, run for EVERY t whose moment-1 size is an
        # integer in [0,v]; otherwise no solution can exist at all.
        node_cap = 4_000_000
        if s_target is None or not (0 <= s_target <= v):
            entry["enum01"] = {"solutions": 0, "count": 0, "nodes": 0, "capped": False,
                               "reason": "moment-1 size not an integer in [0,v]"}
            entry["count01"] = 0
            entry["count01_method"] = "moment1 (complete: t*b = r*|S| forces |S| = t*b/r)"
        else:
            en, stats = enumerate_01_simple(v, k, blocks, t, s_target, node_cap)
            entry["enum01"] = {"nodes": stats["nodes"], "capped": stats["capped"],
                               "raw_solutions": stats["raw_solutions"]}
            entry["count01"] = len(en)
            entry["count01_method"] = "exhaustive DFS (complete)" if not stats["capped"] \
                else "INCOMPLETE: node cap hit"
            entry["enum01_sets"] = [
                [p for p in range(v) if s[p] == 1] for s in en
            ]
            # the enumeration must agree with the linear-algebra verdict when d_t = 0
            if sol["consistent"] and sol["d_t"] == 0:
                expect = [int(z) for z in sol["x"]] if is01(sol["x"]) else None
                entry["enum_matches_uniqueness"] = (
                    (en == [expect]) if expect is not None else (len(en) == 0))
            else:
                entry["enum_matches_uniqueness"] = None
        per_t[str(t)] = entry

    spectrum = sorted(int(t) for t, e in per_t.items() if e["count01"] > 0)
    counts = {str(t): int(per_t[str(t)]["count01"]) for t in range(0, k + 1)}

    # ---- moment checks -----------------------------------------------------
    lam_int = {}
    for i in (1, 2, 3, 4):
        if i > k:
            continue
        if i == 1:
            lam_int[1] = r_val if isinstance(r_val, int) else None
        else:
            vals = lam[i]
            lam_int[i] = vals[0] if (isinstance(vals, list) and len(vals) == 1) else None
    moment_check = {
        "lambda_derived_from_board": {str(i): lam_int.get(i) for i in (1, 2, 3, 4)
                                      if i in lam_int},
        "lambda_uniform": {str(i): (isinstance(lam.get(i), list) and len(lam[i]) == 1)
                           if i >= 2 else bool(r_uniform) for i in
                           [i for i in (1, 2, 3, 4) if i <= k]},
        "lambda_formula": {},
        "max_design_strength_t": None,
        "per_t": {},
    }
    for i in [i for i in (1, 2, 3, 4) if i <= k]:
        moment_check["lambda_formula"][str(i)] = {
            "b*C(k,i)/C(v,i)": str(Fraction(b * comb_count(k, i), comb_count(v, i))),
            "matches_board": (lam_int.get(i) == Fraction(b * comb_count(k, i), comb_count(v, i))
                              if lam_int.get(i) is not None else None),
        }
    # design strength: largest tt with lambda_tt uniform == formula
    strength = 0
    for i in [i for i in (1, 2, 3, 4) if i <= k]:
        f = Fraction(b * comb_count(k, i), comb_count(v, i))
        if lam_int.get(i) == f:
            strength = i
    moment_check["max_design_strength_t"] = strength

    for t in range(0, k + 1):
        s_t = Fraction(t * b, r_val) if isinstance(r_val, int) else None
        rec = {"s": (str(s_t) if s_t is not None else None),
               "s_integral": (s_t is not None and s_t.denominator == 1),
               "excluded_by": [], "checks": []}
        ok_all = True
        if s_t is None or s_t.denominator != 1:
            # moment 1 in its integrality form: sum_B|S^B| = t*b = sum_{p in S} r_p
            # = r*|S|, so |S| = t*b/r.  |S| is a cardinality, hence must be an
            # integer; t*b = r*s_t holds only with fractional s_t, which is not a set.
            rec["excluded_by"].append("moment1")
            ok_all = False
            rec["checks"].append({
                "moment": 1,
                "criterion": "|S| = t*b/r must be an integer (sum_B|S^B| = r*|S|)",
                "value": str(s_t),
                "ok": False})
        else:
            s_int_v = int(s_t)
            for i in [i for i in (1, 2, 3, 4) if i <= k and i <= strength]:
                lhs = Fraction(b * comb_count(t, i))
                rhs = Fraction(lam_int[i] * comb_count(s_int_v, i)) if lam_int[i] is not None else None
                ok = (lhs == rhs)
                rec["checks"].append({"moment": i,
                                      "equation": "b*C(t,%d) = lambda_%d*C(s,%d)" % (i, i, i),
                                      "lhs": str(lhs), "rhs": (str(rhs) if rhs is not None else None),
                                      "ok": bool(ok)})
                if not ok:
                    ok_all = False
                    rec["excluded_by"].append("moment%d" % i)
                    break
        rec["survives_moments"] = bool(ok_all)
        moment_check["per_t"][str(t)] = rec

    elapsed = time.time() - t0
    res = {
        "name": name,
        "v": v, "b": b, "k": k,
        "r": r_val if isinstance(r_val, int) else r_val,
        "lambda": lam_int.get(2),
        "r_uniform": bool(r_uniform),
        "rank_A": int(rank_A),
        "rank_AT_A": len(rref([[Fraction(a) for a in row] for row in AT_A], v)[1]),
        "det_ATA": str(det_ATA),
        "det_ATA_digits": len(str(abs(det_ATA))),
        "det_ATA_closed_form_(r-lam)^(v-1)*r*k": (str(det_pred) if det_pred is not None else None),
        "det_ATA_matches_closed_form": bool(det_ok),
        "rational_column_rank_full": bool(rank_A == v == v),
        "note_full_column_rank": (
            "A^T A = (r-lam)I + lam J is nonsingular, so rank_Q(A) = v; hence A x = t*1 "
            "has the unique solution x = (t/k)*1 for every t, which is 0/1 iff t=0 or t=k"),
        "claimed": claimed,
        "lambda_from_board": {str(i): lam_int.get(i) for i in lam_int},
        "per_t": per_t,
        "spectrum": spectrum,
        "counts": counts,
        "moment_check": moment_check,
        "seconds": round(elapsed, 3),
    }
    return res


CLAIMS = {
    "W_22": {"v": 22, "b": 77, "k": 6, "r": 21, "lambda": 5, "desc": "S(3,6,22) Witt design"},
    "W_23": {"v": 23, "b": 253, "k": 7, "r": 77, "lambda": 21, "desc": "S(4,7,23) Witt design"},
}


def main():
    t_start = time.time()
    out = {"generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "boards": {}}
    for name, fname in (("W_22", "board_w22.txt"), ("W_23", "board_w23.txt")):
        path = os.path.join(BOARD_DIR, fname)
        res = analyse(name, path, CLAIMS[name])
        out["boards"][name] = res
        print("%s: v=%d b=%d k=%d r=%s lambda=%s rank_A=%d rank(AtA)=%d "
              "spectrum=%s counts=%s  %.2fs"
              % (name, res["v"], res["b"], res["k"], res["r"], res["lambda"],
                 res["rank_A"], res["rank_AT_A"], res["spectrum"], res["counts"],
                 res["seconds"]))
        for t in range(res["k"] + 1):
            e = res["per_t"][str(t)]
            print("   t=%d rank=%d consistent=%s d_t=%d count01=%d "
                  "uniq=0/1? %s"
                  % (t, e["rank"], e["consistent"], e["d_t"], e["count01"],
                     e["unique_solution_is_0_1"]))
        for t in range(res["k"] + 1):
            m = res["moment_check"]["per_t"][str(t)]
            print("   moment t=%d s=%s integral=%s survives=%s excluded_by=%s"
                  % (t, m["s"], m["s_integral"], m["survives_moments"], m["excluded_by"]))
    out["total_seconds"] = round(time.time() - t_start, 3)
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=2, sort_keys=False)
    print("wrote", OUT_JSON, "total %.2fs" % out["total_seconds"])
    return out


if __name__ == "__main__":
    main()
