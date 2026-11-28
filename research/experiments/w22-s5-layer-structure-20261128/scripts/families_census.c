/* Families census for the W_22 s=5 layer-structure study.
 *
 * Computes the candidate "special families" whose k-subsets might decompose
 * the Grundy layers (analogue of the dodecads / maximal 13-caps of W_24 s=7):
 *
 *   A. F2 span of the 77 hexads ("hexad code"): rank, weight distribution,
 *      word lists per weight (weight 6 = the hexads themselves).
 *   B. s=4 game: all safe4 masks by size + maximal4 caps (expected graded
 *      with K_4 = 10, K1293).  safe4 = every hexad meets the set in <= 4.
 *   C. Blocking sets: k-subsets B meeting every hexad (k = 7..11), with the
 *      "exposed" refinement: every p in B lies in a hexad H with H ∩ B = {p}
 *      (E = V \ B is then a terminal cap of the s=5 game of size 22-k).
 *      Cross-check against maxcaps.txt from grundy_dp.
 *   D. Intersection profiles of the blocking 7-sets ("heptads") with hexads,
 *      and mutual intersections, to see the orbit structure (176+176?).
 *
 * Outputs (output/):
 *   code_words_w<k>.txt   hexad-code words of weight k (k = 6,8,10,12,...)
 *   max4caps.txt          maximal s=4 caps: "size mask"
 *   blocking7.txt         blocking 7-sets: "exposed profile... mask"
 *   blocking_<k>.txt      blocking k-sets (exposed only) for k = 8..11
 *   families_raw.json     all counts and histograms
 *
 * Build: gcc -O2 -o families_census families_census.c
 * Run:   ./families_census ../design-kyouen-witt-20261125/output/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;

static int ok4(uint32_t m) {
    for (int i = 0; i < nb; i++)
        if (__builtin_popcount(m & blocks[i]) >= 5) return 0;
    return 1;
}
static int ok5(uint32_t m) {
    for (int i = 0; i < nb; i++)
        if ((m & blocks[i]) == blocks[i]) return 0;
    return 1;
}
/* number of hexads with |H ∩ B| = 0 */
static int disjoint_hexads(uint32_t m) {
    int c = 0;
    for (int i = 0; i < nb; i++)
        if (!(m & blocks[i])) c++;
    return c;
}
/* exposed: for every p in B there is a hexad H with H ∩ B = {p} */
static int exposed(uint32_t m) {
    for (int p = 0; p < n; p++) {
        if (!(m & (1u << p))) continue;
        int hit = 0;
        for (int i = 0; i < npc[p]; i++)
            if (__builtin_popcount(m & blocks[pcnt[p][i]]) == 1) { hit = 1; break; }
        if (!hit) return 0;
    }
    return 1;
}

static void foreach_k(int k, void (*f)(uint32_t)) {
    if (k == 0) { f(0); return; }
    uint32_t m = (1u << k) - 1;
    while ((m & (1u << n)) == 0) {
        f(m);
        uint32_t c = m & -m, r = m + c;
        if (r == 0 || (r & (1u << n))) break;
        m = r | (((r ^ m) >> 2) / c);
    }
}

static FILE *fb7;
static long long nblock7, nblock7_exp;
static long long heptad_mutual[8];           /* |B1∩B2| hist between blocking 7-sets */

static void scan7(uint32_t m) {
    if (disjoint_hexads(m) > 0) return;
    nblock7++;
    int prof[7] = {0};
    for (int i = 0; i < nb; i++) prof[__builtin_popcount(m & blocks[i])]++;
    int ex = exposed(m);
    if (ex) nblock7_exp++;
    fprintf(fb7, "%d %d %d %d %d %d %d %u\n", ex, prof[1], prof[2], prof[3], prof[4], prof[5], prof[6], m);
}

static long long safe4_by_k[32], max4_by_k[32];
static FILE *fm4;
static uint32_t cur4;
static int is_max4(uint32_t m) {
    /* safe4(m) already known; a move p is illegal iff some hexad through p
     * already carries >= 4 points of m (then m+p has >= 5 in that hexad) */
    for (int p = 0; p < n; p++) {
        if (m & (1u << p)) continue;
        int bad = 0;
        for (int i = 0; i < npc[p]; i++)
            if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 4) { bad = 1; break; }
        if (!bad) return 0;
    }
    return 1;
}
static void scan4(uint32_t m) {
    if (!ok4(m)) return;
    safe4_by_k[__builtin_popcount(m)]++;
    if (is_max4(m)) { max4_by_k[__builtin_popcount(m)]++; fprintf(fm4, "%d %u\n", __builtin_popcount(m), m); }
    (void)cur4;
}

