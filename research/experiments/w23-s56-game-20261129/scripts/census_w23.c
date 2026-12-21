/* Full census of Golay-code family membership vs Grundy for the W_23
 * s-parameter kyouen games (s = 4, 5, 6), port of the census methodology of
 * census_w24_s6.c (design-parity-census-20261129, K1382) / census.c
 * (w24-s7-size-ladder-20261128, K1350).
 *
 * Board: board_w23.txt (n=23, 253 heptads of the 4-(23,7,1) design = weight-7
 * words of the punctured Golay code [23,12,7]).  The DP (grundy_dp_full.c)
 * established:
 *   s=4: SAFE 57,961,  terminals 506 (all size 8),  G = k mod 2
 *   s=5: SAFE 727,928, terminals 8,878 (9: 7,590 / 11: 1,288), G = (k+1) mod 2
 *   s=6: SAFE 4,211,048, terminals 16,997 (12: 16,744 / 16: 253), G = k mod 2
 *
 * This tool answers, at mask level over all 2^23 masks:
 *   - the [23,12,7] code span and its weight distribution (expect
 *     {7:253, 8:506, 11:1288, 12:1288, 15:506, 16:253, 23:1});
 *   - exact terminal-type identification (mask-set equality):
 *       s=4: terminals == weight-8 words (506);
 *       s=5: terminals == {octad+point (7,590)} disjoint {weight-11 words (1,288)};
 *       s=6: terminals == {dodecads (1,288)} + {cododecad+1 (15,456)} + {weight-16 words (253)};
 *   - multiplicity histograms per safe mask: number of weight-8 / 11 / 12 / 16
 *     words containing it, number of terminal caps containing it, number of
 *     weight-8 words it contains, cross-tabulated by (k, G);
 *   - reachable terminal types per safe position (union over all legal plays,
 *     descending-k DP) cross-tabulated by (k, G, class);
 *   - legal move counts per (k, G, class): all children of a position have the
 *     same G (parity law), so mex is forced and the profile is the move count.
 *
 * Single-threaded (shared-machine load cap: max 4 workers).
 *
 * Build:  gcc -O2 -o census_w23 census_w23.c
 * Run:    ./census_w23 board.txt s grundy.bin term.bin out.json
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 23, nb, s_cap;
static uint32_t blocks[1024];
static uint32_t allmask;

static uint32_t fam8[600], fam11[1300], fam12[1300], fam16[300];
static int n8, n11, n12, n16;
static uint16_t *mult8, *mult11, *mult12, *multT;
static uint8_t *mult16, *cnt8;
static uint8_t *gd, *tm, *reach;
static uint8_t *is_w11, *is_dodec, *is_cododp, *is_w16, *is_octp, *is_w8w;

static long long xkg[24][4];
static long long xkg_sig[24][4][16];
static long long xkg_m8[24][4][17];
static long long xkg_m11[24][4][17];
static long long xkg_m12[24][4][17];
static long long xkg_m16[24][4][9];
static long long xkg_mT[24][4][17];
static long long xkg_c8[24][4][17];
static long long xkg_moves[24][4][16][34];
static long long xkg_reach[24][4][16][8];
static long long term_type[8];
static long long term_not_any_fam, term_multi_type;
static long long w8_not_term, w11_not_term, octp_not_term;
static long long dodec_not_term, cododp_not_term, w16_not_term;
static long long nterm_total;

static void die(const char *msg) { fprintf(stderr, "FATAL %s\n", msg); exit(3); }

/* enumerate all masks of popcount k in increasing order */
static void foreach_k(int k, void (*f)(uint32_t)) {
    if (k == 0) { f(0); return; }
    uint32_t m = (1u << k) - 1;
    uint32_t lim = allmask;
    while (m <= lim && !(m & (1u << n))) {
        f(m);
        uint32_t c = m & -m, r = m + c;
        if (r == 0) break;
        m = r | (((r ^ m) >> 2) / c);
    }
}

