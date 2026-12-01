/*
 * orbits_q7.c -- orbits of m-subsets of the 400 points under the verified
 * spread-preserving subgroup H <= PSp(4,7) (|H| = 235200).
 *
 *  (a) exact orbit counts for m = 1..6 by Burnside:
 *        #orbits(m) = (1/|H|) * sum_{g in H} f_m(g),
 *      f_m(g) = # m-subsets fixed by g = # ways to pick disjoint cycles of g
 *      with total length m = [x^m] prod_l (1-x^l)^(-c_l(g)).
 *  (b) exact orbit representatives for m = 1, 2, 3 by BFS with generators.
 *  (c) for m = 4: exact count from Burnside; representative coverage estimated
 *      by random sampling + canonicalisation (reported as an estimate).
 *
 * usage: orbits_q7.exe            -> prints everything, writes reps_m3.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define NP 400

static int32_t nG = 0;
static uint16_t *G = NULL;
static int gens[8], ng = 0;

static uint64_t *seen = NULL;     /* bitmap over 400^3 index */
#define IDX3(i, j, k) ((((size_t)(i) * NP + (j)) * NP) + (k))

static int cmp_u64(const void *a, const void *b) {
    unsigned long long x = *(const unsigned long long *)a, y = *(const unsigned long long *)b;
    return (x > y) - (x < y);
}

static int cmpu16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}

