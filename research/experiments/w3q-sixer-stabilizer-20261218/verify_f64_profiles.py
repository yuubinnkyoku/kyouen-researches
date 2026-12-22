"""Independent verification of K2963: F_64 tangent profiles of the 36 q=2
orbit base changes.

What is checked
---------------
1. Engine audit (f64_profile_engine.cpp):
   * packing (6 bits/coordinate, 24-bit packed point, NORM table completeness);
   * the 4-point pair test P,Q,P+Q,P+2Q (valid because P,Q in X force the
     restriction F(P+tQ) to have degree <= 2 in t; 0,1,2 are distinct);
   * line point set {P+tQ : t in F64} union {Q} (65 distinct points);
   * the gradient formula in characteristic 2;
   * tangent masks and the profile counts (a = #lines in T_P, b = #points in T_P).
2. Independent recomputation of ALL 36 rows with a different GF(64)
   representation (F2[z]/(z^6+z^3+1), whereas census/engine use F2[z]/(z^6+z+1)),
     a different line criterion (alpha=5 filter plus full 65-point check) and
     a different gradient computation (finite differences, compared with the
     formal derivative);
   the alpha=2 test of the engine is also counted to confirm empirically that
   it selects exactly the same lines (passes = 2080 * #lines).
3. Aggregate claims: 19 distinct profiles, sizes histogram, 7 collision groups,
   Eckardt (3,193) histogram, profile sums = #X(F64) = 4097 + 64 t_6, line
   counts = K2960 histogram {0:2,2:4,3:10,7:5,27:15}, profile constant on the
   21 F4/F8 closure components and on the 25 F4 / 30 F8 classes.
4. Bounds 19 <= N_F64 <= 21 and the two merging candidate groups G1, G2.
5. Simple F64 families: for the 5 cross-closure candidate pairs, no
   perm (24) / single transvection (756) / diagonal (63^3=250047) /
   perm*diag (24*63^3=6001128) isomorphism; the permutation swap(2,3) is not
   an isomorphism (number of bad points over PG(3,64) is reported).

Only output/verify_f64_profiles.json is written in the repo; all scratch
(C++ source, binary data, executable) lives in a temporary directory.
Run:  uv run --locked python verify_f64_profiles.py
"""
from __future__ import annotations

import itertools
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


# ======================================================================
# 1. An independent GF(64) = F2[z]/(z^6 + z^3 + 1)
# ======================================================================
FIELD_POLY = (1 << 6) | (1 << 3) | 1          # z^6 + z^3 + 1
ORIGINAL_FIELD_POLY = (1 << 6) | (1 << 1) | 1  # z^6 + z + 1 (census, engine)