static void process_mask(uint32_t m) {
    if (gd[m] == 0xFF) return;
    int k = __builtin_popcount(m);
    int g = gd[m];
    if (g > 3) die("grundy > 3");
    int moves = 0;
    uint8_t r = 0;
    if (tm[m]) {
        nterm_total++;
        int t = 0;
        if (s_cap == 4) { if (is_w8w[m]) t = 1; }
        else if (s_cap == 5) { if (is_octp[m]) t |= 1; if (is_w11[m]) t |= 2; }
        else if (s_cap == 6) { if (is_dodec[m]) t |= 1; if (is_cododp[m]) t |= 2; if (is_w16[m]) t |= 4; }
        if (!t) term_not_any_fam++;
        if (s_cap == 6 && (t & 1) && (t & 2)) term_multi_type++;
        reach[m] = (uint8_t)t;
        term_type[t]++;
        r = (uint8_t)t;
    } else {
        for (int p = 0; p < n; p++) {
            if (m & (1u << p)) continue;
            int legal = 1;
            for (int i = 0; i < nb; i++)
                if ((blocks[i] & (1u << p)) && __builtin_popcount(m & blocks[i]) >= s_cap) { legal = 0; break; }
            if (!legal) continue;
            moves++;
            r |= reach[m | (1u << p)];
        }
        reach[m] = r;
    }
    int c8 = 0;
    for (int i = 0; i < n8; i++) if ((m & fam8[i]) == fam8[i]) c8++;
    int sig = (mult11[m] > 0) | ((mult12[m] > 0) << 1) | ((mult16[m] > 0) << 2) | ((c8 > 0) << 3);
    xkg[k][g]++;
    xkg_sig[k][g][sig]++;
    xkg_m8[k][g][mult8[m] > 16 ? 16 : mult8[m]]++;
    xkg_m11[k][g][mult11[m] > 16 ? 16 : mult11[m]]++;
    xkg_m12[k][g][mult12[m] > 16 ? 16 : mult12[m]]++;
    xkg_m16[k][g][mult16[m] > 8 ? 8 : mult16[m]]++;
    xkg_mT[k][g][multT[m] > 16 ? 16 : multT[m]]++;
    xkg_c8[k][g][c8 > 16 ? 16 : c8]++;
    xkg_moves[k][g][sig][moves > 33 ? 33 : moves]++;
    xkg_reach[k][g][sig][r > 7 ? 7 : r]++;
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s board.txt s grundy.bin term.bin out.json\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) die("board");
    if (fscanf(f, "%d %d", &n, &nb) != 2) die("board header");
    for (int i = 0; i < nb; i++) {
        int k, p; if (fscanf(f, "%d", &k) != 1) die("block len");
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { if (fscanf(f, "%d", &p) != 1) die("block pt"); m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    s_cap = atoi(argv[2]);
    allmask = (1u << n) - 1;
    if (n != 23 || nb != 253) die("board is not W23");

    /* Golay span from heptads */
    uint32_t piv[32]; memset(piv, 0, sizeof piv);
    for (int i = 0; i < nb; i++) {
        uint32_t x = blocks[i];
        while (x) { int hb = 31 - __builtin_clz(x); if (piv[hb]) x ^= piv[hb]; else { piv[hb] = x; break; } }
    }
    uint32_t basis[32]; int nbasis = 0;
    for (int i = 0; i < 32; i++) if (piv[i]) basis[nbasis++] = piv[i];
    static uint32_t span[8192]; int nspan = 0;
    span[nspan++] = 0;
    for (int i = 0; i < nbasis; i++) {
        int cur = nspan;
        for (int j = 0; j < cur; j++) span[nspan++] = span[j] ^ basis[i];
    }
    long long wdist[25]; memset(wdist, 0, sizeof wdist);
    for (int i = 0; i < nspan; i++) wdist[__builtin_popcount(span[i])]++;
    fprintf(stderr, "span %d, weights 7:%lld 8:%lld 11:%lld 12:%lld 15:%lld 16:%lld 23:%lld\n",
            nspan, wdist[7], wdist[8], wdist[11], wdist[12], wdist[15], wdist[16], wdist[23]);
    if (nspan != 4096 || wdist[7] != 253 || wdist[8] != 506 || wdist[11] != 1288 ||
        wdist[12] != 1288 || wdist[15] != 506 || wdist[16] != 253 || wdist[23] != 1)
        die("golay span");
    n8 = n11 = n12 = n16 = 0;
    for (int i = 0; i < nspan; i++) {
        int w = __builtin_popcount(span[i]);
        if (w == 8) fam8[n8++] = span[i];
        else if (w == 11) fam11[n11++] = span[i];
        else if (w == 12) fam12[n12++] = span[i];
        else if (w == 16) fam16[n16++] = span[i];
    }

    gd = malloc(1ull << n); tm = malloc(1ull << n); reach = calloc(1ull << n, 1);
    mult8 = calloc(1ull << n, sizeof(uint16_t));
    mult11 = calloc(1ull << n, sizeof(uint16_t));
    mult12 = calloc(1ull << n, sizeof(uint16_t));
    multT = calloc(1ull << n, sizeof(uint16_t));
    mult16 = calloc(1ull << n, 1);
    cnt8 = calloc(1ull << n, 1);
    is_w11 = calloc(1ull << n, 1); is_dodec = calloc(1ull << n, 1);
    is_cododp = calloc(1ull << n, 1); is_w16 = calloc(1ull << n, 1);
    is_octp = calloc(1ull << n, 1); is_w8w = calloc(1ull << n, 1);
    if (!gd || !tm || !reach || !mult8 || !mult11 || !mult12 || !multT ||
        !mult16 || !cnt8 || !is_w11 || !is_dodec || !is_cododp || !is_w16 ||
        !is_octp || !is_w8w) die("oom");
    FILE *fg = fopen(argv[3], "rb"); if (!fg) die("grundy");
    if (fread(gd, 1, 1ull << n, fg) != (1ull << n)) die("grundy size");
    fclose(fg);
    FILE *ft = fopen(argv[4], "rb"); if (!ft) die("term");
    if (fread(tm, 1, 1ull << n, ft) != (1ull << n)) die("term size");
    fclose(ft);

    /* superset multiplicities: for each word, increment all its subsets */
    for (int i = 0; i < n8; i++)
        for (uint32_t s = fam8[i]; ; s = (s - 1) & fam8[i]) { mult8[s]++; if (!s) break; }
    for (int i = 0; i < n11; i++) {
        is_w11[fam11[i]] = 1;
        for (uint32_t s = fam11[i]; ; s = (s - 1) & fam11[i]) { mult11[s]++; if (!s) break; }
    }
    for (int i = 0; i < n12; i++) {
        is_dodec[fam12[i]] = 1;
        for (uint32_t s = fam12[i]; ; s = (s - 1) & fam12[i]) { mult12[s]++; if (!s) break; }
    }
    for (int i = 0; i < n16; i++) {
        is_w16[fam16[i]] = 1;
        for (uint32_t s = fam16[i]; ; s = (s - 1) & fam16[i]) { mult16[s]++; if (!s) break; }
    }
    for (int i = 0; i < n8; i++) is_w8w[fam8[i]] = 1;
    /* terminal bitmap family members */
    long long cododp_total = 0, octp_total = 0;
    if (s_cap == 6) {
        for (int i = 0; i < n11; i++) {
            uint32_t A = fam11[i], D = allmask ^ A;
            for (int p = 0; p < n; p++) if (D & (1u << p)) { is_cododp[A | (1u << p)] = 1; cododp_total++; }
        }
    }
    if (s_cap == 5) {
        for (int i = 0; i < n8; i++) {
            uint32_t O = fam8[i], out = allmask ^ O;
            for (int p = 0; p < n; p++) if (out & (1u << p)) { is_octp[O | (1u << p)] = 1; octp_total++; }
        }
    }
    /* multT: terminal-superset multiplicity (mark subsets of every terminal) */
    long long nterm_mark = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (!tm[m]) continue;
        nterm_mark++;
        for (uint32_t s = m; ; s = (s - 1) & m) { multT[s]++; if (!s) break; }
    }
    fprintf(stderr, "families w8 %d w11 %d w12 %d w16 %d cododp %lld octp %lld terminals %lld\n",
            n8, n11, n12, n16, cododp_total, octp_total, nterm_mark);

    /* descending-k DP for reach + cross-tabs */
    for (int k = n; k >= 0; k--) foreach_k(k, process_mask);

    /* family member vs terminal cross checks over all safe masks */
    for (uint32_t m = 0; m <= allmask; m++) {
        if (gd[m] == 0xFF) continue;
        if (s_cap == 4) { if (is_w8w[m] && !tm[m]) w8_not_term++; }
        else if (s_cap == 5) {
            if (is_w11[m] && !tm[m]) w11_not_term++;
            if (is_octp[m] && !tm[m]) octp_not_term++;
        } else if (s_cap == 6) {
            if (is_dodec[m] && !tm[m]) dodec_not_term++;
            if (is_cododp[m] && !tm[m]) cododp_not_term++;
            if (is_w16[m] && !tm[m]) w16_not_term++;
        }
    }

    FILE *fo = fopen(argv[5], "w");
    if (!fo) die("out");
    fprintf(fo, "{\n");
    fprintf(fo, " \"s\": %d, \"n\": %d, \"nb\": %d,\n", s_cap, n, nb);
    fprintf(fo, " \"span\": %d, \"weights\": {\"7\": %lld, \"8\": %lld, \"11\": %lld, \"12\": %lld, \"15\": %lld, \"16\": %lld, \"23\": %lld},\n",
            nspan, wdist[7], wdist[8], wdist[11], wdist[12], wdist[15], wdist[16], wdist[23]);
    fprintf(fo, " \"family_counts\": {\"w8\": %d, \"w11\": %d, \"w12\": %d, \"w16\": %d, \"cododecad_plus_1\": %lld, \"octad_plus_point\": %lld},\n",
            n8, n11, n12, n16, cododp_total, octp_total);
    fprintf(fo, " \"terminals_total\": %lld,\n", nterm_total);
    fprintf(fo, " \"terminal_type_counts\": {\"unidentified\": %lld, \"type1\": %lld, \"type2\": %lld, \"type4\": %lld},\n",
            term_type[0], term_type[1], term_type[2], term_type[4]);
    fprintf(fo, " \"checks\": {\"term_not_any_fam\": %lld, \"term_multi_type\": %lld, \"w8_not_term\": %lld, \"w11_not_term\": %lld, \"octp_not_term\": %lld, \"dodec_not_term\": %lld, \"cododp_not_term\": %lld, \"w16_not_term\": %lld},\n",
            term_not_any_fam, term_multi_type, w8_not_term, w11_not_term, octp_not_term,
            dodec_not_term, cododp_not_term, w16_not_term);
#define EMIT(name, arr, C) do { \
    fprintf(fo, " \"%s\": [", name); \
    int _first = 1; \
    for (int k = 0; k <= n; k++) for (int g = 0; g < 4; g++) for (int c = 0; c < C; c++) \
        if (arr[k][g][c]) { \
            fprintf(fo, "%s[%d,%d,%d,%lld]", _first ? "" : ",", k, g, c, arr[k][g][c]); \
            _first = 0; \
        } \
    fprintf(fo, "],\n"); \
} while (0)
    fprintf(fo, " \"xkg\": [");
    {
        int _first = 1;
        for (int k = 0; k <= n; k++) for (int g = 0; g < 4; g++)
            if (xkg[k][g]) {
                fprintf(fo, "%s[%d,%d,%lld]", _first ? "" : ",", k, g, xkg[k][g]);
                _first = 0;
            }
    }
    fprintf(fo, "],\n");
    EMIT("xkg_sig", xkg_sig, 16);
    EMIT("xkg_m8", xkg_m8, 17);
    EMIT("xkg_m11", xkg_m11, 17);
    EMIT("xkg_m12", xkg_m12, 17);
    EMIT("xkg_m16", xkg_m16, 9);
    EMIT("xkg_mT", xkg_mT, 17);
    EMIT("xkg_c8", xkg_c8, 17);