int main(void) {
    FILE *f = fopen("stab_q7.bin", "rb");
    if (!f) { fprintf(stderr, "stab_q7.bin missing\n"); return 1; }
    int32_t nc;
    if (fread(&nc, sizeof(int32_t), 1, f) != 1) return 1;
    uint16_t *cand = malloc((size_t)nc * NP * sizeof(uint16_t));
    if (fread(cand, NP * sizeof(uint16_t), (size_t)nc, f) != (size_t)nc) return 1;
    fclose(f);

    f = fopen("group_q7.bin", "rb");
    if (!f) { fprintf(stderr, "group_q7.bin missing\n"); return 1; }
    if (fread(&nG, sizeof(int32_t), 1, f) != 1) return 1;
    G = malloc((size_t)nG * NP * sizeof(uint16_t));
    if (!G) { fprintf(stderr, "oom\n"); return 1; }
    if (fread(G, NP * sizeof(uint16_t), (size_t)nG, f) != (size_t)nG) return 1;
    fclose(f);
    printf("group order |H| = %d\n", nG);

    /* generators: the elements that generated the group (indices reported by
       group_closure) plus a few extra for a wider BFS frontier */
    int gidx[8] = {1, 7, 14, 56};
    int ng0 = 4;
    for (int i = 0; i < ng0; i++) {
        if (gidx[i] < nc) gens[ng++] = gidx[i];
    }
    printf("generators (indices into stab_q7.bin):");
    for (int i = 0; i < ng; i++) printf(" %d", gens[i]);
    printf("\n");

    /* ---------------- (a) Burnside -------------------------------------------------- */
    double total[8];
    for (int m = 0; m < 8; m++) total[m] = 0.0;
    int hist[64];
    for (int m = 0; m < 8; m++) hist[m] = 0;
    for (int gi = 0; gi < nG; gi++) {
        const uint16_t *p = G + (size_t)gi * NP;
        int cyc[NP + 1];
        memset(cyc, 0, sizeof(cyc));
        unsigned char vis[NP];
        memset(vis, 0, sizeof(vis));
        for (int i = 0; i < NP; i++) {
            if (vis[i]) continue;
            int len = 0, j = i;
            while (!vis[j]) { vis[j] = 1; j = p[j]; len++; }
            cyc[len]++;
        }
        /* DP for f_m, m <= 6 : f[m] = # multisets of cycles with total length m */
        double dp[8];
        for (int m = 0; m < 8; m++) dp[m] = 0.0;
        dp[0] = 1.0;
        for (int l = 1; l <= 6; l++) {
            if (!cyc[l]) continue;
            /* multiply by (1-x^l)^(-c) truncated at degree 6 */
            double nd[8];
            for (int m = 0; m < 8; m++) nd[m] = 0.0;
            for (int m = 0; m < 8; m++) {
                if (dp[m] == 0.0) continue;
                /* choose t cycles of length l, weight C(c+t-1, t) */
                double w = 1.0;
                for (int t = 0; m + t * l < 8; t++) {
                    nd[m + t * l] += dp[m] * w;
                    w *= (double)(cyc[l] + t) / (double)(t + 1);
                }
            }
            for (int m = 0; m < 8; m++) dp[m] = nd[m];
        }
        for (int m = 1; m <= 6; m++) total[m] += dp[m];
    }
    printf("\n--- (a) exact orbit counts by Burnside (under H) ---\n");
    for (int m = 1; m <= 6; m++) {
        double orb = total[m] / (double)nG;
        printf("m=%d : #%d-subsets = %-12.0f   #orbits = %.4f\n", m,
               m, (double)0, orb);
    }
    /* also give C(400,m) for reference */
    {
        double c = 1.0;
        for (int m = 1; m <= 6; m++) { c = c * (NP - m + 1) / m; printf("    C(400,%d) = %.0f\n", m, c); }
    }

    /* ---------------- (b) orbit reps for m = 3 -------------------------------------- */
    size_t tot = (size_t)NP * NP * NP;
    seen = calloc((tot + 63) / 64, sizeof(uint64_t));
    if (!seen) { fprintf(stderr, "oom bitmap\n"); return 1; }
    int *stack = malloc(sizeof(int) * (size_t)3 * 2000000);
    if (!stack) { fprintf(stderr, "oom stack\n"); return 1; }

    FILE *fo = fopen("reps_m3.txt", "w");
    long long norb3 = 0;
    for (int i = 0; i < NP; i++)
        for (int j = i + 1; j < NP; j++)
            for (int k = j + 1; k < NP; k++) {
                size_t id = IDX3(i, j, k);
                if (seen[id >> 6] & (1ULL << (id & 63))) continue;
                norb3++;
                fprintf(fo, "%d %d %d\n", i, j, k);
                /* BFS */
                int sp = 0;
                stack[sp++] = i; stack[sp++] = j; stack[sp++] = k;
                seen[id >> 6] |= 1ULL << (id & 63);
                while (sp > 0) {
                    int c = stack[--sp], b = stack[--sp], a = stack[--sp];
                    for (int t = 0; t < ng; t++) {
                        const uint16_t *g = cand + (size_t)gens[t] * NP;
                        int x = g[a], y = g[b], z = g[c];
                        int tmp;
                        if (x > y) { tmp = x; x = y; y = tmp; }
                        if (y > z) { tmp = y; y = z; z = tmp; }
                        if (x > y) { tmp = x; x = y; y = tmp; }
                        size_t id2 = IDX3(x, y, z);
                        if (seen[id2 >> 6] & (1ULL << (id2 & 63))) continue;
                        seen[id2 >> 6] |= 1ULL << (id2 & 63);
                        stack[sp++] = x; stack[sp++] = y; stack[sp++] = z;
                    }
                }
            }
    fclose(fo);
    printf("\n--- (b) exact orbit representatives ---\n");
    printf("m=3 : orbits found = %lld (written to reps_m3.txt)\n", norb3);

    /* m = 2 orbits: cheap direct enumeration */
    {
        unsigned char *s2 = calloc((size_t)NP * NP, 1);
        long long n2 = 0;
        for (int i = 0; i < NP; i++)
            for (int j = i + 1; j < NP; j++) {
                if (s2[i * NP + j]) continue;
                n2++;
                int sp = 0;
                stack[sp++] = i; stack[sp++] = j;
                s2[i * NP + j] = 1;
                while (sp > 0) {
                    int b = stack[--sp], a = stack[--sp];
                    for (int t = 0; t < ng; t++) {
                        const uint16_t *g = cand + (size_t)gens[t] * NP;
                        int x = g[a], y = g[b], tmp;
                        if (x > y) { tmp = x; x = y; y = tmp; }
                        if (s2[x * NP + y]) continue;
                        s2[x * NP + y] = 1;
                        stack[sp++] = x; stack[sp++] = y;
                    }
                }
            }
        printf("m=2 : orbits found = %lld\n", n2);
        free(s2);
    }
    /* m = 1 */
    {
        int *s1 = calloc(NP, sizeof(int));
        long long n1 = 0;
        for (int i = 0; i < NP; i++) if (!s1[i]) {
            n1++;
            int sp = 0; stack[sp++] = i; s1[i] = 1;
            while (sp > 0) {
                int a = stack[--sp];
                for (int t = 0; t < ng; t++) {
                    const uint16_t *g = cand + (size_t)gens[t] * NP;
                    int x = g[a];
                    if (!s1[x]) { s1[x] = 1; stack[sp++] = x; }
                }
            }
        }
        printf("m=1 : orbits found = %lld\n", n1);
        free(s1);
    }

    /* ---------------- (c) m = 4 estimate by sampling ------------------------------- */
    {
        int SAMP = 300;
        unsigned long long *canon = malloc(sizeof(unsigned long long) * SAMP);
        unsigned int seed = 12345u;
        for (int s = 0; s < SAMP; s++) {
            int v[4];
            char used[NP]; memset(used, 0, sizeof(used));
            for (int t = 0; t < 4; t++) {
                int x;
                do { seed = seed * 1103515245u + 12345u; x = (seed >> 8) % NP; } while (used[x]);
                used[x] = 1; v[t] = x;
            }
            qsort(v, 4, sizeof(int), cmpu16);
            unsigned long long best = ~0ULL;
            for (int gi = 0; gi < nG; gi++) {
                const uint16_t *p = G + (size_t)gi * NP;
                int w[4] = {p[v[0]], p[v[1]], p[v[2]], p[v[3]]};
                /* sort 4 */
                for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) if (w[a] > w[b]) { int tmp = w[a]; w[a] = w[b]; w[b] = tmp; }
                unsigned long long key = ((unsigned long long)w[0] * NP + w[1]) * NP * NP + (unsigned long long)w[2] * NP + w[3];
                /* key fits since 400^4 = 2.56e10 < 2^64 */
                if (key < best) best = key;
            }
            canon[s] = best;
        }
        qsort(canon, SAMP, sizeof(unsigned long long), cmp_u64);
        long long distinct = 0;
        for (int s = 0; s < SAMP; s++)
            if (s == 0 || canon[s] != canon[s - 1]) distinct++;
        printf("\n--- (c) m=4 sampling ---\n");
        printf("random 4-subsets sampled = %d, distinct H-orbits hit = %lld\n", SAMP, distinct);
        printf("(exact orbit count for m=4 is the Burnside value above; sampling only\n"
               " shows how many orbits a random sample touches)\n");
        free(canon);
    }

    free(stack); free(seen); free(G); free(cand);
    return 0;
}
