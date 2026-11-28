/* Full census of dodecad-subset membership vs Grundy for the W_24 s=6 game.
 *
 * Board: board_w24.txt (n=24, 759 octads).  s=6 game: a position meets every
 * octad in at most 6 points.  The full DP (grundy_dp_full.c) established
 * SAFE 1,937,867, terminal caps 2,576 (size 12 only), G = k mod 2.
 *
 * This tool (port of the Golay-span construction of census.c,
 * w24-s7-size-ladder-20261128, K1350) answers the s=6 analogue of the K1350
 * census questions at full scale:
 *   - dodecads = Golay weight-12 words, verified against the origin/main list;
 *   - D_k = distinct dodecad k-subsets vs safe k-sets of the s=6 game
 *     (equality check: safe = exactly the dodecad subsets?);
 *   - multiplicity histogram of dodecad k-subsets (how many dodecads contain
 *     a given k-set);
 *   - (k, multiplicity class, Grundy) cross-tab: does dodecad membership or
 *     multiplicity split the Grundy within a size layer?  (expect: no);
 *   - terminal mask set vs dodecad set (expect: equal, the 2,576 dodecads);
 *   - dodecad-octad intersection profile per dodecad (expect {2:132, 4:495,
 *     6:132}, K1350).
 *
 * Single-threaded (shared-machine load cap: max 4 workers).
 *
 * Build: gcc -O2 -o census_w24_s6 census_w24_s6.c
 * Run:   ./census_w24_s6 board_w24.txt ../output/w24_s6_grundy.bin
 *        ../output/w24_s6_term.bin ../reference/dodecads_2576.txt
 *        ../output/census_w24_s6_raw.json
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 24, nb;
static uint32_t blocks[1024];
static uint32_t allmask;

static uint16_t *dcnt;    /* dodecad multiplicity per mask */
static uint8_t *dmask;    /* 1 = mask is a dodecad */
static uint8_t *gd, *tm;  /* grundy.bin / term.bin contents */

static uint32_t dodec[4096]; int ndodec = 0;