#undef EMIT
    fprintf(fo, " \"xkg_moves\": [");
    {
        int _first = 1;
        for (int k = 0; k <= n; k++) for (int g = 0; g < 4; g++) for (int c = 0; c < 16; c++)
            for (int mv = 0; mv < 34; mv++)
                if (xkg_moves[k][g][c][mv]) {
                    fprintf(fo, "%s[%d,%d,%d,%d,%lld]", _first ? "" : ",", k, g, c, mv, xkg_moves[k][g][c][mv]);
                    _first = 0;
                }
    }
    fprintf(fo, "],\n");
    fprintf(fo, " \"xkg_reach\": [");
    {
        int _first = 1;
        for (int k = 0; k <= n; k++) for (int g = 0; g < 4; g++) for (int c = 0; c < 16; c++)
            for (int r = 0; r < 8; r++)
                if (xkg_reach[k][g][c][r]) {
                    fprintf(fo, "%s[%d,%d,%d,%d,%lld]", _first ? "" : ",", k, g, c, r, xkg_reach[k][g][c][r]);
                    _first = 0;
                }
    }
    fprintf(fo, "]\n}\n");
    fclose(fo);
    fprintf(stderr, "census done: terminals %lld, unidentified %lld\n", nterm_total, term_not_any_fam);
    return 0;
}