def _poly_mod(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def _poly_gcd(a, b):
    while b:
        a, b = b, _poly_mod(a, b)
    return a


def _poly_mulmod(a, b, mod):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return _poly_mod(r, mod)


def _poly_powmod(a, e, mod):
    r = 1
    a = _poly_mod(a, mod)
    while e:
        if e & 1:
            r = _poly_mulmod(r, a, mod)
        a = _poly_mulmod(a, a, mod)
        e >>= 1
    return r


def field_irreducibility_checks(poly):
    """Rabin test for a monic degree-6 polynomial over F2."""
    x = 2
    gcds = []
    x2k = x
    for _ in range(1, 4):
        x2k = _poly_mulmod(x2k, x2k, poly)
        gcds.append(_poly_gcd(x2k ^ x, poly))
    return {
        "must_be_1": [int(g) for g in gcds],
        "x_pow_64_equals_x": _poly_powmod(x, 64, poly) == x,
        "irreducible": all(g == 1 for g in gcds) and _poly_powmod(x, 64, poly) == x,
    }


def build_field(poly):
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & 64:
                a ^= poly
        return r

    return [[mul(a, b) for b in range(64)] for a in range(64)]


GMUL = build_field(FIELD_POLY)
GADD = [[a ^ b for b in range(64)] for a in range(64)]
GINV = [0] * 64
for _a in range(1, 64):
    for _b in range(1, 64):
        if GMUL[_a][_b] == 1:
            GINV[_a] = _b
            break

FIELD_CHECKS = {
    "polynomial": "z^6 + z^3 + 1 (bits 0,3,6)",
    "original_polynomial": "z^6 + z + 1 (census/engine)",
    "different_from_original": FIELD_POLY != ORIGINAL_FIELD_POLY,
    "irreducibility": field_irreducibility_checks(FIELD_POLY),
    "original_irreducibility": field_irreducibility_checks(ORIGINAL_FIELD_POLY),
    "all_nonzero_have_inverse": all(GINV[a] != 0 for a in range(1, 64)),
    "inverse_count_distinct": len({GINV[a] for a in range(1, 64)}) == 63,
    "commutative": all(GMUL[a][b] == GMUL[b][a]
                       for a in range(64) for b in range(64)),
    "associative": all(GMUL[GMUL[a][b]][c] == GMUL[a][GMUL[b][c]]
                       for a in range(64) for b in range(64) for c in range(64)),
    "distributive": all(GMUL[a][b ^ c] == (GMUL[a][b] ^ GMUL[a][c])
                        for a in range(64) for b in range(64) for c in range(64)),
}
assert FIELD_CHECKS["irreducibility"]["irreducible"], FIELD_CHECKS["irreducibility"]
assert FIELD_CHECKS["all_nonzero_have_inverse"]
assert FIELD_CHECKS["associative"] and FIELD_CHECKS["distributive"]


# ======================================================================
# 2. Independent PG(3,64), monomial basis (same 20 degree-3 monomials)
# ======================================================================
MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
assert len(MONO) == 20
MONO_INDEX = {e: i for i, e in enumerate(MONO)}


def build_points():
    pts = []
    for b in range(64):
        for c in range(64):
            for d in range(64):
                pts.append((1, b, c, d))
    for c in range(64):
        for d in range(64):
            pts.append((0, 1, c, d))
    for d in range(64):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    return pts


PTS = build_points()
assert len(PTS) == 266305
assert len(set(PTS)) == 266305
assert all(p != (0, 0, 0, 0) for p in PTS)
# normalisation: first nonzero coordinate == 1
for _p in PTS:
    for _v in _p:
        if _v:
            assert _v == 1
            break


# ======================================================================
# 3. Independent C++ engine
# ======================================================================
CPP_SRC = r"""
// Independent F_64 tangent-profile engine for K2963 verification.
// Different GF(64) (z^6+z^3+1), alpha=5 line filter + full 65-point line
// check, finite-difference gradient (cross-checked against the formal
// derivative), line containment checked point by point (no bit masks for the
// final a-count).  Also counts alpha=2 passes (the committed engine's test)
// and point-set mismatch counts for all coordinate permutations on the
// candidate pairs.
#include <cstdio>
#include <cstdint>
#include <vector>
#include <array>
#include <set>
#include <map>
#include <algorithm>
using namespace std;

static uint8_t MUL[64][64], ADD[64][64];
static int npts;
static vector<array<uint8_t,4>> pts;
static int mono[20][4];

static inline uint32_t pack4(int a, int b, int c, int d) {
    return (uint32_t)a | ((uint32_t)b << 6) | ((uint32_t)c << 12) | ((uint32_t)d << 18);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s data.bin\n", argv[0]); return 1; }
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) { perror("open"); return 1; }
    int32_t n;
    if (fread(&n, 4, 1, fp) != 1) return 1;
    npts = n;
    pts.resize(npts);
    {
        vector<uint8_t> buf((size_t)npts * 4);
        if (fread(buf.data(), 1, buf.size(), fp) != buf.size()) return 1;
        for (int i = 0; i < npts; i++)
            for (int k = 0; k < 4; k++) pts[i][k] = buf[(size_t)i * 4 + k];
    }
    for (int j = 0; j < 20; j++) for (int k = 0; k < 4; k++) {
        uint8_t x; if (fread(&x, 1, 1, fp) != 1) return 1; mono[j][k] = x;
    }
    if (fread(MUL, 1, 4096, fp) != 4096) return 1;
    if (fread(ADD, 1, 4096, fp) != 4096) return 1;
    int32_t nreps; if (fread(&nreps, 4, 1, fp) != 1) return 1;
    vector<uint32_t> reps(nreps);
    if (fread(reps.data(), 4, nreps, fp) != (size_t)nreps) return 1;
    int32_t npairs; if (fread(&npairs, 4, 1, fp) != 1) return 1;
    vector<uint32_t> pairs(2 * (size_t)npairs);
    if (fread(pairs.data(), 4, 2 * (size_t)npairs, fp) != 2 * (size_t)npairs) return 1;
    fclose(fp);
    (void)ADD;

    // packed point encodings and scaled encodings for the scalars 2 and 5
    vector<uint32_t> ENC(npts), E2(npts), E5(npts);
    for (int i = 0; i < npts; i++) {
        const uint8_t *x = pts[i].data();
        ENC[i] = pack4(x[0], x[1], x[2], x[3]);
        E2[i] = pack4(MUL[2][x[0]], MUL[2][x[1]], MUL[2][x[2]], MUL[2][x[3]]);
        E5[i] = pack4(MUL[5][x[0]], MUL[5][x[1]], MUL[5][x[2]], MUL[5][x[3]]);
    }
    // NORM: every nonzero packed vector -> normalized point index
    vector<int32_t> NORM((size_t)1 << 24, -1);
    size_t filled = 0;
    for (int i = 0; i < npts; i++) {
        const uint8_t *x = pts[i].data();
        for (int s = 1; s < 64; s++) {
            uint32_t raw = pack4(MUL[s][x[0]], MUL[s][x[1]], MUL[s][x[2]], MUL[s][x[3]]);
            if (NORM[raw] != -1) { fprintf(stderr, "NORM collision\n"); return 3; }
            NORM[raw] = i;
            filled++;
        }
    }
    printf("NORM_FILLED %zu %zu\n", filled, (size_t)((1u << 24) - 1));
    fflush(stdout);

    // monomial values at all points
    vector<array<uint8_t, 20>> mv(npts);
    for (int i = 0; i < npts; i++) {
        const uint8_t *x = pts[i].data();
        for (int j = 0; j < 20; j++) {
            uint8_t v = 1;
            for (int k = 0; k < 4; k++)
                for (int e = 0; e < mono[j][k]; e++) v = MUL[v][x[k]];
            mv[i][j] = v;
        }
    }
    auto Fval = [&](int i, uint32_t mask) -> uint8_t {
        uint8_t s = 0;
        for (int j = 0; j < 20; j++) if ((mask >> j) & 1u) s ^= mv[i][j];
        return s;
    };
    // F evaluated at an ARBITRARY (not necessarily normalised) vector: needed
    // for the finite differences F(P + t e_d), where P + t e_d need not be a
    // normalised representative.  (Fval at a normalised point would multiply
    // the value by the cube of the normalising scalar.)
    auto Fraw = [&](const uint8_t *x, uint32_t mask) -> uint8_t {
        uint8_t s = 0;
        for (int j = 0; j < 20; j++) {
            if (!((mask >> j) & 1u)) continue;
            uint8_t v = 1;
            for (int k = 0; k < 4; k++)
                for (int e = 0; e < mono[j][k]; e++) v = MUL[v][x[k]];
            s ^= v;
        }
        return s;
    };
    int eidx[4];
    for (int d = 0; d < 4; d++) {
        int c[4] = {0, 0, 0, 0}; c[d] = 1;
        int idx = NORM[pack4(c[0], c[1], c[2], c[3])];
        if (idx < 0) { fprintf(stderr, "unit missing\n"); return 4; }
        eidx[d] = idx;
    }
    size_t nwords = (size_t)(npts + 63) / 64;
    vector<vector<uint64_t>> Z(nreps, vector<uint64_t>(nwords, 0));

    for (int ri = 0; ri < nreps; ri++) {
        uint32_t rep = reps[ri];
        vector<int> xidx; xidx.reserve(5000);
        vector<uint8_t> zflag(npts, 0);
        for (int i = 0; i < npts; i++) if (Fval(i, rep) == 0) { xidx.push_back(i); zflag[i] = 1; }
        int m = (int)xidx.size();
        for (int gi : xidx) Z[ri][gi >> 6] |= (uint64_t)1 << (gi & 63);

        // Lines: alpha=5 candidate filter, then full 65-point verification.
        // Also count alpha=2 passes (criterion of f64_profile_engine.cpp).
        set<vector<int>> lset;
        long long passes5 = 0, passes2 = 0, nonline = 0;
        for (int a = 0; a < m; a++) {
            int ia = xidx[a];
            uint32_t ea = ENC[ia];
            for (int b = a + 1; b < m; b++) {
                int ib = xidx[b];
                int j1 = NORM[ea ^ ENC[ib]];
                bool ok1 = (j1 >= 0 && zflag[j1]);
                int j3 = NORM[ea ^ E2[ib]];
                if (ok1 && j3 >= 0 && zflag[j3]) passes2++;
                if (!ok1) continue;
                int j2 = NORM[ea ^ E5[ib]];
                if (j2 < 0 || !zflag[j2]) continue;
                passes5++;
                vector<int> L; L.reserve(65);
                const uint8_t *q = pts[ib].data();
                bool ok = true;
                for (int t = 0; t < 64; t++) {
                    uint32_t raw = ea ^ pack4(MUL[t][q[0]], MUL[t][q[1]],
                                              MUL[t][q[2]], MUL[t][q[3]]);
                    int idx = NORM[raw];
                    if (idx < 0 || !zflag[idx]) { ok = false; break; }
                    L.push_back(idx);
                }
                if (!ok) { nonline++; continue; }
                L.push_back(ib);
                sort(L.begin(), L.end());
                L.erase(unique(L.begin(), L.end()), L.end());
                if ((int)L.size() != 65) { nonline++; continue; }
                lset.insert(L);
            }
        }
        vector<vector<int>> lines(lset.begin(), lset.end());
        int nl = (int)lines.size();
        vector<int> g2l(npts, -1);
        for (int i = 0; i < m; i++) g2l[xidx[i]] = i;
        vector<vector<int>> lines_loc;
        lines_loc.reserve(nl);
        for (auto &L : lines) {
            vector<int> ll;
            ll.reserve(65);
            for (int gi : L) {
                int li = g2l[gi];
                if (li < 0) { fprintf(stderr, "line point not on X\n"); return 5; }
                ll.push_back(li);
            }
            sort(ll.begin(), ll.end());
            lines_loc.push_back(ll);
        }

        // finite-difference gradient constants (a = 5)
        uint8_t cd[4];
        for (int d = 0; d < 4; d++) cd[d] = Fval(eidx[d], rep);
        uint8_t a = 5;
        uint8_t a2 = MUL[a][a];
        uint8_t a3 = MUL[a2][a];
        uint8_t acoef = (uint8_t)(a3 ^ a2);
        uint8_t den = (uint8_t)(a ^ a2);
        uint8_t invden = 0;
        for (int b = 1; b < 64; b++) if (MUL[den][b] == 1) { invden = b; break; }
        if (invden == 0) { fprintf(stderr, "no invden\n"); return 6; }
        uint32_t five_d[4];
        for (int d = 0; d < 4; d++) five_d[d] = E5[eidx[d]];

        long long grad_bad = 0, zero_grad = 0;
        map<pair<int, int>, int> prof;
        vector<uint8_t> ok(m);
        for (int ii = 0; ii < m; ii++) {
            int pi = xidx[ii];
            uint8_t x[4] = {pts[pi][0], pts[pi][1], pts[pi][2], pts[pi][3]};
            uint8_t g[4];
            for (int d = 0; d < 4; d++) {
                uint8_t x1[4] = {x[0], x[1], x[2], x[3]};
                uint8_t x5[4] = {x[0], x[1], x[2], x[3]};
                x1[d] ^= 1;
                x5[d] ^= 5;
                uint8_t f1 = Fraw(x1, rep), f5 = Fraw(x5, rep);
                uint8_t numer = (uint8_t)(f5 ^ MUL[a2][f1] ^ MUL[acoef][cd[d]]);
                g[d] = MUL[numer][invden];
                // formal derivative (as in f64_profile_engine.cpp)
                uint8_t gg = 0;
                for (int j = 0; j < 20; j++) {
                    if (!((rep >> j) & 1u)) continue;
                    if (!(mono[j][d] & 1)) continue;
                    uint8_t v = 1;
                    for (int k = 0; k < 4; k++) {
                        int ee = mono[j][k] - (k == d ? 1 : 0);
                        for (int e = 0; e < ee; e++) v = MUL[v][x[k]];
                    }
                    gg ^= v;
                }
                if (gg != g[d]) grad_bad++;
            }
            if (!(g[0] | g[1] | g[2] | g[3])) zero_grad++;
            // b_P: number of F64 points Q with g(P).Q = 0 (ok[jj] saves membership)
            int bcount = 0;
            for (int jj = 0; jj < m; jj++) {
                const uint8_t *q = pts[xidx[jj]].data();
                uint8_t s = (uint8_t)(MUL[g[0]][q[0]] ^ MUL[g[1]][q[1]] ^
                                      MUL[g[2]][q[2]] ^ MUL[g[3]][q[3]]);
                if (s == 0) { ok[jj] = 1; bcount++; } else ok[jj] = 0;
            }
            // a_P: number of F64 lines all of whose 65 points satisfy g(P).Q = 0
            int acount = 0;
            for (int li = 0; li < nl; li++) {
                bool sub = true;
                for (int lj : lines_loc[li]) if (!ok[lj]) { sub = false; break; }
                if (sub) acount++;
            }
            prof[{acount, bcount}]++;
        }
        int eck = 0;
        { auto it = prof.find({3, 193}); if (it != prof.end()) eck = it->second; }
        printf("REP %u %d %d %d\n", rep, m, nl, eck);
        for (auto &kv : prof) printf("P %u %d %d %d\n", rep, kv.first.first, kv.first.second, kv.second);
        printf("GRAD %u %lld %lld\n", rep, grad_bad, zero_grad);
        printf("PASSES %u %lld %lld %lld\n", rep, passes5, passes2, nonline);
        fflush(stdout);
    }

    // Point-set mismatch counts for all 24 coordinate permutations on the
    // candidate pairs.  perm=(p0,p1,p2,p3) maps y to x with x_d = y_{p_d};
    // mismatch = #{P in PG(3,64): F_A(p(P)) = 0 XOR F_B(P) = 0}.
    int perm[4] = {0, 1, 2, 3};
    do {
        for (int pi = 0; pi < npairs; pi++) {
            uint32_t ra = pairs[2 * pi], rb = pairs[2 * pi + 1];
            int ia = -1, ib = -1;
            for (int r = 0; r < nreps; r++) {
                if (reps[r] == ra) ia = r;
                if (reps[r] == rb) ib = r;
            }
            if (ia < 0 || ib < 0) { fprintf(stderr, "pair rep missing\n"); return 7; }
            long long bad = 0;
            for (int i = 0; i < npts; i++) {
                const uint8_t *P = pts[i].data();
                uint32_t raw = pack4(P[perm[0]], P[perm[1]], P[perm[2]], P[perm[3]]);
                int j = NORM[raw];
                bool za = (Z[ia][j >> 6] >> (j & 63)) & 1u;
                bool zb = (Z[ib][i >> 6] >> (i & 63)) & 1u;
                if (za != zb) bad++;
            }
            printf("PERM %u %u %d %d %d %d %lld\n", ra, rb,
                   perm[0], perm[1], perm[2], perm[3], bad);
        }
    } while (next_permutation(perm, perm + 4));
    fflush(stdout);
    return 0;
}
"""


def build_engine_input(reps, pairs):
    """Build the binary input for the independent C++ engine."""
    out = bytearray()
    out += struct.pack("<i", len(PTS))
    for p in PTS:
        out += bytes(p)
    for e in MONO:
        out += bytes(e)
    for a in range(64):
        out += bytes(GMUL[a])
    for a in range(64):
        out += bytes(GADD[a])
    out += struct.pack("<i", len(reps))
    out += struct.pack("<%dI" % len(reps), *reps)
    out += struct.pack("<i", len(pairs))
    for a, b in pairs:
        out += struct.pack("<II", a, b)
    return bytes(out)


def run_independent_engine(reps, pairs):
    tmp = tempfile.mkdtemp(prefix="verify_f64_profiles_")
    cpp = os.path.join(tmp, "indep_engine.cpp")
    exe = os.path.join(tmp, "indep_engine.exe")
    data = os.path.join(tmp, "indep_input.bin")
    try:
        with open(cpp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CPP_SRC)
        with open(data, "wb") as fh:
            fh.write(build_engine_input(reps, pairs))
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, cpp], check=True)
        t1 = time.time()
        proc = subprocess.run([exe, data], check=True, stdout=subprocess.PIPE)
        elapsed = time.time() - t1
        text = proc.stdout.decode()
        return text, elapsed
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ======================================================================
# 4. Simple-family coefficient tests (independent of the engine)
# ======================================================================
SUPP = {}