static long long safe_by_k[32], D_by_k[32], unsafeD, g_D_mismatch, term_not_dodec, dodec_not_term;
static long long dmult_hist[32][2600];
static long long xtab[32][2][8];       /* (k, class 0=nonD 1=D, G) */
static long long xtabm[32][64][8];     /* (k, min(mult,63), G) for D masks */
static long long oct_cross[9];         /* dodecad-octad intersection histogram */
static long long per_dodec_bad;

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s board grundy.bin term.bin dodecads.txt out.json\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("board"); return 2; }
    if (fscanf(f, "%d %d", &n, &nb) != 2) return 2;
    for (int i = 0; i < nb; i++) {
        int k, p; if (fscanf(f, "%d", &k) != 1) return 2;
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { fscanf(f, "%d", &p); m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    allmask = (1u << n) - 1;

    /* Golay span from octads (same construction as census.c of K1350) */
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
    for (int i = 0; i < nspan; i++) wdist[__builtin_popcount(span[i])]++;
    for (int i = 0; i < nspan; i++) if (__builtin_popcount(span[i]) == 12) dodec[ndodec++] = span[i];
    fprintf(stderr, "span %d (weights 0:%lld 8:%lld 12:%lld 16:%lld 24:%lld), dodecads %d\n",
            nspan, wdist[0], wdist[8], wdist[12], wdist[16], wdist[24], ndodec);
    if (nspan != 4096 || ndodec != 2576 || wdist[8] != 759 || wdist[16] != 759 || wdist[24] != 1) {
        fprintf(stderr, "FATAL golay span\n"); return 3;
    }

    /* verify generated dodecads against the origin/main list */
    FILE *fd = fopen(argv[4], "r");
    if (!fd) { perror("dodecads"); return 2; }
    int refn; char word[64];
    if (fscanf(fd, "%s %d", word, &refn) != 2 || refn != 2576) { fprintf(stderr, "FATAL dodecads header\n"); return 3; }
    dmask = calloc(1ull << n, 1);
    for (int i = 0; i < ndodec; i++) dmask[dodec[i]] = 1;
    long long ref_mismatch = 0; int refc = 0;
    while (fscanf(fd, "%s", word) == 1) {
        uint32_t m = (uint32_t)strtoul(word, NULL, 10);
        refc++;
        if (m > allmask || !dmask[m]) ref_mismatch++;
    }
    fclose(fd);
    if (refc != 2576 || ref_mismatch != 0) { fprintf(stderr, "FATAL dodecad list mismatch %d %lld\n", refc, ref_mismatch); return 3; }
    fprintf(stderr, "dodecad list matches origin/main (2576 masks)\n");

    /* multiplicity marking */
    dcnt = calloc(1ull << n, sizeof(uint16_t));
    if (!dcnt || !dmask) { fprintf(stderr, "OOM\n"); return 2; }
    for (int i = 0; i < ndodec; i++) {
        uint32_t D = dodec[i];
        for (uint32_t s = D; ; s = (s - 1) & D) {
            dcnt[s]++;
            if (s == 0) break;
        }
    }

    /* dodecad-octad intersection profile */
    for (int i = 0; i < ndodec; i++) {
        long long lo[9] = {0};
        for (int c = 0; c < nb; c++) lo[__builtin_popcount(dodec[i] & blocks[c])]++;
        int ok = (lo[2] == 132 && lo[4] == 495 && lo[6] == 132 && lo[0] == 0 && lo[1] == 0 && lo[3] == 0 && lo[5] == 0 && lo[7] == 0 && lo[8] == 0);
        for (int t = 0; t < 9; t++) oct_cross[t] += lo[t];
        if (!ok) per_dodec_bad++;
    }

    /* load DP outputs */
    gd = malloc(1ull << n); tm = malloc(1ull << n);
    FILE *fg = fopen(argv[2], "rb"); if (!fg) { perror("grundy"); return 2; }
    if (fread(gd, 1, 1ull << n, fg) != (1ull << n)) { fprintf(stderr, "FATAL grundy size\n"); return 3; }
    fclose(fg);
    FILE *ft = fopen(argv[3], "rb"); if (!ft) { perror("term"); return 2; }
    if (fread(tm, 1, 1ull << n, ft) != (1ull << n)) { fprintf(stderr, "FATAL term size\n"); return 3; }
    fclose(ft);

    /* main scan.  isSub = dodecad k-subset (dcnt > 0); dmask = the mask itself
     * is a dodecad (only meaningful at k = 12). */
    for (uint32_t m = 0; m <= allmask; m++) {
        int k = __builtin_popcount(m);
        int isD = dcnt[m] > 0;
        int isDod = dmask[m] != 0;
        if (isD) D_by_k[k]++;
        if (tm[m]) { if (isDod) ; else term_not_dodec++; }
        else if (isDod) dodec_not_term++;
        if (gd[m] == 0xFF) {
            if (isD) unsafeD++;
            continue;
        }
        safe_by_k[k]++;
        int cls = isD ? 1 : 0;
        xtab[k][cls][gd[m]]++;
        if (isD) {
            int mu = dcnt[m]; if (mu > 63) mu = 63;
            xtabm[k][mu][gd[m]]++;
            dmult_hist[k][dcnt[m] > 2599 ? 2599 : dcnt[m]]++;
        }
    }
    fprintf(stderr, "scan done\n");

    /* output JSON */
    FILE *fo = fopen(argv[5], "w");
    fprintf(fo, "{\n");
    fprintf(fo, "  \"board\": \"%s\",\n", argv[1]);
    fprintf(fo, "  \"game\": \"W_24 s=6\",\n");
    fprintf(fo, "  \"dodecads\": %d,\n", ndodec);
    fprintf(fo, "  \"checks\": {\n");
    fprintf(fo, "    \"golay_span_4096\": true,\n");
    fprintf(fo, "    \"dodecad_list_matches_origin_main\": true,\n");
    fprintf(fo, "    \"dodecad_octad_profile_uniform_132_495_132\": %s,\n", per_dodec_bad == 0 ? "true" : "false");
    fprintf(fo, "    \"per_dodec_bad\": %lld,\n", per_dodec_bad);
    fprintf(fo, "    \"dodecad_subsets_all_safe\": %s,\n", unsafeD == 0 ? "true" : "false");
    fprintf(fo, "    \"unsafe_dodecad_subsets\": %lld,\n", unsafeD);
    fprintf(fo, "    \"terminals_equal_dodecads\": %s,\n", (term_not_dodec == 0 && dodec_not_term == 0) ? "true" : "false");
    fprintf(fo, "    \"terminals_not_dodecad\": %lld,\n", term_not_dodec);
    fprintf(fo, "    \"dodecads_not_terminal\": %lld,\n", dodec_not_term);
    fprintf(fo, "    \"oct_cross_total\": {\"2\": %lld, \"4\": %lld, \"6\": %lld}\n", oct_cross[2], oct_cross[4], oct_cross[6]);
    fprintf(fo, "  },\n");
    fprintf(fo, "  \"per_k\": [\n");
    for (int k = 0; k <= 12; k++) {
        fprintf(fo, "    {\"k\": %d, \"safe\": %lld, \"D_distinct\": %lld, \"safe_eq_D\": %s, ",
                k, safe_by_k[k], D_by_k[k], safe_by_k[k] == D_by_k[k] ? "true" : "false");
        fprintf(fo, "\"g_by_class\": {\"nonD\": {");
        int first = 1;
        for (int g = 0; g < 8; g++) if (xtab[k][0][g]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", g, xtab[k][0][g]); first = 0; }
        fprintf(fo, "}, \"D\": {");
        first = 1;
        for (int g = 0; g < 8; g++) if (xtab[k][1][g]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", g, xtab[k][1][g]); first = 0; }
        fprintf(fo, "}}, \"multiplicity_hist\": {");
        first = 1;
        for (int mu = 0; mu <= 2599; mu++) if (dmult_hist[k][mu]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", mu, dmult_hist[k][mu]); first = 0; }
        fprintf(fo, "}, \"g_by_multiplicity\": {");
        first = 1;
        for (int mu = 0; mu < 64; mu++) {
            long long t0 = 0, t1 = 0;
            for (int g = 0; g < 8; g++) { t0 += xtabm[k][mu][g]; }
            if (t0 == 0) continue;
            fprintf(fo, "%s\"%d\": {", first ? "" : ", ", mu);
            int f2 = 1;
            for (int g = 0; g < 8; g++) if (xtabm[k][mu][g]) { fprintf(fo, "%s\"%d\": %lld", f2 ? "" : ", ", g, xtabm[k][mu][g]); f2 = 0; }
            fprintf(fo, "}");
            first = 0;
        }
        fprintf(fo, "}}%s\n", k < 12 ? "," : "");
    }
    fprintf(fo, "  ]\n}\n");
    fclose(fo);
    fprintf(stderr, "census written\n");

    /* summary to stderr */
    long long nonD_total = 0;
    for (int k = 0; k <= 12; k++) {
        nonD_total += xtab[k][0][0] + xtab[k][0][1];
        fprintf(stderr, "k=%d safe=%lld D=%lld eq=%d\n", k, safe_by_k[k], D_by_k[k], safe_by_k[k] == D_by_k[k]);
    }
    fprintf(stderr, "safe masks outside dodecad subsets: %lld\n", nonD_total);
    return 0;
}
