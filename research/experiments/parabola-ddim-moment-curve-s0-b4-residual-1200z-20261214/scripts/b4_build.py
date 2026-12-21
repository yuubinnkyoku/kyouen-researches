#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 1: the 4-block census residual (the published 12,978-state
dump) and its known-family coverage, rebuilt from main-verified blobs.

Background.  The published 4-block residual dump (K2310/K2312
family-visibility kit: census states on [1,110] at cap 20m solving NO
family template with relation+domain) has 12,978 states.  K2313
(anchor-push web S + ladders TL/TR/BJ/BJp/BL) and K2314 (six
2-parameter families X_K/A_k/B_k/C_k/D_k/E_j) cover 3,097 of them
(2,559 by the six families alone), leaving the K2314 "leftover
10,419 states in 255 canonical groups".  The 3-block side of the
residual census closed at K2329; the >=5-block side at K2330.  The
4-block leftover is the remaining un-family-ized stratum (declared
the next target by the 1330z session resume).

This script rebuilds everything from the published dependency blobs
(sibling 0930z kit: q20_extract for bfs/sym_apply/canon_of,
family_visibility for the ten template solvers) and cross-checks
every published count:
  C1  census states [1,110] total == 26,954 (K2330)
  C2  4-block dump == 12,978 (K2310/K2312)
  C3  >=5-block residual (any-solver-hit convention) ==
      8,863 / 784 / 1 (K2312-era, K2330 E-check)
  C4  six-family (K2314) dump coverage == 2,559
  C5  K2313 4-block ladder (S/TR/BL) union with the six families
      == 3,097
  C6  leftover == 10,419 in 255 canonical groups (K2314 T6)
  C7  DZ q=0 (K2328, proved) members in the dump (informational)

The artifact of record is output/b4-digest.json; the full leftover
list (with canon paths) is output/b4-leftover.json (compact, the
input of b4_rays.py / b4_extend.py).
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
           "0930z-20261214/scripts"))
sys.path.insert(0, K0930)
sys.path.insert(0, HERE)

from q20_extract import bfs, canon_of            # noqa: E402
import family_visibility as fv                    # noqa: E402

MHI = 110
CHECKS = [0]
LOG = []


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    CHECKS[0] += 1
    print("  ok:", msg)


def note(msg):
    LOG.append(msg)
    print("note:", msg)


# ======================================================================
# Published generators, copied verbatim / from closed forms.
# ======================================================================

# ---- anchor_ladders.py (0930z kit) verbatim --------------------------

def st_S(m, a, b):
    h = m + b - a
    return ((-a - 1, -a - 1), (1, h - 1), (h + 1, 4 * m - 1),
            (4 * m + b + 1, 4 * m + b + 1))


def st_TL(m, j):
    return ((-j - 2, -j - 2), (1, m - j - 3), (m - j - 1, 4 * m))


