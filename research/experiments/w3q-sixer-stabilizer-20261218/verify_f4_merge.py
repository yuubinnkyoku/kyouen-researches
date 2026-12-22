"""Independent verification of the F2 -> F4 base-change merge (round 4).

Self-contained: nothing from the experiment's modules (census, f4_isom_search,
f4_isom_summary, f4_base_change_geometry, ...) is imported.  Recomputes from
scratch:

  * F4 = F2[w]/(w^2+w+1), elements 0,1,2,3 <-> 0,1,w,w+1 (addition XOR);
  * PG(3,4): 85 points (normalised nonzero vectors) and 357 lines;
  * the 20 degree-3 monomials and the 20-bit cubic-form encoding;
  * the 11 claimed F4-isomorphisms in output/f4_isomorphism_classes.json:
    invertibility of M, T(Mx) = lambda S(x) as polynomials AND at all 85 points;
  * the F4-rational geometry reported in output/f4_base_change_geometry.json
    for ALL 36 F2-orbits (points, lines, tangent profile, line-incidence,
    Eckardt points), and the formulas 17+4 t2 / #1+2*#2 cycles;
  * the union-find partition and the F4 tangent-profile (collision) groups;
  * the exhaustiveness audit of the frame search for 73248 / 73250, including
    an embedded, independent C++17 exhaustive re-run of that search (compiled
    in a temp directory outside the repo), plus a positive control;
  * the mass argument for C1 (|C1|P_C1(4)/51840 = 1/25920), and an independent
    computation of |Aut_F4(Fermat)| = |PGU4(2)| = 25920 (no literature input).

Only output/verify_f4_merge.json is written.
Run: uv run --locked python verify_f4_merge.py  [--skip-cpp-rerun]
"""
import argparse
import hashlib
import itertools
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
        for d in range(4) if a + b + c + d == 3]
F2_MONO = ((3, 0, 0, 0), (0, 3, 0, 0), (0, 0, 3, 0), (0, 0, 0, 3))


# --------------------------------------------------------------------------
# F4 arithmetic built from the bit encoding 0,1,2,3 = 0,1,w,w+1, w^2=w+1
# --------------------------------------------------------------------------
def _mul4(a, b):
    a0, a1 = a & 1, (a >> 1) & 1
    b0, b1 = b & 1, (b >> 1) & 1
    c0 = (a0 & b0) ^ (a1 & b1)
    c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
    return c0 | (c1 << 1)


ADD4 = [[a ^ b for b in range(4)] for a in range(4)]
MUL4 = [[_mul4(a, b) for b in range(4)] for a in range(4)]
INV4 = [0, 1, 3, 2]


def field_axioms():
    ok = True
    for a in range(4):
        for b in range(4):
            ok &= ADD4[a][b] == ADD4[b][a]
            ok &= MUL4[a][b] == MUL4[b][a]
            ok &= ADD4[a][b] < 4 and MUL4[a][b] < 4
    for a in range(4):
        for b in range(4):
            for c in range(4):
                ok &= ADD4[ADD4[a][b]][c] == ADD4[a][ADD4[b][c]]
                ok &= MUL4[MUL4[a][b]][c] == MUL4[a][MUL4[b][c]]
                ok &= MUL4[a][ADD4[b][c]] == ADD4[MUL4[a][b]][MUL4[a][c]]
    for a in range(1, 4):
        ok &= MUL4[a][INV4[a]] == 1
    return bool(ok)


# --------------------------------------------------------------------------
# vectors and PG(3,4)
# --------------------------------------------------------------------------
def enc(v):
    return (v[0] << 6) | (v[1] << 4) | (v[2] << 2) | v[3]


def dec(n):
    return ((n >> 6) & 3, (n >> 4) & 3, (n >> 2) & 3, n & 3)


def normv(v):
    for x in v:
        if x:
            iv = INV4[x]
            return tuple(MUL4[iv][y] for y in v)
    raise ValueError("zero vector")


def addv(u, v):
    return tuple(u[k] ^ v[k] for k in range(4))


def smul4(t, v):
    return tuple(MUL4[t][x] for x in v)


def build_pg34():
    pts = set()
    for n in range(1, 256):
        pts.add(normv(dec(n)))
    pts = tuple(sorted(pts))
    line_set = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            u, v = pts[i], pts[j]
            L = frozenset(
                normv(addv(smul4(a, u), smul4(b, v)))
                for a in range(4) for b in range(4) if (a, b) != (0, 0))
            line_set.add(L)
    lines = tuple(tuple(sorted(L)) for L in line_set)
    return pts, lines


PTS, LINES = build_pg34()
PI = {p: i for i, p in enumerate(PTS)}
LINES_IDX = tuple(tuple(PI[p] for p in L) for L in LINES)
assert len(PTS) == 85 and len(LINES_IDX) == 357
assert all(len(l) == 5 for l in LINES_IDX)


def point_line_checks():
    through = [0] * 85
    for l in LINES_IDX:
        for i in l:
            through[i] += 1
    pairs = set()
    unique = True
    for l in LINES_IDX:
        for a, b in itertools.combinations(l, 2):
            if (a, b) in pairs:
                unique = False
            pairs.add((a, b))
    return {
        "all_points_21_lines": all(x == 21 for x in through),
        "each_pair_on_exactly_one_line": unique and len(pairs) == 85 * 84 // 2,
        "incidence_total": sum(through),
    }


# --------------------------------------------------------------------------
# cubic forms, evaluation, derivatives, geometry
# --------------------------------------------------------------------------
def _mono_val(e, v):
    r = 1
    for k in range(4):
        for _ in range(e[k]):
            r = MUL4[r][v[k]]
    return r


# MONVAL[i][enc(v)] for all 20 monomials and all 256 vectors
MONVAL = [[_mono_val(e, dec(n)) for n in range(256)] for e in MONO]


def val_table(mask):
    bits = [i for i in range(20) if (mask >> i) & 1]
    return [0] * 256 if not bits else [
        _xor_list([MONVAL[i][n] for i in bits]) for n in range(256)]


def _xor_list(xs):
    s = 0
    for x in xs:
        s ^= x
    return s


def fval(mask, v):
    n = enc(v)
    s = 0
    for i in range(20):
        if (mask >> i) & 1:
            s ^= MONVAL[i][n]
    return s


def grad(mask, p):
    """Formal gradient over F4 (coefficients 0/1; char 2, e_i mod 2)."""
    out = [0, 0, 0, 0]
    for j, e in enumerate(MONO):
        if (mask >> j) & 1:
            for i in range(4):
                if e[i] & 1:
                    v = 1
                    for k in range(4):
                        exp = e[k] - (1 if k == i else 0)
                        for _ in range(exp):
                            v = MUL4[v][p[k]]
                    out[i] ^= v
    return tuple(out)


def dot4(g, q):
    s = 0
    for i in range(4):
        s ^= MUL4[g[i]][q[i]]
    return s


def geometry(mask, vals=None):
    if vals is None:
        vals = val_table(mask)
    xidx = [i for i in range(85) if vals[enc(PTS[i])] == 0]
    xset = set(xidx)
    xlines = [l for l in LINES_IDX if all(j in xset for j in l)]
    through = [0] * 85
    for l in xlines:
        for j in l:
            through[j] += 1
    inc = Counter(through[i] for i in xidx)
    tang = Counter()
    plane_sizes = Counter()
    gradient_ok = True
    for i in xidx:
        p = PTS[i]
        g = grad(mask, p)
        if not any(g):
            gradient_ok = False
            continue
        if dot4(g, p) != 0:
            gradient_ok = False
        tset = frozenset(j for j in range(85) if dot4(g, PTS[j]) == 0)
        plane_sizes[len(tset)] += 1
        a = sum(1 for l in xlines if all(j in tset for j in l))
        b = sum(1 for j in xidx if j in tset)
        tang[(a, b)] += 1
    n_eck = sum(1 for i in xidx if through[i] >= 3)
    return {
        "n_points_f4": len(xidx),
        "n_lines_f4": len(xlines),
        "n_eckardt_f4": n_eck,
        "tangent_profile_f4": [[a, b, n] for (a, b), n in sorted(tang.items())],
        "line_incidence_profile_f4": {str(k): v for k, v in sorted(inc.items())},
        "_tangent_plane_sizes": dict(plane_sizes),
        "_gradient_nonzero_and_orthogonal": gradient_ok,
    }


def geometry_public(g):
    return {k: v for k, v in g.items() if not k.startswith("_")}


# --------------------------------------------------------------------------
# F4 matrices and polynomial substitution T(Mx)
# --------------------------------------------------------------------------
def mat_det4(M):
    """Determinant over F4 (char 2: sign is +1, so plain Leibniz sum)."""
    s = 0
    for perm in itertools.permutations(range(4)):
        t = 1
        for i in range(4):
            t = MUL4[t][M[i][perm[i]]]
        s ^= t
    return s


def mat_apply(M, v):
    return tuple(_xor_list([MUL4[M[i][j]][v[j]] for j in range(4)])
                 for i in range(4))


