/* probe2: fixed key packing; W10 pair intersection max; G1 child identity. */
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
    int cap = 1024, z = 0; uint32_t *v = malloc(cap * sizeof(uint32_t)); char line[64];
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '\n' || line[0] == '\r' || !line[0]) continue;
        if (z == cap) { cap *= 2; v = realloc(v, cap * sizeof(uint32_t)); }
        v[z++] = (uint32_t)strtoul(line, NULL, 10);
    }
    fclose(f); *cnt = z; return v;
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
    fread(g, 1, 1ull << n, fg); fclose(fg);
    int nw10; uint32_t *w10 = load_words("data/code_words_w10.txt", &nw10);

    /* W10 pair intersection histogram (all 189,420 pairs) */
    long long inter[25]; memset(inter, 0, sizeof inter);
    for (int i = 0; i < nw10; i++)
        for (int j = i + 1; j < nw10; j++)
            inter[__builtin_popcount(w10[i] & w10[j])]++;
    printf("W10 pair intersection histogram:");
    for (int c = 0; c <= 10; c++) if (inter[c]) printf(" %d:%lld", c, inter[c]);
    printf("\n");

    /* sampled G3 caps: c9 (exact), child profile (exact base-10 key), G1 child identity */
    FILE *f3 = fopen("output/masks_g3_k10.txt", "r");
    if (!f3) { perror("masks_g3"); return 2; }
    char line[64]; long long idx = 0;
    long long c9h[4] = {0};
    long long profh[10000]; memset(profh, 0, sizeof profh);
    /* G1 child identity: for sampled caps, record for each G1 child q: relation to (u,a,p) */
    long long g1child_kind[8]; memset(g1child_kind, 0, sizeof g1child_kind); /* 0=q=a,1=q in u part,2=q in H'..., just classify q vs u */
    long long n_with_u = 0;
    while (fgets(line, sizeof line, f3) && idx < 2000) {
        uint32_t S = (uint32_t)strtoul(line, NULL, 10);
        int c9 = 0; int ui = -1;
        for (int i = 0; i < nw10; i++) {
            int t = __builtin_popcount(S & w10[i]);
            if (t >= 9) { c9++; ui = i; }
        }
        c9h[c9 > 3 ? 3 : c9]++;
        if (ui >= 0) n_with_u++;
        int c[6] = {0}; int moves = 0;
        uint32_t u = ui >= 0 ? w10[ui] : 0;
        int a = ui >= 0 ? __builtin_ctz(u & ~S) : -1;
        for (int p = 0; p < n; p++) {
            if (S & (1u << p)) continue;
            int legal = 1;
            for (int i = 0; i < npc[p]; i++)
                if (__builtin_popcount(S & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
            if (!legal) continue;
            moves++;
            int cg = g[S | (1u << p)];
            c[cg]++;
            if (cg == 1 && ui >= 0) {
                /* classify: q == a? q in u? q not in u? */
                int kind = (p == a) ? 0 : ((u >> p) & 1) ? 1 : 2;
                g1child_kind[kind]++;
            }
        }
        int key = c[0] + 10*c[1] + 100*c[2] + 1000*c[3] + 10000*c[4];
        if (key < 10000) profh[key]++; 
        idx++;
    }
    fclose(f3);
    printf("G3 sample 2000: c9 hist {0:%lld, 1:%lld, 2:%lld, 3+:%lld}, with_u=%lld\n",
           c9h[0], c9h[1], c9h[2], c9h[3], n_with_u);
    printf("child profiles (G0*1+G1*10+G2*100+G3*1000):\n");
    for (int k = 0; k < 10000; k++)
        if (profh[k]) printf("   G0=%d G1=%d G2=%d G3=%d G4=%d : %lld caps\n",
                             k % 10, (k / 10) % 10, (k / 100) % 10, (k / 1000) % 10, k / 10000, profh[k]);
    printf("G1 children classification: q==a:%lld q_in_u:%lld q_not_in_u:%lld\n",
           g1child_kind[0], g1child_kind[1], g1child_kind[2]);
    return 0;
}
