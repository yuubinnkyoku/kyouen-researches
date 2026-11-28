/* Layer-structure census of the W_24 s=4 / s=5 kyouen games.
 *
 * Inputs: board file (24 points, 759 octads), the grundy/term dumps of
 * grundy_dp_full.c (uint8[2^24] each), the game parameter s (4 or 5).
 * Output: JSON census with
 *   - per-layer (k) safe / terminal / move-count / Grundy tables,
 *   - mask-level identification of the terminal family against the
 *     prediction ("terminal = all 4-sets" for s=4, "terminal = 6-sets
 *     contained in no octad" for s=5), two-way (no unidentified terminal,
 *     no family member that is not terminal),
 *   - the structure of every terminal 6-set (s=5): f5 = octads meeting T in
 *     exactly 5 points, full profile (n0..n4) of octad intersections, dodecad
 *     containment d(T) (terminal and in-octad), octad-clique /
 *     triple-partition / transversal checks,
 *   - mult marking (number of terminal caps containing each safe position)
 *     with per-layer uniformity and (k, mult) x G / (k, moves) x G split
 *     checks (K1381/K1385 style),
 *   - lambda_5 = 1 verification and the 7-set covering histogram
 *     (every 7-set contains an in-octad 6-subset; derived hist {1,7}).
 *
 * Build: gcc -O2 -o census_w24_s45.exe census_w24_s45.c
 * Run:   ./census_w24_s45.exe reference/board_w24.txt 5 \
 *          output/w24_s5_grundy.bin output/w24_s5_term.bin output/census_w24_s5.json
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, nb, s_cap;
static uint32_t blocks[1024];
static uint32_t allmask;
static uint8_t *g, *term;
static uint32_t *mult;          /* terminal caps containing each mask */
static uint8_t *cnt5, *dcnt, *cov7, *inoct6;
static long long code_wd[32];
static uint32_t dodecads[4096];
static int ndodecads;

static void die(const char *m) { fprintf(stderr, "FATAL %s\n", m); exit(3); }