def poly_mul4(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = r.get(e, 0) ^ MUL4[c1][c2]
    return {e: c for e, c in r.items() if c}


def compose_cubic(Tmask, M):
    """Coefficient dict of the polynomial T(Mx) over F4."""
    ys = []
    for i in range(4):
        d = {}
        for j in range(4):
            if M[i][j]:
                d[tuple(1 if k == j else 0 for k in range(4))] = M[i][j]
        ys.append(d)
    out = {}
    for idx, e in enumerate(MONO):
        if (Tmask >> idx) & 1:
            p = {(0, 0, 0, 0): 1}
            for k in range(4):
                for _ in range(e[k]):
                    p = poly_mul4(p, ys[k])
            for ex, c in p.items():
                out[ex] = out.get(ex, 0) ^ c
    return {e: c for e, c in out.items() if c}


def mask_poly(mask):
    return {MONO[i]: 1 for i in range(20) if (mask >> i) & 1}


def proportional_lambda(tr, Smask):
    ss = mask_poly(Smask)
    lam = None
    for e in set(tr) | set(ss):
        a = tr.get(e, 0)
        b = ss.get(e, 0)
        if b == 0:
            if a:
                return None
        else:
            if a == 0:
                return None
            r = MUL4[a][INV4[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


def check_iso_candidate(S, T, M, lam_reported):
    """Full independent check of one claimed isomorphism S -> T with matrix M."""
    res = {"from": S, "to": T, "lambda_reported": lam_reported}
    try:
        shape_ok = (isinstance(M, list) and len(M) == 4
                    and all(isinstance(r, list) and len(r) == 4 for r in M))
        entries_ok = shape_ok and all(
            isinstance(x, int) and 0 <= x <= 3 for r in M for x in r)
        res["shape_ok"] = bool(shape_ok)
        res["entries_in_F4"] = bool(entries_ok)
        if not entries_ok:
            return res
        M = [list(r) for r in M]
        det = mat_det4(M)
        res["det"] = det
        res["invertible"] = det != 0

        tr = compose_cubic(T, M)
        lam_poly = proportional_lambda(tr, S)
        res["lambda_from_polynomial"] = lam_poly
        res["polynomial_identity"] = (
            lam_poly is not None and lam_poly == lam_reported)
        res["n_polynomial_monomials_T"] = len(tr)

        mismatches = 0
        ratio_set = set()
        for p in PTS:
            fp = fval(S, p)
            y = mat_apply(M, p)
            fy = fval(T, y)
            if fy != MUL4[lam_reported][fp]:
                mismatches += 1
            if fp:
                ratio_set.add(MUL4[fy][INV4[fp]])
        res["n_points_checked"] = 85
        res["n_point_mismatches"] = mismatches
        res["all_85_points_ok"] = (mismatches == 0)
        res["evaluation_lambdas"] = sorted(ratio_set)
        res["lambda_consistent_at_all_points"] = (
            ratio_set == {lam_reported})
        # Independent sanity: value vectors at all 85 points determine a cubic
        # (rank 20, verified in geometry/audit section), so the point check is
        # equivalent to a polynomial identity.
        res["verified_unconditionally"] = bool(
            res["invertible"] and res["polynomial_identity"]
            and res["all_85_points_ok"])
    except Exception as exc:  # pragma: no cover - report instead of crashing
        res["error"] = repr(exc)
        res["verified_unconditionally"] = False
    return res


# --------------------------------------------------------------------------
# union-find
# --------------------------------------------------------------------------
class DSU:
    def __init__(self, items):
        self.p = {x: x for x in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.p[ra] = rb
        return True


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(fn):
    with open(os.path.join(OUT, fn), encoding="utf-8") as fh:
        return json.load(fh)


def frac_str(x):
    return "%d/%d" % (x.numerator, x.denominator)


# --------------------------------------------------------------------------
# embedded independent C++ rerun of the frame search for (73248, 73250)
# --------------------------------------------------------------------------
CPP_SOURCE = r'''// Independent exhaustive re-run of the F4-isomorphism search for
// (S,T) = (73248, 73250), using a different implementation from
// f4_isom_search.py: F4 arithmetic built from bits, PG(3,4) built from
// projective normal forms, basis + (F4*)^4 scaling enumeration, and
// two independent decision procedures.
#include <bits/stdc++.h>
using namespace std;

typedef array<unsigned char, 4> Vec;

static const unsigned char MUL[4][4] = {
    {0, 0, 0, 0}, {0, 1, 2, 3}, {0, 2, 3, 1}, {0, 3, 1, 2}};
static const unsigned char INV[4] = {0, 1, 3, 2};

static inline unsigned char fadd(unsigned char a, unsigned char b) { return (unsigned char)(a ^ b); }

struct Mon {
    int e[4];
};
static vector<Mon> MONO;
static vector<Vec> PTS;
static int vIdx[256];
static unsigned char valS[256], valT[256];  // values of the cubic at encoded vectors
static unsigned char monVal[20][256];

static inline int enc(const Vec &v) {
    return (v[0] << 6) | (v[1] << 4) | (v[2] << 2) | v[3];
}
static inline Vec dec(int x) {
    return Vec{(unsigned char)((x >> 6) & 3), (unsigned char)((x >> 4) & 3),
               (unsigned char)((x >> 2) & 3), (unsigned char)(x & 3)};
}
static Vec normv(Vec v) {
    for (int i = 0; i < 4; i++) {
        if (v[i]) {
            unsigned char iv = INV[v[i]];
            for (int j = 0; j < 4; j++) v[j] = MUL[iv][v[j]];
            return v;
        }
    }
    throw runtime_error("zero vector");
}

static void build_mono() {
    for (int a = 0; a < 4; a++)
        for (int b = 0; b < 4; b++)
            for (int c = 0; c < 4; c++)
                for (int d = 0; d < 4; d++)
                    if (a + b + c + d == 3) MONO.push_back(Mon{{a, b, c, d}});
    if ((int)MONO.size() != 20) throw runtime_error("mono count");
}

static void build_pts() {
    set<Vec> s;
    for (int x = 1; x < 256; x++) s.insert(normv(dec(x)));
    for (auto &p : s) PTS.push_back(p);
    if ((int)PTS.size() != 85) throw runtime_error("pts count");
    for (int i = 0; i < 256; i++) vIdx[i] = -1;
    for (int i = 0; i < 85; i++) vIdx[enc(PTS[i])] = i;
}

static unsigned char fval_raw(unsigned mask, const Vec &p) {
    unsigned char s = 0;
    for (int i = 0; i < 20; i++) {
        if ((mask >> i) & 1U) {
            unsigned char v = 1;
            for (int k = 0; k < 4; k++)
                for (int r = 0; r < MONO[i].e[k]; r++) v = MUL[v][p[k]];
            s ^= v;
        }
    }
    return s;
}

static void build_tables(unsigned mask, unsigned char val[256]) {
    for (int i = 0; i < 256; i++) val[i] = fval_raw(mask, dec(i));
}

static unsigned char det4cols(const Vec &c0, const Vec &c1, const Vec &c2, const Vec &c3) {
    Vec col[4] = {c0, c1, c2, c3};
    int perm[4] = {0, 1, 2, 3};
    unsigned char s = 0;
    do {
        unsigned char t = 1;
        for (int i = 0; i < 4; i++) t = MUL[t][col[perm[i]][i]];
        s ^= t;
    } while (next_permutation(perm, perm + 4));
    return s;
}

static bool invert4(const unsigned char M[4][4], unsigned char Minv[4][4]) {
    unsigned char a[4][8];
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) {
            a[i][j] = M[i][j];
            a[i][4 + j] = (i == j) ? 1 : 0;
        }
    for (int col = 0; col < 4; col++) {
        int piv = -1;
        for (int r = col; r < 4; r++)
            if (a[r][col]) {
                piv = r;
                break;
            }
        if (piv < 0) return false;
        if (piv != col)
            for (int j = 0; j < 8; j++) swap(a[col][j], a[piv][j]);
        unsigned char iv = INV[a[col][col]];
        for (int j = 0; j < 8; j++) a[col][j] = MUL[iv][a[col][j]];
        for (int r = 0; r < 4; r++) {
            if (r == col || !a[r][col]) continue;
            unsigned char f = a[r][col];
            for (int j = 0; j < 8; j++) a[r][j] ^= MUL[f][a[col][j]];
        }
    }
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) Minv[i][j] = a[i][4 + j];
    return true;
}

struct SearchOut {
    long long n_q = 0;
    long long n_indep = 0;
    long long n_cand = 0;
    long long n_found = 0;
    unsigned char M_found[4][4] = {};
    unsigned char lam_found = 0;
    double seconds = 0;
};

// Full decision: T(Mx) == lam S(x) at all 85 projective points (evaluation
// map on homogeneous cubics is injective; checked separately: rank 20).
static bool full_check(const unsigned char M[4][4], unsigned char *lam_out = nullptr) {
    int p0 = -1;
    for (int i = 0; i < 85; i++)
        if (valS[enc(PTS[i])]) {
            p0 = i;
            break;
        }
    if (p0 < 0) return false;
    auto apply = [&](int idx, Vec &y) {
        const Vec &x = PTS[idx];
        for (int i = 0; i < 4; i++) {
            unsigned char s = 0;
            for (int j = 0; j < 4; j++) s ^= MUL[M[i][j]][x[j]];
            y[i] = s;
        }
    };
    Vec y;
    apply(p0, y);
    unsigned char t0 = valT[enc(y)];
    if (!t0) return false;
    unsigned char lam = MUL[t0][INV[valS[enc(PTS[p0])]]];
    for (int i = 0; i < 85; i++) {
        apply(i, y);
        if (valT[enc(y)] != MUL[lam][valS[enc(PTS[i])]]) return false;
    }
    if (lam_out) *lam_out = lam;
    return true;
}

static void make_mat(const Vec &q0, const Vec &q1, const Vec &q2, const Vec &q3,
                     const unsigned char diag[4], const unsigned char Pinv[4][4],
                     unsigned char M[4][4]) {
    Vec Q[4] = {q0, q1, q2, q3};
    for (int i = 0; i < 4; i++)
        for (int k = 0; k < 4; k++) {
            unsigned char s = 0;
            for (int j = 0; j < 4; j++)
                s ^= MUL[Q[j][i]][MUL[diag[j]][Pinv[j][k]]];
            M[i][k] = s;
        }
}

// Mode A: replicate the original search's basis choice and 3-point filter,
// all 81 diagonal scalings; count candidates and run the evaluation check.
static SearchOut mode_a(const vector<int> &xS, const vector<int> &xT) {
    SearchOut out;
    auto t0 = chrono::steady_clock::now();
    // first independent 4-subset in lexicographic combination order (same as
    // itertools.combinations used by f4_isom_search.py)
    int bi[4] = {-1, -1, -1, -1};
    int n = (int)xS.size();
    bool ok = false;
    for (int i = 0; i < n && !ok; i++)
        for (int j = i + 1; j < n && !ok; j++)
            for (int k = j + 1; k < n && !ok; k++)
                for (int l = k + 1; l < n && !ok; l++)
                    if (det4cols(PTS[xS[i]], PTS[xS[j]], PTS[xS[k]], PTS[xS[l]])) {
                        bi[0] = xS[i], bi[1] = xS[j], bi[2] = xS[k], bi[3] = xS[l];
                        ok = true;
                    }
    if (!ok) throw runtime_error("no basis");
    Vec P[4];
    for (int i = 0; i < 4; i++) P[i] = PTS[bi[i]];
    unsigned char Pmat[4][4], Pinv[4][4];
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) Pmat[i][j] = P[j][i];
    if (!invert4(Pmat, Pinv)) throw runtime_error("P not invertible");
    // rest = xS \ P, preserving xS order
    vector<int> rest;
    for (int ix : xS) {
        bool inP = false;
        for (int t = 0; t < 4; t++)
            if (bi[t] == ix) inP = true;
        if (!inP) rest.push_back(ix);
    }
    if ((int)rest.size() < 3) throw runtime_error("too few rest");
    unsigned char a[3][4];
    for (int t = 0; t < 3; t++)
        for (int i = 0; i < 4; i++) {
            unsigned char s = 0;
            for (int j = 0; j < 4; j++) s ^= MUL[Pinv[i][j]][PTS[rest[t]][j]];
            a[t][i] = s;
        }
    int m = (int)xT.size();
    for (int i0 = 0; i0 < m; i0++)
        for (int i1 = 0; i1 < m; i1++) {
            if (i1 == i0) continue;
            for (int i2 = 0; i2 < m; i2++) {
                if (i2 == i0 || i2 == i1) continue;
                for (int i3 = 0; i3 < m; i3++) {
                    if (i3 == i0 || i3 == i1 || i3 == i2) continue;
                    out.n_q++;
                    const Vec &q0 = PTS[xT[i0]], &q1 = PTS[xT[i1]], &q2 = PTS[xT[i2]],
                              &q3 = PTS[xT[i3]];
                    if (!det4cols(q0, q1, q2, q3)) continue;
                    out.n_indep++;
                    unsigned char Qm[4][4];
                    Vec Q[4] = {q0, q1, q2, q3};
                    for (int i = 0; i < 4; i++)
                        for (int j = 0; j < 4; j++) Qm[i][j] = Q[j][i];
                    for (int code = 0; code < 81; code++) {
                        int cc = code;
                        unsigned char c[4];
                        for (int j = 0; j < 4; j++) {
                            c[j] = (unsigned char)(1 + cc % 3);
                            cc /= 3;
                        }
                        bool pass = true;
                        for (int t = 0; t < 3 && pass; t++) {
                            Vec y;
                            for (int i = 0; i < 4; i++) {
                                unsigned char s = 0;
                                for (int j = 0; j < 4; j++)
                                    s ^= MUL[Qm[i][j]][MUL[c[j]][a[t][j]]];
                                y[i] = s;
                            }
                            if (valT[enc(y)] != 0) pass = false;
                        }
                        if (!pass) continue;
                        out.n_cand++;
                        unsigned char M[4][4];
                        make_mat(q0, q1, q2, q3, c, Pinv, M);
                        unsigned char lam_found = 0;
                        if (full_check(M, &lam_found)) {
                            out.n_found++;
                            memcpy(out.M_found, M, 16);
                            out.lam_found = lam_found;
                            if (getenv("STOP_FIRST")) {
                                out.seconds = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
                                return out;
                            }
                        }
                    }
                }
            }
        }
    out.seconds = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    return out;
}

// Mode B: independent variant. Different basis (last independent 4-subset),
// all 21 remaining F4-points of X_S must map into X_T, and only 27 scalings
// with c_0 = 1 (a global scalar c in F4* satisfies c^3 = 1, so it does not
// change T(Mx)).  Since the cubic forms vanishing at X_S(F4) are 1-dim
// (rank 19, verified separately), passing this filter is equivalent to
// T(Mx) = lambda S(x).
static SearchOut mode_b(const vector<int> &xS, const vector<int> &xT) {
    SearchOut out;
    auto t0 = chrono::steady_clock::now();
    int bi[4] = {-1, -1, -1, -1};
    int n = (int)xS.size();
    bool ok = false;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++)
                for (int l = k + 1; l < n; l++)
                    if (det4cols(PTS[xS[i]], PTS[xS[j]], PTS[xS[k]], PTS[xS[l]])) {
                        bi[0] = xS[i], bi[1] = xS[j], bi[2] = xS[k], bi[3] = xS[l];
                        ok = true;
                    }
    if (!ok) throw runtime_error("no basis");
    Vec P[4];
    for (int i = 0; i < 4; i++) P[i] = PTS[bi[i]];
    unsigned char Pmat[4][4], Pinv[4][4];
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) Pmat[i][j] = P[j][i];
    if (!invert4(Pmat, Pinv)) throw runtime_error("P not invertible");
    vector<int> rest;
    for (int ix : xS) {
        bool inP = false;
        for (int t = 0; t < 4; t++)
            if (bi[t] == ix) inP = true;
        if (!inP) rest.push_back(ix);
    }
    int nr = (int)rest.size();
    vector<array<unsigned char, 4>> a(nr);
    for (int t = 0; t < nr; t++)
        for (int i = 0; i < 4; i++) {
            unsigned char s = 0;
            for (int j = 0; j < 4; j++) s ^= MUL[Pinv[i][j]][PTS[rest[t]][j]];
            a[t][i] = s;
        }
    int m = (int)xT.size();
    for (int i0 = 0; i0 < m; i0++)
        for (int i1 = 0; i1 < m; i1++) {
            if (i1 == i0) continue;
            for (int i2 = 0; i2 < m; i2++) {
                if (i2 == i0 || i2 == i1) continue;
                for (int i3 = 0; i3 < m; i3++) {
                    if (i3 == i0 || i3 == i1 || i3 == i2) continue;
                    out.n_q++;
                    const Vec &q0 = PTS[xT[i0]], &q1 = PTS[xT[i1]], &q2 = PTS[xT[i2]],
                              &q3 = PTS[xT[i3]];
                    if (!det4cols(q0, q1, q2, q3)) continue;
                    out.n_indep++;
                    unsigned char Qm[4][4];
                    Vec Q[4] = {q0, q1, q2, q3};
                    for (int i = 0; i < 4; i++)
                        for (int j = 0; j < 4; j++) Qm[i][j] = Q[j][i];
                    for (int code = 0; code < 27; code++) {
                        int cc = code;
                        unsigned char c[4] = {1, 1, 1, 1};
                        for (int j = 1; j < 4; j++) {
                            c[j] = (unsigned char)(1 + cc % 3);
                            cc /= 3;
                        }
                        bool pass = true;
                        for (int t = 0; t < nr && pass; t++) {
                            Vec y;
                            for (int i = 0; i < 4; i++) {
                                unsigned char s = 0;
                                for (int j = 0; j < 4; j++)
                                    s ^= MUL[Qm[i][j]][MUL[c[j]][a[t][j]]];
                                y[i] = s;
                            }
                            if (valT[enc(y)] != 0) pass = false;
                        }
                        if (!pass) continue;
                        out.n_cand++;
                        unsigned char M[4][4];
                        make_mat(q0, q1, q2, q3, c, Pinv, M);
                        unsigned char lam_found = 0;
                        if (full_check(M, &lam_found)) {
                            out.n_found++;
                            memcpy(out.M_found, M, 16);
                            out.lam_found = lam_found;
                            if (getenv("STOP_FIRST")) {
                                out.seconds = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
                                return out;
                            }
                        }
                    }
                }
            }
        }
    out.seconds = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    return out;
}

int main(int argc, char **argv) {
    unsigned repS = 73248, repT = 73250;
    if (argc >= 3) {
        repS = (unsigned)stoul(argv[1]);
        repT = (unsigned)stoul(argv[2]);
    }
    build_mono();
    build_pts();
    build_tables(repS, valS);
    build_tables(repT, valT);
    vector<int> xS, xT;
    for (int i = 0; i < 85; i++) {
        if (valS[enc(PTS[i])] == 0) xS.push_back(i);
        if (valT[enc(PTS[i])] == 0) xT.push_back(i);
    }
    printf("pair %u %u nX_S %zu nX_T %zu\n", repS, repT, xS.size(), xT.size());
    fflush(stdout);
    string only = (argc >= 4) ? argv[3] : "both";
    if (only == "both" || only == "a") {
        SearchOut a = mode_a(xS, xT);
        printf("mode_a n_q_tuples=%lld n_independent=%lld n_candidates=%lld n_found=%lld seconds=%.3f\n",
               a.n_q, a.n_indep, a.n_cand, a.n_found, a.seconds);
        if (a.n_found) {
            printf("mode_a found_lambda=%d found_M=", (int)a.lam_found);
            for (int i = 0; i < 4; i++)
                for (int j = 0; j < 4; j++) printf("%d%s", (int)a.M_found[i][j], (i == 3 && j == 3) ? "\n" : ",");
        }
        fflush(stdout);
    }
    if (only == "both" || only == "b") {
        SearchOut b = mode_b(xS, xT);
        printf("mode_b n_q_tuples=%lld n_independent=%lld n_candidates=%lld n_found=%lld seconds=%.3f\n",
               b.n_q, b.n_indep, b.n_cand, b.n_found, b.seconds);
        if (b.n_found) {
            printf("mode_b found_lambda=%d found_M=", (int)b.lam_found);
            for (int i = 0; i < 4; i++)
                for (int j = 0; j < 4; j++) printf("%d%s", (int)b.M_found[i][j], (i == 3 && j == 3) ? "\n" : ",");
        }
        fflush(stdout);
    }
    return 0;
}
'''


def run_cpp_rerun(skip=False):
    """Compile and run the embedded independent C++17 exhaustive search.

    Returns a JSON-friendly result dict.  The C++ code implements its own F4
    arithmetic, PG(3,4), basis + diagonal-scaling enumeration and two decision
    procedures:
      mode_a: same basis / 3-point filter / all 81 scalings as the Python
              search, independently implemented, counting candidates;
      mode_b: a different basis, only 27 scalings (c0=1; global scalar c in
              F4* has c^3=1 so it does not change T(Mx)), and the stronger
              filter that ALL 21 remaining F4-points of X_S map to X_T.  The
              cubics vanishing on X_S(F4) are 1-dimensional (rank 19, checked
              in Python), so this filter is equivalent to T(Mx) ~ S(x).
      positive control: mode_b on the known isomorphic pair (66880, 66881).
    """
    res = {"skipped": True, "reason": "not attempted"}
    exe = shutil.which("g++")
    if skip:
        res = {"skipped": True, "reason": "--skip-cpp-rerun"}
        return res
    if exe is None:
        res = {"skipped": True,
               "reason": "g++ not found on PATH; optional independent rerun not performed"}
        return res
    td = tempfile.mkdtemp(prefix="verify_f4_merge_rerun_")
    try:
        src = os.path.join(td, "rerun_f4.cpp")
        exe_path = os.path.join(td, "rerun_f4.exe")
        with open(src, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CPP_SOURCE)
        comp = subprocess.run(
            [exe, "-O2", "-std=c++17", "-o", exe_path, src],
            capture_output=True, text=True, timeout=300)
        if comp.returncode != 0:
            return {"skipped": True, "reason": "compilation failed",
                    "stderr": comp.stderr[-2000:]}
        res = {
            "skipped": False,
            "language": "C++17",
            "compiler": exe,
            "source_sha256": hashlib.sha256(CPP_SOURCE.encode("utf-8")).hexdigest(),
            "temporary_directory_cleaned": True,
            "modes": {},
        }

        def parse_out(text):
            d = {}
            for line in text.splitlines():
                m = re.match(r"^(mode_[ab]) n_q_tuples=(\d+) n_independent=(\d+) "
                             r"n_candidates=(\d+) n_found=(\d+) seconds=([0-9.]+)$", line)
                if m:
                    d[m.group(1)] = {
                        "n_q_tuples": int(m.group(2)),
                        "n_independent": int(m.group(3)),
                        "n_candidates": int(m.group(4)),
                        "n_found": int(m.group(5)),
                        "seconds": float(m.group(6)),
                    }
                fl = re.match(r"^(mode_[ab]) found_lambda=(\d+) found_M=(.*)$", line)
                if fl:
                    vals = [int(x) for x in fl.group(3).split(",")]
                    d.setdefault(fl.group(1), {})["found_M"] = [
                        vals[0:4], vals[4:8], vals[8:12], vals[12:16]]
                    d[fl.group(1)]["found_lambda"] = int(fl.group(2))
            return d

        neg = subprocess.run([exe_path, "73248", "73250", "both"],
                             capture_output=True, text=True, timeout=600)
        if neg.returncode != 0:
            res["negative_pair_error"] = neg.stderr[-2000:]
        else:
            res["negative_pair_stdout"] = neg.stdout.strip()
            res["modes"] = parse_out(neg.stdout)

        env = dict(os.environ)
        env["STOP_FIRST"] = "1"
        pos = subprocess.run([exe_path, "66880", "66881", "b"],
                             capture_output=True, text=True, timeout=600, env=env)
        if pos.returncode != 0:
            res["positive_control_error"] = pos.stderr[-2000:]
        else:
            res["positive_control_stdout"] = pos.stdout.strip()
            res["positive_control"] = parse_out(pos.stdout).get("mode_b", {})
    except Exception as exc:  # pragma: no cover
        res = {"skipped": True, "reason": "exception: %r" % (exc,)}
    finally:
        shutil.rmtree(td, ignore_errors=True)
    return res


# --------------------------------------------------------------------------
# main verification
# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-cpp-rerun", action="store_true")
    args = ap.parse_args()
    t_start = time.time()
    checks = []

    def check(name, cond, detail=None):
        rec = {"name": name, "ok": bool(cond)}
        if detail is not None:
            rec["detail"] = detail
        checks.append(rec)
        return bool(cond)

    # ---- inputs ------------------------------------------------------------
    input_names = [
        "f2_isomorphism_classes.json", "field_spectrum.json",
        "class_power_map.json", "f4_base_change_geometry.json",
        "f4_isomorphism_classes.json",
        "f4_isom_73248_73250.json", "f4_isom_66882_66891.json",
        "f4_isom_66912_66920.json",
    ]
    input_hashes = {}
    for fn in input_names:
        p = os.path.join(OUT, fn)
        input_hashes[fn] = {"sha256": sha256_file(p),
                            "bytes": os.path.getsize(p)}
    f2iso = load_json("f2_isomorphism_classes.json")
    fs = load_json("field_spectrum.json")
    pm = load_json("class_power_map.json")
    geo = load_json("f4_base_change_geometry.json")
    f4cls = load_json("f4_isomorphism_classes.json")
    search_json = {
        (73248, 73250): load_json("f4_isom_73248_73250.json"),
        (66882, 66891): load_json("f4_isom_66882_66891.json"),
        (66912, 66920): load_json("f4_isom_66912_66920.json"),
    }

    orbits = sorted(f2iso["orbits"], key=lambda o: o["rep"])
    reps = [o["rep"] for o in orbits]
    orbit_info = {o["rep"]: o for o in orbits}
    fs_by_label = {r["short_label"]: r for r in fs["per_class"]}
    power2 = pm["power"]["2"]
    geo_rows = {r["rep"]: r for r in geo["rows"]}
    assert len(reps) == 36 and len(set(reps)) == 36
    assert set(geo_rows) == set(reps)

    check("field.F4_axioms", field_axioms(),
          "F4 = F2[w]/(w^2+w+1); addition XOR, multiplication from bit table")
    plc = point_line_checks()
    check("pg34.85_points_357_lines", len(PTS) == 85 and len(LINES) == 357)
    check("pg34.each_line_has_5_points", all(len(l) == 5 for l in LINES_IDX))
    check("pg34.each_point_on_21_lines", plc["all_points_21_lines"])
    check("pg34.unique_line_through_each_point_pair",
          plc["each_pair_on_exactly_one_line"])
    check("monomials.20_degree3", len(MONO) == 20)
    coeff_ok = all(
        [((o["rep"] >> i) & 1) for i in range(20)] == o["rep_coefficients"]
        for o in orbits)
    check("monomials.rep_bits_match_rep_coefficients_all_36", coeff_ok)

    # ---- F4 geometry recomputed for all 36 reps ----------------------------
    t0 = time.time()
    recomputed = {}
    for rep in reps:
        recomputed[rep] = geometry(rep)
    geom_seconds = round(time.time() - t0, 2)

    mism = {"n_points_f4": [], "n_lines_f4": [], "n_eckardt_f4": [],
            "tangent_profile_f4": [], "line_incidence_profile_f4": []}
    for rep in reps:
        r = geo_rows[rep]
        g = recomputed[rep]
        for key in mism:
            if key in ("tangent_profile_f4",):
                a = [[int(x) for x in row] for row in r[key]]
                if a != g[key]:
                    mism[key].append(rep)
            elif key == "line_incidence_profile_f4":
                if r[key] != g[key]:
                    mism[key].append(rep)
            else:
                if r[key] != g[key]:
                    mism[key].append(rep)
    for key in mism:
        check("geometry.all_36_match_reported.%s" % key, not mism[key],
              {"mismatching_reps": mism[key]} if mism[key] else None)

    pts_ok, lines_ok, eck_ok = [], [], []
    expected_pts = {}
    expected_lines = {}
    for rep in reps:
        cl = orbit_info[rep]["class"]
        info = fs_by_label[cl]
        t2 = info["t_prefix"][1]
        ct = info["cycle_type_27"]
        ep = 17 + 4 * t2
        el = sum(1 for x in ct if x == 1) + 2 * sum(1 for x in ct if x == 2)
        expected_pts[rep] = ep
        expected_lines[rep] = el
        g = recomputed[rep]
        pts_ok.append(g["n_points_f4"] == ep)
        lines_ok.append(g["n_lines_f4"] == el)
        eck_ok.append(g["n_eckardt_f4"] == sum(
            1 for row in g["tangent_profile_f4"] if row[0] == 3 and row[1] == 13
            for _ in range(row[2])))
    check("geometry.points_eq_17_plus_4_t2_all_36", all(pts_ok))
    check("geometry.lines_eq_1cycles_plus_2_twocycles_all_36", all(lines_ok))
    check("geometry.eckardt_equals_(3,13)_count_all_36", all(eck_ok))
    check("geometry.all_tangent_planes_have_21_points_all_36",
          all(set(g["_tangent_plane_sizes"]) == {21} for g in recomputed.values()))
    check("geometry.gradient_nonzero_and_orthogonal_all_36",
          all(g["_gradient_nonzero_and_orthogonal"] for g in recomputed.values()))

    # class / aut / square-class consistency with the F2 data
    check("geometry.class_f2_matches_f2_isomorphism_classes",
          all(geo_rows[r]["class_f2"] == orbit_info[r]["class"] for r in reps))
    check("geometry.aut_f2_matches_f2_isomorphism_classes",
          all(geo_rows[r]["aut_f2"] == orbit_info[r]["aut_order"] for r in reps))
    check("geometry.square_class_f4_eq_power_map_square",
          all(geo_rows[r]["square_class_f4"] == power2[orbit_info[r]["class"]]
              for r in reps))

    # square-class partition recomputed from the power map
    sq_groups = defaultdict(list)
    for rep in reps:
        sq_groups[power2[orbit_info[rep]["class"]]].append(rep)
    sq_sizes = {k: len(v) for k, v in sorted(sq_groups.items(),
                                             key=lambda kv: int(kv[0][1:]))}
    expected_sq_sizes = {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                         "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
    check("geometry.square_class_partition_10_classes_sizes",
          sq_sizes == expected_sq_sizes, sq_sizes)
    reported_sq = {p["square_class"]: sorted(p["reps"])
                   for p in geo["partition_by_square_class"]}
    check("geometry.square_class_partition_matches_reported",
          {k: sorted(v) for k, v in sq_groups.items()} == reported_sq)
    check("geometry.n_points_and_lines_constant_within_square_class",
          all(len({(recomputed[r]["n_points_f4"], recomputed[r]["n_lines_f4"])
                   for r in v}) == 1 for v in sq_groups.values()))
    check("geometry.square_partition_has_10_classes", len(sq_groups) == 10)

    # ---- isomorphisms -------------------------------------------------------
    isos = f4cls["isomorphisms"]
    iso_rows = []
    for iso in isos:
        row = check_iso_candidate(iso["from"], iso["to"], iso["M"], iso["lambda"])
        row["method_reported"] = iso.get("method")
        iso_rows.append(row)
    n_iso = len(iso_rows)
    check("iso.count_is_11", n_iso == 11, n_iso)
    check("iso.all_invertible", all(r.get("invertible") for r in iso_rows))
    check("iso.all_polynomial_identity_T(Mx)=lambda*S(x)",
          all(r.get("polynomial_identity") for r in iso_rows))
    check("iso.all_85_point_evaluations_ok",
          all(r.get("all_85_points_ok") for r in iso_rows))
    check("iso.all_lambda_reproduced",
          all(r.get("lambda_from_polynomial") == r["lambda_reported"]
              for r in iso_rows))
    check("iso.endpoints_are_36_reps",
          all(r["from"] in orbit_info and r["to"] in orbit_info for r in iso_rows))
    check("iso.no_self_loop_or_duplicate_edge",
          all(r["from"] != r["to"] for r in iso_rows)
          and len({tuple(sorted((r["from"], r["to"]))) for r in iso_rows})
          == n_iso)
    check("iso.all_pairs_share_recomputed_geometry",
          all(recomputed[r["from"]] == recomputed[r["to"]] for r in iso_rows))

    # transvection structure
    trans = [r for r in iso_rows if r.get("method_reported", "").startswith("transvection")]
    frame = [r for r in iso_rows if r.get("method_reported", "").startswith("frame search")]
    trans_patterns = []
    for r in trans:
        # recover M from the reported isomorphisms list by (from,to)
        M = next(i["M"] for i in isos
                 if i["from"] == r["from"] and i["to"] == r["to"])
        ident_ok = all(M[a][b] == (1 if a == b else 0)
                       for a in range(4) for b in range(4)
                       if not (a == 0 and b in (2, 3)))
        trans_patterns.append(
            ident_ok and M[0][2] + M[0][3] == 2
            and sorted([M[0][2], M[0][3]]) == [0, 2])
    check("iso.transvection_matrices_have_declared_x0_form",
          len(trans) == 9 and all(trans_patterns))
    check("iso.frame_search_count_2", len(frame) == 2)

    # reported verified_all_85_points flags
    search_flag_checks = []
    for pair in ((66882, 66891), (66912, 66920)):
        sj = search_json[pair]
        row = next(r for r in iso_rows if (r["from"], r["to"]) == pair)
        search_flag_checks.append({
            "pair": list(pair),
            "reported_verified_all_85_points": sj.get("verified_all_85_points"),
            "recomputed_all_85_points_ok": row["all_85_points_ok"],
            "agree": sj.get("verified_all_85_points") is True
                     and row["all_85_points_ok"] is True,
        })
    check("iso.reported_verified_all_85_points_flags_agree",
          all(x["agree"] for x in search_flag_checks), search_flag_checks)
    rep_check_flag = f4cls.get("checks", {}).get(
        "all_found_isomorphisms_verified_all_85_points")
    check("iso.summary_flag_all_found_isomorphisms_verified_true",
          rep_check_flag is True and all(r["all_85_points_ok"] for r in iso_rows),
          {"reported_flag": rep_check_flag})

    # ---- union-find partition ----------------------------------------------
    dsu = DSU(reps)
    cycle_edges = []
    for iso in isos:
        if not dsu.union(iso["from"], iso["to"]):
            cycle_edges.append([iso["from"], iso["to"]])
    comps = defaultdict(list)
    for rep in reps:
        comps[dsu.find(rep)].append(rep)
    components = sorted((sorted(v) for v in comps.values()), key=lambda v: v[0])
    rep_class = {r: c for c in components for r in c}
    merged = [c for c in components if len(c) > 1]
    singletons = [c[0] for c in components if len(c) == 1]
    size_hist = Counter(len(c) for c in components)

    check("partition.n_classes_is_25", len(components) == 25, len(components))
    check("partition.all_36_reps_covered_once",
          sum(len(c) for c in components) == 36
          and sorted(r for c in components for r in c) == sorted(reps))
    check("partition.n_merged_groups_is_9", len(merged) == 9, len(merged))
    check("partition.n_singletons_is_16", len(singletons) == 16, len(singletons))
    check("partition.component_size_histogram__1x16__2x8__4x1",
          dict(size_hist) == {1: 16, 2: 8, 4: 1}, dict(size_hist))
    check("partition.edges_form_forest_(11_edges_reduce_36_to_25)",
          len(cycle_edges) == 0 and len(isos) == 36 - len(components),
          {"cycle_edges": cycle_edges})

    reported_components = sorted(
        (sorted(c["members"]) for c in f4cls["f4_isomorphism_classes"]),
        key=lambda v: v[0])
    check("partition.components_match_reported_f4_isomorphism_classes",
          components == reported_components)
    reported_merged = sorted(
        (sorted(g["members"]) for g in f4cls["merged_groups"]),
        key=lambda v: v[0])
    check("partition.merged_groups_match_reported",
          sorted(merged, key=lambda v: v[0]) == reported_merged)
    check("partition.reported_merged_group_class_and_aut_data_match",
          all(
              g["classes_f2"] == [orbit_info[m]["class"] for m in g["members"]]
              and g["aut_f2"] == [orbit_info[m]["aut_order"] for m in g["members"]]
              for g in f4cls["merged_groups"]))
    # every reported class's stored invariants agree with our recomputation
    class_field_mismatch = []
    for c in f4cls["f4_isomorphism_classes"]:
        ms = sorted(c["members"])
        first = geo_rows[ms[0]]
        exp = {
            "members": ms,
            "n_members": len(ms),
            "classes_f2": [orbit_info[m]["class"] for m in ms],
            "aut_f2": [orbit_info[m]["aut_order"] for m in ms],
            "square_class_f4": first["square_class_f4"],
            "f4_tangent_profile": first["tangent_profile_f4"],
            "n_points_f4": first["n_points_f4"],
            "n_lines_f4": first["n_lines_f4"],
            "n_eckardt_f4": first["n_eckardt_f4"],
            "merged": len(ms) > 1,
        }
        for k, v in exp.items():
            if c.get(k) != v:
                class_field_mismatch.append([ms, k, c.get(k), v])
        # all members must share the stored/recomputed invariants
        if len({tuple(map(tuple, recomputed[m]["tangent_profile_f4"]))
                for m in ms}) != 1:
            class_field_mismatch.append([ms, "recomputed_profile_not_constant"])
    check("partition.reported_class_fields_match_recomputed",
          not class_field_mismatch,
          class_field_mismatch[:5] if class_field_mismatch else None)

    # ---- F4 tangent-profile groups -----------------------------------------
    prof_groups = defaultdict(list)
    for rep in reps:
        key = tuple(tuple(row) for row in recomputed[rep]["tangent_profile_f4"])
        prof_groups[key].append(rep)
    prof_list = sorted((sorted(v) for v in prof_groups.values()), key=lambda v: v[0])
    prof_size_hist = Counter(len(v) for v in prof_list)
    collision_groups = [v for v in prof_list if len(v) > 1]
    check("partition.n_f4_tangent_profiles_is_24", len(prof_list) == 24,
          len(prof_list))
    check("partition.profile_group_size_histogram__1x14__2x9__4x1",
          dict(prof_size_hist) == {1: 14, 2: 9, 4: 1}, dict(prof_size_hist))
    check("partition.n_profile_collision_groups_is_10",
          len(collision_groups) == 10, len(collision_groups))

    reported_coll = sorted(
        (sorted(g["reps"]) for g in geo["f4_tangent_profile"]["collision_groups"]),
        key=lambda v: v[0])
    check("partition.profile_collision_groups_match_reported",
          collision_groups == reported_coll)
    check("partition.profile_n_distinct_and_histogram_match_reported",
          geo["f4_tangent_profile"]["n_distinct"] == 24
          and geo["f4_tangent_profile"]["n_collision_groups"] == 10
          and geo["f4_tangent_profile"]["group_size_histogram"]
          == {"1": 14, "2": 9, "4": 1})

    # every class is inside one profile group
    within_ok = all(
        len({tuple(map(tuple, recomputed[m]["tangent_profile_f4"]))
             for m in c}) == 1 for c in components)
    check("partition.every_f4_class_lies_in_one_tangent_profile_group", within_ok)

    split_profile_groups = []
    profile_class_counts = []
    for grp in prof_list:
        roots = {dsu.find(r) for r in grp}
        profile_class_counts.append(len(roots))
        if len(roots) > 1:
            split_profile_groups.append(sorted(grp))
    check("partition.only_profile_group_splitting_into_multiple_classes_is_73248_73250",
          split_profile_groups == [[73248, 73250]], split_profile_groups)
    check("partition.reported_unmerged_profile_collisions_match",
          f4cls.get("unmerged_profile_collisions") == [[73248, 73250]])
    non_split_collisions = [v for i, v in enumerate(prof_list, 1)
                            if len(v) > 1 and profile_class_counts[i - 1] == 1]
    check("partition.other_9_collision_groups_are_single_f4_classes",
          len(non_split_collisions) == 9
          and sorted(non_split_collisions, key=lambda v: v[0])
          == sorted([c for c in merged], key=lambda v: v[0]))

    # ---- exhaustiveness audit for 73248 / 73250 -----------------------------
    S0, T0 = 73248, 73250
    sj = search_json[(S0, T0)]
    xidxS = [i for i in range(85) if recomputed.get(S0) and
             fval(S0, PTS[i]) == 0]
    xidxT = [i for i in range(85) if fval(T0, PTS[i]) == 0]
    n_25P4 = 25 * 24 * 23 * 22
    check("exhaust.recomputed_XS_XT_have_25_points",
          len(xidxS) == 25 and len(xidxT) == 25,
          {"n_XS": len(xidxS), "n_XT": len(xidxT)})
    check("exhaust.search_json_found_is_false", sj.get("found") is False)
    check("exhaust.search_json_timeout_is_false", sj.get("timeout") is False)
    check("exhaust.search_json_n_q_tuples_equals_303600",
          sj.get("n_q_tuples") == 303600, sj.get("n_q_tuples"))
    check("exhaust.search_json_n_q_tuples_equals_25_24_23_22",
          sj.get("n_q_tuples") == n_25P4)
    check("exhaust.search_json_pair_is_73248_73250",
          sj.get("pair") == [S0, T0], sj.get("pair"))
    check("exhaust.search_json_matches_f4_isomorphism_classes_summary",
          f4cls.get("frame_search_results", {}).get("73248-73250") == sj)
    check("exhaust.search_json_n_candidates_1023840",
          sj.get("n_candidates") == 1023840, sj.get("n_candidates"))

    # reconstruct the deterministic basis P used by f4_isom_search.search
    def first_basis(rep):
        xs = [i for i in range(85) if fval(rep, PTS[i]) == 0]
        for comb in itertools.combinations(xs, 4):
            if mat_det4([list(PTS[i]) for i in comb]) != 0:
                return list(comb)
        return None

    def last_basis(rep):
        xs = [i for i in range(85) if fval(rep, PTS[i]) == 0]
        last = None
        for comb in itertools.combinations(xs, 4):
            if mat_det4([list(PTS[i]) for i in comb]) != 0:
                last = list(comb)
        return last

    Pb = first_basis(S0)
    Pb2 = last_basis(S0)
    P = [PTS[i] for i in Pb]
    Pmat = [[P[j][i] for j in range(4)] for i in range(4)]
    detP = mat_det4(Pmat)
    # inverse of Pmat via solving Pmat Pinv = I with Gauss-Jordan over F4
    def inv4(A):
        a = [list(A[i]) + [1 if i == j else 0 for j in range(4)] for i in range(4)]
        for col in range(4):
            piv = next((r for r in range(col, 4) if a[r][col]), None)
            if piv is None:
                return None
            a[col], a[piv] = a[piv], a[col]
            iv = INV4[a[col][col]]
            a[col] = [MUL4[iv][x] for x in a[col]]
            for r in range(4):
                if r != col and a[r][col]:
                    f = a[r][col]
                    a[r] = [a[r][c] ^ MUL4[f][a[col][c]] for c in range(8)]
        return [row[4:] for row in a]

    Pinv = inv4(Pmat)
    def mat_mul4(A, B):
        return [[_xor_list([MUL4[A[i][k]][B[k][j]] for k in range(4)])
                 for j in range(4)] for i in range(4)]

    ident = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    check("exhaust.reconstructed_P_is_a_basis_of_F4^4",
          detP != 0 and len(set(Pb)) == 4, {"P_indices": Pb, "P": P})
    check("exhaust.reconstructed_P_points_lie_on_XS",
          all(fval(S0, p) == 0 for p in P))
    check("exhaust.Pinv_is_two_sided_inverse",
          Pinv is not None and mat_mul4(Pmat, Pinv) == ident
          and mat_mul4(Pinv, Pmat) == ident)
    check("exhaust.reconstructed_basis_differs_for_independent_mode_b",
          Pb != Pb2 and Pb2 is not None)

    rest_idx = [i for i in range(85) if fval(S0, PTS[i]) == 0 and i not in Pb]
    check("exhaust.rest_points_count_21", len(rest_idx) == 21, len(rest_idx))

    # how many ordered 4-tuples of X_T(F4) are linearly independent?
    n_sub = 0
    n_ind_sub = 0
    for comb in itertools.combinations(xidxT, 4):
        n_sub += 1
        if mat_det4([list(PTS[i]) for i in comb]) != 0:
            n_ind_sub += 1
    n_ind_tuples = 24 * n_ind_sub
    check("exhaust.n_4_subsets_of_XT_12650", n_sub == 12650, n_sub)
    check("exhaust.n_independent_4_subsets_9528", n_ind_sub == 9528, n_ind_sub)
    check("exhaust.n_independent_ordered_4_tuples_228672",
          n_ind_tuples == 228672, n_ind_tuples)

    # For all 11 claimed isomorphisms, check that they occur in the
    # enumeration form M = [c_i Q_i] [P_i]^{-1} for the deterministic basis P_S.
    known_enum_rows = []
    known_enum_ok = True
    for iso in isos:
        S, T, M = iso["from"], iso["to"], iso["M"]
        pidx = first_basis(S)
        Ps = [PTS[i] for i in pidx]
        Pm = [[Ps[j][i] for j in range(4)] for i in range(4)]
        Pmi = inv4(Pm)
        Qs, cs = [], []
        for j in range(4):
            y = mat_apply(M, Ps[j])
            Q = normv(y)
            c = next(x for x in y if x)  # first nonzero coordinate, Q's first is 1
            Qs.append(Q)
            cs.append(c)
        # verify M P_j = c_j Q_j and reconstruct M from Q,c,P^{-1}
        reconstruct_ok = True
        for j in range(4):
            mp = mat_apply(M, Ps[j])
            if mp != tuple(MUL4[cs[j]][x] for x in Qs[j]):
                reconstruct_ok = False
        Qm = [[Qs[j][i] for j in range(4)] for i in range(4)]
        diag_c = [[MUL4[Qs[j][i]][cs[j]] for j in range(4)] for i in range(4)]
        # M = Qm diag(c) Pinv
        Mrec = [[_xor_list([MUL4[Qm[i][j]][MUL4[cs[j]][Pmi[j][k]]]
                            for j in range(4)]) for k in range(4)]
                for i in range(4)]
        ok = (reconstruct_ok and Mrec == M
              and all(fval(T, q) == 0 for q in Qs)
              and mat_det4([list(q) for q in Qs]) != 0
              and all(c in (1, 2, 3) for c in cs))
        known_enum_ok &= ok
        known_enum_rows.append({
            "from": S, "to": T, "c": cs,
            "Q_points_on_XT": all(fval(T, q) == 0 for q in Qs),
            "Q_independent": mat_det4([list(q) for q in Qs]) != 0,
            "reconstructed_M_equals_reported": Mrec == M,
            "in_enumeration_form": ok,
        })
    check("exhaust.all_11_known_isomorphisms_have_(Q,c)_enumeration_form",
          known_enum_ok, {"n": len(known_enum_rows)})

    # random spot-check of transformations from the enumeration
    rng = random.Random(20261222)
    spot = {"n_sampled": 20, "all_form_ok": True, "all_invertible": True,
            "all_same_under_global_scalar": True, "all_actually_Q_on_XT": True}
    # sample independent Q tuples from X_T
    indep_subsets = [list(c) for c in itertools.combinations(xidxT, 4)
                     if mat_det4([list(PTS[i]) for i in c]) != 0]
    for _ in range(spot["n_sampled"]):
        comb = rng.choice(indep_subsets)
        qidx = list(comb)
        rng.shuffle(qidx)
        Qs = [PTS[i] for i in qidx]
        cs = [rng.choice([1, 2, 3]) for _ in range(4)]
        Qm = [[Qs[j][i] for j in range(4)] for i in range(4)]
        M = [[_xor_list([MUL4[Qm[i][j]][MUL4[cs[j]][Pinv[j][k]]]
                         for j in range(4)]) for k in range(4)]
             for i in range(4)]
        # M P_j == c_j Q_j ?
        if any(mat_apply(M, P[j]) != tuple(MUL4[cs[j]][x] for x in Qs[j])
               for j in range(4)):
            spot["all_form_ok"] = False
        if mat_det4(M) == 0:
            spot["all_invertible"] = False
        if any(fval(T0, q) != 0 for q in Qs):
            spot["all_actually_Q_on_XT"] = False
        # global scalar t: M' = t*M represents the same projective map and
        # T(M'x) = t^3 T(Mx) = T(Mx) on cubic forms over F4.
        t = rng.choice([2, 3])
        Mt = [[MUL4[t][M[i][j]] for j in range(4)] for i in range(4)]
        cst = [MUL4[t][c] for c in cs]
        Qt = Qs
        if any(mat_apply(Mt, P[j]) != tuple(MUL4[cst[j]][x] for x in Qt[j])
               for j in range(4)):
            spot["all_same_under_global_scalar"] = False
    check("exhaust.spot_check_20_random_enumeration_transformations",
          spot["all_form_ok"] and spot["all_invertible"]
          and spot["all_actually_Q_on_XT"],
          spot)

    # evaluation map injectivity ranks: full 85 points (rank 20) and the
    # 25-point sets of 73248 / 73250 (rank 19: kernel spanned by the form)
    def eval_rank(point_indices):
        rows = []
        for pi in point_indices:
            p = PTS[pi]
            rows.append([_mono_val(e, p) for e in MONO])
        # Gaussian elimination over F4
        m = [r[:] for r in rows]
        rk = 0
        ncol = 20
        for col in range(ncol):
            piv = next((r for r in range(rk, len(m)) if m[r][col]), None)
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            iv = INV4[m[rk][col]]
            m[rk] = [MUL4[iv][x] for x in m[rk]]
            for r in range(len(m)):
                if r != rk and m[r][col]:
                    f = m[r][col]
                    m[r] = [m[r][c] ^ MUL4[f][m[rk][c]] for c in range(ncol)]
            rk += 1
        return rk

    rank_all85 = eval_rank(list(range(85)))
    rank_xS = eval_rank(xidxS)
    rank_xT = eval_rank(xidxT)
    check("exhaust.evaluation_map_on_all_85_points_has_rank_20_(injective)",
          rank_all85 == 20, rank_all85)
    check("exhaust.cubics_vanishing_on_XS(25)_are_1_dim_(rank_19)",
          rank_xS == 19, rank_xS)
    check("exhaust.cubics_vanishing_on_XT(25)_are_1_dim_(rank_19)",
          rank_xT == 19, rank_xT)

    code_audit = {
        "source_file": "f4_isom_search.py",
        "method": "frame search: choose basis P0..P3 of F4^4 inside X_S(F4); "
                  "enumerate ordered independent 4-tuples Q0..Q3 of X_T(F4) and "
                  "diagonals c_i in F4*; M = [c_i Q_i] [P_i]^{-1}.",
        "coverage_argument": [
            "Every F4-linear isomorphism of smooth cubic surfaces is induced by "
            "a matrix M in GL4(F4) (anticanonical embedding), and the map searched "
            "is T(Mx) = lambda S(x).",
            "For any such M, the images Q_i = M(P_i) of the ordered basis P of F4^4 "
            "are four distinct linearly independent points of X_T(F4); M is "
            "determined by them. After normalising each Q_i to the canonical "
            "representative in build_pg34, M(P_i) = c_i Q_i with a unique "
            "c_i in F4* = {1,2,3}; the tuple (c_0..c_3) is one of the 81 DIAGS.",
            "Conversely, every enumerated (Q,c) with Q independent gives an "
            "invertible M = Qm diag(c) Pinv, hence a map in PGL4(F4). So the "
            "enumeration is a (3-to-1, because global scalar c gives c^3=1 and "
            "T(cMx)=T(Mx)) cover of all PGL4(F4) maps in the searched form; "
            "it is exhaustive, with no missing transformation.",
            "The 3-point filter is necessary for an isomorphism (it maps X_S(F4) "
            "into X_T(F4)), so it cannot discard a true isomorphism; the final "
            "coefficient check T(Mx) ~ S(x) is exactly the isomorphism condition. "
            "All found isomorphisms are additionally evaluated on all 85 points.",
        ],
        "line_references": {
            "basis_P_first_rank4_combination": "f4_isom_search.py:208-214",
            "rest_and_first_3_filter_points": "f4_isom_search.py:217-220",
            "DIAGS_81_scalings": "f4_isom_search.py:221",
            "permutations_over_XT": "f4_isom_search.py:225",
            "rank4_skip_dependent_Q": "f4_isom_search.py:231-232",
            "M_eq_Q_diag_c_Pinv": "f4_isom_search.py:245-246",
            "polynomial_check_and_all85": "f4_isom_search.py:247-262",
            "completion_return": "f4_isom_search.py:264-265",
            "timeout_only_at_multiples_of_20000": "f4_isom_search.py:227-229",
        },
        "n_q_tuples_semantics": "nQ counts every ordered 4-tuple of distinct points "
                                "of X_T(F4) visited (303600 = 25P4), including the "
                                "74,928 dependent tuples skipped by rank4; the "
                                "81 scalings are tried on the 228,672 independent ones.",
        "timeout_argument": "The only early return is the timeout branch (nQ a "
                            "multiple of 20000 and elapsed > max_seconds); a found "
                            "map returns found=true. The JSON has found=false, "
                            "timeout=false and nQ=303600 = 25P4, i.e. the loop ran "
                            "to its natural end. seconds=490.4 < default 900.",
        "no_holes_found": True,
        "caveats": [
            "n_q_tuples in the JSON is the number of permutations tried, not the "
            "number of independent bases (228,672) on which scalings are tried.",
            "DIAGS has 81 = 3*27 entries; the factor 3 is redundant (global scalar) "
            "but harmless. The independent C++ mode_b uses only c0=1 (27).",
            "The search relies on the standard fact that every isomorphism of "
            "smooth cubic surfaces is induced by a projective linear map; this is "
            "not an extra restriction (anticanonical embedding is canonical).",
        ],
    }

    cpp = run_cpp_rerun(skip=args.skip_cpp_rerun)
    cpp_checks = {}
    if not cpp.get("skipped"):
        ma = cpp.get("modes", {}).get("mode_a", {})
        mb = cpp.get("modes", {}).get("mode_b", {})
        cpp_checks = {
            "mode_a_n_q_tuples_match_303600":
                ma.get("n_q_tuples") == 303600,
            "mode_a_n_independent_match_228672":
                ma.get("n_independent") == n_ind_tuples,
            "mode_a_n_candidates_match_1023840":
                ma.get("n_candidates") == sj.get("n_candidates") == 1023840,
            "mode_a_n_found_is_0": ma.get("n_found") == 0,
            "mode_b_n_q_tuples_match_303600":
                mb.get("n_q_tuples") == 303600,
            "mode_b_n_independent_match_228672":
                mb.get("n_independent") == n_ind_tuples,
            "mode_b_n_found_is_0": mb.get("n_found") == 0,
        }
        check("exhaust.cpp_rerun_mode_a_matches_original_counts",
              all(cpp_checks[k] for k in cpp_checks
                  if k.startswith("mode_a")), cpp_checks)
        check("exhaust.cpp_rerun_mode_b_independent_no_isomorphism",
              cpp_checks["mode_b_n_q_tuples_match_303600"]
              and cpp_checks["mode_b_n_independent_match_228672"]
              and cpp_checks["mode_b_n_found_is_0"], cpp_checks)

        pc = cpp.get("positive_control", {})
        if pc.get("n_found"):
            Mpc = pc.get("found_M")
            lampc = pc.get("found_lambda")
            pc_res = check_iso_candidate(66880, 66881, Mpc, lampc)
            cpp["positive_control"]["verified_with_python_checker"] = pc_res
            check("exhaust.cpp_rerun_positive_control_66880_66881_verified",
                  pc_res.get("verified_unconditionally") is True,
                  {"M": Mpc, "lambda": lampc})
        else:
            check("exhaust.cpp_rerun_positive_control_66880_66881_verified",
                  False, pc)

    # ---- mass argument for C1 ----------------------------------------------
    c1 = fs_by_label["C1"]
    check("mass.C1_size_1_and_P_at_4_2",
          c1["size"] == 1 and c1["P_at_4"] == 2,
          {"size": c1["size"], "P_at_4": c1["P_at_4"]})
    mass_c1 = Fraction(c1["size"] * c1["P_at_4"], 51840)
    check("mass.C1_mass_equals_1_over_25920",
          mass_c1 == Fraction(1, 25920), frac_str(mass_c1))
    sum_size_p4 = sum(r["size"] * r["P_at_4"] for r in fs["per_class"])
    check("mass.sum_C_size_times_P_C(4)_equals_51840_times_4^4",
          sum_size_p4 == 51840 * 4 ** 4,
          {"sum": sum_size_p4, "expected": 51840 * 4 ** 4})
    total_mass_q4 = sum((Fraction(r["size"] * r["P_at_4"], 51840)
                         for r in fs["per_class"]), Fraction(0))
    check("mass.total_mass_at_q4_equals_256", total_mass_q4 == 256,
          frac_str(total_mass_q4))

    # Validate the same mass normalization directly at q=2 from the 36 orbits:
    # sum_{orbits in C} 1/|Aut| == |C| P_C(2) / 51840.
    orb_by_class = defaultdict(list)
    for o in orbits:
        orb_by_class[o["class"]].append(o)
    q2_rows = []
    q2_ok = True
    for lab, info in fs_by_label.items():
        got = sum((Fraction(1, o["aut_order"]) for o in orb_by_class.get(lab, [])),
                  Fraction(0))
        exp = Fraction(info["size"] * info["P_at_2"], 51840)
        q2_rows.append({"class": lab, "mass_from_orbits": frac_str(got),
                        "expected": frac_str(exp), "ok": got == exp})
        q2_ok &= (got == exp)
    q2_total = sum((Fraction(1, o["aut_order"]) for o in orbits), Fraction(0))
    check("mass.q2_mass_identity_validated_on_all_25_classes", q2_ok)
    check("mass.q2_total_mass_equals_16_and_forms_322560",
          q2_total == 16 and f2iso["n_forms"] == 20160 * 16,
          {"q2_total": frac_str(q2_total), "n_forms": f2iso["n_forms"]})
    pgl4_2 = 20160
    pgl4_4 = 255 * 252 * 240 * 192 // 3
    check("mass.pgl4_4_order_987033600", pgl4_4 == 987033600, pgl4_4)
    n_forms_c1 = pgl4_4 * mass_c1
    check("mass.forms_in_C1_at_q4_equals_38080",
          n_forms_c1 == 38080, int(n_forms_c1))

    # Fermat cubic over F4: x0^3+x1^3+x2^3+x3^3 = x^T x^(2) (Hermitian form)
    fermat_mask = 0
    for i, e in enumerate(MONO):
        if e in F2_MONO:
            fermat_mask |= 1 << i
    fermat_geo = geometry(fermat_mask)
    fermat_geo_pub = geometry_public(fermat_geo)
    check("mass.fermat_mask_is_524809", fermat_mask == 524809, fermat_mask)
    r66880 = geometry_public(recomputed[66880])
    r66881 = geometry_public(recomputed[66881])
    check("mass.fermat_F4_geometry_equals_recomputed_66880_and_66881",
          fermat_geo_pub == r66880 == r66881,
          {"fermat": {k: fermat_geo_pub[k] for k in
                      ("n_points_f4", "n_lines_f4", "n_eckardt_f4",
                       "tangent_profile_f4")}})
    check("mass.fermat_has_45_points_27_F4_lines_all_eckardt_profile_(3,13)x45",
          fermat_geo["n_points_f4"] == 45 and fermat_geo["n_lines_f4"] == 27
          and fermat_geo["n_eckardt_f4"] == 45
          and fermat_geo["tangent_profile_f4"] == [[3, 13, 45]])

    # Fermat over F2 is in class C17 (from f2_smooth_forms.txt); C17^2 = C1.
    fermat_f2_class = None
    with open(os.path.join(OUT, "f2_smooth_forms.txt"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.split()
            if parts and parts[0] == "524809":
                fermat_f2_class = parts[1] if len(parts) > 1 else None
                break
    check("mass.fermat_is_F2_class_C17_in_f2_smooth_forms",
          fermat_f2_class == "C17", fermat_f2_class)
    check("mass.fermat_in_C1_over_F4_(via_C17_squared_and_27_rational_lines)",
          power2.get("C17") == "C1"
          and fermat_geo["n_lines_f4"] == 27
          and fs_by_label["C1"]["cycle_type_27"] == [1] * 27)
    check("mass.C16_C17_both_square_to_C1_and_have_order_2",
          power2.get("C16") == "C1" and power2.get("C17") == "C1"
          and fs_by_label["C16"]["order"] == 2
          and fs_by_label["C17"]["order"] == 2)
    check("mass.C16_C17_t2_7_giving_45_F4_points",
          fs_by_label["C16"]["t_prefix"][1] == 7
          and fs_by_label["C17"]["t_prefix"][1] == 7)

    # --- Aut_F4(Fermat) = |PGU4(2)| = 25920, computed independently ---
    def herm(v, w):
        s = 0
        for i in range(4):
            s ^= MUL4[v[i]][MUL4[w[i]][w[i]]]
        return s

    allv = [dec(n) for n in range(256)]
    herm_values = Counter(herm(v, v) for v in allv)
    check("mass.hermitian_diagonal_values_are_in_F2",
          set(herm_values) <= {0, 1}, dict(herm_values))

    # U4(2): ordered orthonormal bases for the Hermitian form
    n1 = [v for v in allv if herm(v, v) == 1]
    orth = {v: [w for w in n1 if herm(v, w) == 0] for v in n1}
    u4_count = 0
    for v1 in n1:
        o1 = set(orth[v1])
        for v2 in orth[v1]:
            o2 = o1.intersection(orth[v2])
            for v3 in o2:
                o3 = o2.intersection(orth[v3])
                u4_count += len(o3)
    u4_formula = 2 ** 6 * (2 + 1) * (4 - 1) * (8 + 1) * (16 - 1)
    check("mass.U4(2)_count_is_77760", u4_count == 77760, u4_count)
    check("mass.U4(2)_count_equals_formula_2^6*3*3*9*15",
          u4_formula == 77760, u4_formula)
    scalars = [[[1 if i == j else 0 for j in range(4)] for i in range(4)],
               [[2 if i == j else 0 for j in range(4)] for i in range(4)],
               [[3 if i == j else 0 for j in range(4)] for i in range(4)]]
    scalars_in_u4 = all(
        all(herm(sc[i], sc[j]) == (1 if i == j else 0) for i in range(4)
            for j in range(4)) for sc in scalars)
    check("mass.three_scalars_are_in_U4(2)", scalars_in_u4)
    aut_f4_fermat = u4_count // 3
    check("mass.Aut_F4(Fermat)=U4(2)/scalars=25920",
          aut_f4_fermat == 25920 and u4_count % 3 == 0, aut_f4_fermat)
    check("mass.mass_C1_equals_1_over_Aut_F4(Fermat)",
          mass_c1 == Fraction(1, aut_f4_fermat))

    # Hermitian forms are determined by their values: evaluation map of the
    # 16-dimensional F2-space of 4x4 Hermitian matrices into F2^256 is injective.
    herm_basis = []
    for i in range(4):
        A = [[0] * 4 for _ in range(4)]
        A[i][i] = 1
        herm_basis.append(A)
    for i in range(4):
        for j in range(i + 1, 4):
            A = [[0] * 4 for _ in range(4)]
            A[i][j] = 1
            A[j][i] = 1
            herm_basis.append(A)
            B = [[0] * 4 for _ in range(4)]
            B[i][j] = 2
            B[j][i] = 3
            herm_basis.append(B)
    rows_bits = []
    for A in herm_basis:
        bits = 0
        for n, x in enumerate(allv):
            val = 0
            for i in range(4):
                for j in range(4):
                    if A[i][j]:
                        val ^= MUL4[A[i][j]][MUL4[x[i]][MUL4[x[j]][x[j]]]]
            if val:
                bits |= 1 << n
        rows_bits.append(bits)
    basis_rank = {}
    for row in rows_bits:
        r = row
        while r:
            p = r.bit_length() - 1
            if p in basis_rank:
                r ^= basis_rank[p]
            else:
                basis_rank[p] = r
                break
    herm_eval_rank = len(basis_rank)
    check("mass.hermitian_forms_determined_by_values_(evaluation_rank_16)",
          herm_eval_rank == 16, herm_eval_rank)

    mass_section = {
        "class": "C1",
        "c1_table_row": {"size": c1["size"], "P_at_4": c1["P_at_4"],
                         "order": c1["order"], "trace": c1["trace"],
                         "t_prefix": c1["t_prefix"],
                         "cycle_type_27": c1["cycle_type_27"]},
        "mass_formula": "sum_{F4-isomorphism classes [S] in C} 1/|Aut_F4(S)| = "
                        "sum_{orbits in C} 1/|Aut_F2| (at q=2) = |C| P_C(q) / 51840",
        "identity_mass_computation": {
            "formula": "|C1| * P_C1(4) / 51840 = 1 * 2 / 51840",
            "exact": frac_str(mass_c1),
            "float": float(mass_c1),
            "equals_1_over_25920": mass_c1 == Fraction(1, 25920),
        },
        "normalization_51840": {
            "51840_is_order_of_W(E6)": True,
            "sum_C_size_P_C(4)": sum_size_p4,
            "sum_C_size_P_C(4)_expected": 51840 * 4 ** 4,
            "total_mass_q4": frac_str(total_mass_q4),
            "q2_mass_identity_from_36_orbits": q2_rows,
            "q2_mass_identity_all_ok": bool(q2_ok),
            "q2_total_mass": frac_str(q2_total),
            "pgl4_2_order": pgl4_2,
            "pgl4_4_order": pgl4_4,
            "n_forms_C1_at_q4": int(n_forms_c1),
            "n_forms_C1_at_q4_expected": 38080,
        },
        "fermat_over_F4": {
            "form": "x0^3+x1^3+x2^3+x3^3 = x^T x^(2) (Hermitian form over F4)",
            "bitmask": fermat_mask,
            "f2_class_from_f2_smooth_forms_txt": fermat_f2_class,
            "f4_geometry": fermat_geo_pub,
            "f4_geometry_equals_66880_66881": fermat_geo_pub == r66880 == r66881,
            "f4_frobenius_class_is_C1": (
                "all 27 lines are F4-rational, so Frob4 fixes all 27 lines and is "
                "the identity of W(E6) (faithful on the 27 lines); C1 is the "
                "identity class (order 1, 27-line cycle type 1^27). Also Fermat "
                "over F2 is in C17 and C17^2 = C1."),
            "all_27_lines_F4_rational": fermat_geo["n_lines_f4"] == 27,
        },
        "aut_F4_fermat": {
            "derivation": [
                "F = x^T x^(2) is Hermitian; for M in GL4(F4), F(Mx) = "
                "x^T (M^T M^(2)) x^(2).",
                "Any automorphism of a smooth cubic surface is induced by a "
                "projective linear map, so F(Mx) = lambda F(x) for all x.",
                "Two Hermitian forms with the same values on F4^4 have the same "
                "matrix (evaluation map on the 16-dim F2-space of Hermitian "
                "matrices is injective, rank 16 checked). Hence M^T M^(2) = "
                "lambda I.",
                "h(v,v) in F2 for all v, so lambda = h(v1,v1) in F2* = {1}; "
                "M in U4(2). Conversely every M in U4(2) preserves F.",
                "|U4(2)| = 2^6*(2+1)(4-1)(8+1)(16-1) = 77760, confirmed by "
                "explicitly counting ordered orthonormal bases over F4.",
                "The scalar subgroup has order 3 and acts trivially on PG(3,4), "
                "and |U4(2)|/3 = 25920 = |PGU4(2)| = |PSU4(2)|.",
            ],
            "u4_2_order_counted": u4_count,
            "u4_2_order_formula": u4_formula,
            "scalar_subgroup_order": 3,
            "aut_f4_order": aut_f4_fermat,
            "hermitian_evaluation_rank": herm_eval_rank,
            "hermitian_diagonal_value_histogram": dict(herm_values),
        },
        "conclusion": (
            "mass(C1, q=4) = 1/25920 = 1/|Aut_F4(Fermat)|. Fermat is an F4-class "
            "in C1 (all 27 lines F4-rational -> Frobenius identity -> C1), so its "
            "class already contributes the whole mass 1/25920. Since every "
            "F4-isomorphism class has positive mass 1/|Aut_F4(S)|, C1 consists of "
            "exactly one F4-isomorphism class, namely the Fermat class. The base "
            "changes of C16 and C17 both lie in C1 (C16^2 = C17^2 = C1, both "
            "order 2), hence are both F4-isomorphic to Fermat and to each other. "
            "An explicit transvection x0 -> x0 + 2 x3 realises 66880 -> 66881."),
    }

    # ---- reported checks / claims cross-check ------------------------------
    rchk = f4cls.get("checks", {})
    claims = {
        "n_f2_orbits_36": f4cls.get("n_f2_orbits") == 36,
        "n_f4_isomorphism_classes_25": f4cls.get("n_f4_isomorphism_classes") == 25,
        "n_merged_groups_9": f4cls.get("n_merged_groups") == 9,
        "n_singletons_16": f4cls.get("n_singletons") == 16,
        "n_f4_tangent_profiles_24": f4cls.get("n_f4_tangent_profiles") == 24,
        "profile_histogram_matches": f4cls.get(
            "f4_tangent_profile_group_size_histogram") == {"1": 14, "2": 9, "4": 1},
        "unmerged_collisions_73248_73250":
            f4cls.get("unmerged_profile_collisions") == [[73248, 73250]],
        "isomorphisms_11": len(isos) == 11,
        "reported_checks_all_true": all(rchk.values()) if rchk else False,
        "reported_checks": rchk,
    }
    claims["recomputed_equivalents"] = {
        "all_found_isomorphisms_verified_all_85_points":
            all(r["all_85_points_ok"] for r in iso_rows),
        "all_36_orbits_covered": len(components) == 25
        and sum(len(c) for c in components) == 36,
        "f2_subclass_within_same_square_class": all(
            len({geo_rows[m]["square_class_f4"] for m in c}) == 1
            for c in components),
        "profile_constant_inside_each_f4_class": within_ok,
        "25_f4_classes_vs_24_profiles": len(components) == 25 and len(prof_list) == 24,
        "unique_unmerged_profile_collision_is_73248_73250":
            split_profile_groups == [[73248, 73250]],
        "frame_search_73248_73250_exhaustive":
            sj.get("found") is False and sj.get("timeout") is False
            and sj.get("n_q_tuples") == 303600
            and (cpp.get("skipped") or
                 (cpp.get("modes", {}).get("mode_a", {}).get("n_found") == 0
                  and cpp.get("modes", {}).get("mode_b", {}).get("n_found") == 0)),
    }
    check("reported.checks_all_true_and_match_recomputed_equivalents",
          claims["reported_checks_all_true"]
          and all(claims["recomputed_equivalents"].values()),
          claims["recomputed_equivalents"])

    # ---- assemble output ----------------------------------------------------
    named_reps = [66880, 66881, 73248, 73250, 66912]
    named = {}
    for rep in named_reps:
        g = recomputed[rep]
        r = geo_rows[rep]
        cl = orbit_info[rep]["class"]
        info = fs_by_label[cl]
        named[str(rep)] = {
            "rep": rep,
            "class_f2": cl,
            "aut_f2": orbit_info[rep]["aut_order"],
            "square_class_f4": power2[cl],
            "t_prefix": info["t_prefix"],
            "t2": info["t_prefix"][1],
            "cycle_type_27": info["cycle_type_27"],
            "expected_points_17_plus_4_t2": expected_pts[rep],
            "recomputed_n_points_f4": g["n_points_f4"],
            "reported_n_points_f4": r["n_points_f4"],
            "points_agree": g["n_points_f4"] == r["n_points_f4"],
            "expected_lines_1cycles_plus_2_twocycles": expected_lines[rep],
            "recomputed_n_lines_f4": g["n_lines_f4"],
            "reported_n_lines_f4": r["n_lines_f4"],
            "lines_agree": g["n_lines_f4"] == r["n_lines_f4"],
            "recomputed_n_eckardt_f4": g["n_eckardt_f4"],
            "reported_n_eckardt_f4": r["n_eckardt_f4"],
            "eckardt_agree": g["n_eckardt_f4"] == r["n_eckardt_f4"],
            "recomputed_tangent_profile_f4": g["tangent_profile_f4"],
            "reported_tangent_profile_f4": r["tangent_profile_f4"],
            "tangent_profile_agree": g["tangent_profile_f4"]
            == [[int(x) for x in row] for row in r["tangent_profile_f4"]],
            "recomputed_line_incidence_profile_f4":
                g["line_incidence_profile_f4"],
            "reported_line_incidence_profile_f4": r["line_incidence_profile_f4"],
            "line_incidence_profile_agree":
                g["line_incidence_profile_f4"] == r["line_incidence_profile_f4"],
        }

    all_rows_recomputed = []
    for rep in reps:
        g = recomputed[rep]
        all_rows_recomputed.append({
            "rep": rep,
            "class_f2": orbit_info[rep]["class"],
            "square_class_f4": power2[orbit_info[rep]["class"]],
            "n_points_f4": g["n_points_f4"],
            "n_lines_f4": g["n_lines_f4"],
            "n_eckardt_f4": g["n_eckardt_f4"],
            "tangent_profile_f4": g["tangent_profile_f4"],
            "line_incidence_profile_f4": g["line_incidence_profile_f4"],
        })

    failures = [c for c in checks if not c["ok"]]
    out = {
        "title": "Independent verification of the F2 -> F4 base-change merge "
                 "(round 4): 11 isomorphisms, 25 classes, frame-search audit, "
                 "geometry, C1 mass argument",
        "script": "verify_f4_merge.py",
        "generated_from": input_hashes,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "seconds": None,
            "geometry_recompute_seconds": geom_seconds,
        },
        "summary": {
            "all_checks_passed": not failures,
            "n_checks": len(checks),
            "n_failed": len(failures),
            "failed_checks": [c["name"] for c in failures],
            "verdict": (
                "All independently recomputed checks agree with the round-4 "
                "claims; no discrepancy found." if not failures else
                "Some checks failed; see failed_checks."),
        },
        "f4_field": {
            "definition": "F2[w]/(w^2+w+1); elements 0,1,2,3 = 0,1,w,w+1; "
                          "addition is XOR",
            "mul_table": MUL4,
            "inv": INV4,
            "axioms_checked": field_axioms(),
        },
        "pg34": {
            "n_points": 85,
            "n_lines": 357,
            "points_per_line": 5,
            "lines_through_each_point": 21,
            "unique_line_through_each_pair_of_points":
                plc["each_pair_on_exactly_one_line"],
            "incidence_total": plc["incidence_total"],
            "construction": "all 255 nonzero vectors normalised so the first "
                            "nonzero coordinate is 1; lines are all spans of "
                            "pairs of points",
        },
        "isomorphisms": {
            "n_reported": len(isos),
            "n_verified_unconditionally":
                sum(1 for r in iso_rows if r.get("verified_unconditionally")),
            "all_invertible": all(r.get("invertible") for r in iso_rows),
            "all_polynomial_identity": all(
                r.get("polynomial_identity") for r in iso_rows),
            "all_85_points_ok": all(r.get("all_85_points_ok") for r in iso_rows),
            "all_lambda_reproduced": all(
                r.get("lambda_from_polynomial") == r["lambda_reported"]
                for r in iso_rows),
            "lambdas": sorted({r["lambda_reported"] for r in iso_rows}),
            "n_transvections": len(trans),
            "n_frame_search": len(frame),
            "rows": iso_rows,
            "reported_verified_all_85_points_flags": search_flag_checks,
            "summary_all_85_flag_reported": rep_check_flag,
        },
        "partition": {
            "n_f2_orbits": 36,
            "n_isomorphism_edges": len(isos),
            "edges_forest": len(cycle_edges) == 0,
            "cycle_edges": cycle_edges,
            "n_recomputed_f4_classes": len(components),
            "component_size_histogram": {str(k): v for k, v in
                                         sorted(size_hist.items())},
            "n_merged_groups": len(merged),
            "n_singletons": len(singletons),
            "singletons": sorted(singletons),
            "merged_groups": [
                {"members": c,
                 "classes_f2": [orbit_info[m]["class"] for m in c],
                 "aut_f2": [orbit_info[m]["aut_order"] for m in c]} for c in merged],
            "reported_f4_classes_match": components == reported_components,
            "reported_merged_groups_match": sorted(merged) == sorted(reported_merged),
            "n_f4_tangent_profiles": len(prof_list),
            "profile_group_size_histogram": {str(k): v for k, v in
                                             sorted(prof_size_hist.items())},
            "n_collision_groups": len(collision_groups),
            "collision_groups": collision_groups,
            "collision_groups_match_reported": collision_groups == reported_coll,
            "profile_class_count_histogram": {
                str(k): v for k, v in sorted(Counter(profile_class_counts).items())},
            "profile_groups_splitting_into_multiple_f4_classes":
                split_profile_groups,
            "only_split_profile_group_is_73248_73250":
                split_profile_groups == [[73248, 73250]],
            "every_f4_class_lies_in_one_profile_group": within_ok,
            "reported_unmerged_profile_collisions":
                f4cls.get("unmerged_profile_collisions"),
            "square_class_partition": {
                "n_square_classes": len(sq_groups),
                "sizes": sq_sizes,
                "groups": {k: sorted(v) for k, v in sq_groups.items()},
                "matches_reported": {k: sorted(v) for k, v in sq_groups.items()}
                == reported_sq,
            },
        },
        "geometry": {
            "method": "enumerated all 85 points of PG(3,4) and all 357 lines "
                      "from scratch; xpts = zeros of the form; xlines = lines "
                      "all of whose 5 points vanish; tangent plane at p = "
                      "kernel of the formal gradient (non-zero on all F4-points); "
                      "profile = multiset over xpts of (#xlines in T_p, #xpts in T_p)",
            "n_reps_recomputed": len(reps),
            "mismatches_vs_reported": mism,
            "all_36_match_reported": all(not v for v in mism.values()),
            "points_eq_17_plus_4_t2_all_36": all(pts_ok),
            "lines_eq_1cycles_plus_2_twocycles_all_36": all(lines_ok),
            "eckardt_equals_(3,13)_count_all_36": all(eck_ok),
            "tangent_plane_sizes": all(
                set(g["_tangent_plane_sizes"]) == {21}
                for g in recomputed.values()),
            "named_reps": named,
            "all_36_recomputed": all_rows_recomputed,
        },
        "exhaustiveness_audit": {
            "pair": [S0, T0],
            "reported_search_json": sj,
            "n_q_tuples_expected": n_25P4,
            "reconstructed_original_basis_P": {"indices": Pb, "points": P,
                                               "det": detP},
            "reconstructed_independent_variant_basis_P2": {
                "indices": Pb2, "points": [PTS[i] for i in Pb2] if Pb2 else None},
            "first_3_filter_points": [PTS[i] for i in rest_idx[:3]],
            "counts": {
                "n_4_subsets_of_XT": n_sub,
                "n_independent_4_subsets_of_XT": n_ind_sub,
                "n_ordered_4_tuples_of_XT": n_25P4,
                "n_independent_ordered_4_tuples_of_XT": n_ind_tuples,
                "n_diagonal_scalings_per_tuple": 81,
                "n_independent_tuple_scaling_pairs": n_ind_tuples * 81,
                "n_candidates_reported": sj.get("n_candidates"),
            },
            "evaluation_ranks": {
                "all_85_points": rank_all85,
                "XS_25_points": rank_xS,
                "XT_25_points": rank_xT,
                "interpretation": "rank 20 on 85 points => evaluation of cubics "
                                  "is injective; rank 19 on the 25 F4-points of "
                                  "either surface => the cubics vanishing there "
                                  "are exactly the multiples of the surface form.",
            },
            "code_audit": code_audit,
            "known_isomorphisms_in_enumeration_form": known_enum_rows,
            "spot_check": spot,
            "embedded_cpp_rerun": cpp,
            "cpp_rerun_checks": cpp_checks,
            "holes_found": [],
            "conclusion": (
                "No hole found in the frame-search exhaustiveness argument. "
                "The JSON's found=false/timeout=false/n_q_tuples=303600 is "
                "consistent with a complete run over all 25P4 ordered tuples; "
                "the embedded independent C++17 rerun (different arithmetic, "
                "different basis/filter in mode_b) finds no isomorphism either."),
        },
        "mass_argument": mass_section,
        "reported_claims_cross_check": claims,
        "checks": checks,
        "concerns": [
            "No hole found in the exhaustiveness of the frame search: the "
            "basis-image + 81 diagonal scalings parameterises every PGL4(F4) map "
            "of the form T(Mx)=lambda S(x); the 3-point filter is necessary; "
            "nQ=303600 is the full 25P4 permutation count.",
            "n_q_tuples counts dependent tuples too; only 228672 of 303600 are "
            "independent and receive the 81 scalings. n_candidates=1023840 is "
            "reproduced exactly by the independent C++ mode_a.",
            "Global scalar redundancy: the 81 diagonal scalings are 3 copies of "
            "27 (c -> t c gives c^3=1 and T(tMx)=T(Mx)); harmless, not a gap.",
            "The tangent-profile partition of the 36 base changes is computed "
            "here from scratch for all 36 reps; it is a complete invariant only "
            "modulo the one collision pair, whose non-isomorphism is established "
            "by the exhaustive negative search (confirmed independently).",
            "Prior-round inputs taken as given (but sanity-checked here): the "
            "classification of the 36 smooth F2-orbits, the power map C->C^2 "
            "(used for square classes; C16,C17 have order 2 so C^2=C1), and the "
            "field-spectrum table P_C(4)/cycle types. The mass normalization "
            "51840 was validated at q=2 directly against the 36 orbit "
            "automorphism orders.",
            "Aut_F4(Fermat)=25920 was re-derived here by counting U4(2) and "
            "proving the projective stabilizer is U4(2) (Hermitian rigidity); "
            "no literature value was needed.",
        ],
        "total_seconds": None,
    }
    out["environment"]["seconds"] = round(time.time() - t_start, 2)
    out["total_seconds"] = out["environment"]["seconds"]

    out_path = os.path.join(OUT, "verify_f4_merge.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=False)
        fh.write("\n")

    print("checks:", len(checks), "failed:", len(failures))
    for c in failures:
        print("FAILED:", c["name"], c.get("detail"))
    print("isomorphisms verified:",
          sum(1 for r in iso_rows if r.get("verified_unconditionally")), "/", n_iso)
    print("partition: classes", len(components), "merged", len(merged),
          "singletons", len(singletons), "profiles", len(prof_list),
          "split", split_profile_groups)
    print("C1 mass", frac_str(mass_c1), "Aut_F4(Fermat)", aut_f4_fermat,
          "U4(2)", u4_count)
    if not cpp.get("skipped"):
        print("cpp rerun mode_a:", cpp.get("modes", {}).get("mode_a"))
        print("cpp rerun mode_b:", cpp.get("modes", {}).get("mode_b"))
        print("cpp positive control:", {
            k: v for k, v in cpp.get("positive_control", {}).items()
            if k in ("n_found", "n_candidates", "found_lambda")})
    else:
        print("cpp rerun skipped:", cpp.get("reason"))
    print("wrote", out_path, "in", out["total_seconds"], "s")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
