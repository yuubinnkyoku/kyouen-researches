/*
 * stage2_intersect.c — W_24 s=7 全数検証 stage2（4 並列プロセス）
 *
 * (A) 極大 12-cap のドデカッド交差プロファイル（Task 4、新規構造分解）:
 *     各極大 12-cap M に対し全 2,576 ドデカッド D との交差 |M ∩ D| を全数計算し、
 *     最大交差 imax、最大交差を与えるドデカッド数 nmax、|M∩D| = 10/9/8 の個数、
 *     交差サイズ分布・クラス分解 census を出力する。
 *     先行事実: 極大 12-cap は d11 を含まない（d11 の 12-cap 拡大はすべて非極大、
 *     前 wave 全数）ゆえ imax ≤ 10 が従う（本プログラムで全数検証）。
 *
 * (B) stage1 の独立再計算（別手法・別プロセス）:
 *     - 極大 12-cap の定義による全数再列挙（safe ∧ 合法拡大なし — tf12/capbit
 *       を一切使わない）と stage1 のリストとの全マスク一致、
 *     - 非極大 12-cap リストの同様の再検証、
 *     - 極大 13-cap の独立再列挙（safe 13 = 30,912、すべて終端の全数再確認）、
 *     - 極大拡大プロファイルの独立再計算（マーキングではなく上位集合全列挙のみ）。
 *
 * 使い方:
 *   stage2_intersect board max12caps.bin nonmax12.bin part nparts out_json
 * マスク空間は (m >> 22) == part の 4 分割、極大 12-cap は添字 i % nparts == part。
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXBLOCKS 1024
#define NDOD 2576
#define NCAP 30912
#define NMAX12 1020096L
#define NNONMAX12 373520L

static int n = 24, nb;
static uint32_t blocks[MAXBLOCKS];
static int pc[32][MAXBLOCKS], npc[32];

static uint16_t *dcnt2;
static uint8_t *capbit2, *unsafeb2, *maxbit_def, *nonmaxbit_def, *maxbit_file, *nonmaxbit_file;
static uint32_t dodecs2[NDOD];

static inline int bittest(const uint8_t *b, uint32_t m) { return (b[m >> 3] >> (m & 7)) & 1; }
static inline void bitsetit(uint8_t *b, uint32_t m) { b[m >> 3] |= (uint8_t)(1u << (m & 7)); }

static inline int ok_add(uint32_t mask, int p) {
    for (int i = 0; i < npc[p]; i++)
        if (__builtin_popcount(mask & blocks[pc[p][i]]) >= 7) return 0;
    return 1;
}
static int is_safe_direct(uint32_t m) {
    for (int i = 0; i < nb; i++)
        if ((m & blocks[i]) == blocks[i]) return 0;
    return 1;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}
static double now_sec(void) { return (double)clock() / CLOCKS_PER_SEC; }

/* profile accumulation (same layout as stage1) */
#define KLO 9
#define KHI 12
#define NCLS 4
#define PAIRCAP 64
typedef struct { int s12, s13; long long cnt; } profpair;
static long long hist12[14][NCLS][512];
static long long hist13[14][NCLS][1408];
static long long popc[14][NCLS], sum12[14][NCLS], sum13[14][NCLS];
static profpair pairs[14 * NCLS * PAIRCAP];
static int npairs[14][NCLS];
static int pairs_overflow = 0, hist_overflow = 0;

static void accum(int k, int cls, int s12, int s13) {
    popc[k][cls]++;
    sum12[k][cls] += s12;
    sum13[k][cls] += s13;
    if (s12 < 512) hist12[k][cls][s12]++; else hist_overflow = 1;
    if (s13 < 1408) hist13[k][cls][s13]++; else hist_overflow = 1;
    int base = k * NCLS + cls;
    for (int i = 0; i < npairs[k][cls]; i++) {
        profpair *pr = &pairs[base * PAIRCAP + i];
        if (pr->s12 == s12 && pr->s13 == s13) { pr->cnt++; return; }
    }
    if (npairs[k][cls] >= PAIRCAP) { pairs_overflow++; return; }
    profpair *pr = &pairs[base * PAIRCAP + npairs[k][cls]];
    pr->s12 = s12; pr->s13 = s13; pr->cnt = 1;
    npairs[k][cls]++;
}

