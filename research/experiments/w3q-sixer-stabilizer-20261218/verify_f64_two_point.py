#!/usr/bin/env python
"""Independent verification of the K2965 F64 two-point separation claim.

Round-16 claim (K2965): the F64 two-point tangent invariant separates the two
F64 profile-collision candidate groups
    G1 = {68121, 68125} U {68169, 68173}
    G2 = {73248} U {73250}
so the 21 F4/F8-isomorphism closure components (K2960) are exactly the
F64-isomorphism classes: N_F64 = 21.

This script verifies the claim without reusing f64_two_point_engine.cpp:

  * GF(64) is rebuilt from scratch with a *different* modulus,
    t^6 + t^5 + 1 (the census uses t^6 + t + 1), with field-axiom checks and
    exhaustive verification that t generates the 63 nonzero elements.
  * PG(3,64) is rebuilt in a different order (first nonzero coordinate 1),
    the 20 cubic monomials are re-derived, and F, the formal gradient and the
    tangent hyperplane T_P = {Q : sum_d dF/dx_d(P) Q_d = 0} are reimplemented.
  * A C++ helper compiled in a temp directory counts |X(F64) cap T_P cap T_Q|
    for all unordered pairs via incidence bitmasks, builds the local profiles,
    and cross-checks the global histogram with a second, algorithmically
    different accumulation: for each R in X increment all unordered pairs
    {P,Q} with R in T_P cap T_Q (transpose incidence), then compare the full
    count matrices.  Nothing except this file and the JSON report is written
    into the repo.
  * The independent histograms / local profiles are compared with
    output/f64_two_point_candidates.json, output/f64_two_point_candidates.log
    and the b-part of the K2963 tangent profiles.
  * The F4/F8 closure (K2960), the 19 F64 tangent profiles (K2963), the
    component-level "only G1 and G2 could merge" logic, and the support/sum
    sanity checks are audited from the JSON inputs.

Run: uv run --locked python verify_f64_two_point.py
Writes: output/verify_f64_two_point.json
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

CPP_SOURCE = r'''
// Independent K2965 two-point recomputation (see verify_f64_two_point.py).
// Own GF(64): GF(2)[t]/(t^6+t^5+1), modulus 0x61 (different from census).
// Own PG(3,64) enumeration (first nonzero coordinate = 1, tail-major order).
// Own monomial / derivative / gradient code.  Explicit count matrix C[i][j] =
// |X(F64) cap T_{P_i} cap T_{P_j}|; local profiles from rows; global histogram
// from C; independent transpose accumulation C2[R] over pairs in A_R.
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <string>
#include <map>
#include <algorithm>
using namespace std;

static uint8_t MUL[64][64];
static int MONO[20][4];

struct Pt { uint8_t c[4]; };

static int build_field() {
    const int MOD = 0x61;  // t^6 + t^5 + 1
    for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) {
        int x = a, y = b, r = 0;
        while (y) {
            if (y & 1) r ^= x;
            y >>= 1;
            x <<= 1;
            if (x & 64) x ^= MOD;
        }
        MUL[a][b] = (uint8_t)r;
    }
    int v = 1, ord = 0;
    for (int e = 1; e <= 63; e++) {
        v = MUL[v][2];
        if (v == 1) { ord = e; break; }
    }
    bool seen[64] = {false};
    v = 1;
    for (int e = 1; e <= 63; e++) { v = MUL[v][2]; seen[v] = true; }
    int nonzero_all = 1;
    for (int i = 1; i < 64; i++) if (!seen[i]) nonzero_all = 0;
    int unit = 1;
    for (int a = 0; a < 64; a++) if (MUL[1][a] != a || MUL[a][1] != a) unit = 0;
    int assoc = 1;
    for (int a = 0; a < 64 && assoc; a++) for (int b = 0; b < 64 && assoc; b++)
        for (int c = 0; c < 64; c++)
            if (MUL[MUL[a][b]][c] != MUL[a][MUL[b][c]]) { assoc = 0; break; }
    int distrib = 1;
    for (int a = 0; a < 64 && distrib; a++) for (int b = 0; b < 64 && distrib; b++)
        for (int c = 0; c < 64; c++)
            if (MUL[a][b ^ c] != (uint8_t)(MUL[a][b] ^ MUL[a][c])) { distrib = 0; break; }
    int comm = 1;
    for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++)
        if (MUL[a][b] != MUL[b][a]) comm = 0;
    printf("FIELD mod=0x61 ord2=%d nonzero_all=%d unit=%d comm=%d assoc=%d distrib=%d\n",
           ord, nonzero_all, unit, comm, assoc, distrib);
    return ord == 63 && nonzero_all && unit && comm && assoc && distrib;
}

static int build_mono() {
    int n = 0;
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++)
        for (int c = 0; c < 4; c++) for (int d = 0; d < 4; d++)
            if (a + b + c + d == 3) {
                MONO[n][0] = a; MONO[n][1] = b; MONO[n][2] = c; MONO[n][3] = d; n++;
            }
    return n;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s rep ...\n", argv[0]); return 1; }
    int field_ok = build_field();
    int nmono = build_mono();

    // Own enumeration of PG(3,64): first nonzero coordinate normalized to 1.
    vector<Pt> pts;
    pts.reserve(266305);
    for (int i = 0; i < 4; i++) {
        int rem = 3 - i;
        int total = 1 << (6 * rem);
        for (int t = 0; t < total; t++) {
            Pt p;
            p.c[0] = p.c[1] = p.c[2] = p.c[3] = 0;
            p.c[i] = 1;
            int tt = t;
            for (int k = i + 1; k < 4; k++) { p.c[k] = (uint8_t)(tt & 63); tt >>= 6; }
            pts.push_back(p);
        }
    }
    vector<int32_t> seen((size_t)1 << 24, -1);
    int unique = 1;
    for (size_t i = 0; i < pts.size(); i++) {
        uint32_t key = (uint32_t)pts[i].c[0] | ((uint32_t)pts[i].c[1] << 6) |
                       ((uint32_t)pts[i].c[2] << 12) | ((uint32_t)pts[i].c[3] << 18);
        if (seen[key] != -1) unique = 0;
        seen[key] = (int32_t)i;
    }
    printf("GEOM npts=%d unique=%d nmono=%d pts_ok=%d field_ok=%d\n",
           (int)pts.size(), unique, nmono,
           (int)(pts.size() == 266305 && unique), (int)field_ok);

    // Monomial values at all points (independent of the representative).
    vector<array<uint8_t, 20>> mv(pts.size());
    for (size_t i = 0; i < pts.size(); i++) {
        for (int j = 0; j < nmono; j++) {
            uint8_t v = 1;
            for (int k = 0; k < 4; k++)
                for (int e = 0; e < MONO[j][k]; e++) v = MUL[v][pts[i].c[k]];
            mv[i][j] = v;
        }
    }

    for (int ai = 1; ai < argc; ai++) {
        uint32_t rep = (uint32_t)strtoul(argv[ai], nullptr, 10);
        vector<int> xidx;
        for (size_t i = 0; i < pts.size(); i++) {
            uint8_t s = 0;
            for (int j = 0; j < nmono; j++) if ((rep >> j) & 1) s ^= mv[i][j];
            if (s == 0) xidx.push_back((int)i);
        }
        int m = (int)xidx.size();
        int nw = (m + 63) / 64;
        vector<Pt> xp(m);
        for (int ii = 0; ii < m; ii++) xp[ii] = pts[xidx[ii]];

        // Formal gradient at each X point (formal derivative of F).
        vector<array<uint8_t, 4>> g(m);
        int zerograd = 0;
        for (int ii = 0; ii < m; ii++) {
            const uint8_t *x = xp[ii].c;
            for (int d = 0; d < 4; d++) {
                uint8_t s = 0;
                for (int j = 0; j < nmono; j++) {
                    if (!((rep >> j) & 1)) continue;
                    if (!(MONO[j][d] & 1)) continue;
                    uint8_t v = 1;
                    for (int k = 0; k < 4; k++)
                        for (int e = 0; e < MONO[j][k] - (k == d ? 1 : 0); e++)
                            v = MUL[v][x[k]];
                    s ^= v;
                }
                g[ii][d] = s;
            }
            if (!(g[ii][0] | g[ii][1] | g[ii][2] | g[ii][3])) zerograd++;
        }

        // Incidence rows: bit j of row i <=> Q_j in T_{P_i}, i.e. g(P_i).Q_j = 0.
        vector<uint64_t> masks((size_t)m * nw, 0);
        for (int ii = 0; ii < m; ii++) {
            uint64_t *mw = &masks[(size_t)ii * nw];
            for (int jj = 0; jj < m; jj++) {
                const uint8_t *q = xp[jj].c;
                uint8_t v = MUL[g[ii][0]][q[0]] ^ MUL[g[ii][1]][q[1]] ^
                            MUL[g[ii][2]][q[2]] ^ MUL[g[ii][3]][q[3]];
                if (v == 0) mw[jj >> 6] |= (uint64_t)1 << (jj & 63);
            }
        }

        vector<uint16_t> C((size_t)m * m, 0);
        map<int, long long> gh, eqm;
        long long hi65_bad = 0, eq_lo = 0;
        for (int i = 0; i < m; i++) {
            const uint64_t *mi = &masks[(size_t)i * nw];
            int bi = 0;
            for (int w = 0; w < nw; w++) bi += __builtin_popcountll(mi[w]);
            for (int j = i + 1; j < m; j++) {
                const uint64_t *mj = &masks[(size_t)j * nw];
                int c = 0;
                for (int w = 0; w < nw; w++) c += __builtin_popcountll(mi[w] & mj[w]);
                C[(size_t)i * m + j] = C[(size_t)j * m + i] = (uint16_t)c;
                gh[c]++;
                int eq = 1;
                for (int w = 0; w < nw; w++) if (mi[w] != mj[w]) { eq = 0; break; }
                if (eq) {
                    eqm[bi]++;
                    if (c <= 65) eq_lo++;
                } else if (c > 65) hi65_bad++;
            }
        }

        // Local profile: for each P the multiset over Q != P, then multiset of profiles.
        vector<int> h(m + 1);
        map<string, int> sigcount;
        for (int i = 0; i < m; i++) {
            fill(h.begin(), h.end(), 0);
            const uint16_t *row = &C[(size_t)i * m];
            for (int j = 0; j < m; j++) if (j != i) h[row[j]]++;
            string sig;
            sig.reserve(256);
            for (int c = 0; c <= m; c++) if (h[c]) {
                char buf[40];
                snprintf(buf, sizeof buf, "%d:%d,", c, h[c]);
                sig += buf;
            }
            sigcount[sig]++;
        }

        // Second, algorithmically different accumulation of the same global
        // statistic: for each R in X, A_R = {P : R in T_P}; every unordered
        // pair {P,Q} in A_R gets one more R witnessing R in T_P cap T_Q.
        vector<uint16_t> C2((size_t)m * m, 0);
        vector<int> col;
        col.reserve(m);
        for (int j = 0; j < m; j++) {
            col.clear();
            for (int i = 0; i < m; i++) {
                uint64_t w = masks[(size_t)i * nw + (j >> 6)];
                if ((w >> (j & 63)) & 1) col.push_back(i);
            }
            for (size_t a = 0; a < col.size(); a++)
                for (size_t b = a + 1; b < col.size(); b++) {
                    int x = col[a], y = col[b];
                    C2[(size_t)x * m + y]++;
                    C2[(size_t)y * m + x]++;
                }
        }
        long long diffs = 0;
        for (size_t z = 0; z < C.size(); z++) if (C[z] != C2[z]) diffs++;

        // b-marginal of the one-point tangent profile: b_P = |X cap T_P|.
        map<int, long long> bdist;
        for (int i = 0; i < m; i++) {
            const uint64_t *mi = &masks[(size_t)i * nw];
            int bi = 0;
            for (int w = 0; w < nw; w++) bi += __builtin_popcountll(mi[w]);
            bdist[bi]++;
        }

        printf("REP rep=%u m=%d zerograd=%d\n", rep, m, zerograd);
        for (auto &kv : gh) printf("HIST rep=%u c=%d count=%lld\n", rep, kv.first, kv.second);
        for (auto &kv : bdist) printf("BDIST rep=%u b=%d count=%lld\n", rep, kv.first, kv.second);
        for (auto &kv : eqm) printf("EQMASK rep=%u b=%d count=%lld\n", rep, kv.first, kv.second);
        printf("HI65BAD rep=%u count=%lld\n", rep, hi65_bad);
        printf("EQLO rep=%u count=%lld\n", rep, eq_lo);
        for (auto &kv : sigcount)
            printf("LOCALSIG rep=%u count=%d sig=%s\n", rep, kv.second, kv.first.c_str());
        printf("TRANSPOSE rep=%u diffs=%lld\n", rep, diffs);
        fflush(stdout);
    }
    return 0;
}
'''


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def group_closure(f4, f8, reps):
    """Recompute the transitive closure of F4- and F8-isomorphisms."""
    parent = {r: r for r in reps}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    covered4, covered8 = [], []
    for c in f4["f4_isomorphism_classes"]:
        ms = c["members"]
        covered4.extend(ms)
        for x in ms[1:]:
            union(ms[0], x)
    for c in f8["f8_isomorphism_classes"]:
        ms = c["members"]
        covered8.extend(ms)
        if c["merged"]:
            for x in ms[1:]:
                union(ms[0], x)
    groups = defaultdict(list)
    for r in reps:
        groups[find(r)].append(r)
    comps = sorted((sorted(v) for v in groups.values()),
                   key=lambda v: (-len(v), v))
    return comps, sorted(covered4), sorted(covered8)


def parse_log(path):
    gh = defaultdict(dict)
    local = defaultdict(lambda: defaultdict(int))
    sizes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            p = line.split()
            if not p:
                continue
            if p[0] == "REP":
                sizes[int(p[1])] = int(p[2])
            elif p[0] == "TWOPT":
                gh[int(p[1])][int(p[2])] = int(p[3])
            elif p[0] == "LOCALSIG":
                local[int(p[1])][p[3]] += int(p[2])
    return sizes, gh, local


def group_by(reps, sigf):
    g = defaultdict(list)
    for r in reps:
        g[sigf(r)].append(r)
    return sorted((sorted(v) for v in g.values()), key=lambda v: (-len(v), v))


def main():
    t_start = time.time()
    cand = load("f64_two_point_candidates.json")
    tp = load("f64_tangent_profiles.json")
    geo = load("f64_base_change_geometry.json")
    f4 = load("f4_isomorphism_classes.json")
    f8 = load("f8_isomorphism_classes.json")
    iso = load("f2_isomorphism_classes.json")

    checks = {}
    discrepancies = []

    def chk(name, cond):
        checks[name] = bool(cond)
        if not cond:
            discrepancies.append(name)
        return bool(cond)

    rows = tp["rows"]
    reps = sorted(r["rep"] for r in rows)
    by = {r["rep"]: r for r in rows}
    geo_by = {r["rep"]: r for r in geo["rows"]}

    chk("36_orbits_36_rows",
        len(reps) == 36 and len(set(reps)) == 36 and tp["n_f2_orbits"] == 36)
    chk("tangent_rows_match_geometry_rows",
        sorted(geo_by) == reps and all(
            geo_by[r]["n_points_f64"] == by[r]["n_points_f64"] and
            geo_by[r]["n_lines_f64"] == by[r]["n_lines_f64"] and
            geo_by[r]["class_f64"] == by[r]["class_f64"] and
            geo_by[r]["class_f2"] == by[r]["class_f2"] for r in reps))
    chk("rep_set_equals_f2_orbits",
        sorted(o["rep"] for o in iso["orbits"]) == reps)

    # ---------- closure audit (K2960) ----------
    comps, cov4, cov8 = group_closure(f4, f8, reps)
    stored_comps = sorted((sorted(c) for c in geo["isomorphism_closure"]["components"]),
                          key=lambda v: (-len(v), v))
    chk("closure_recomputed_from_f4_f8_classes", comps == stored_comps)
    chk("closure_has_21_components",
        len(comps) == 21 and geo["isomorphism_closure"]["n_components"] == 21)
    chk("closure_partitions_all_36",
        sorted(r for c in comps for r in c) == reps)
    chk("f4_classes_partition_36", cov4 == reps)
    chk("f8_classes_partition_36", cov8 == reps)
    class64 = {r["rep"]: r["class_f64"] for r in geo["rows"]}
    chk("closure_components_inside_one_f64_frobenius_class",
        all(len({class64[r] for r in c}) == 1 for c in comps))
    frob = geo["f64_frobenius_classes"]
    chk("f64_frobenius_partition_matches",
        frob["n"] == 6 and
        sorted(sorted(v) for v in frob["class_to_reps"].values()) ==
        sorted(sorted(r for r in reps if class64[r] == cl)
               for cl in frob["class_to_reps"]))
    chk("point_and_line_histograms_match_rows",
        geo["point_count_histogram"] ==
        {str(k): v for k, v in Counter(r["n_points_f64"] for r in geo["rows"]).items()} and
        geo["line_count_histogram"] ==
        {str(k): v for k, v in Counter(r["n_lines_f64"] for r in geo["rows"]).items()})
    chk("27_line_orbits_match_rows",
        sorted(geo["summary"]["orbits_with_27_f64_lines"]) ==
        sorted(r["rep"] for r in geo["rows"] if r["n_lines_f64"] == 27))

    # ---------- tangent profile audit (K2963) ----------
    def psig(r):
        return tuple(tuple(x) for x in by[r]["tangent_profile_f64"])

    pg = defaultdict(list)
    for r in reps:
        pg[psig(r)].append(r)
    prof_groups = sorted((sorted(v) for v in pg.values()),
                         key=lambda v: (-len(v), v))
    n_prof = len(pg)
    chk("tangent_profile_has_19_distinct_values",
        n_prof == 19 and tp["f64_tangent_profile"]["n_distinct"] == 19 and
        tp["n_profile_values"] == 19)
    stored_coll = sorted((sorted(g) for g in tp["f64_tangent_profile"]["collision_groups"]),
                         key=lambda v: (-len(v), v))
    chk("tangent_collision_groups_match_recomputed",
        stored_coll == [g for g in prof_groups if len(g) > 1])
    chk("tangent_profile_sizes_histogram_matches",
        {str(k): v for k, v in Counter(len(g) for g in prof_groups).items()} ==
        tp["f64_tangent_profile"]["sizes_histogram"])
    chk("tangent_profiles_constant_on_closure_components",
        all(len({psig(r) for r in c}) == 1 for c in comps) and
        tp["profile_constant_on_closure_components"] is True)
    chk("tangent_profiles_constant_on_f4_classes",
        all(len({psig(r) for r in c["members"]}) == 1
            for c in f4["f4_isomorphism_classes"]) and
        tp["profile_constant_on_f4_classes"] is True)
    chk("tangent_profiles_constant_on_f8_classes",
        all(len({psig(r) for r in c["members"]}) == 1
            for c in f8["f8_isomorphism_classes"]) and
        tp["profile_constant_on_f8_classes"] is True)
    chk("all_36_profile_sums_equal_n_points",
        all(sum(x[2] for x in by[r]["tangent_profile_f64"]) ==
            by[r]["n_points_f64"] for r in reps))
    chk("tangent_rows_match_geometry_counts",
        all(by[r]["n_points_f64"] == geo_by[r]["n_points_f64"] and
            by[r]["n_lines_f64"] == geo_by[r]["n_lines_f64"] for r in reps))
    chk("eckardt_histogram_matches_rows",
        {str(k): v for k, v in
         Counter(r["n_eckardt_f64"] for r in rows).items()} ==
        tp["n_eckardt_f64_histogram"])

    # component-level structure: which profile groups span >1 closure component?
    comp_of = {}
    for i, c in enumerate(comps):
        for r in c:
            comp_of[r] = i
    prof_to_comps = []
    for g in prof_groups:
        cs = sorted({comp_of[r] for r in g})
        prof_to_comps.append((g, cs))
    multi = [(g, cs) for g, cs in prof_to_comps if len(cs) > 1]
    chk("only_two_profile_groups_span_multiple_components", len(multi) == 2)
    chk("all_other_profile_groups_equal_one_closure_component",
        all(g == comps[cs[0]] for g, cs in prof_to_comps if len(cs) == 1))
    candidate_pairs = []
    for g, cs in multi:
        candidate_pairs.append({
            "profile_group": g,
            "components": [comps[i] for i in cs],
        })
    candidate_pairs = sorted(candidate_pairs,
                             key=lambda x: (x["components"][0][0]))
    expected_candidates = [
        {"profile_group": [68121, 68125, 68169, 68173],
         "components": [[68121, 68125], [68169, 68173]]},
        {"profile_group": [73248, 73250],
         "components": [[73248], [73250]]},
    ]
    chk("candidate_component_pairs_are_exactly_G1_and_G2",
        candidate_pairs == expected_candidates)

    # ---------- candidate two-point JSON / log audit ----------
    REPS = cand["candidate_reps"]
    hist = {int(k): {int(c): v for c, v in h.items()}
            for k, h in cand["two_point_histograms"].items()}
    chk("candidate_reps_are_6_expected",
        REPS == [68121, 68125, 68169, 68173, 73248, 73250])
    chk("candidate_n_points_match_tangent_rows",
        all(cand["n_points"][str(r)] == by[r]["n_points_f64"] for r in REPS))
    chk("candidate_histograms_sum_to_C(m,2)",
        all(sum(hist[r].values()) ==
            by[r]["n_points_f64"] * (by[r]["n_points_f64"] - 1) // 2
            for r in REPS))
    allowed = {}
    for r in REPS:
        bs = {b for a, b, c in by[r]["tangent_profile_f64"]}
        allowed[r] = set(range(66)) | bs
    chk("candidate_histogram_support_matches_tangent_plane_counts",
        all(set(hist[r]) <= allowed[r] for r in REPS))
    chk("support_G1_is_0_1_2_3_65_128_192",
        sorted(set().union(*(set(hist[r]) for r in (68121, 68125, 68169, 68173))))
        == [0, 1, 2, 3, 65, 128, 192])
    chk("support_G2_is_0_1_2_3_65_128",
        sorted(set().union(*(set(hist[r]) for r in (73248, 73250))))
        == [0, 1, 2, 3, 65, 128])
    chk("G1_histograms_equal_within_closure_components",
        hist[68121] == hist[68125] and hist[68169] == hist[68173])
    chk("G1_histograms_differ_between_the_two_components",
        hist[68121] != hist[68169] and hist[68125] != hist[68173])
    chk("G2_histograms_differ_between_the_two_components",
        hist[73248] != hist[73250])

    lsize, lgh, llocal = parse_log(
        os.path.join(OUT, "f64_two_point_candidates.log"))
    chk("log_reps_match_candidates",
        sorted(lsize) == REPS and all(lsize[r] == cand["n_points"][str(r)]
                                      for r in REPS))
    chk("log_histograms_match_json", all(lgh[r] == hist[r] for r in REPS))
    chk("log_local_profile_counts_sum_to_m",
        all(sum(llocal[r].values()) == lsize[r] for r in REPS))

    def local_totals(r):
        tot = Counter()
        for sig, cnt in llocal[r].items():
            for part in sig.split(","):
                if part:
                    k, v = part.split(":")
                    tot[int(k)] += cnt * int(v)
        return dict(tot)

    chk("log_local_totals_equal_2x_global_hist",
        all(local_totals(r) == {k: 2 * v for k, v in hist[r].items()}
            for r in REPS))
    lgroups = group_by(REPS, lambda r: tuple(sorted(llocal[r].items())))
    chk("log_local_profile_groups_match_json",
        lgroups == sorted((sorted(g) for g in cand["local_profile_groups"]),
                          key=lambda v: (-len(v), v)))
    chk("json_global_groups_match_json_histograms",
        group_by(REPS, lambda r: tuple(sorted(hist[r].items()))) ==
        sorted((sorted(g) for g in cand["global_2pt_groups"]),
               key=lambda v: (-len(v), v)))
    chk("json_local_signature_counts_match_log",
        cand["local_profile_signature_count"] ==
        {str(r): sum(llocal[r].values()) for r in REPS})

    delta_g1 = {str(c): hist[68169].get(c, 0) - hist[68121].get(c, 0)
                for c in sorted(set(hist[68121]) | set(hist[68169]))}
    delta_g2 = {str(c): hist[73250].get(c, 0) - hist[73248].get(c, 0)
                for c in sorted(set(hist[73248]) | set(hist[73250]))}
    chk("delta_histograms_sum_to_zero",
        sum(int(v) for v in delta_g1.values()) == 0 and
        sum(int(v) for v in delta_g2.values()) == 0)

    # ---------- independent recomputation ----------
    tmpdir = tempfile.mkdtemp(prefix="verify_f64_two_point_")
    try:
        cpp = os.path.join(tmpdir, "verify_two_point.cpp")
        exe = os.path.join(tmpdir, "verify_two_point.exe" if os.name == "nt"
                           else "verify_two_point")
        with open(cpp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CPP_SOURCE)
        t0 = time.time()
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, cpp], check=True)
        compile_s = round(time.time() - t0, 2)
        t1 = time.time()
        proc = subprocess.run([exe] + [str(r) for r in REPS],
                              capture_output=True, text=True, check=True)
        engine_s = round(time.time() - t1, 2)
        text = proc.stdout
        if proc.stderr.strip():
            print("engine stderr:", proc.stderr, file=sys.stderr)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

    field_info, geom_info = {}, {}
    rec = {r: {"n_points": None, "hist": {}, "bdist": {}, "eqmask": {},
               "local": defaultdict(int), "zerograd": None, "diffs": None,
               "hi65bad": None, "eqlo": None} for r in REPS}
    for line in text.splitlines():
        p = line.split()
        if not p:
            continue
        tag = p[0]
        kv = dict(x.split("=", 1) for x in p[1:])
        if tag == "FIELD":
            field_info = kv
        elif tag == "GEOM":
            geom_info = kv
        elif tag == "REP":
            r = int(kv["rep"])
            rec[r]["n_points"] = int(kv["m"])
            rec[r]["zerograd"] = int(kv["zerograd"])
        elif tag == "HIST":
            rec[int(kv["rep"])]["hist"][int(kv["c"])] = int(kv["count"])
        elif tag == "BDIST":
            rec[int(kv["rep"])]["bdist"][int(kv["b"])] = int(kv["count"])
        elif tag == "EQMASK":
            rec[int(kv["rep"])]["eqmask"][int(kv["b"])] = int(kv["count"])
        elif tag == "HI65BAD":
            rec[int(kv["rep"])]["hi65bad"] = int(kv["count"])
        elif tag == "EQLO":
            rec[int(kv["rep"])]["eqlo"] = int(kv["count"])
        elif tag == "LOCALSIG":
            rec[int(kv["rep"])]["local"][kv["sig"]] += int(kv["count"])
        elif tag == "TRANSPOSE":
            rec[int(kv["rep"])]["diffs"] = int(kv["diffs"])

    chk("independent_field_modulus_t6_t5_1_is_field_with_primitive_t",
        field_info.get("mod") == "0x61" and field_info.get("ord2") == "63" and
        field_info.get("nonzero_all") == "1" and field_info.get("unit") == "1" and
        field_info.get("comm") == "1" and field_info.get("assoc") == "1" and
        field_info.get("distrib") == "1")
    chk("independent_pg364_rebuilt_266305_unique_points",
        geom_info.get("npts") == "266305" and geom_info.get("unique") == "1" and
        geom_info.get("nmono") == "20" and geom_info.get("pts_ok") == "1")

    recomputed = {}
    for r in REPS:
        m = by[r]["n_points_f64"]
        bdist_expected = Counter()
        for a, b, c in by[r]["tangent_profile_f64"]:
            bdist_expected[b] += c
        ok_hist = rec[r]["hist"] == hist[r]
        ok_local = dict(rec[r]["local"]) == {s: c for s, c in llocal[r].items()}
        chk("independent_%d_point_count" % r,
            rec[r]["n_points"] == m and rec[r]["zerograd"] == 0)
        chk("independent_%d_histogram_equals_json" % r, ok_hist)
        chk("independent_%d_bdist_equals_tangent_profile_b_marginal" % r,
            rec[r]["bdist"] == dict(bdist_expected))
        chk("independent_%d_local_profile_equals_log" % r, ok_local)
        chk("independent_%d_transpose_crosscheck_zero_diffs" % r,
            rec[r]["diffs"] == 0)
        chk("independent_%d_c_gt_65_implies_equal_tangent_planes" % r,
            rec[r]["hi65bad"] == 0)
        chk("independent_%d_equal_plane_pair_counts_within_hist" % r,
            all(hist[r].get(b, 0) >= c for b, c in rec[r]["eqmask"].items()))
        recomputed[str(r)] = {
            "n_points": rec[r]["n_points"],
            "zero_gradients": rec[r]["zerograd"],
            "two_point_histogram": {str(c): v for c, v in
                                    sorted(rec[r]["hist"].items())},
            "histogram_matches_json": ok_hist,
            "local_profile_signature_count": sum(rec[r]["local"].values()),
            "local_profile_matches_log": ok_local,
            "bdist": {str(b): v for b, v in sorted(rec[r]["bdist"].items())},
            "bdist_matches_tangent_profile_b_marginal":
                rec[r]["bdist"] == dict(bdist_expected),
            "equal_tangent_plane_pair_counts_by_plane_size":
                {str(b): v for b, v in sorted(rec[r]["eqmask"].items())},
            "pairs_gt_65_without_equal_tangent_planes": rec[r]["hi65bad"],
            "equal_plane_pairs_with_size_le_65": rec[r]["eqlo"],
            "transpose_crosscheck_diffs": rec[r]["diffs"],
        }

    def isig(r):
        return tuple(sorted(rec[r]["hist"].items()))

    def ilsig(r):
        return tuple(sorted(rec[r]["local"].items()))

    ind_global_groups = group_by(REPS, isig)
    ind_local_groups = group_by(REPS, ilsig)
    chk("independent_global_2pt_groups_match_json",
        ind_global_groups ==
        sorted((sorted(g) for g in cand["global_2pt_groups"]),
               key=lambda v: (-len(v), v)))
    chk("independent_local_profile_groups_match_json",
        ind_local_groups ==
        sorted((sorted(g) for g in cand["local_profile_groups"]),
               key=lambda v: (-len(v), v)))
    chk("independent_G1_sides_equal_and_distinct",
        isig(68121) == isig(68125) and isig(68169) == isig(68173) and
        isig(68121) != isig(68169) and
        ilsig(68121) == ilsig(68125) and ilsig(68169) == ilsig(68173) and
        ilsig(68121) != ilsig(68169))
    chk("independent_G2_sides_distinct",
        isig(73248) != isig(73250) and ilsig(73248) != ilsig(73250))

    # ---------- logic / bounds ----------
    sep_g1 = (isig(68121) != isig(68169)) or (ilsig(68121) != ilsig(68169))
    sep_g2 = (isig(73248) != isig(73250)) or (ilsig(73248) != ilsig(73250))
    n_components = len(comps)
    n_profiles = n_prof
    n_components_split_groups = len(multi)
    # 21 components; profile groups allow at most one merge per multi-component
    # group (each has exactly 2 components); both merges are blocked by the 2pt
    # invariant, so N_F64 = 21.
    possible_merges = sum(len(cs) - 1 for g, cs in multi)
    n_f64_lower = n_components - possible_merges  # 21 - 2 = 19
    both_separated = bool(sep_g1 and sep_g2)
    exact_value = n_components if both_separated else None
    chk("both_candidate_component_pairs_separated_by_independent_2pt_invariant",
        sep_g1 and sep_g2)
    chk("profile_lower_bound_equals_19", n_profiles == 19 and n_f64_lower == 19)
    chk("closure_upper_bound_equals_21", n_components == 21)
    chk("N_F64_exact_21", exact_value == 21)

    llog = lambda r: tuple(sorted(llocal[r].items()))  # noqa: E731
    declared = cand["separation"]
    d1 = declared["G1_components_[68121,68125]_vs_[68169,68173]"]
    d2 = declared["G2_73248_vs_73250"]
    chk("candidate_json_declared_separation_matches_independent",
        d1["separated_by_2pt_or_local"] == bool(sep_g1) and
        d1["global_2pt_differs"] == (hist[68121] != hist[68169]) and
        d1["local_profile_differs"] == (llog(68121) != llog(68169)) and
        d2["separated_by_2pt_or_local"] == bool(sep_g2) and
        d2["global_2pt_differs"] == (hist[73248] != hist[73250]) and
        d2["local_profile_differs"] == (llog(73248) != llog(73250)))
    chk("candidate_json_declared_bounds_is_exact_21",
        cand["bounds_f64_classes"]["lower"] == 21 and
        cand["bounds_f64_classes"]["upper"] == 21 and
        cand["bounds_f64_classes"]["exact"] is True and
        cand["bounds_f64_classes"]["lower"] == n_components)
    chk("candidate_json_declared_checks_true",
        cand["checks"]["all_6_reps_present"] is True and
        cand["checks"]["profile_sums_equal_npoints"] is True)

    bounds = {
        "lower_from_tangent_profiles": n_profiles,
        "upper_from_f4_f8_closure": n_components,
        "possible_component_merges": possible_merges,
        "candidate_component_pairs": [
            {"G": "G1", "sides": [[68121, 68125], [68169, 68173]],
             "separated": bool(sep_g1)},
            {"G": "G2", "sides": [[73248], [73250]],
             "separated": bool(sep_g2)},
        ],
        "exact": both_separated,
        "value": exact_value,
        "statement":
            "19 <= N_F64 <= 21 from the 19 tangent profiles and the 21 F4/F8 "
            "closure components; the only two profile groups containing two "
            "closure components are G1 and G2; both are separated by the "
            "F64 two-point invariant (global histogram and local profile), so "
            "no further merge is possible: N_F64 = 21.",
    }

    elapsed = round(time.time() - t_start, 1)
    out = {
        "q_from": 2,
        "q_to": 64,
        "verdict": ("AGREES: independent recomputation reproduces all 6 F64 "
                    "two-point histograms and local profiles; G1 and G2 are "
                    "separated; N_F64 = 21 is supported."
                    if not discrepancies else
                    "DISCREPANCIES: " + "; ".join(discrepancies)),
        "all_checks_pass": not discrepancies,
        "checks": checks,
        "discrepancies": discrepancies,
        "inputs": [
            "output/f64_two_point_candidates.json",
            "output/f64_two_point_candidates.log",
            "output/f64_tangent_profiles.json",
            "output/f64_base_change_geometry.json",
            "output/f4_isomorphism_classes.json",
            "output/f8_isomorphism_classes.json",
            "output/f2_isomorphism_classes.json",
        ],
        "independent_method": {
            "field": "GF(2)[t]/(t^6+t^5+1), modulus 0x61; t has order 63; "
                     "different modulus from census.field(64)'s t^6+t+1",
            "points": "PG(3,64) re-enumerated with first nonzero coordinate 1 "
                      "(different order from f64_base_change_geometry.PTS)",
            "monomials": "20 degree-3 monomials in 4 variables re-derived in "
                         "the census.MONO order",
            "tangent_plane": "T_P = {Q in PG(3,64) : sum_d dF/dx_d(P) Q_d = 0}, "
                             "formal derivative in characteristic 2",
            "two_point": "|X(F64) cap T_P cap T_Q| for all unordered pairs, "
                         "incidence bitmask popcount in an independently written "
                         "C++ helper compiled to a temp directory",
            "crosscheck": "transpose accumulation: for each R in X increment all "
                          "unordered pairs {P,Q} with R in T_P cap T_Q; the full "
                          "count matrices must agree entry by entry",
            "local_profile": "per-P multiset over Q != P, then multiset of "
                             "profiles; compared with output log",
        },
        "independent_recomputation": recomputed,
        "independent_global_2pt_groups": ind_global_groups,
        "independent_local_profile_groups": ind_local_groups,
        "delta_68169_minus_68121": delta_g1,
        "delta_73250_minus_73248": delta_g2,
        "closure_audit": {
            "n_orbits": len(reps),
            "n_closure_components": n_components,
            "closure_recomputed_from_f4_f8_equal_stored": comps == stored_comps,
            "components": comps,
            "n_f64_frobenius_classes": frob["n"],
            "all_components_inside_one_f64_frobenius_class":
                all(len({class64[r] for r in c}) == 1 for c in comps),
            "f4_classes_cover_all_orbits": cov4 == reps,
            "f8_classes_cover_all_orbits": cov8 == reps,
        },
        "tangent_profile_audit": {
            "n_distinct_profiles": n_profiles,
            "n_closure_components": n_components,
            "collision_groups_with_ge2_orbits":
                [g for g in prof_groups if len(g) > 1],
            "profile_groups_spanning_multiple_closure_components":
                candidate_pairs,
            "all_other_profile_groups_equal_one_component":
                all(g == comps[cs[0]] for g, cs in prof_to_comps if len(cs) == 1),
        },
        "candidate_json_audit": {
            "candidate_reps": REPS,
            "n_points": {str(r): cand["n_points"][str(r)] for r in REPS},
            "histogram_sum_equals_C_m_2": {str(r): sum(hist[r].values())
                                           for r in REPS},
            "C_m_2": {str(r): by[r]["n_points_f64"] *
                             (by[r]["n_points_f64"] - 1) // 2 for r in REPS},
            "histogram_support_G1": [0, 1, 2, 3, 65, 128, 192],
            "histogram_support_G2": [0, 1, 2, 3, 65, 128],
            "log_histograms_equal_json": all(lgh[r] == hist[r] for r in REPS),
            "log_local_totals_equal_2x_hist":
                all(local_totals(r) == {k: 2 * v for k, v in hist[r].items()}
                    for r in REPS),
            "delta_68169_minus_68121": delta_g1,
            "delta_73250_minus_73248": delta_g2,
        },
        "bounds_f64_classes": bounds,
        "logic": {
            "step_1_upper_bound": "Every F4- or F8-isomorphism is defined over "
                                  "F64 and hence is an F64-isomorphism. Therefore "
                                  "each closure component is contained in one "
                                  "F64-isomorphism class and N_F64 <= 21.",
            "step_2_which_merges_possible": "If two surfaces are F64-isomorphic "
                                            "their F64 tangent profiles and "
                                            "two-point invariants are equal "
                                            "(a PGL(4,F64) change of coordinates "
                                            "permutes X(F64) and its tangent "
                                            "planes). The 19 profile groups "
                                            "partition the 21 components; only "
                                            "the G1 and G2 groups contain two "
                                            "components, and every other profile "
                                            "group is exactly one component. So "
                                            "only G1's and G2's two components "
                                            "could merge; N_F64 is 19, 20 or 21.",
            "step_3_separation": "For G1, the global two-point histograms of "
                                 "68121 and 68169 differ (and the local "
                                 "profiles differ); for G2, those of 73248 and "
                                 "73250 differ. Equal histograms are necessary "
                                 "for isomorphism, so both merges are blocked.",
            "step_4_conclusion": "No two distinct closure components are "
                                 "F64-isomorphic, while every component is "
                                 "F64-isomorphic internally: the 21 components "
                                 "are exactly the F64-isomorphism classes, "
                                 "N_F64 = 21.",
            "direction_used": "only inequality of the invariant is used as a "
                              "non-isomorphism certificate; equality is never "
                              "used to infer isomorphism, so incompleteness of "
                              "the invariant would not affect the conclusion.",
        },
        "caveats": [
            "The two-point invariant is not claimed to be a complete "
            "isomorphism invariant; only its inequality is used.",
            "The 19-profile count and closure are taken as inputs from the "
            "K2963/K2960 JSON artefacts; this script re-audits their internal "
            "consistency, recomputes the closure from the F4/F8 class files, "
            "and independently recomputes the full 2pt data for the 6 "
            "candidate reps (including the b-marginal of the tangent "
            "profiles). It does not recompute the 27-line counts or the "
            "tangent profiles of the other 30 orbits.",
            "Two distinct tangent planes meet in a line of 65 points, so a "
            "value > 65 forces T_P = T_Q; the independent run confirms this "
            "for every such pair and finds no counterexample.",
            "The independent GF(64) uses a different irreducible polynomial "
            "(t^6+t^5+1 instead of t^6+t+1) and a different enumeration of "
            "PG(3,64); all 6 recomputed histograms still match the JSON "
            "exactly.",
        ],
        "runtime_seconds": elapsed,
        "independent_engine_seconds": engine_s,
        "compile_seconds": compile_s,
    }
    with open(os.path.join(OUT, "verify_f64_two_point.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", out["verdict"])
    print("checks:", sum(checks.values()), "/", len(checks), "discrepancies:",
          discrepancies)
    print("independent groups global:", ind_global_groups)
    print("independent groups local:", ind_local_groups)
    print("delta G1 (68169-68121):", delta_g1)
    print("delta G2 (73250-73248):", delta_g2)
    print("bounds:", bounds["statement"])
    print("runtime %.1fs (compile %.2fs, engine %.2fs)" %
          (elapsed, compile_s, engine_s))
    return 0 if not discrepancies else 1


if __name__ == "__main__":
    sys.exit(main())