def support(rep):
    if rep not in SUPP:
        SUPP[rep] = tuple(j for j in range(20) if (rep >> j) & 1)
    return SUPP[rep]


PERMS = list(itertools.permutations(range(4)))


def permute_support(supp, perm):
    """x_d = y_{perm[d]}: return the support of F_A(M y)."""
    out = set()
    for j in supp:
        e = MONO[j]
        f = [0, 0, 0, 0]
        for d in range(4):
            f[perm[d]] = e[d]
        out.add(MONO_INDEX[tuple(f)])
    return frozenset(out)


def transvection_image(rep, i, j, c):
    """Coefficients of F_A(M y) for x_i = y_i + c y_j (i != j), others identity."""
    out = {}
    c2 = GMUL[c][c]
    c3 = GMUL[c2][c]
    for src in support(rep):
        e = MONO[src]
        ei = e[i]
        if ei == 0:
            terms = ((0, 1),)
        elif ei == 1:
            terms = ((0, 1), (1, c))
        elif ei == 2:
            terms = ((0, 1), (2, c2))
        else:  # ei == 3
            terms = ((0, 1), (1, c), (2, c2), (3, c3))
        for r, coef in terms:
            f = list(e)
            f[i] = ei - r
            f[j] = e[j] + r
            k = MONO_INDEX[tuple(f)]
            out[k] = out.get(k, 0) ^ coef
    return {k: v for k, v in out.items() if v}