/* Task 4 accumulation */
static long long pairhist[16][4096];  /* [imax][nmax], nmax <= 2576 */
static long long ihist[16], histc[16];
static long long sumnmax = 0, sumc_total = 0;
static long long imax_ge11 = 0;
static uint64_t *tuples;
static long ntuples = 0;

int main(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "usage: %s board max12caps.bin nonmax12.bin part nparts out_json\n", argv[0]);
        return 2;
    }
    int part = atoi(argv[4]), nparts = atoi(argv[5]);
    double t0 = now_sec();

    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("board"); return 2; }
    if (fscanf(f, "%d %d", &n, &nb) != 2) return 2;
    for (int i = 0; i < nb; i++) {
        int k, p; if (fscanf(f, "%d", &k) != 1) return 2;
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { if (fscanf(f, "%d", &p) != 1) return 2; m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    memset(npc, 0, sizeof npc);
    for (int i = 0; i < nb; i++)
        for (int p = 0; p < n; p++)
            if (blocks[i] & (1u << p)) pc[p][npc[p]++] = i;

    /* Golay span (independent rebuild) */
    uint32_t piv[32]; memset(piv, 0, sizeof piv);
    for (int i = 0; i < nb; i++) {
        uint32_t x = blocks[i];
        while (x) { int hb = 31 - __builtin_clz(x); if (piv[hb]) x ^= piv[hb]; else { piv[hb] = x; break; } }
    }
    uint32_t basis[32]; int nbasis = 0;
    for (int i = 0; i < 32; i++) if (piv[i]) basis[nbasis++] = piv[i];
    static uint32_t span[4096]; int nspan = 0;
    span[nspan++] = 0;
    for (int i = 0; i < nbasis; i++) {
        int cur = nspan;
        for (int j = 0; j < cur; j++) span[nspan++] = span[j] ^ basis[i];
    }
    long long wdist[25] = {0};
    int ndod = 0;
    for (int i = 0; i < nspan; i++) {
        wdist[__builtin_popcount(span[i])]++;
        if (__builtin_popcount(span[i]) == 12) dodecs2[ndod++] = span[i];
    }
    if (nspan != 4096 || ndod != NDOD) { fprintf(stderr, "FATAL golay\n"); return 3; }

    /* arrays */
    dcnt2 = calloc(1u << 24, sizeof(uint16_t));
    capbit2 = calloc(1u << 21, 1);
    unsafeb2 = calloc(1u << 21, 1);
    maxbit_def = calloc(1u << 21, 1);
    nonmaxbit_def = calloc(1u << 21, 1);
    maxbit_file = calloc(1u << 21, 1);
    nonmaxbit_file = calloc(1u << 21, 1);
    tuples = malloc(NMAX12 * sizeof(uint64_t));
    if (!dcnt2 || !capbit2 || !unsafeb2 || !maxbit_def || !nonmaxbit_def || !maxbit_file ||
        !nonmaxbit_file || !tuples) { fprintf(stderr, "OOM\n"); return 2; }

    /* unsafeb2: octad supersets of sizes 8..13 (added <= 5 points) */
    for (int i = 0; i < nb; i++) {
        uint32_t O = blocks[i];
        int comp[16], nc = 0;
        for (int p = 0; p < n; p++) if (!(O & (1u << p))) comp[nc++] = p;
        for (int a = 0; a < nc; a++) {
            uint32_t m1 = O | (1u << comp[a]);
            bitsetit(unsafeb2, m1);
            for (int b = a + 1; b < nc; b++) {
                uint32_t m2 = m1 | (1u << comp[b]);
                bitsetit(unsafeb2, m2);
                for (int c = b + 1; c < nc; c++) {
                    uint32_t m3 = m2 | (1u << comp[c]);
                    bitsetit(unsafeb2, m3);
                    for (int d = c + 1; d < nc; d++) {
                        uint32_t m4 = m3 | (1u << comp[d]);
                        bitsetit(unsafeb2, m4);
                        for (int e = d + 1; e < nc; e++)
                            bitsetit(unsafeb2, m4 | (1u << comp[e]));
                    }
                }
            }
        }
    }
    /* dcnt2: all dodecad subsets */
    for (int i = 0; i < ndod; i++) {
        uint32_t D = dodecs2[i];
        for (uint32_t s = D; s; s = (s - 1) & D) dcnt2[s]++;
        dcnt2[0]++;
    }

    /* independent 13-cap enumeration via unsafeb2 + full terminality check */
    static uint32_t caps2[NCAP];
    int ncaps2 = 0;
    long sample13_direct = 0, sample13_mismatch = 0;
    for (uint32_t m = 0; m <= (1u << n) - 1; m++) {
        if (__builtin_popcount(m) != 13) continue;
        int safe = !bittest(unsafeb2, m);
        if ((m % 8191u) == (uint32_t)part) {
            sample13_direct++;
            if (safe != is_safe_direct(m)) sample13_mismatch++;
        }
        if (!safe) continue;
        bitsetit(capbit2, m);
        caps2[ncaps2++] = m;
    }
    if (ncaps2 != NCAP) { fprintf(stderr, "FATAL caps2 %d\n", ncaps2); return 3; }
    long caps_nonmax13 = 0;
    for (int i = 0; i < ncaps2; i++) {
        uint32_t c = caps2[i];
        for (int p = 0; p < n; p++) {
            if (c & (1u << p)) continue;
            if (ok_add(c, p)) { caps_nonmax13++; break; }
        }
    }

    /* ---- read stage1 lists; part 0 validates counts/order/popcounts ---- */
    uint32_t *max12arr = malloc(NMAX12 * 4), *nonmaxarr = malloc(NNONMAX12 * 4);
    if (!max12arr || !nonmaxarr) { fprintf(stderr, "OOM\n"); return 2; }
    FILE *fm = fopen(argv[2], "rb");
    if (fread(max12arr, 4, NMAX12, fm) != NMAX12) { fprintf(stderr, "FATAL max12caps size\n"); return 3; }
    fclose(fm);
    FILE *fn = fopen(argv[3], "rb");
    if (fread(nonmaxarr, 4, NNONMAX12, fn) != NNONMAX12) { fprintf(stderr, "FATAL nonmax12 size\n"); return 3; }
    fclose(fn);
    long max_order_bad = 0, nonmax_order_bad = 0, max_pc_bad = 0, nonmax_pc_bad = 0;
    for (long i = 0; i < NMAX12; i++) {
        bitsetit(maxbit_file, max12arr[i]);
        if (__builtin_popcount(max12arr[i]) != 12) max_pc_bad++;
        if (i && max12arr[i] <= max12arr[i - 1]) max_order_bad++;
    }
    for (long i = 0; i < NNONMAX12; i++) {
        bitsetit(nonmaxbit_file, nonmaxarr[i]);
        if (__builtin_popcount(nonmaxarr[i]) != 12) nonmax_pc_bad++;
        if (i && nonmaxarr[i] <= nonmaxarr[i - 1]) nonmax_order_bad++;
    }

    /* ---- definitional 12-scan (full, per part; no tf12/capbit used) ---- */
    long defmax_total = 0, defnonmax_total = 0, nsafe12 = 0, nunsafe12 = 0;
    long sample_direct = 0, sample_mismatch = 0;
    long max_xor_bad = 0, nonmax_xor_bad = 0;
    for (uint32_t m = 0; m <= (1u << n) - 1; m++) {
        if (__builtin_popcount(m) != 12) continue;
        int safe = !bittest(unsafeb2, m);
        if ((m % 9679u) == (uint32_t)part) {
            sample_direct++;
            if (safe != is_safe_direct(m)) sample_mismatch++;
        }
        if (!safe) { nunsafe12++; continue; }
        nsafe12++;
        int hasext = 0;
        for (int p = 0; p < n && !hasext; p++)
            if (!(m & (1u << p)) && ok_add(m, p)) hasext = 1;
        if (!hasext) { bitsetit(maxbit_def, m); defmax_total++; }
        else { bitsetit(nonmaxbit_def, m); defnonmax_total++; }
    }
    /* full XOR comparison against the stage1 lists (redundant across parts, symmetric) */
    for (uint32_t m = 0; m <= (1u << n) - 1; m++) {
        if (__builtin_popcount(m) != 12) continue;
        if (bittest(maxbit_def, m) != bittest(maxbit_file, m)) max_xor_bad++;
        if (bittest(nonmaxbit_def, m) != bittest(nonmaxbit_file, m)) nonmax_xor_bad++;
    }

    /* ---- dodecad k=12 extras (part 0) ---- */
    long dod_bad = 0, dod_add_hist[64] = {0};
    if (part == 0) {
        for (int i = 0; i < ndod; i++) {
            uint32_t D = dodecs2[i];
            int addable = 0, childcap = 0;
            for (int p = 0; p < n; p++) {
                if (D & (1u << p)) continue;
                if (ok_add(D, p)) { addable++; if (bittest(capbit2, D | (1u << p))) childcap++; }
            }
            dod_add_hist[addable < 64 ? addable : 63]++;
            /* children are exactly the caps containing D; all terminal => G = mex{0} = 1 */
            if (addable != 12 || childcap != 12) dod_bad++;
        }
    }

    /* ---- Task 4: dodecad intersection profiles (entry i % nparts == part) ---- */
    for (long i = part; i < NMAX12; i += nparts) {
        uint32_t M = max12arr[i];
        int imax = 0, nmax = 0, n10 = 0, n9 = 0, n8 = 0;
        long long sumc = 0;
        for (int j = 0; j < ndod; j++) {
            int c = __builtin_popcount(M & dodecs2[j]);
            sumc += c;
            if (c > imax) { imax = c; nmax = 1; }
            else if (c == imax) nmax++;
            if (c == 10) n10++; else if (c == 9) n9++; else if (c == 8) n8++;
            histc[c <= 15 ? c : 15]++;
        }
        if (imax >= 11) imax_ge11++;
        ihist[imax <= 15 ? imax : 15]++;
        pairhist[imax <= 15 ? imax : 15][nmax <= 4095 ? nmax : 4095]++;
        sumnmax += nmax;
        sumc_total += sumc;
        uint64_t t = ((uint64_t)(imax & 15) << 48) | ((uint64_t)(nmax & 4095) << 36) |
                     ((uint64_t)(n10 & 4095) << 24) | ((uint64_t)(n9 & 4095) << 12) | (uint64_t)(n8 & 4095);
        tuples[ntuples++] = t;
    }

    /* ---- profile recompute (quarter m >> 22 == part), enumeration only ---- */
    uint32_t qlo = (uint32_t)part << 22, qhi = qlo + (1u << 22);
    for (uint32_t m = qlo; m < qhi; m++) {
        int k = __builtin_popcount(m);
        if (k < KLO || k > KHI) continue;
        int comp[24], nc = 0;
        for (int p = 0; p < n; p++) if (!(m & (1u << p))) comp[nc++] = p;
        int s12e = 0, s13e = 0;
        if (k == 12) {
            s12e = bittest(maxbit_def, m) ? 1 : 0;
            for (int a = 0; a < nc; a++) if (bittest(capbit2, m | (1u << comp[a]))) s13e++;
        } else if (k == 11) {
            for (int a = 0; a < nc; a++) if (bittest(maxbit_def, m | (1u << comp[a]))) s12e++;
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                if (bittest(capbit2, m | (1u << comp[a]) | (1u << comp[b]))) s13e++;
        } else if (k == 10) {
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                if (bittest(maxbit_def, m | (1u << comp[a]) | (1u << comp[b]))) s12e++;
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++)
                    if (bittest(capbit2, m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]))) s13e++;
        } else {
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++)
                    if (bittest(maxbit_def, m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]))) s12e++;
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++)
                    for (int d = c + 1; d < nc; d++)
                        if (bittest(capbit2, m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]) | (1u << comp[d]))) s13e++;
        }
        int safe = !bittest(unsafeb2, m);
        if (!safe) continue;
        int cls;
        if (k == 12) cls = dcnt2[m] ? 0 : (bittest(maxbit_def, m) ? 3 : (bittest(nonmaxbit_def, m) ? 2 : -1));
        else cls = dcnt2[m] ? 0 : 1;
        if (cls < 0) { fprintf(stderr, "FATAL class\n"); return 3; }
        accum(k, cls, s12e, s13e);
    }

    /* ---- RLE of tuples ---- */
    qsort(tuples, ntuples, sizeof(uint64_t), cmp_u64);
    long nclasses = 0;
    long cap_classes = 0;
    for (long i = 0; i < ntuples; i++) {
        if (i == 0 || tuples[i] != tuples[i - 1]) nclasses++;
    }
    uint64_t *utuples = malloc((nclasses > 0 ? nclasses : 1) * 16);
    long long *ucounts = malloc((nclasses > 0 ? nclasses : 1) * 8);
    if (!utuples || !ucounts) { fprintf(stderr, "OOM\n"); return 2; }
    long w = 0;
    for (long i = 0; i < ntuples; i++) {
        if (i == 0 || tuples[i] != tuples[i - 1]) {
            utuples[w] = tuples[i];
            ucounts[w] = 1;
            w++;
        } else ucounts[w - 1]++;
    }
    cap_classes = w;
    (void)cap_classes;

    /* ---- JSON ---- */
    FILE *fo = fopen(argv[6], "w");
    fprintf(fo, "{\n  \"stage\": 2, \"part\": %d, \"nparts\": %d,\n", part, nparts);
    fprintf(fo, "  \"weight_distribution\": {");
    int first = 1;
    for (int w2 = 0; w2 <= 24; w2++) if (wdist[w2]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", w2, wdist[w2]); first = 0; }
    fprintf(fo, "},\n");
    fprintf(fo, "  \"caps2\": %d, \"caps_nonmax13\": %ld,\n", ncaps2, caps_nonmax13);
    fprintf(fo, "  \"bitmap13_sample\": %ld, \"bitmap13_mismatch\": %ld,\n", sample13_direct, sample13_mismatch);
    fprintf(fo, "  \"lists\": {\"max_order_bad\": %ld, \"max_pc_bad\": %ld, \"nonmax_order_bad\": %ld, \"nonmax_pc_bad\": %ld},\n",
            max_order_bad, max_pc_bad, nonmax_order_bad, nonmax_pc_bad);
    fprintf(fo, "  \"defscan\": {\"safe12\": %ld, \"unsafe12\": %ld, \"defmax\": %ld, \"defnonmax\": %ld,\n", nsafe12, nunsafe12, defmax_total, defnonmax_total);
    fprintf(fo, "    \"bitmap12_sample\": %ld, \"bitmap12_mismatch\": %ld, \"max_xor_bad\": %ld, \"nonmax_xor_bad\": %ld},\n",
            sample_direct, sample_mismatch, max_xor_bad, nonmax_xor_bad);
    fprintf(fo, "  \"dodecad_extras\": {\"add_hist\": {\"12\": %ld}, \"bad\": %ld},\n", dod_add_hist[12], dod_bad);
    fprintf(fo, "  \"task4_part\": {\"caps_processed\": %ld, \"imax_ge11\": %lld, \"sum_nmax\": %lld, \"sum_inter\": %lld,\n",
            ntuples, imax_ge11, sumnmax, sumc_total);
    fprintf(fo, "    \"ihist\": {");
    first = 1;
    for (int v = 0; v < 16; v++) if (ihist[v]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", v, ihist[v]); first = 0; }
    fprintf(fo, "}, \"histc\": {");
    first = 1;
    for (int v = 0; v < 16; v++) if (histc[v]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", v, histc[v]); first = 0; }
    fprintf(fo, "}, \"pairhist\": [");
    first = 1;
    for (int a = 0; a < 16; a++) for (int b = 0; b < 4096; b++)
        if (pairhist[a][b]) { fprintf(fo, "%s{\"imax\": %d, \"nmax\": %d, \"cnt\": %lld}", first ? "" : ", ", a, b, pairhist[a][b]); first = 0; }
    fprintf(fo, "]},\n");
    fprintf(fo, "  \"classes\": [");
    for (long i = 0; i < w; i++) {
        uint64_t t = utuples[i];
        fprintf(fo, "%s{\"imax\": %d, \"nmax\": %d, \"n10\": %d, \"n9\": %d, \"n8\": %d, \"cnt\": %lld}",
                i ? ", " : "",
                (int)(t >> 48), (int)((t >> 36) & 4095), (int)((t >> 24) & 4095),
                (int)((t >> 12) & 4095), (int)(t & 4095), ucounts[i]);
    }
    fprintf(fo, "],\n");
    fprintf(fo, "  \"profiles\": [\n");
    int prof_first = 1;
    for (int k = KLO; k <= KHI; k++)
        for (int cls = 0; cls < NCLS; cls++) {
            if (!popc[k][cls] && !npairs[k][cls]) continue;
            const char *names[4] = {"dodecad", "nondodecad", "nonmax_nondodecad", "maximal"};
            fprintf(fo, "    %s{\"k\": %d, \"class\": \"%s\", \"pop\": %lld, \"sum12\": %lld, \"sum13\": %lld,\n",
                    prof_first ? "" : ",\n", k, names[cls], popc[k][cls], sum12[k][cls], sum13[k][cls]);
            prof_first = 0;
            fprintf(fo, "     \"hist12\": {");
            first = 1;
            for (int v = 0; v < 512; v++) if (hist12[k][cls][v]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", v, hist12[k][cls][v]); first = 0; }
            fprintf(fo, "}, \"hist13\": {");
            first = 1;
            for (int v = 0; v < 1408; v++) if (hist13[k][cls][v]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", v, hist13[k][cls][v]); first = 0; }
            fprintf(fo, "}, \"pairs\": [");
            for (int i = 0; i < npairs[k][cls]; i++) {
                profpair *pr = &pairs[(k * NCLS + cls) * PAIRCAP + i];
                fprintf(fo, "%s{\"12\": %d, \"13\": %d, \"cnt\": %lld}", i ? ", " : "", pr->s12, pr->s13, pr->cnt);
            }
            fprintf(fo, "]}\n");
        }
    fprintf(fo, "  ],\n  \"pairs_overflow\": %d, \"hist_overflow\": %d,\n", pairs_overflow, hist_overflow);
    fprintf(fo, "  \"seconds\": %.2f\n}\n", now_sec() - t0);
    fclose(fo);
    fprintf(stderr, "stage2 part %d done: caps %d defmax %ld xor_bad %ld/%ld task4 %ld classes %ld (%.1fs)\n",
            part, ncaps2, defmax_total, max_xor_bad, nonmax_xor_bad, ntuples, w, now_sec() - t0);
    free(max12arr); free(nonmaxarr); free(tuples); free(utuples); free(ucounts);
    return 0;
}
