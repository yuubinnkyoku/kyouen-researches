/*
 * stage1_max12.c — W_24 s=7 全数検証 stage1
 *
 * 極大 12-cap 全列挙（Task 1）、非極大 12-cap の構造分解と
 * (d11, 13-cap) 対 → 12-cap 全単射（Task 3）、
 * サイズ 9-13 各層の極大拡大プロファイル（Task 2、包含の意味）、
 * ドデカッド自身（k=12）の全数検査、d11 の拡大監査。
 *
 * 規約（s=7 ゲーム、fullcheck.c / census.c と同一）:
 *   局面が safe ⟺ すべての octad と高々 7 点で交わる（= octad を含まない）。
 *   safe 13-点集合はすべて終端（本プログラムが全数検証する）。
 *   よって safe 12-マスク M について:
 *     M が極大 12-cap ⟺ M はどの極大 13-cap の 12-部分集合でもない（¬tf12）。
 * プロファイルの定義（K1349 / 84-84 監査と同一）:
 *   12 側 = #{極大 12-cap M : S ⊆ M}、13 側 = #{極大 13-cap M : S ⊆ M}。
 *   k=11 では「包含される極大 12-cap」と「1 点拡大が極大 12-cap」が一致する。
 *   k=12 では M 自身のみが候補（極大なら 1、非極大なら 0）。
 *
 * 2 つの独立手法で各プロファイルを全数計算し全マスクで照合:
 *   (a) sup12m: 各極大 12-cap のサイズ 9-12 部分集合への多重度マーキング
 *   (b) sup12e: 各マスクの 12-上位集合全列挙（maximal ⟺ safe ∧ ¬tf12）
 *       sup13e: 各マスクの 13-上位集合全列挙（capbit）
 *   に対して (a') tcnt: 各極大 13-cap のサイズ 9-13 部分集合マーキング
 *   の 2 組。不一致は 1 件も許さない。
 *
 * 出力（output/）:
 *   max12caps.bin   極大 12-cap 昇順 u32 LE（期待 1,020,096 個）
 *   nonmax12.bin    非極大 safe 12-マスク昇順 u32 LE（期待 373,520 個）
 *   max13caps.txt   極大 13-cap 30,912（python チェッカ用）
 *   dodecads.txt    ドデカッド 2,576（python チェッカ用）
 *   stage1_summary.json
 *
 * 単一プロセス（共有マシンの負荷上限 4 のうち stage2 が 4 使用するため）。
 * Build: gcc -O2 -o stage1_max12.exe stage1_max12.c
 * Run:   ./stage1_max12.exe <board_w24.txt>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXBLOCKS 1024
#define NDOD 2576
#define NCAP 30912
#define ND11 30912
#define NMAX12 1020096L
#define NNONMAX12 373520L

static int n = 24, nb;
static uint32_t blocks[MAXBLOCKS];
static int pc[32][MAXBLOCKS], npc[32];
static uint32_t allmask;

static uint16_t *dcnt, *tcnt, *sup12m;   /* 2^24 arrays */
static uint8_t *capbit, *tf12, *unsafeb; /* 2^24 bitsets */
static uint8_t *gen12, *nondod12;        /* 2^24 byte flags */
static uint32_t dodecs[NDOD], caps[NCAP];
static uint32_t *d11;                    /* sorted, ND11 */
static uint8_t *d11bit;                  /* 2^21 bitset */
static int dod_of_d11[ND11];             /* d11 -> dodecad index */
static long long maxpt[24];              /* point -> #maximal 12-caps containing it */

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
static int cmp_u32(const void *a, const void *b) {
    uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b;
    return (x > y) - (x < y);
}
static int bsearch_u32(const uint32_t *arr, int N, uint32_t v) {
    int lo = 0, hi = N - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] == v) return mid;
        if (arr[mid] < v) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
static double now_sec(void) { return (double)clock() / CLOCKS_PER_SEC; }