int main(int argc, char **argv) {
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
    memset(npc, 0, sizeof npc);
    for (int i = 0; i < nb; i++)
        for (int p = 0; p < n; p++)
            if (blocks[i] & (1u << p)) pcnt[p][npc[p]++] = i;
    allmask = (1u << n) - 1;

    /* A. hexad code span */
    uint32_t piv[32]; memset(piv, 0, sizeof piv);
    for (int i = 0; i < nb; i++) {
        uint32_t x = blocks[i];
        while (x) { int hb = 31 - __builtin_clz(x); if (piv[hb]) x ^= piv[hb]; else { piv[hb] = x; break; } }
    }
    uint32_t basis[32]; int nbasis = 0;
    for (int i = 0; i < 32; i++) if (piv[i]) basis[nbasis++] = piv[i];
    int nspan = 1 << nbasis;
    fprintf(stderr, "hexad code rank %d -> %d words\n", nbasis, nspan);
    long long *wdist = calloc(n + 1, sizeof(long long));
    FILE **wfile = calloc(n + 1, sizeof(FILE *));
    for (int w = 0; w <= n; w++) {
        char nm[128]; snprintf(nm, sizeof nm, "output/code_words_w%d.txt", w);
        wfile[w] = fopen(nm, "w");
    }
    for (int v = 0; v < nspan; v++) {
        uint32_t x = 0;
        for (int i = 0; i < nbasis; i++) if ((v >> i) & 1) x ^= basis[i];
        int w = __builtin_popcount(x);
        wdist[w]++;
        fprintf(wfile[w], "%u\n", x);
    }
    for (int w = 0; w <= n; w++) fclose(wfile[w]);
    fprintf(stderr, "code weight distribution:");
    for (int w = 0; w <= n; w++) if (wdist[w]) fprintf(stderr, " %d:%lld", w, wdist[w]);
    fprintf(stderr, "\n");

    /* B. s=4 game */
    fm4 = fopen("output/max4caps.txt", "w");
    for (uint32_t m = 0; m <= allmask; m++) scan4(m);
    fclose(fm4);
    fprintf(stderr, "safe4:");
    long long safe4tot = 0, max4tot = 0;
    for (int k = 0; k <= n; k++) if (safe4_by_k[k]) { fprintf(stderr, " %d:%lld(max %lld)", k, safe4_by_k[k], max4_by_k[k]); max4tot += max4_by_k[k]; safe4tot += safe4_by_k[k]; }
    fprintf(stderr, "\nsafe4 total %lld, max4 total %lld\n", safe4tot, max4tot);

    /* C. blocking sets k = 7..11 */
    fb7 = fopen("output/blocking7.txt", "w");
    foreach_k(7, scan7);
    fclose(fb7);
    fprintf(stderr, "blocking 7-sets %lld (exposed %lld)\n", nblock7, nblock7_exp);

    /* mutual intersections of blocking 7-sets */
    {
        uint32_t *b7 = malloc((nblock7 ? nblock7 : 1) * sizeof(uint32_t));
        long long z = 0;
        fb7 = fopen("output/blocking7.txt", "r");
        char line[256];
        while (fgets(line, sizeof line, fb7)) {
            char *sp = strrchr(line, ' ');
            b7[z++] = (uint32_t)strtoul(sp + 1, NULL, 10);
        }
        fclose(fb7);
        for (long long i = 0; i < z; i++)
            for (long long j = i + 1; j < z; j++) {
                int c = __builtin_popcount(b7[i] & b7[j]);
                if (c <= 7) heptad_mutual[c]++;
            }
        free(b7);
    }

    long long blocking_exp[16] = {0}, blocking_all[16] = {0};
    for (int k = 8; k <= 11; k++) {
        char nm[128]; snprintf(nm, sizeof nm, "output/blocking_%d.txt", k);
        FILE *fk = fopen(nm, "w");
        long long call = 0, cex = 0;
        uint32_t m = (1u << k) - 1;
        while ((m & (1u << n)) == 0) {
            if (disjoint_hexads(m) == 0) {
                call++;
                int ex = exposed(m);
                if (ex) { cex++; fprintf(fk, "%u\n", m); }
            }
            uint32_t c = m & -m, r = m + c;
            if (r == 0 || (r & (1u << n))) break;
            m = r | (((r ^ m) >> 2) / c);
        }
        fclose(fk);
        blocking_all[k] = call; blocking_exp[k] = cex;
        fprintf(stderr, "blocking %d-sets: all %lld, exposed %lld\n", k, call, cex);
    }

    /* D. families_raw.json */
    FILE *fo = fopen("output/families_raw.json", "w");
    fprintf(fo, "{\n");
    fprintf(fo, "  \"board\": \"%s\",\n", argv[1]);
    fprintf(fo, "  \"hexad_code\": {\"rank\": %d, \"words\": %d, \"weight_distribution\": {", nbasis, nspan);
    int first = 1;
    for (int w = 0; w <= n; w++) if (wdist[w]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", w, wdist[w]); first = 0; }
    fprintf(fo, "}},\n");
    fprintf(fo, "  \"s4_game\": {\"safe_by_size\": {");
    first = 1;
    for (int k = 0; k <= n; k++) if (safe4_by_k[k]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", k, safe4_by_k[k]); first = 0; }
    fprintf(fo, "}, \"maximal_by_size\": {");
    first = 1;
    for (int k = 0; k <= n; k++) if (max4_by_k[k]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", k, max4_by_k[k]); first = 0; }
    fprintf(fo, "}},\n");
    fprintf(fo, "  \"blocking7\": {\"all\": %lld, \"exposed\": %lld, \"intersection_profile_rows\": [", nblock7, nblock7_exp);
    /* re-read blocking7.txt to emit per-set profiles grouped */
    fclose(fo);
    {
        /* aggregate: profile signature -> count */
        typedef struct { long long prof[7]; long long cnt; } Sig;
        static Sig sigs[4096]; int nsig = 0;
        fb7 = fopen("output/blocking7.txt", "r");
        char line[256];
        long long ex_total = 0;
        while (fgets(line, sizeof line, fb7)) {
            long long ex, p1, p2, p3, p4, p5, p6; unsigned msk;
            sscanf(line, "%lld %lld %lld %lld %lld %lld %lld %u", &ex, &p1, &p2, &p3, &p4, &p5, &p6, &msk);
            ex_total += ex;
            int found = 0;
            for (int i = 0; i < nsig; i++)
                if (sigs[i].prof[0] == p1 && sigs[i].prof[1] == p2 && sigs[i].prof[2] == p3 &&
                    sigs[i].prof[3] == p4 && sigs[i].prof[4] == p5 && sigs[i].prof[5] == p6) { sigs[i].cnt++; found = 1; break; }
            if (!found && nsig < 4096) {
                sigs[nsig].prof[0] = p1; sigs[nsig].prof[1] = p2; sigs[nsig].prof[2] = p3;
                sigs[nsig].prof[3] = p4; sigs[nsig].prof[4] = p5; sigs[nsig].prof[5] = p6;
                sigs[nsig].cnt = 1; nsig++;
            }
        }
        fclose(fb7);
        fo = fopen("output/families_raw.json", "a");
        first = 1;
        for (int i = 0; i < nsig; i++) {
            fprintf(fo, "%s{\"hexad_int_profile\": {\"1\": %lld, \"2\": %lld, \"3\": %lld, \"4\": %lld, \"5\": %lld, \"6\": %lld}, \"count\": %lld}",
                    first ? "" : ",\n   ", sigs[i].prof[0], sigs[i].prof[1], sigs[i].prof[2], sigs[i].prof[3], sigs[i].prof[4], sigs[i].prof[5], sigs[i].cnt);
            first = 0;
        }
        fprintf(fo, "], \"exposed_total\": %lld},\n", ex_total);
        fprintf(fo, "  \"blocking7_mutual_intersections\": {");
        first = 1;
        for (int c = 0; c <= 7; c++) if (heptad_mutual[c]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", c, heptad_mutual[c]); first = 0; }
        fprintf(fo, "},\n");
    }
    fprintf(fo, "  \"blocking_by_size\": {");
    first = 1;
    for (int k = 7; k <= 11; k++) {
        long long a = (k == 7) ? nblock7 : blocking_all[k];
        long long e = (k == 7) ? nblock7_exp : blocking_exp[k];
        if (a) { fprintf(fo, "%s\"%d\": {\"all\": %lld, \"exposed\": %lld}", first ? "" : ", ", k, a, e); first = 0; }
    }
    fprintf(fo, "},\n");
    fprintf(fo, "  \"note\": \"exposed = every point of B lies in a hexad meeting B only there; complement is then a terminal cap of the s=5 game\"\n");
    fprintf(fo, "}\n");
    fclose(fo);
    fprintf(stderr, "families_raw.json written\n");
    return 0;
}