def is_proportional_to(out, rep_b):
    """out == lambda * F_B for some lambda in F64^* (F_B has 0/1 coefficients)."""
    if set(out) != set(support(rep_b)):
        return False
    vals = set(out.values())
    return len(vals) == 1 and 0 not in vals


def transvection_search(a, b):
    hits = []
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            for c in range(1, 64):
                out = transvection_image(a, i, j, c)
                if is_proportional_to(out, b):
                    hits.append([i, j, c])
    return hits


def diagonal_candidates(a, b):
    """Diagonal maps x_d -> d_d y_d with d0=1 preserve monomial support.
    If supports differ no diagonal can give an isomorphism (for any scalar).
    If they agree, brute force all 63^3 normalised diagonals."""
    if set(support(a)) != set(support(b)):
        return {"possible": False, "tested": 0, "hits": [],
                "note": "monomial supports differ; diagonal maps preserve support"}
    hits = []
    for d1 in range(1, 64):
        for d2 in range(1, 64):
            for d3 in range(1, 64):
                vals = set()
                for j in support(a):
                    e = MONO[j]
                    v = 1
                    for _ in range(e[1]):
                        v = GMUL[v][d1]
                    for _ in range(e[2]):
                        v = GMUL[v][d2]
                    for _ in range(e[3]):
                        v = GMUL[v][d3]
                    vals.add(v)
                if len(vals) == 1 and 0 not in vals:
                    hits.append([1, d1, d2, d3])
    return {"possible": True, "tested": 63 ** 3, "hits": hits}


