/* Quick probe: test the hypothesis "G3@10 = { u \ {a} + {p} : u W10, a in u, p not in u }"
 * and related facts, before writing the full census program.
 * Build: gcc -O2 -o scripts/probe_hypothesis.exe scripts/probe_hypothesis.c
 * Run:   ./scripts/probe_hypothesis.exe data/board_w22.txt output/grundy.bin
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;
static uint8_t *g;

static uint32_t *load_words(const char *path, int *cnt) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    int cap = 1024, z = 0;
    uint32_t *v = malloc(cap * sizeof(uint32_t));
    char line[64];
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '\n' || line[0] == '\r' || !line[0]) continue;
        if (z == cap) { cap *= 2; v = realloc(v, cap * sizeof(uint32_t)); }
        v[z++] = (uint32_t)strtoul(line, NULL, 10);
    }
    fclose(f);
    *cnt = z;
    return v;
}
static int hexads_in(uint32_t m) {  /* number of hexads fully contained in m */
    int c = 0;
    for (int i = 0; i < nb; i++) if ((m & blocks[i]) == blocks[i]) c++;
    return c;
}
static int is_safe(uint32_t m) { return hexads_in(m) == 0; }
static int fives(uint32_t m) {      /* hexads meeting m in exactly 5 points */
    int c = 0;
    for (int i = 0; i < nb; i++)
        if (__builtin_popcount(m & blocks[i]) == 5) c++;
    return c;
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

    g = malloc(1ull << n);
    FILE *fg = fopen(argv[2], "rb");
    if (!fg) { perror("grundy.bin"); return 2; }
    fread(g, 1, 1ull << n, fg);
    fclose(fg);

    int nw10; uint32_t *w10 = load_words("data/code_words_w10.txt", &nw10);
    printf("W10 words: %d\n", nw10);

    /* fact A: is every W10 word s4-maximal at every outside point?
     * count outside points q with u+{q} SAFE (no hexad) */
    long long tot_safe_ext = 0;
    int words_with_safe_ext = 0;
    for (int i = 0; i < nw10; i++) {
        uint32_t u = w10[i];
        int c = 0;
        for (int p = 0; p < n; p++) {
            if (u & (1u << p)) continue;
            if (is_safe(u | (1u << p))) c++;
        }
        tot_safe_ext += c;
        if (c) words_with_safe_ext++;
    }
    printf("A) W10 safe extensions: total=%lld words_with=%d (0 => fully s4-maximal)\n",
           tot_safe_ext, words_with_safe_ext);

    /* fact B: hypothesis test — for all (u,a,p): S = u\{a}+{p}, record g[S] histogram */
    long long gh[8] = {0}; long long ntest = 0;
    for (int i = 0; i < nw10; i++) {
        uint32_t u = w10[i];
        for (int a = 0; a < n; a++) {
            if (!(u & (1u << a))) continue;
            uint32_t s9 = u & ~(1u << a);
            for (int p = 0; p < n; p++) {
                if (u & (1u << p)) continue;
                uint32_t S = s9 | (1u << p);
                if (!is_safe(S)) { gh[7]++; continue; }
                gh[g[S]]++; ntest++;
            }
        }
    }
    printf("B) (u,a,p) caps: safe g-hist G0=%lld G1=%lld G2=%lld G3=%lld unsafe=%lld (tested safe=%lld)\n",
           gh[0], gh[1], gh[2], gh[3], gh[7], ntest);

    /* fact C: sample 1000 G3 caps: count c9 = # W10 words meeting in >= 9 */
    FILE *f3 = fopen("output/masks_g3_k10.txt", "r");
    if (!f3) { perror("masks_g3"); return 2; }
    char line[64]; long long idx = 0;
    long long c9hist[8] = {0};
    while (fgets(line, sizeof line, f3) && idx < 1000) {
        uint32_t S = (uint32_t)strtoul(line, NULL, 10);
        int c9 = 0;
        for (int i = 0; i < nw10; i++) {
            int t = __builtin_popcount(S & w10[i]);
            if (t >= 9) c9++;
        }
        if (c9 < 8) c9 = 8;
        c9hist[c9]++;
        idx++;
    }
    fclose(f3);
    printf("C) first 1000 G3 caps: c9 histogram {<9:%lld, 9:%lld, 10:%lld}\n",
           c9hist[8], c9hist[9], c9hist[10]);

    /* fact D: sample 1000 G3 caps: child profile (G values of legal children) */
    f3 = fopen("output/masks_g3_k10.txt", "r");
    idx = 0; long long profhist[4096]; memset(profhist, 0, sizeof profhist);
    long long nchildren_tot = 0;
    while (fgets(line, sizeof line, f3) && idx < 1000) {
        uint32_t S = (uint32_t)strtoul(line, NULL, 10);
        int c[5] = {0}; int moves = 0;
        for (int p = 0; p < n; p++) {
            if (S & (1u << p)) continue;
            int legal = 1;
            for (int i = 0; i < npc[p]; i++)
                if (__builtin_popcount(S & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
            if (!legal) continue;
            moves++;
            c[g[S | (1u << p)]]++;
        }
        int key = c[0] * 64 + c[1] * 16 + c[2] * 4 + c[3];
        profhist[key]++; nchildren_tot += moves;
        idx++;
    }
    fclose(f3);
    printf("D) first 1000 G3 caps: child profiles (G0,G1,G2,G3 -> key, count), moves avg %.2f\n",
           nchildren_tot / 1000.0);
    for (int k = 0; k < 4096; k++)
        if (profhist[k]) printf("   profile G0=%d G1=%d G2=%d G3=%d : %lld caps\n",
                                k / 64, (k / 16) % 4, (k / 4) % 4, k % 4, profhist[k]);

    /* fact E: for sampled G3 caps with c9 == 1: identify u, a = u\S, p = S\u;
     * is a legal? is u+{p} safe? */
    f3 = fopen("output/masks_g3_k10.txt", "r");
    idx = 0; long long with_u = 0, a_legal = 0;
    while (fgets(line, sizeof line, f3) && idx < 1000) {
        uint32_t S = (uint32_t)strtoul(line, NULL, 10);
        int ci = -1;
        for (int i = 0; i < nw10; i++)
            if (__builtin_popcount(S & w10[i]) >= 9) { ci = i; break; }
        if (ci < 0) continue;
        with_u++;
        uint32_t u = w10[ci];
        int a = __builtin_ctz(u & ~S);       /* u \ S */
        int p = __builtin_ctz(S & ~u);       /* S \ u */
        int legal = 1;
        for (int i = 0; i < npc[a]; i++)
            if (__builtin_popcount(S & blocks[pcnt[a][i]]) >= 5) { legal = 0; break; }
        if (legal) a_legal++;
        idx++;
    }
    fclose(f3);
    printf("E) sampled G3 caps containing a W10 9-subset: %lld / 1000; move 'a' legal in %lld\n",
           with_u, a_legal);
    return 0;
}