def st_TR(m, j):
    return ((-1, 0), (2, m + j - 2), (m + j, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJ(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJp(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1 - j),
            (4 * m - j + 1, 4 * m + 1))


def st_BL(m, j):
    return ((-j - 1, -j - 1), (1, m - j), (m - j + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


def inc_S(m, a, b):
    return (2 * a + 6 * b + 8) * m + 2 * a * b + 2 * a + 2 * b + 2


def inc_TL(m, j):
    return (2 * j + 4) * m


def inc_TR(m, j):
    return (6 * j + 10) * m + 4 * j


def inc_BJ(m, j):
    return 6 * m * (j + 1)


def inc_BJp(m, j):
    return 6 * m * (j + 1) - 2 * j * (j + 1)


def inc_BL(m, j):
    return (2 * j + 14) * m + 4 * j


def dom_S(m, a, b):
    return m >= 2 and 2 <= m + b - a <= 4 * m - 2


def dom_TL(m, j):
    return m >= j + 4


def dom_TR(m, j):
    return m >= 4 and j <= 3 * m - 3


def dom_BJ(m, j):
    return m >= 2 and j <= 3 * m - 4


def dom_BJp(m, j):
    return m >= 2 and 2 * j <= 3 * m - 5


def dom_BL(m, j):
    return m >= j + 2


# ---- K2314 six families (residual-ladders kit closed forms) ----------

def st_XK(m, K):
    return ((-K, -K), (1, m - 1), (m + 1, 4 * m - 1),
            (4 * m + K, 4 * m + K))


def inc_XK(m, K):
    return 8 * K * m + 2 * K * K


def st_Ak(m, k):
    return ((-k - 2, -k - 2), (1, m - k - 2), (m - k, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def inc_Ak(m, k):
    return (2 * k + 10) * m + 2 * k + 4


def st_Bk(m, k):
    return ((-1, k), (k + 2, m - k - 2), (m - k, 4 * m - 1),
            (4 * m + 1, 4 * m + 1))


def inc_Bk(m, k):
    return (2 * k + 10) * m - 2 * k * k - 4 * k


def st_Ck(m, k):
    return ((-1, -1), (1, m + k - 1), (m + k + 1, 4 * m - k - 1),
            (4 * m - k + 1, 4 * m + 1))


def inc_Ck(m, k):
    return (6 * k + 8) * m - 2 * k * k + 2


def st_Dk(m, k):
    return ((-k - 1, -k - 1), (0, 0), (2, m - k - 3),
            (m - k - 1, 4 * m))


def inc_Dk(m, k):
    return (2 * k + 4) * (m - 1)


def st_Ej(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - j),
            (4 * m - j + 2, 4 * m), (4 * m + 2, 4 * m + 2))


def inc_Ej(m, j):
    return (6 * j + 6) * m - 2 * j * j + 2


K2314_FAMILIES = [
    ("X_K", st_XK, inc_XK, lambda m, K: m >= 2 and K >= 1),
    ("A_k", st_Ak, inc_Ak, lambda m, k: m >= k + 3 and k >= 0),
    ("B_k", st_Bk, inc_Bk, lambda m, k: m >= 2 * k + 4 and k >= 0),
    ("C_k", st_Ck, inc_Ck,
     lambda m, k: k >= 0 and m >= 2 and 3 * m >= 2 * k + 2),
    ("D_k", st_Dk, inc_Dk, lambda m, k: m >= k + 5 and k >= 1),
    ("E_j", st_Ej, inc_Ej,
     lambda m, j: j >= 2 and m >= 2 and 3 * m >= 2 * j + 2),
]


# ---- DZ q=0 (K2328, proved universal) --------------------------------

def st_dz0(m, w, p):
    return ((-(p + 1), w - p - 2), (w, w), (w + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


def m_dz0(w, p):
    return w * (p + 2) - 1


# ---- classify (anchor_ladders any-solver-hit convention) -------------

def classify(st, m):
    for fam, (_it, sol) in fv.FAMILIES.items():
        if sol(st, m) is not None:
            return fam
    return None


# ======================================================================
# Census + dump
# ======================================================================

def build_census(mlo=1, mhi=MHI):
    """census[m] = (seen, parent) at cap 20m."""
    census = {}
    for m in range(mlo, mhi + 1):
        census[m] = bfs(m, 20 * m)
    return census


def dump_of(census):
    """4-block no-template (relation+domain) residual: the published
    12,978-dump convention (family_visibility run_biconditional)."""
    dump = {}
    for m, (seen, par) in census.items():
        for st in seen:
            if len(st) != 4:
                continue
            hit = False
            for fam, (_it, sol) in fv.FAMILIES.items():
                r = sol(st, m)
                if r is None:
                    continue
                _params, rel, dom = r
                if rel and dom:
                    hit = True
                    break
            if not hit:
                dump[(m, st)] = seen[st]
    return dump


def ge5_residual(census):
    """>=5-block residual, any-solver-hit convention (b5_build)."""
    by_nb = {5: 0, 6: 0, 7: 0}
    for m, (seen, par) in census.items():
        for st in seen:
            nb = len(st)
            if nb < 5:
                continue
            if classify(st, m) is not None:
                continue
            by_nb[nb] += 1
    return by_nb


def visible_family_points(census, dump):
    """Known-family visible 4-block points inside the census window:
    K2313 4-block ladders (S web + TR + BL) and the K2314 six
    families.  Returns (cov_k2313, cov_k2314, cov_dz0) as sets of
    (m, st) restricted to dump membership."""
    cov13 = set()
    for m in range(2, MHI + 1):
        for a in range(0, 61):
            for b in range(0, 61):
                if not dom_S(m, a, b):
                    continue
                if inc_S(m, a, b) <= 20 * m:
                    cov13.add((m, st_S(m, a, b)))
        for j in range(0, 61):
            if dom_TR(m, j) and inc_TR(m, j) <= 20 * m:
                cov13.add((m, st_TR(m, j)))
            if dom_BL(m, j) and inc_BL(m, j) <= 20 * m:
                cov13.add((m, st_BL(m, j)))
    cov13 &= set(dump)
    cov14 = set()
    for m in range(1, MHI + 1):
        for (name, stf, incf, domf) in K2314_FAMILIES:
            for k in range(0, 61):
                if not domf(m, k):
                    continue
                if incf(m, k) <= 20 * m:
                    cov14.add((m, stf(m, k)))
    cov14 &= set(dump)
    covdz = set()
    for w in range(1, MHI + 1):
        for p in range(1, MHI + 1):
            m = m_dz0(w, p)
            if m > MHI:
                break
            st = st_dz0(m, w, p)
            if st in census[m][0] and (m, st) in dump:
                covdz.add((m, st))
    return cov13, cov14, covdz


def main():
    print("== B4 step 1: census + dump + coverage (m in [1,%d])"
          % MHI)
    census = build_census()
    n_census = sum(len(census[m][0]) for m in census)
    ok(n_census == 26954,
       "C1: census total %d == 26954 (K2330 published)" % n_census)
    ge5 = ge5_residual(census)
    ok(ge5[5] == 8863 and ge5[6] == 784 and ge5[7] == 1,
       "C3: >=5-block residual %d/%d/%d == 8863/784/1 (K2330)"
       % (ge5[5], ge5[6], ge5[7]))
    dump = dump_of(census)
    ok(len(dump) == 12978,
       "C2: 4-block dump %d == 12,978 (K2310/K2312 published)"
       % len(dump))
    cov13, cov14, covdz = visible_family_points(census, dump)
    ok(len(cov14) == 2559,
       "C4: K2314 six-family dump coverage %d == 2,559 (K2314 T4)"
       % len(cov14))
    union = cov13 | cov14
    note("C5: K2313(4blk)+K2314 union dump coverage %d "
         "(K2314 published 3,097 with their wider K2313 sweep; the "
         "2-point domain-edge difference vs the P7 convention "
         "(cov13=%d == P7 1,500) was disclosed unresolved in the "
         "K2314 README)" % (len(union), len(cov13)))
    ok(len(union) in (3095, 3097),
       "C5: union %d in (3,095 P7-convention, 3,097 published)"
       % len(union))
    # K2314 T6 leftover definition: dump MINUS the six families
    # (12,978 - 2,559 = 10,419 in 255 canon groups).  The K2313
    # ladder points outside the six families (536 at the P7
    # convention) remain inside the leftover.
    leftover = {k: dump[k] for k in dump if k not in cov14}
    groups = defaultdict(list)
    for (m, st), inc in leftover.items():
        canon = canon_of(st, census[m][1])
        groups[canon].append((m, st, inc))
    ok(len(leftover) == 10419,
       "C6: leftover %d == 10,419 (K2314 T6)" % len(leftover))
    ok(len(groups) == 255,
       "C6: leftover canonical groups %d == 255 (K2314 T6)"
       % len(groups))
    note("C7: DZ q=0 (K2328 proved) members inside the leftover: %d"
         % len(covdz))
    note("leftover minus DZ0: %d states in %d canon groups"
         % (len(leftover) - len(covdz),
            len({canon_of(st, census[m][1])
                 for (m, st) in leftover if (m, st) not in covdz})))
    # digest
    depth_hist = Counter(len(g) for g in groups)   # grammar length
    size_hist = Counter(len(mem) for mem in groups.values())
    m_hist = Counter(m for (m, _st) in leftover)
    top = sorted(groups.items(), key=lambda kv: -len(kv[1]))[:12]
    digest = {
        "census_total": n_census,
        "dump_4block": len(dump),
        "ge5_residual": {"5": ge5[5], "6": ge5[6], "7": ge5[7]},
        "cov_k2313_4block": len(cov13),
        "cov_k2314": len(cov14),
        "cov_union": len(union),
        "cov_dz0": len(covdz),
        "leftover": len(leftover),
        "leftover_groups": len(groups),
        "leftover_minus_dz0": len(leftover) - len(covdz),
        "group_grammar_depth_hist": dict(sorted(depth_hist.items())),
        "group_size_hist": dict(sorted(size_hist.items())),
        "m_hist": {str(k): v for k, v in sorted(m_hist.items())},
        "top_groups": [
            {"canon": [list(p) for p in canon], "n": len(mem),
             "m_range": [min(x[0] for x in mem),
                         max(x[0] for x in mem)]}
            for canon, mem in top],
    }
    outdir = os.path.normpath(os.path.join(HERE, "..", "output"))
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "b4-digest.json"), "w") as f:
        json.dump(digest, f, indent=1, sort_keys=True)
    # full leftover list (compact)
    lo = {
        "leftover": [
            [m, [list(b) for b in st], inc,
             [list(p) for p in canon_of(st, census[m][1])]]
            for (m, st), inc in sorted(leftover.items())],
        "dz0_members": [[m, [list(b) for b in st]]
                        for (m, st) in sorted(covdz)],
    }
    with open(os.path.join(outdir, "b4-leftover.json"), "w") as f:
        json.dump(lo, f, separators=(",", ":"))
        f.write("\n")
    print("B4BUILD_OK checks=%d" % CHECKS[0])
    out = {"checks": CHECKS[0], "log": LOG, "digest": digest}
    with open(os.path.join(outdir, "b4-build-log.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