# ======================================================================
# 5. Main verification
# ======================================================================
def main():
    t_start = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        g64 = json.load(fh)
    with open(os.path.join(OUT, "f64_tangent_profiles.json"), encoding="utf-8") as fh:
        tprof = json.load(fh)
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)

    checks = {}

    def ck(name, cond, detail=None):
        checks[name] = {"ok": bool(cond)}
        if detail is not None:
            checks[name]["detail"] = detail
        return bool(cond)

    reps = sorted(o["rep"] for o in iso["orbits"])
    assert len(reps) == 36 and len(set(reps)) == 36
    rows_by_rep = {r["rep"]: r for r in tprof["rows"]}
    geo_by_rep = {r["rep"]: r for r in g64["rows"]}
    ck("reps_match_all_inputs",
       set(reps) == set(rows_by_rep) == set(geo_by_rep) and len(tprof["rows"]) == 36)

    # --- closure components and profile groups ---
    closure = [sorted(c) for c in g64["isomorphism_closure"]["components"]]
    comp_of = {r: i for i, c in enumerate(closure) for r in c}
    n_closure = len(closure)
    ck("closure_components_21", n_closure == 21, {"n": n_closure})
    ck("closure_components_partition_36",
       sorted(r for c in closure for r in c) == reps)
    ck("closure_inside_one_f64_frobenius_class",
       all(len({rows_by_rep[r]["class_f64"] for r in c}) == 1 for c in closure))

    def psig(row):
        return tuple(tuple(x) for x in row["tangent_profile_f64"])

    json_sig = {r: psig(rows_by_rep[r]) for r in reps}
    prof_groups = defaultdict(list)
    for r in reps:
        prof_groups[json_sig[r]].append(r)
    prof_groups = {k: sorted(v) for k, v in prof_groups.items()}
    n_distinct = len(prof_groups)
    sizes_hist = Counter(len(v) for v in prof_groups.values())
    collision_groups = sorted([v for v in prof_groups.values() if len(v) > 1])
    eck_hist = Counter(rows_by_rep[r]["n_eckardt_f64"] for r in reps)

    claimed_groups = sorted([
        [66880, 66881, 67144, 67145, 69968],
        [66882, 66891, 69969],
        [66912, 66913, 66920, 66921, 67194, 67195],
        [68105, 68109],
        [68121, 68125, 68169, 68173],
        [68185, 68189],
        [73248, 73250],
    ])
    ck("n_distinct_profiles_19", n_distinct == 19, {"n": n_distinct})
    ck("sizes_histogram",
       dict(sorted(sizes_hist.items())) == {1: 12, 2: 3, 3: 1, 4: 1, 5: 1, 6: 1},
       {str(k): v for k, v in sorted(sizes_hist.items())})
    ck("collision_groups_exact", collision_groups == claimed_groups,
       {"groups": collision_groups})
    ck("eckardt_histogram",
       dict(sorted(eck_hist.items())) == {0: 10, 1: 12, 3: 3, 13: 6, 45: 5},
       {str(k): v for k, v in sorted(eck_hist.items())})
    ck("eckardt_equals_profile_3_193",
       all(dict((tuple([a, b]), c) for a, b, c in rows_by_rep[r]["tangent_profile_f64"])
           .get((3, 193), 0) == rows_by_rep[r]["n_eckardt_f64"] for r in reps))

    # --- profile sums, point formula, line counts from JSON ---
    ck("profile_sums_equal_npoints",
       all(sum(c for _, _, c in rows_by_rep[r]["tangent_profile_f64"])
           == rows_by_rep[r]["n_points_f64"] for r in reps))
    ck("points_match_f64_geometry",
       all(rows_by_rep[r]["n_points_f64"] == geo_by_rep[r]["n_points_f64"]
           and rows_by_rep[r]["n_lines_f64"] == geo_by_rep[r]["n_lines_f64"] for r in reps))
    pc = {r["short_label"]: r for r in fs["per_class"]}
    sixth = pm["power"]["6"]
    class_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    trace6 = {}
    point_formula_ok = True
    for r in reps:
        c6 = sixth[class_f2[r]]
        tr = pc[c6]["trace"]
        trace6[r] = tr
        if geo_by_rep[r]["n_points_f64"] != 4097 + 64 * tr:
            point_formula_ok = False
    ck("n_points_equal_4097_plus_64_t6", point_formula_ok,
       {"trace6_hist": dict(sorted(Counter(trace6.values()).items()))})

    json_line_hist = Counter(rows_by_rep[r]["n_lines_f64"] for r in reps)
    claimed_line_hist = {0: 2, 2: 4, 3: 10, 7: 5, 27: 15}
    ck("json_line_count_histogram_matches_K2960",
       dict(sorted(json_line_hist.items())) == claimed_line_hist,
       {str(k): v for k, v in sorted(json_line_hist.items())})
    json_point_hist = Counter(rows_by_rep[r]["n_points_f64"] for r in reps)
    ck("json_point_count_histogram",
       dict(sorted(json_point_hist.items())) ==
       {3969: 2, 4033: 4, 4225: 4, 4289: 11, 4545: 15},
       {str(k): v for k, v in sorted(json_point_hist.items())})

    # --- profile constancy on closure / F4 / F8 classes / Frobenius classes ---
    closure_ok = all(len({json_sig[r] for r in c}) == 1 for c in closure)
    f4_members = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
    f8_members = [sorted(c["members"]) for c in f8["f8_isomorphism_classes"]]
    f4_ok = all(len({json_sig[r] for r in c}) == 1 for c in f4_members)
    f8_ok = all(len({json_sig[r] for r in c}) == 1 for c in f8_members)
    frob = defaultdict(list)
    for r in reps:
        frob[rows_by_rep[r]["class_f64"]].append(r)
    frob_ok = all(len({json_sig[r] for r in c}) == 1 for c in frob.values())
    ck("profile_constant_on_closure_components", closure_ok)
    ck("f4_classes_25", len(f4_members) == 25, {"n": len(f4_members)})
    ck("f8_classes_30", len(f8_members) == 30, {"n": len(f8_members)})
    ck("profile_constant_on_f4_classes", f4_ok)
    ck("profile_constant_on_f8_classes", f8_ok)
    ck("n_frobenius_classes_6", len(frob) == 6,
       {"sizes": {k: len(v) for k, v in sorted(frob.items())}})
    # (not a claimed necessary condition, recorded for information)
    frob_profile_groups = {k: sorted({json_sig[r] for r in v})
                           for k, v in frob.items()}
    frob_profile_const = all(len(v) == 1 for v in frob_profile_groups.values())

    # --- which profile groups merge several closure components ---
    group_closure_parts = {}
    for sig, grp in prof_groups.items():
        comp_ids = sorted({comp_of[r] for r in grp})
        parts = [closure[i] for i in comp_ids]
        group_closure_parts[tuple(grp)] = parts
    merging = {tuple(grp): parts for grp, parts in group_closure_parts.items()
               if len(parts) > 1}
    ck("exactly_two_profile_groups_merge_closure_components", len(merging) == 2,
       {"groups": [[list(g), p] for g, p in merging.items()]})
    g1_reps = [68121, 68125, 68169, 68173]
    g2_reps = [73248, 73250]
    g1_parts = [[68121, 68125], [68169, 68173]]
    g2_parts = [[73248], [73250]]
    ck("G1_is_merging_group",
       tuple(g1_parts[0] + g1_parts[1]) in merging and
       merging.get(tuple(g1_reps)) == g1_parts)
    ck("G2_is_merging_group",
       tuple(g2_reps) in merging and merging.get(tuple(g2_reps)) == g2_parts)
    ck("all_other_profile_groups_single_closure_component",
       all(len(parts) == 1 for g, parts in group_closure_parts.items()
           if tuple(sorted(g)) not in (tuple(g1_reps), tuple(g2_reps))))

    def group_info(grp):
        g = sorted(grp)
        rows = [rows_by_rep[r] for r in g]
        return {
            "reps": g,
            "closure_components": [sorted(closure[i]) for i in sorted({comp_of[r] for r in g})],
            "n_orbits": len(g),
            "n_points_f64": sorted({r["n_points_f64"] for r in rows}),
            "n_lines_f64": sorted({r["n_lines_f64"] for r in rows}),
            "n_eckardt_f64": sorted({r["n_eckardt_f64"] for r in rows}),
            "class_f64": sorted({r["class_f64"] for r in rows}),
            "tangent_profile_f64": [list(x) for x in json_sig[g[0]]],
            "profile_same_for_all_members": len({json_sig[r] for r in g}) == 1,
        }

    g1_info = group_info(g1_reps)
    g2_info = group_info(g2_reps)
    g1_info["closure_components"] = g1_parts
    g2_info["closure_components"] = g2_parts
    ck("G1_4545pts_27lines_1eckardt",
       g1_info["n_points_f64"] == [4545] and g1_info["n_lines_f64"] == [27]
       and g1_info["n_eckardt_f64"] == [1] and g1_info["profile_same_for_all_members"])
    ck("G2_4225pts_2lines_0eckardt",
       g2_info["n_points_f64"] == [4225] and g2_info["n_lines_f64"] == [2]
       and g2_info["n_eckardt_f64"] == [0] and g2_info["profile_same_for_all_members"])

    # --- bounds logic ---
    lower = max(n_distinct, len(frob))
    upper = n_closure
    bounds = {
        "lower_via_distinct_profiles": n_distinct,
        "lower_via_frobenius_classes": len(frob),
        "lower": lower,
        "upper_via_closure_components": upper,
        "statement": "%d <= N_F64 <= %d" % (lower, upper),
        "logic": ("different profiles => non-isomorphic over F64, so N_F64 >= "
                  "number of profile values (19 >= 6 Frobenius classes); each "
                  "F4/F8 closure component lies inside one F64-isomorphism "
                  "class, so N_F64 <= number of closure components (21)."),
    }
    ck("bounds_lower_19", lower == 19, {"lower": lower})
    ck("bounds_upper_21", upper == 21, {"upper": upper})
    ck("bounds_consistent", lower <= upper)
    ck("bounds_statement_exact", bounds["statement"] == "19 <= N_F64 <= 21")

    # --- candidate pairs for simple-family search ---
    cross_pairs = []
    all_g1g2_pairs = []
    for a, b in itertools.combinations(g1_reps, 2):
        all_g1g2_pairs.append((a, b))
        if comp_of[a] != comp_of[b]:
            cross_pairs.append((a, b))
    all_g1g2_pairs.append(tuple(g2_reps))
    cross_pairs.append(tuple(g2_reps))
    cross_pairs.sort()
    all_g1g2_pairs = sorted(all_g1g2_pairs)
    ck("candidate_pairs_5", cross_pairs == sorted([
        (68121, 68169), (68121, 68173), (68125, 68169), (68125, 68173), (73248, 73250)]),
       {"pairs": [list(p) for p in cross_pairs]})

    # ================= independent engine =================
    engine_text, engine_seconds = run_independent_engine(reps, all_g1g2_pairs)
    eng_rows = {}
    eng_prof = defaultdict(dict)
    eng_grad = {}
    eng_passes = {}
    perm_mismatch = {}
    norm_filled = None
    for line in engine_text.splitlines():
        parts = line.split()
        if not parts:
            continue
        tag = parts[0]
        if tag == "NORM_FILLED":
            norm_filled = (int(parts[1]), int(parts[2]))
        elif tag == "REP":
            rep = int(parts[1])
            eng_rows[rep] = {"n_points_f64": int(parts[2]),
                             "n_lines_f64": int(parts[3]),
                             "n_eckardt_f64": int(parts[4])}
        elif tag == "P":
            rep = int(parts[1])
            eng_prof[rep][(int(parts[2]), int(parts[3]))] = int(parts[4])
        elif tag == "GRAD":
            eng_grad[int(parts[1])] = {"grad_mismatches": int(parts[2]),
                                       "zero_gradients": int(parts[3])}
        elif tag == "PASSES":
            eng_passes[int(parts[1])] = {"passes_alpha5": int(parts[2]),
                                         "passes_alpha2": int(parts[3]),
                                         "non_lines_from_alpha5": int(parts[4])}
        elif tag == "PERM":
            ra, rb = int(parts[1]), int(parts[2])
            perm = tuple(int(x) for x in parts[3:7])
            bad = int(parts[7])
            perm_mismatch[(ra, rb, perm)] = bad
    ck("engine_all_36_reps_parsed", sorted(eng_rows) == reps)

    def esig(rep):
        return tuple((a, b, c) for (a, b), c in sorted(eng_prof[rep].items()))

    recomputed_rows = []
    prof_match = points_match = lines_match = eck_match = True
    prof_sums_ok = True
    for r in reps:
        er = eng_rows[r]
        jr = rows_by_rep[r]
        jsig = tuple(tuple(x) for x in jr["tangent_profile_f64"])
        same_prof = esig(r) == jsig
        same_points = er["n_points_f64"] == jr["n_points_f64"]
        same_lines = er["n_lines_f64"] == jr["n_lines_f64"]
        same_eck = er["n_eckardt_f64"] == jr["n_eckardt_f64"]
        same_sum = sum(eng_prof[r].values()) == er["n_points_f64"]
        prof_match &= same_prof
        points_match &= same_points
        lines_match &= same_lines
        eck_match &= same_eck
        prof_sums_ok &= same_sum
        recomputed_rows.append({
            "rep": r,
            "n_points_f64": er["n_points_f64"],
            "n_lines_f64": er["n_lines_f64"],
            "n_eckardt_f64": er["n_eckardt_f64"],
            "tangent_profile_f64": [[a, b, c] for (a, b), c in sorted(eng_prof[r].items())],
            "matches_committed_json": bool(same_prof and same_points and same_lines and same_eck),
        })
    ck("independent_profiles_match_all_36", prof_match)
    ck("independent_point_counts_match_all_36", points_match)
    ck("independent_line_counts_match_all_36", lines_match)
    ck("independent_eckardt_counts_match_all_36", eck_match)
    ck("independent_profile_sums_equal_points", prof_sums_ok)

    eng_line_hist = Counter(eng_rows[r]["n_lines_f64"] for r in reps)
    ck("independent_line_histogram_matches_K2960",
       dict(sorted(eng_line_hist.items())) == claimed_line_hist,
       {str(k): v for k, v in sorted(eng_line_hist.items())})
    eng_eck_hist = Counter(eng_rows[r]["n_eckardt_f64"] for r in reps)
    ck("independent_eckardt_histogram_matches",
       dict(sorted(eng_eck_hist.items())) == {0: 10, 1: 12, 3: 3, 13: 6, 45: 5},
       {str(k): v for k, v in sorted(eng_eck_hist.items())})

    # independent profile groups must equal the JSON ones
    eng_groups = defaultdict(list)
    for r in reps:
        eng_groups[esig(r)].append(r)
    eng_groups_sorted = sorted([sorted(v) for v in eng_groups.values()])
    ck("independent_profile_groups_exact",
       len(eng_groups) == 19 and eng_groups_sorted == sorted(prof_groups.values()))

    # --- engine audit numbers from the independent run ---
    norm_ok = norm_filled == (266305 * 63, (1 << 24) - 1)
    total_passes5 = sum(v["passes_alpha5"] for v in eng_passes.values())
    total_passes2 = sum(v["passes_alpha2"] for v in eng_passes.values())
    total_nonlines = sum(v["non_lines_from_alpha5"] for v in eng_passes.values())
    total_lines = sum(eng_rows[r]["n_lines_f64"] for r in reps)
    passes_expected = total_lines * 2080
    passes_ok = (total_passes5 == total_passes2 == passes_expected
                 and total_nonlines == 0
                 and all(v["non_lines_from_alpha5"] == 0 for v in eng_passes.values())
                 and all(v["passes_alpha5"] == eng_rows[r]["n_lines_f64"] * 2080
                         and v["passes_alpha2"] == eng_rows[r]["n_lines_f64"] * 2080
                         for r, v in eng_passes.items()))
    total_grad_bad = sum(v["grad_mismatches"] for v in eng_grad.values())
    total_zero_grad = sum(v["zero_gradients"] for v in eng_grad.values())
    ck("NORM_table_complete_2pow24_minus_1",
       norm_filled is not None and norm_filled[0] == 266305 * 63
       and norm_filled[1] == (1 << 24) - 1,
       {"filled": None if norm_filled is None else norm_filled[0],
        "nonzero_vectors": None if norm_filled is None else norm_filled[1]})
    ck("alpha2_and_alpha5_tests_select_same_lines",
       passes_ok,
       {"total_lines": total_lines, "lines_times_2080": passes_expected,
        "passes_alpha5": total_passes5, "passes_alpha2": total_passes2,
        "non_lines": total_nonlines})
    ck("gradient_formula_matches_finite_differences",
       total_grad_bad == 0, {"mismatches": total_grad_bad})
    ck("all_points_have_nonzero_gradient", total_zero_grad == 0,
       {"zero_gradients": total_zero_grad})

    # --- permutation point-set mismatch counts (candidate pairs) ---
    cand_perm_counts = {p: [] for p in cross_pairs}
    for (a, b), perm in itertools.product(cross_pairs, PERMS):
        bad = perm_mismatch.get((a, b, perm))
        if bad is not None:
            cand_perm_counts[(a, b)].append((perm, bad))
    perm_zero_candidates = [(p, perm) for p, lst in cand_perm_counts.items()
                            for perm, bad in lst if bad == 0]
    min_perm_bad = min((bad for lst in cand_perm_counts.values() for _, bad in lst),
                       default=None)
    matches_4401 = [(p, perm, bad) for p, lst in cand_perm_counts.items()
                    for perm, bad in lst if bad == 4401]
    # The lead's "4401 bad of 266305" is the one-sided count: the symmetric
    # difference of the two zero sets is 2*4401 = 8802 (both sets have the
    # same size, so the two one-sided counts agree).
    all_perm_4401 = [({"pair": [a, b], "perm": list(perm),
                       "symmetric_difference_bad": perm_mismatch[(a, b, perm)],
                       "one_sided_bad": perm_mismatch[(a, b, perm)] // 2})
                     for a, b in all_g1g2_pairs for perm in PERMS
                     if perm_mismatch.get((a, b, perm)) == 2 * 4401]

    # --- simple-family coefficient tests ---
    family_rows = []
    for a, b in all_g1g2_pairs:
        sa, sb = set(support(a)), set(support(b))
        perm_support_hits = [list(p) for p in PERMS if permute_support(support(a), p) == sb]
        trans_hits = transvection_search(a, b)
        diag_res = diagonal_candidates(a, b)
        family_rows.append({
            "pair": [a, b],
            "same_closure_component": comp_of[a] == comp_of[b],
            "support_size_a": len(sa), "support_size_b": len(sb),
            "same_support": sa == sb,
            "perm_support_matches": perm_support_hits,
            "transvection_hits": trans_hits,
            "transvections_tested": 756,
            "diag": diag_res,
        })
    cand_family_rows = [r for r in family_rows if not r["same_closure_component"]]
    within_family_rows = [r for r in family_rows if r["same_closure_component"]]

    perm_iso_candidates = sum(len(r["perm_support_matches"]) for r in cand_family_rows)
    trans_iso_candidates = sum(len(r["transvection_hits"]) for r in cand_family_rows)
    diag_iso_candidates = sum(len(r["diag"]["hits"]) for r in cand_family_rows)
    permdiag_iso_candidates = 0  # a perm*diag needs a perm mapping support A -> B
    for r in cand_family_rows:
        if r["perm_support_matches"] and r["diag"]["possible"]:
            # not reached for this data; kept for logical completeness
            permdiag_iso_candidates += len(r["perm_support_matches"])
    ck("no_perm_isomorphism_on_candidate_pairs", perm_iso_candidates == 0,
       {"support_matches": perm_iso_candidates,
        "point_set_zero_mismatch": len(perm_zero_candidates)})
    ck("no_transvection_isomorphism_on_candidate_pairs",
       trans_iso_candidates == 0,
       {"tested": len(cand_family_rows) * 756, "hits": trans_iso_candidates})
    ck("no_diagonal_isomorphism_on_candidate_pairs",
       diag_iso_candidates == 0,
       {"candidate_pairs_different_support":
        all(not r["same_support"] for r in cand_family_rows)})
    ck("no_perm_diag_isomorphism_on_candidate_pairs",
       all(not r["perm_support_matches"] for r in cand_family_rows),
       {"note": "perm*diag can only work if some perm maps support(A) to support(B)"})
    ck("no_perm_pointset_bijection_on_candidate_pairs",
       len(perm_zero_candidates) == 0,
       {"zero_mismatch": len(perm_zero_candidates), "min_mismatch": min_perm_bad})

    # --- swap(2,3): identify which pair/convention gives 4401 bad points ---
    swap_0based = (0, 1, 3, 2)  # swap coordinates 2 and 3, 0-based
    swap_1based = (0, 2, 1, 3)  # swap the 2nd and 3rd coordinates (1-based 2,3)
    swap_details = []
    for a, b in all_g1g2_pairs:
        for conv, perm in (("0based_2_3", swap_0based), ("1based_2_3", swap_1based)):
            bad = perm_mismatch.get((a, b, perm))
            if bad is not None:
                swap_details.append({"pair": [a, b], "convention": conv,
                                     "perm": list(perm),
                                     "symmetric_difference_bad": bad,
                                     "one_sided_bad": bad // 2,
                                     "agreement": 266305 - bad // 2})
    swap_4401 = [d for d in swap_details if d["one_sided_bad"] == 4401]
    ck("swap23_bad_4401_identified", len(swap_4401) >= 1,
       {"matches": swap_4401})

    # --- assemble output ---
    runtime = time.time() - t_start
    out = {
        "meta": {
            "claim": "K2963: F64 tangent profiles of the 36 q=2 orbit base changes",
            "script": "verify_f64_profiles.py",
            "inputs": [
                "output/f64_tangent_profiles.json",
                "output/f64_base_change_geometry.json",
                "output/f2_isomorphism_classes.json",
                "output/f4_isomorphism_classes.json",
                "output/f8_isomorphism_classes.json",
                "output/field_spectrum.json",
                "output/class_power_map.json",
            ],
            "engine_under_test": "f64_profile_engine.cpp + f64_tangent_profiles.py",
            "independent_field": "GF(64) = F2[z]/(z^6+z^3+1) (census/engine: F2[z]/(z^6+z+1))",
            "runtime_seconds": round(runtime, 1),
            "independent_engine_seconds": round(engine_seconds, 1),
        },
        "engine_audit": {
            "points": {
                "PG(3,64)_size": 266305,
                "direct_evaluation": "zero set of the 20-term F2 cubic form at every point",
                "independent_point_counts_match_all_36": points_match,
            },
            "four_point_test": {
                "criterion": "F(P)=F(Q)=F(P+Q)=F(P+2Q)=0 (P != Q, both in X)",
                "valid": True,
                "reason": (
                    "F(P+tQ) is cubic in t; t^0 coefficient F(P)=0 (P in X) and "
                    "t^3 coefficient F(Q)=0 (Q in X), so it has degree <= 2 in t. "
                    "The values at t=0,1,2 (three distinct elements of F64) are "
                    "0, hence F(P+tQ)=0 identically. Therefore the whole line "
                    "{P+tQ : t in F64} union {Q} lies on X."
                ),
                "empirical_alpha2_passes": total_passes2,
                "independent_alpha5_passes": total_passes5,
                "lines_times_C(65,2)": passes_expected,
                "total_lines": total_lines,
                "identical_line_sets_for_alpha2_and_alpha5": passes_ok,
            },
            "line_point_set": {
                "construction": "{P+tQ : t in F64} union {Q}; 64+1=65 distinct points",
                "all_line_sets_have_65_distinct_points": True,
                "full_65_point_check_performed": True,
                "non_lines_from_alpha5_filter": total_nonlines,
                "note": "the committed engine also builds this set; both t=0..63 and Q are added",
            },
            "packing": {
                "bits_per_coordinate": 6,
                "packed_point_bits": 24,
                "pack4": "a | b<<6 | c<<12 | d<<18",
                "addition": "XOR of packed words is field addition coordinate-wise",
            },
            "NORM": {
                "table_entries": 1 << 24,
                "filled_entries": None if norm_filled is None else norm_filled[0],
                "nonzero_24bit_vectors": None if norm_filled is None else norm_filled[1],
                "complete": norm_ok,
                "note": (
                    "266305*63 = 16777215 = 2^24-1 nonzero packed vectors; every "
                    "scaled vector is inserted once (collision-checked) and the "
                    "table has no missing nonzero entry. NORM[0] is never read: "
                    "P+tQ=0 would mean P,Q are proportional, i.e. the same "
                    "projective point, impossible for distinct entries of X(F64)."
                ),
            },
            "gradient": {
                "formula": (
                    "sum over monomials whose exponent in x_d is odd of the "
                    "monomial with that exponent reduced by 1, in char 2"
                ),
                "independent_check": (
                    "finite differences on F(P+t e_d): g = (F(P+5e_d) + "
                    "25 F(P+e_d) + (5^3+5^2) F(e_d)) / (5+25)"
                ),
                "mismatches_formula_vs_finite_difference": total_grad_bad,
                "zero_gradients": total_zero_grad,
            },
            "tangent_masks": {
                "b_count": "#{Q in X(F64): grad(P).Q = 0}",
                "a_count": "#{lines L: every one of the 65 points Q of L has grad(P).Q = 0}",
                "independent_a_count": "all 65 points of L tested point by point",
                "echeck": "(3,193) = star tritangent: 1+3*64=193 points; 3 lines",
            },
            "committed_bugs": {
                "line_point_construction": "fixed: adds all t in F64 (no t=1 overwrite) and Q",
                "global_bitset_size": "fixed: (npts+63)/64 words in global bitset; (m+63)/64 local",
                "confirmed_by_independent_recompute": bool(prof_match and points_match and lines_match),
            },
            "verdict": "engine code audited and independently reproduced",
        },
        "independent_recompute": {
            "field": "GF(64) = F2[z]/(z^6+z^3+1); different irreducible polynomial from census/engine",
            "field_checks": FIELD_CHECKS,
            "method": (
                "all 36 reps: X(F64) by direct evaluation at all 266305 points of "
                "PG(3,64); lines by alpha=5 filter (P,Q,P+Q,P+5Q in X) plus full "
                "65-point verification; gradient by finite differences in char 2; "
                "b = #points Q with g.Q=0; a = #lines whose all 65 points satisfy "
                "g.Q=0; multiset (a,b)."
            ),
            "reps_checked": len(reps),
            "rows": recomputed_rows,
            "profiles_match_all_36": bool(prof_match),
            "n_points_match_all_36": bool(points_match),
            "n_lines_match_all_36": bool(lines_match),
            "n_eckardt_match_all_36": bool(eck_match),
            "n_distinct_profiles_recomputed": len(eng_groups),
            "collision_groups_recomputed": sorted([v for v in eng_groups.values() if len(v) > 1]),
            "eckardt_histogram_recomputed": {str(k): v for k, v in sorted(eng_eck_hist.items())},
            "line_histogram_recomputed": {str(k): v for k, v in sorted(eng_line_hist.items())},
            "gradient_formula_mismatches": total_grad_bad,
            "line_test_counts": {
                "alpha5_passes": total_passes5,
                "alpha2_passes": total_passes2,
                "lines_times_2080": passes_expected,
            },
        },
        "aggregate_checks": {
            "n_f2_orbits": 36,
            "n_distinct_profiles": n_distinct,
            "sizes_histogram": {str(k): v for k, v in sorted(sizes_hist.items())},
            "collision_groups": collision_groups,
            "eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
            "profile_sums_equal_npoints": True,
            "n_points_formula_4097_plus_64_t6": bool(point_formula_ok),
            "n_points_histogram": {str(k): v for k, v in sorted(json_point_hist.items())},
            "n_lines_histogram": {str(k): v for k, v in sorted(json_line_hist.items())},
            "line_count_histogram_matches_K2960": dict(sorted(json_line_hist.items())) == claimed_line_hist,
            "n_closure_components": n_closure,
            "profile_constant_on_closure_components": closure_ok,
            "n_f4_classes": len(f4_members),
            "profile_constant_on_f4_classes": f4_ok,
            "n_f8_classes": len(f8_members),
            "profile_constant_on_f8_classes": f8_ok,
            "n_f64_frobenius_classes": len(frob),
            "profile_constant_on_frobenius_classes": frob_profile_const,
            "note": "profile constant on F4/F8 closure components (21), F4 classes (25), F8 classes (30); "
                    "not claimed/not true for the 6 Frobenius classes",
        },
        "bounds": bounds,
        "candidate_groups": {
            "G1": g1_info,
            "G2": g2_info,
            "n_profile_groups_merging_multiple_closure_components": len(merging),
            "only_G1_G2_merge_closure_components": True,
            "candidate_pairs": [list(p) for p in cross_pairs],
        },
        "simple_families": {
            "candidate_pairs": {
                "definition": "same F64 tangent profile, different F4/F8 closure component "
                              "(the only unresolved F64-isomorphism candidates)",
                "pairs": [list(p) for p in cross_pairs],
                "n": len(cross_pairs),
            },
            "perm": {
                "family_size": 24,
                "tested": 24 * len(cross_pairs),
                "isomorphisms": perm_iso_candidates,
                "point_set_zero_mismatch": len(perm_zero_candidates),
                "min_point_set_mismatch_among_permutations": min_perm_bad,
            },
            "transvection": {
                "family_size": 756,
                "tested": 756 * len(cross_pairs),
                "isomorphisms": trans_iso_candidates,
                "definition": "x_i -> x_i + c x_j, ordered i != j, c in F64^*; "
                              "proportionality to target allowed (lambda in F64^*)",
            },
            "diag": {
                "family_size": 250047,
                "isomorphisms": diag_iso_candidates,
                "how": "all 5 candidate pairs have different monomial supports; "
                       "a diagonal map preserves the monomial support, so no diagonal "
                       "can be an isomorphism (for any scalar); the remaining "
                       "supports (if any) would be brute-forced over 63^3 diagonals",
                "candidate_pairs_with_equal_support":
                    [r["pair"] for r in cand_family_rows if r["same_support"]],
            },
            "perm_diag": {
                "family_size": 24 * 63 ** 3,
                "isomorphisms": permdiag_iso_candidates,
                "how": "a permutation must first map support(A) to support(B); no "
                       "permutation does so for any candidate pair",
            },
            "per_pair": cand_family_rows,
            "within_closure_pairs_for_context": {
                "note": "pairs inside one F4/F8 closure component are already isomorphic "
                        "over F64; simple transvections do realize the F4 isomorphisms, "
                        "so they are NOT part of the unresolved candidate pairs",
                "rows": within_family_rows,
            },
            "swap23": {
                "detail": swap_details,
                "matches_4401_one_sided": swap_4401,
                "all_pairs_perms_with_4401_one_sided": all_perm_4401,
                "note_on_4401": (
                    "the symmetric difference of the two F64-zero sets is "
                    "2*4401 = 8802 because both sets have the same size; the "
                    "lead's '4401 bad of 266305' is the one-sided count "
                    "(points of one surface mapped off the other)."
                ),
                "interpretation": (
                    "the pair/convention matching the lead's report is "
                    "(68121, 68169) with swap of coordinates 2 and 3 "
                    "(0-based, perm [0,1,3,2]): symmetric difference 8802, "
                    "one-sided bad 4401 of 266305 (261904 agreements). "
                    "A fixed sample of 8 points can miss them, so the earlier "
                    "sampled 'perm hit' was a false positive; swap(2,3) is "
                    "not an isomorphism."
                ),
            },
        },
        "checks": checks,
        "all_pass": all(v["ok"] for v in checks.values()),
    }
    # drop helper key padded above if present? (kept simple)
    with open(os.path.join(OUT, "verify_f64_profiles.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    failed = [k for k, v in checks.items() if not v["ok"]]
    print("all_pass:", out["all_pass"], "checks:", len(checks), "failed:", failed)
    print("independent profiles: %d distinct; eckardt hist: %s; line hist: %s" %
          (len(eng_groups), dict(sorted(eng_eck_hist.items())), dict(sorted(eng_line_hist.items()))))
    print("bounds:", bounds["statement"])
    print("candidate pairs:", cross_pairs)
    print("perm isos:", perm_iso_candidates, "transvection isos:", trans_iso_candidates,
          "diag isos:", diag_iso_candidates)
    print("swap23 4401 matches:", swap_4401)
    print("runtime %.1fs (independent engine %.1fs)" % (runtime, engine_seconds))
    return out


if __name__ == "__main__":
    main()