/* ---- profile accumulation (sparse pairs + dense component hists) ---- */
#define KLO 9
#define KHI 12
#define NCLS 4 /* 0=DOD 1=NONDOD 2=NONMAX_ND(k12) 3=MAXIMAL(k12) */
#define PAIRCAP 64
typedef struct { int s12, s13; long long cnt; } profpair;
static long long hist12[14][NCLS][512];   /* sup12 value (<= 455) -> count */
static long long hist13[14][NCLS][1408];  /* sup13 value (<= 1365) -> count */
static long long popc[14][NCLS], sum12[14][NCLS], sum13[14][NCLS];
static profpair pairs[14 * NCLS * PAIRCAP];
static int npairs[14][NCLS];
static int pairs_overflow = 0, hist_overflow = 0;
static long long unsafe_pop[14];
static long long sup12_mismatch, sup13_mismatch;
static uint32_t sup12_mm_first, sup13_mm_first;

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

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: %s board\n", argv[0]); return 2; }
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
    allmask = (1u << n) - 1;
    fprintf(stderr, "board n=%d nb=%d\n", n, nb);

    /* ---- Golay span from octads (same construction as census.c) ---- */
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
        if (__builtin_popcount(span[i]) == 12) dodecs[ndod++] = span[i];
    }
    fprintf(stderr, "span %d dodecads %d\n", nspan, ndod);
    if (nspan != 4096 || ndod != NDOD) { fprintf(stderr, "FATAL golay\n"); return 3; }

    /* ---- d11 set: all 11-subsets of dodecads, sorted, pairwise distinct ---- */
    d11 = malloc((size_t)NDOD * 12 * sizeof(uint32_t));
    int nd11 = 0;
    for (int i = 0; i < ndod; i++)
        for (int p = 0; p < n; p++)
            if (dodecs[i] & (1u << p)) d11[nd11++] = dodecs[i] ^ (1u << p);
    qsort(d11, nd11, sizeof(uint32_t), cmp_u32);
    long d11_dup = 0;
    for (int i = 1; i < nd11; i++) if (d11[i] == d11[i - 1]) d11_dup++;
    if (nd11 != ND11 || d11_dup) { fprintf(stderr, "FATAL d11 %d dup %ld\n", nd11, d11_dup); return 3; }
    d11bit = calloc(1u << 21, 1);
    for (int i = 0; i < nd11; i++) bitsetit(d11bit, d11[i]);

    /* d11 -> dodecad map (each d11 lies in exactly one dodecad: dodecad
     * intersections are <= 8 since the code is linear of min weight 8) */
    memset(dod_of_d11, -1, sizeof dod_of_d11);
    for (int i = 0; i < ndod; i++)
        for (int p = 0; p < n; p++)
            if (dodecs[i] & (1u << p)) {
                int idx = bsearch_u32(d11, nd11, dodecs[i] ^ (1u << p));
                if (idx < 0) { fprintf(stderr, "FATAL d11 index\n"); return 3; }
                if (dod_of_d11[idx] >= 0 && dod_of_d11[idx] != i) { fprintf(stderr, "FATAL d11 in two dodecads\n"); return 3; }
                dod_of_d11[idx] = i;
            }
    int d11_mapped = 0;
    for (int i = 0; i < nd11; i++) if (dod_of_d11[i] >= 0) d11_mapped++;
    if (d11_mapped != ND11) { fprintf(stderr, "FATAL d11 map %d\n", d11_mapped); return 3; }

    /* ---- enumerate all safe 13-subsets (= maximal 13-caps) ---- */
    int ncaps = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (__builtin_popcount(m) != 13) continue;
        int safe = 1;
        for (int i = 0; i < nb; i++) if ((m & blocks[i]) == blocks[i]) { safe = 0; break; }
        if (safe) caps[ncaps++] = m;
    }
    fprintf(stderr, "max13caps %d (%.1fs)\n", ncaps, now_sec() - t0);
    if (ncaps != NCAP) { fprintf(stderr, "FATAL 13cap count\n"); return 3; }
    /* full terminality check: every safe 13-mask admits no legal addition */
    long caps_nonmax13 = 0;
    for (int i = 0; i < ncaps; i++) {
        uint32_t c = caps[i];
        for (int p = 0; p < n; p++) {
            if (c & (1u << p)) continue;
            if (ok_add(c, p)) { caps_nonmax13++; break; }
        }
    }

    /* ---- arrays ---- */
    dcnt = calloc(1u << 24, sizeof(uint16_t));
    tcnt = calloc(1u << 24, sizeof(uint16_t));
    sup12m = calloc(1u << 24, sizeof(uint16_t));
    capbit = calloc(1u << 21, 1);
    tf12 = calloc(1u << 21, 1);
    unsafeb = calloc(1u << 21, 1);
    gen12 = calloc(1u << 24, 1);
    nondod12 = calloc(1u << 24, 1);
    if (!dcnt || !tcnt || !sup12m || !capbit || !tf12 || !unsafeb || !gen12 || !nondod12) {
        fprintf(stderr, "OOM\n"); return 2;
    }

    /* unsafeb: exact bitmap of masks (sizes 9-12) containing an octad =
     * union of octad supersets with <= 4 added points */
    for (int i = 0; i < nb; i++) {
        uint32_t O = blocks[i];
        int comp[16], nc = 0;
        for (int p = 0; p < n; p++) if (!(O & (1u << p))) comp[nc++] = p;
        for (int a = 0; a < nc; a++) {
            uint32_t m1 = O | (1u << comp[a]);
            bitsetit(unsafeb, m1);
            for (int b = a + 1; b < nc; b++) {
                uint32_t m2 = m1 | (1u << comp[b]);
                bitsetit(unsafeb, m2);
                for (int c = b + 1; c < nc; c++) {
                    uint32_t m3 = m2 | (1u << comp[c]);
                    bitsetit(unsafeb, m3);
                    for (int d = c + 1; d < nc; d++)
                        bitsetit(unsafeb, m3 | (1u << comp[d]));
                }
            }
        }
    }

    /* dcnt: multiplicity over all dodecad subsets */
    for (int i = 0; i < ndod; i++) {
        uint32_t D = dodecs[i];
        for (uint32_t s = D; s; s = (s - 1) & D) dcnt[s]++;
        dcnt[0]++;
    }
    /* tcnt: multiplicity over 9..13-subsets of each cap; capbit, tf12 */
    for (int i = 0; i < ncaps; i++) {
        uint32_t Cm = caps[i];
        bitsetit(capbit, Cm);
        int pts[13], np = 0;
        for (int p = 0; p < n; p++) if (Cm & (1u << p)) pts[np++] = p;
        tcnt[Cm]++;                                   /* size 13 */
        for (int a = 0; a < 13; a++) {
            uint32_t r1 = (uint32_t)1u << pts[a];
            tcnt[Cm ^ r1]++;                          /* size 12 */
            bitsetit(tf12, Cm ^ r1);
            for (int b = a + 1; b < 13; b++) {
                uint32_t r2 = r1 | (1u << pts[b]);
                tcnt[Cm ^ r2]++;                      /* size 11 */
                for (int c = b + 1; c < 13; c++) {
                    uint32_t r3 = r2 | (1u << pts[c]);
                    tcnt[Cm ^ r3]++;                  /* size 10 */
                    for (int d = c + 1; d < 13; d++)
                        tcnt[Cm ^ (r3 | (1u << pts[d]))]++; /* size 9 */
                }
            }
        }
    }
    fprintf(stderr, "marking done (%.1fs)\n", now_sec() - t0);

    /* ---- Task 1: full scan of C(24,12) = 2,704,156 12-masks ---- */
    static uint32_t max12arr[NMAX12], nonmaxarr[NNONMAX12];
    long nmax12 = 0, nnonmax12 = 0, nsafe12 = 0, nunsafe12 = 0, ndod12 = 0;
    long sample_direct = 0, sample_mismatch = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (__builtin_popcount(m) != 12) continue;
        int safe = !bittest(unsafeb, m);
        if ((m % 97u) == 3u) { /* bitmap vs direct-containment validation */
            sample_direct++;
            if (safe != is_safe_direct(m)) sample_mismatch++;
        }
        if (!safe) { nunsafe12++; continue; }
        nsafe12++;
        if (dcnt[m]) ndod12++;
        if (!bittest(tf12, m)) {
            if (nmax12 < NMAX12) max12arr[nmax12] = m;
            nmax12++;
            for (int p = 0; p < n; p++) if (m & (1u << p)) maxpt[p]++;
        } else {
            if (nnonmax12 < NNONMAX12) nonmaxarr[nnonmax12] = m;
            nnonmax12++;
            if (!dcnt[m]) nondod12[m] = 1;
        }
    }
    fprintf(stderr, "12-scan: safe %ld max %ld nonmax %ld unsafe %ld (%.1fs)\n",
            nsafe12, nmax12, nnonmax12, nunsafe12, now_sec() - t0);

    int checks_ok = 1;
    #define CHK(cond) do { if (!(cond)) { fprintf(stderr, "CHECK FAIL %s\n", #cond); checks_ok = 0; } } while (0)
    CHK(nmax12 == NMAX12); CHK(nnonmax12 == NNONMAX12);
    CHK(nsafe12 == nmax12 + nnonmax12); CHK(nsafe12 == 1393616L);
    CHK(ndod12 == NDOD);
    CHK(sample_mismatch == 0);
    /* every 12-mask with dcnt>0 is exactly a dodecad, non-maximal */
    long dod_in_nonmax = 0;
    for (int i = 0; i < ndod; i++) {
        uint32_t D = dodecs[i];
        CHK(!bittest(unsafeb, D));
        CHK(bittest(tf12, D));
        CHK(dcnt[D] > 0);
        int addable = 0, child_ok = 0;
        for (int p = 0; p < n; p++) {
            if (D & (1u << p)) continue;
            if (ok_add(D, p)) { addable++; if (bittest(capbit, D | (1u << p))) child_ok++; }
        }
        CHK(addable == 12); CHK(child_ok == 12); /* 12 legal moves, all children are caps */
        CHK(tcnt[D] == 12);                      /* contained in exactly 12 maximal 13-caps */
    }
    for (int i = 0; i < nnonmax12; i++) if (dcnt[nonmaxarr[i]]) dod_in_nonmax++;
    CHK(dod_in_nonmax == NDOD);

    /* ---- Task 3: non-maximal 12-cap decomposition ---- */
    long ext_hist[2][64] = {{0}}, d11_hist[2][64] = {{0}}, tn_hist[2][64] = {{0}};
    long ext_mismatch = 0; /* legal-extension count vs tcnt[M] */
    for (long i = 0; i < nnonmax12; i++) {
        uint32_t M = nonmaxarr[i];
        int dod = dcnt[M] > 0;
        int ext = 0;
        for (int p = 0; p < n; p++)
            if (!(M & (1u << p)) && ok_add(M, p)) ext++;
        if (ext != tcnt[M]) ext_mismatch++;
        int nd11here = 0;
        for (int p = 0; p < n; p++)
            if ((M & (1u << p)) && bittest(d11bit, M ^ (1u << p))) nd11here++;
        if (ext < 64) ext_hist[dod][ext]++;
        if (nd11here < 64) d11_hist[dod][nd11here]++;
        if (tcnt[M] < 64) tn_hist[dod][tcnt[M]]++;
    }
    CHK(ext_mismatch == 0);
    CHK(ext_hist[0][1] == 370944L && ext_hist[1][12] == NDOD);  /* nondodecad: 1, dodecad: 12 legal extensions */
    CHK(d11_hist[0][1] == 370944L && d11_hist[1][12] == NDOD);  /* exactly one d11 vs twelve */
    CHK(tn_hist[0][1] == 370944L && tn_hist[1][12] == NDOD);    /* one cap vs twelve caps */

    /* ---- Task 3 structure: (d11, cap) pair -> d11 + outer point, bijection ---- */
    long bij_pairs = 0, bij_distinct = 0, bij_bad = 0;
    for (int i = 0; i < ncaps; i++) {
        uint32_t c = caps[i];
        int pts[13], np = 0;
        for (int p = 0; p < n; p++) if (c & (1u << p)) pts[np++] = p;
        int d11_hit = 0, cap_dod = -1;
        uint32_t extra = 0;
        for (int a = 0; a < 13; a++) for (int b = a + 1; b < 13; b++) {
            uint32_t s11 = c ^ ((1u << pts[a]) | (1u << pts[b]));
            if (!bittest(d11bit, s11)) continue;
            d11_hit++;
            int dodidx = dod_of_d11[bsearch_u32(d11, nd11, s11)];
            if (cap_dod < 0) cap_dod = dodidx;
            else if (cap_dod != dodidx) bij_bad++;
        }
        if (d11_hit != 12 || cap_dod < 0) { bij_bad++; continue; }
        uint32_t D = dodecs[cap_dod];
        extra = c & ~D;
        if (__builtin_popcount(extra) != 1) { bij_bad++; continue; }
        uint32_t pbit = extra;
        for (int a = 0; a < 13; a++) for (int b = a + 1; b < 13; b++) {
            uint32_t s11 = c ^ ((1u << pts[a]) | (1u << pts[b]));
            if (!bittest(d11bit, s11)) continue;
            uint32_t M = s11 | pbit;
            bij_pairs++;
            if (__builtin_popcount(M) != 12 || bittest(unsafeb, M) ||
                !bittest(tf12, M) || dcnt[M] != 0 || !nondod12[M]) { bij_bad++; continue; }
            if (!gen12[M]) { gen12[M] = 1; bij_distinct++; }
        }
    }
    CHK(bij_pairs == 30912L * 12); CHK(bij_distinct == 370944L); CHK(bij_bad == 0);
    CHK(memcmp(gen12, nondod12, 1u << 24) == 0); /* generated set == directly enumerated set */

    /* ---- Task 2 (a): sup12m marking from maximal 12-caps (subsets of size >= 9) ---- */
    for (long i = 0; i < nmax12; i++) {
        uint32_t M = max12arr[i];
        int pts[12], np = 0;
        for (int p = 0; p < n; p++) if (M & (1u << p)) pts[np++] = p;
        sup12m[M]++;
        for (int a = 0; a < 12; a++) {
            uint32_t r1 = (uint32_t)1u << pts[a];
            sup12m[M ^ r1]++;
            for (int b = a + 1; b < 12; b++) {
                uint32_t r2 = r1 | (1u << pts[b]);
                sup12m[M ^ r2]++;
                for (int c = b + 1; c < 12; c++)
                    sup12m[M ^ (r2 | (1u << pts[c]))]++;
            }
        }
    }

    /* ---- Task 2 (b): per-mask superset enumeration + comparison + profiles ---- */
    for (uint32_t m = 0; m <= allmask; m++) {
        int k = __builtin_popcount(m);
        if (k < KLO || k > KHI) continue;
        int comp[24], nc = 0;
        for (int p = 0; p < n; p++) if (!(m & (1u << p))) comp[nc++] = p;
        int s12e = 0, s13e = 0;
        if (k == 12) {
            s12e = (!bittest(tf12, m) && !bittest(unsafeb, m)) ? 1 : 0;
            for (int a = 0; a < nc; a++) if (bittest(capbit, m | (1u << comp[a]))) s13e++;
        } else if (k == 11) {
            for (int a = 0; a < nc; a++) {
                uint32_t M = m | (1u << comp[a]);
                if (!bittest(tf12, M) && !bittest(unsafeb, M)) s12e++;
            }
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                if (bittest(capbit, m | (1u << comp[a]) | (1u << comp[b]))) s13e++;
        } else if (k == 10) {
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++) {
                uint32_t M = m | (1u << comp[a]) | (1u << comp[b]);
                if (!bittest(tf12, M) && !bittest(unsafeb, M)) s12e++;
            }
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++)
                    if (bittest(capbit, m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]))) s13e++;
        } else { /* k == 9 */
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++) {
                    uint32_t M = m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]);
                    if (!bittest(tf12, M) && !bittest(unsafeb, M)) s12e++;
                }
            for (int a = 0; a < nc; a++) for (int b = a + 1; b < nc; b++)
                for (int c = b + 1; c < nc; c++)
                    for (int d = c + 1; d < nc; d++)
                        if (bittest(capbit, m | (1u << comp[a]) | (1u << comp[b]) | (1u << comp[c]) | (1u << comp[d]))) s13e++;
        }
        if ((int)sup12m[m] != s12e) {
            if (!sup12_mismatch) sup12_mm_first = m;
            sup12_mismatch++;
        }
        if ((int)tcnt[m] != s13e) {
            if (!sup13_mismatch) sup13_mm_first = m;
            sup13_mismatch++;
        }
        int safe = !bittest(unsafeb, m);
        if (!safe) { unsafe_pop[k]++; continue; }
        int cls;
        if (k == 12) cls = dcnt[m] ? 0 : (bittest(tf12, m) ? 2 : 3);
        else cls = dcnt[m] ? 0 : 1;
        accum(k, cls, s12e, s13e);
    }
    CHK(sup12_mismatch == 0); CHK(sup13_mismatch == 0);
    CHK(pairs_overflow == 0); CHK(hist_overflow == 0);
    fprintf(stderr, "profile scan done (%.1fs)\n", now_sec() - t0);

    /* ---- d11 extras: 13 legal extensions, all non-maximal ---- */
    long d11_ext_bad = 0, d11_ext_hist[64] = {0};
    for (int i = 0; i < nd11; i++) {
        uint32_t S = d11[i];
        int ext = 0, nonmax_ext = 0;
        for (int p = 0; p < n; p++) {
            if (S & (1u << p)) continue;
            if (!ok_add(S, p)) continue;
            uint32_t M = S | (1u << p);
            ext++;
            if (bittest(tf12, M)) nonmax_ext++;
        }
        d11_ext_hist[ext < 64 ? ext : 63]++;
        if (ext != 13 || nonmax_ext != 13 || tcnt[S] != 12 || sup12m[S] != 0) d11_ext_bad++;
    }
    CHK(d11_ext_bad == 0);

    /* ---- cross-sum identity: sum_{M,D} |M ∩ D| via maxpt vs dodecad side ---- */
    long long suminter_dod = 0;
    for (int i = 0; i < ndod; i++)
        for (int p = 0; p < n; p++)
            if (dodecs[i] & (1u << p)) suminter_dod += maxpt[p];

    /* ---- write outputs ---- */
    FILE *fm = fopen("output/max12caps.bin", "wb");
    fwrite(max12arr, 4, nmax12, fm); fclose(fm);
    FILE *fn = fopen("output/nonmax12.bin", "wb");
    fwrite(nonmaxarr, 4, nnonmax12, fn); fclose(fn);
    FILE *fc = fopen("output/max13caps.txt", "w");
    for (int i = 0; i < ncaps; i++) fprintf(fc, "%u\n", caps[i]);
    fclose(fc);
    FILE *fd = fopen("output/dodecads.txt", "w");
    for (int i = 0; i < ndod; i++) fprintf(fd, "%u\n", dodecs[i]);
    fclose(fd);

    FILE *fo = fopen("output/stage1_summary.json", "w");
    fprintf(fo, "{\n  \"stage\": 1,\n  \"board\": \"%s\",\n", argv[1]);
    fprintf(fo, "  \"span\": %d, \"weight_distribution\": {", nspan);
    int first = 1;
    for (int w = 0; w <= 24; w++) if (wdist[w]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", w, wdist[w]); first = 0; }
    fprintf(fo, "},\n");
    fprintf(fo, "  \"dodecads\": %d, \"d11\": %d, \"max13caps\": %d,\n", ndod, nd11, ncaps);
    fprintf(fo, "  \"caps_nonmaximal13\": %ld,\n", caps_nonmax13);
    fprintf(fo, "  \"task1\": {\"binom24_12\": 2704156, \"unsafe12\": %ld, \"safe12\": %ld, \"maximal12\": %ld, \"nonmaximal12\": %ld, \"dodecad12\": %ld,\n",
            nunsafe12, nsafe12, nmax12, nnonmax12, ndod12);
    fprintf(fo, "    \"bitmap_sample\": %ld, \"bitmap_sample_mismatch\": %ld},\n", sample_direct, sample_mismatch);
    fprintf(fo, "  \"task3\": {\"dodecad_ext_hist\": {\"12\": %ld}, \"nondodecad_ext_hist\": {\"1\": %ld},\n", ext_hist[1][12], ext_hist[0][1]);
    fprintf(fo, "    \"dodecad_d11_hist\": {\"12\": %ld}, \"nondodecad_d11_hist\": {\"1\": %ld},\n", d11_hist[1][12], d11_hist[0][1]);
    fprintf(fo, "    \"ext_vs_tcnt_mismatch\": %ld,\n", ext_mismatch);
    fprintf(fo, "    \"bij_pairs\": %ld, \"bij_distinct\": %ld, \"bij_bad\": %ld, \"bij_set_equal\": %s},\n",
            bij_pairs, bij_distinct, bij_bad, memcmp(gen12, nondod12, 1u << 24) == 0 ? "true" : "false");
    fprintf(fo, "  \"d11_extras\": {\"ext_hist\": {\"13\": %ld}, \"bad\": %ld},\n", d11_ext_hist[13], d11_ext_bad);
    fprintf(fo, "  \"crosscheck\": {\"sup12_mismatch\": %lld, \"sup13_mismatch\": %lld, \"sum_inter_dod_side\": %lld,\n",
            sup12_mismatch, sup13_mismatch, suminter_dod);
    fprintf(fo, "    \"maxpt\": [");
    for (int p = 0; p < n; p++) fprintf(fo, "%s%lld", p ? ", " : "", maxpt[p]);
    fprintf(fo, "]},\n");
    fprintf(fo, "  \"unsafe_pop\": {");
    first = 1;
    for (int k = KLO; k <= KHI; k++) if (unsafe_pop[k]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", k, unsafe_pop[k]); first = 0; }
    fprintf(fo, "},\n");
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
    fprintf(fo, "  \"checks_ok\": %s,\n  \"seconds\": %.2f\n}\n", checks_ok ? "true" : "false", now_sec() - t0);
    fclose(fo);
    fprintf(stderr, "stage1 done checks_ok=%d (%.1fs)\n", checks_ok, now_sec() - t0);
    return checks_ok ? 0 : 1;
}