/* enumerate every mask of popcount exactly k in increasing order */
#define FOREACH_K(k, mvar, body) do { \
    if ((k) == 0) { uint32_t mvar = 0; body; } \
    else { \
        uint32_t mvar = (1u << (k)) - 1; \
        while (mvar <= allmask && (mvar & (1u << n)) == 0) { \
            body; \
            uint32_t c_ = mvar & -mvar, r_ = mvar + c_; \
            if (r_ == 0 || r_ > allmask) break; \
            mvar = r_ | (((r_ ^ mvar) >> 2) / c_); \
        } \
    } \
} while (0)

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s board.txt s grundy.bin term.bin out.json\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("board"); return 2; }
    if (fscanf(f, "%d %d", &n, &nb) != 2) die("board header");
    for (int i = 0; i < nb; i++) {
        int k, p; if (fscanf(f, "%d", &k) != 1) die("board");
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { fscanf(f, "%d", &p); m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    s_cap = atoi(argv[2]);
    allmask = (1u << n) - 1;
    size_t N = 1ull << n;

    g = malloc(N); term = malloc(N);
    if (!g || !term) die("oom");
    FILE *fg = fopen(argv[3], "rb"); if (!fg) die("grundy.bin");
    if (fread(g, 1, N, fg) != N) die("grundy.bin short");
    fclose(fg);
    FILE *ft = fopen(argv[4], "rb"); if (!ft) die("term.bin");
    if (fread(term, 1, N, ft) != N) die("term.bin short");
    fclose(ft);

    /* ---- Golay span of the octads -> weight distribution + dodecads ------- */
    {
        uint32_t basis[32]; int dim = 0;
        for (int i = 0; i < nb; i++) {
            uint32_t v = blocks[i];
            for (int j = 0; j < dim; j++) {
                uint32_t u = v ^ basis[j];
                if (u < v) v = u;
            }
            if (v) {
                int j = dim - 1;
                while (j >= 0 && basis[j] < v) { basis[j + 1] = basis[j]; j--; }
                basis[j + 1] = v; dim++;
            }
        }
        static uint32_t words[8192]; int nw = 1; words[0] = 0;
        for (int j = 0; j < dim; j++) {
            int old = nw;
            for (int t = 0; t < old; t++) words[nw++] = words[t] ^ basis[j];
        }
        for (int t = 0; t < nw; t++) code_wd[__builtin_popcount(words[t])]++;
        for (int t = 0; t < nw; t++)
            if (__builtin_popcount(words[t]) == 12 && ndodecads < 4096)
                dodecads[ndodecads++] = words[t];
        fprintf(stderr, "code dim %d words %d weight12 %d\n", dim, nw, ndodecads);
    }

    /* ---- markings ---------------------------------------------------------- */
    inoct6 = calloc(N, 1); cnt5 = calloc(N, 1); dcnt = calloc(N, 1); cov7 = calloc(N, 1);
    mult = calloc(N, sizeof(uint32_t));
    if (!inoct6 || !cnt5 || !dcnt || !cov7 || !mult) die("oom2");

    for (int i = 0; i < nb; i++) {
        uint32_t b = blocks[i];
        /* 6-subsets of the octad: in-octad marker + 7-set coverage marks */
        for (uint32_t t6 = b; ; t6 = (t6 - 1) & b) {
            if (__builtin_popcount(t6) == 6) {
                inoct6[t6] = 1;
                for (int p = 0; p < n; p++)
                    if (!(t6 >> p & 1)) cov7[t6 | (1u << p)]++;
            }
            if (!t6) break;
        }
        /* 5-subsets of the octad: lambda_5 counter */
        for (uint32_t t5 = b; ; t5 = (t5 - 1) & b) {
            if (__builtin_popcount(t5) == 5) cnt5[t5]++;
            if (!t5) break;
        }
    }
    /* dodecad -> its 924 six-subsets */
    for (int t = 0; t < ndodecads; t++) {
        uint32_t d = dodecads[t];
        for (uint32_t s6 = d; ; s6 = (s6 - 1) & d) {
            if (__builtin_popcount(s6) == 6) dcnt[s6]++;
            if (!s6) break;
        }
    }
    /* mult: every terminal cap marks all its submasks */
    long long nterm = 0;
    long long term_pc[32]; memset(term_pc, 0, sizeof term_pc);
    for (uint32_t m = 0; m <= allmask; m++) {
        if (term[m]) {
            nterm++; term_pc[__builtin_popcount(m)]++;
            for (uint32_t sm = m; ; sm = (sm - 1) & m) {
                mult[sm]++;
                if (!sm) break;
            }
        }
    }
    fprintf(stderr, "terminals %lld\n", nterm);

    /* ---- layer scan ---------------------------------------------------------- */
    long long safe_by_k[32], term_by_k[32];
    static long long move_hist[32][64], gsize[32][32];
    static long long mult_hist[32][131072];
    static int mult_g_seen[32][131072], moves_g_seen[32][64]; /* -1 unset, else G */
    memset(safe_by_k, 0, sizeof safe_by_k);
    memset(term_by_k, 0, sizeof term_by_k);
    memset(move_hist, 0, sizeof move_hist);
    memset(gsize, 0, sizeof gsize);
    memset(mult_hist, 0, sizeof mult_hist);
    for (int k = 0; k < 32; k++) {
        for (int mu = 0; mu < 131072; mu++) mult_g_seen[k][mu] = -1;
        for (int v = 0; v < 64; v++) moves_g_seen[k][v] = -1;
    }
    long long gsplit_mult = 0, gsplit_moves = 0; 
    for (int k = 0; k <= n; k++) {
        FOREACH_K(k, m, {
            if (g[m] != 0xFF) {
                safe_by_k[k]++;
                if (term[m]) term_by_k[k]++;
                /* illegal points = union of blocks carrying exactly s points */
                uint32_t il = 0;
                for (int i = 0; i < nb; i++)
                    if (__builtin_popcount(m & blocks[i]) == s_cap) il |= blocks[i];
                int mv = __builtin_popcount(~m & ~il & allmask);
                int gv = g[m];
                if (mv > 63) die("moves overflow");
                move_hist[k][mv]++;
                gsize[k][gv]++;
                int mu = mult[m];
                if (mu > 131071) die("mult overflow");
                mult_hist[k][mu]++;
                if (mult_g_seen[k][mu] < 0) mult_g_seen[k][mu] = gv;
                else if (mult_g_seen[k][mu] != gv) gsplit_mult++;
                if (moves_g_seen[k][mv] < 0) moves_g_seen[k][mv] = gv;
                else if (moves_g_seen[k][mv] != gv) gsplit_moves++;
            }
        });
    }

    /* ---- terminal family identification (mask level, two-way) ---------------- */
    long long term_not_predicted = 0, predicted_not_term = 0, family_members = 0;
    long long inoct6_count = 0, inoct6_unsafe = 0, inoct6_oct_hist[8];
    memset(inoct6_oct_hist, 0, sizeof inoct6_oct_hist);
    if (s_cap == 5) {
        FOREACH_K(6, m, {
            int io = inoct6[m];
            if (io) {
                inoct6_count++;
                int c = 0;
                for (int i = 0; i < nb; i++) c += ((m & blocks[i]) == m);
                inoct6_oct_hist[c]++;
                if (g[m] == 0xFF) inoct6_unsafe++;
                if (term[m]) term_not_predicted++;
            } else {
                family_members++;
                if (!term[m] || g[m] == 0xFF) predicted_not_term++;
            }
        });
    } else {
        /* s=4: family = all 4-sets */
        FOREACH_K(4, m, {
            family_members++;
            if (!term[m] || g[m] == 0xFF) predicted_not_term++;
        });
        term_not_predicted = nterm - term_pc[4];
    }
    long long term_pc_bad = 0;
    if (s_cap == 4) { if (term_pc[4] != nterm) term_pc_bad = nterm - term_pc[4]; }
    else { if (term_pc[6] != nterm) term_pc_bad = nterm - term_pc[6]; }

    /* ---- lambda_5 check: every 5-set in exactly one octad --------------------- */
    long long lam5_bad = 0;
    FOREACH_K(5, m, { if (cnt5[m] != 1) lam5_bad++; });

    /* ---- 7-set coverage histogram --------------------------------------------- */
    long long cov_hist[16], cov_uncovered = 0;
    memset(cov_hist, 0, sizeof cov_hist);
    FOREACH_K(7, m, {
        int v = cov7[m];
        if (v == 0) cov_uncovered++;
        if (v > 15) v = 15;
        cov_hist[v]++;
    });

    /* ---- per-terminal structure (s=5) ------------------------------------------ */
    long long f5_hist[16];
    long long d_hist[32], d_hist_in[32];
    /* profile histogram: key packs (n0..n4), each < 2048, small map */
    static unsigned long long prof_key[8192];
    static long long prof_cnt[8192];
    long long structure_bad = 0, transversal_bad = 0;
    memset(f5_hist, 0, sizeof f5_hist);
    memset(d_hist, 0, sizeof d_hist);
    memset(d_hist_in, 0, sizeof d_hist_in);
    if (s_cap == 5) {
        uint32_t clique[6];
        FOREACH_K(6, m, {
            if (term[m]) {
                int prof[8]; memset(prof, 0, sizeof prof);
                int ncl = 0;
                for (int i = 0; i < nb; i++) {
                    int c = __builtin_popcount(m & blocks[i]);
                    if (c <= 7) prof[c]++;
                    if (c == 5 && ncl < 6) clique[ncl++] = blocks[i];
                }
                {
                    unsigned long long key = ((unsigned long long)prof[0] << 44)
                                           | ((unsigned long long)prof[1] << 33)
                                           | ((unsigned long long)prof[2] << 22)
                                           | ((unsigned long long)prof[3] << 11)
                                           | (unsigned long long)prof[4];
                    size_t hh = (size_t)((key * 0x9E3779B97F4A7C15ull) >> 50) & 8191;
                    while (prof_cnt[hh] && prof_key[hh] != key) hh = (hh + 1) & 8191;
                    prof_key[hh] = key; prof_cnt[hh]++;
                }
                f5_hist[prof[5]]++;
                d_hist[dcnt[m]]++;
                int bad = 0;
                if (ncl != 6 || prof[5] != 6 || prof[6] != 0) bad = 1;
                if (!bad)
                    for (int i = 0; i < 6 && !bad; i++)
                        for (int j = i + 1; j < 6 && !bad; j++)
                            if (__builtin_popcount(clique[i] & clique[j]) != 4) bad = 1;
                if (!bad) {
                    uint32_t u = 0;
                    for (int i = 0; i < 6 && !bad; i++) {
                        uint32_t tr = clique[i] & ~m;
                        if (__builtin_popcount(tr) != 3 || (u & tr)) bad = 1;
                        u |= tr;
                    }
                    if (!bad && u != (~m & allmask)) bad = 1;
                }
                if (!bad) {
                    for (int p = 0; p < n && !bad; p++) {
                        if (!(m >> p & 1)) { continue; }
                        int c = 0;
                        for (int i = 0; i < 6; i++) c += (clique[i] >> p & 1);
                        if (c != 5) bad = 1;
                    }
                }
                if (bad) structure_bad++;
                else {
                    uint32_t trips[6];
                    for (int i = 0; i < 6; i++) trips[i] = clique[i] & ~m;
                    for (int t = 0; t < ndodecads; t++) {
                        uint32_t d = dodecads[t];
                        if ((d & m) != m) continue;
                        for (int i = 0; i < 6; i++)
                            if (__builtin_popcount(d & trips[i]) != 1) { transversal_bad++; break; }
                    }
                }
            }
        });
        /* in-octad 6-sets: dodecad containment */
        for (int i = 0; i < nb; i++) {
            uint32_t b = blocks[i];
            for (uint32_t t6 = b; ; t6 = (t6 - 1) & b) {
                if (__builtin_popcount(t6) == 6) d_hist_in[dcnt[t6]]++;
                if (!t6) break;
            }
        }
    }

    /* ---- uniformity per layer --------------------------------------------------- */
    int move_uniform[32]; memset(move_uniform, -1, sizeof move_uniform);
    int mult_uniform[32]; memset(mult_uniform, -1, sizeof mult_uniform);
    for (int k = 0; k <= n; k++) {
        int mv = -1, uni = 1, mu = -1, muni = 1;
        for (int v = 0; v < 64; v++) if (move_hist[k][v]) { if (mv < 0) mv = v; else uni = 0; }
        for (int v = 0; v < 131072; v++) if (mult_hist[k][v]) { if (mu < 0) mu = v; else muni = 0; }
        if (uni) move_uniform[k] = mv;
        if (muni) mult_uniform[k] = mu;
    }

    /* ---- JSON output -------------------------------------------------------------- */
    FILE *o = fopen(argv[5], "w");
    if (!o) die("out");
    long long sc = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        int ok = 1;
        for (int i = 0; i < nb; i++)
            if (__builtin_popcount(m & blocks[i]) > s_cap) { ok = 0; break; }
        sc += ok;
    }
    fprintf(o, "{\n");
    fprintf(o, " \"s\": %d,\n \"n\": %d, \"blocks\": %d,\n", s_cap, n, nb);
    fprintf(o, " \"safe_total_recomputed\": %lld,\n", sc);
    fprintf(o, " \"root_grundy\": %d,\n", g[0]);
    fprintf(o, " \"code\": {\"weight_dist\": {");
    int first = 1;
    for (int w = 0; w < 32; w++)
        if (code_wd[w]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", w, code_wd[w]); first = 0; }
    fprintf(o, "}, \"dodecads\": %d},\n", ndodecads);
    fprintf(o, " \"layers\": [\n");
    first = 1;
    for (int k = 0; k <= n; k++) {
        if (!safe_by_k[k]) continue;
        fprintf(o, "%s  {\"k\": %d, \"safe\": %lld, \"terminal\": %lld, \"moves\": {",
                first ? "" : ",\n", k, safe_by_k[k], term_by_k[k]);
        first = 0;
        int f2 = 1;
        for (int v = 0; v < 64; v++)
            if (move_hist[k][v]) { fprintf(o, "%s\"%d\": %lld", f2 ? "" : ", ", v, move_hist[k][v]); f2 = 0; }
        fprintf(o, "}, \"g\": {");
        f2 = 1;
        for (int v = 0; v < 32; v++)
            if (gsize[k][v]) { fprintf(o, "%s\"%d\": %lld", f2 ? "" : ", ", v, gsize[k][v]); f2 = 0; }
        fprintf(o, "}}");
    }
    fprintf(o, "\n ],\n");
    fprintf(o, " \"move_uniform_per_k\": {");
    first = 1;
    for (int k = 0; k <= n; k++)
        if (safe_by_k[k]) { fprintf(o, "%s\"%d\": %d", first ? "" : ", ", k, move_uniform[k]); first = 0; }
    fprintf(o, "},\n \"mult_uniform_per_k\": {");
    first = 1;
    for (int k = 0; k <= n; k++)
        if (safe_by_k[k]) { fprintf(o, "%s\"%d\": %d", first ? "" : ", ", k, mult_uniform[k]); first = 0; }
    fprintf(o, "},\n \"mult_hist_per_k\": {");
    first = 1;
    for (int k = 0; k <= n; k++) {
        if (!safe_by_k[k]) continue;
        fprintf(o, "%s\"%d\": {", first ? "" : ", ", k);
        int f2 = 1;
        for (int v = 0; v < 131072; v++)
            if (mult_hist[k][v]) { fprintf(o, "%s\"%d\": %lld", f2 ? "" : ", ", v, mult_hist[k][v]); f2 = 0; }
        fprintf(o, "}");
        first = 0;
    }
    fprintf(o, "},\n");
    fprintf(o, " \"g_split_cells_k_mult\": %lld,\n \"g_split_cells_k_moves\": %lld,\n",
            gsplit_mult, gsplit_moves);
    fprintf(o, " \"terminals\": %lld,\n", nterm);
    fprintf(o, " \"terminal_popcount_hist\": {");
    first = 1;
    for (int k = 0; k < 32; k++)
        if (term_pc[k]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", k, term_pc[k]); first = 0; }
    fprintf(o, "},\n \"terminal_popcount_bad\": %lld,\n", term_pc_bad);
    if (s_cap == 5) {
        fprintf(o, " \"identification\": {\"family\": \"6-sets contained in no octad\",\n"
                   "  \"in_octad_six\": %lld,\n"
                   "  \"in_octad_containing_octads_hist\": {", inoct6_count);
        first = 1;
        for (int c = 0; c < 8; c++)
            if (inoct6_oct_hist[c]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", c, inoct6_oct_hist[c]); first = 0; }
        fprintf(o, "},\n  \"in_octad_unsafe\": %lld,\n"
                   "  \"terminals_inside_family_failure\": %lld,\n"
                   "  \"family_members_not_terminal\": %lld,\n"
                   "  \"family_members\": %lld},\n",
                inoct6_unsafe, term_not_predicted, predicted_not_term, family_members);
        fprintf(o, " \"terminal_structure\": {\n  \"f5_hist\": {");
        first = 1;
        for (int v = 0; v < 16; v++)
            if (f5_hist[v]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", v, f5_hist[v]); first = 0; }
        fprintf(o, "},\n  \"profile_hist_n0_n4\": {");
        first = 1;
        for (int z = 0; z < 8192; z++)
            if (prof_cnt[z]) {
                unsigned long long kk = prof_key[z];
                fprintf(o, "%s\"%llu,%llu,%llu,%llu,%llu\": %lld", first ? "" : ", ",
                        (kk >> 44) & 2047, (kk >> 33) & 2047, (kk >> 22) & 2047,
                        (kk >> 11) & 2047, kk & 2047, prof_cnt[z]);
                first = 0;
            }
        fprintf(o, "},\n  \"dodecad_hist\": {");
        first = 1;
        for (int v = 0; v < 32; v++)
            if (d_hist[v]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", v, d_hist[v]); first = 0; }
        fprintf(o, "},\n  \"dodecad_hist_in_octad\": {");
        first = 1;
        for (int v = 0; v < 32; v++)
            if (d_hist_in[v]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", v, d_hist_in[v]); first = 0; }
        fprintf(o, "},\n  \"structure_bad\": %lld, \"transversal_bad\": %lld},\n",
                structure_bad, transversal_bad);
    } else {
        fprintf(o, " \"identification\": {\"family\": \"all 4-point subsets (free game)\",\n"
                   "  \"family_members\": %lld,\n"
                   "  \"family_members_not_terminal\": %lld,\n"
                   "  \"terminals_outside_family\": %lld},\n",
                family_members, predicted_not_term, term_not_predicted);
    }
    fprintf(o, " \"lambda5_bad\": %lld,\n", lam5_bad);
    fprintf(o, " \"seven_set_coverage_hist\": {");
    first = 1;
    for (int v = 0; v < 16; v++)
        if (cov_hist[v]) { fprintf(o, "%s\"%d\": %lld", first ? "" : ", ", v, cov_hist[v]); first = 0; }
    fprintf(o, "}, \"seven_set_uncovered\": %lld\n", cov_uncovered);
    fprintf(o, "}\n");
    fclose(o);
    fprintf(stderr, "census done\n");
    return 0;
}
