/* Exact solver for the K(s) ladder of W(3,5) = GQ(5,5).
 *
 * mode "mpo"   : maximum partial ovoid = max clique of the non-collinearity
 *                graph (155-regular complement of the collinearity graph).
 *                Two-phase Tomita/MCS branch & bound with greedy-colouring
 *                bound; phase 1 finds the maximum size, phase 2 counts every
 *                clique of exactly that size.
 * mode "block" : minimum blocking set (hitting set of the 156 lines) by
 *                iterative deepening on the budget with the prune
 *                uncovered > 6*remaining-budget; counts minimum blocking sets
 *                and dumps one witness.
 *
 * Counting shortcuts used (point-transitivity of PSp(4,5) on points):
 *   #max partial ovoids  = 156 * M_p / K        (M_p through a fixed point p)
 *   #min blocking sets   = 156 * M'_p / tau     (M'_p through p)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 156
#define MAXW 3

static int N = 156, NL = 156;
static int LP[MAXN][6];
static uint64_t ADJ[MAXN][MAXW];   /* non-collinearity graph */
static uint64_t COLL[MAXN][MAXW];  /* collinearity graph */
static uint64_t PLM[MAXN][MAXW];   /* points -> incident lines (bit over lines) */
static uint64_t LINEMASK[MAXN];    /* unused, kept for clarity */

static int best;
static long long cnt;
static int order_[MAXN], color_[MAXN];
static int stamp[MAXN];
static int witness[MAXN];
static int have_witness;

static inline int GET(uint64_t *s, int v) { return (int)((s[v >> 6] >> (v & 63)) & 1ULL); }
static inline void SETB(uint64_t *s, int v) { s[v >> 6] |= (1ULL << (v & 63)); }
static inline void CLRB(uint64_t *s, int v) { s[v >> 6] &= ~(1ULL << (v & 63)); }
static int PC(uint64_t *s) { int c = 0, w; for (w = 0; w < MAXW; w++) c += __builtin_popcountll(s[w]); return c; }

/* ---------- colouring of the induced subgraph on P ---------- */
static int colour_sort(uint64_t *P) {
    int k = 0, col = 0, rem = PC(P);
    uint64_t unc[MAXW];
    memcpy(unc, P, sizeof unc);
    while (rem) {
        col++;
        uint64_t av[MAXW];
        memcpy(av, unc, sizeof av);
        int v, w;
        for (v = 0; v < N; v++) {
            if (!GET(av, v)) continue;
            order_[k] = v; color_[k] = col; k++; rem--;
            CLRB(unc, v);
            for (w = 0; w < MAXW; w++) av[w] &= ~ADJ[v][w];
            CLRB(av, v);
        }
    }
    return k;
}

/* ---------- phase 1: maximum clique size ---------- */
static void findmax(uint64_t *P, int cur) {
    int k = colour_sort(P), i, w;
    for (i = k - 1; i >= 0; i--) {
        if (cur + color_[i] <= best) return;
        int v = order_[i];
        uint64_t np[MAXW];
        for (w = 0; w < MAXW; w++) np[w] = P[w] & ADJ[v][w];
        if (cur + 1 > best) {
            best = cur + 1;
            if (!have_witness) { memcpy(witness, stamp, sizeof(int) * (cur + 1)); witness[cur] = v; have_witness = 1; }
        }
        stamp[cur] = v;
        findmax(np, cur + 1);
        CLRB(P, v);
    }
}

/* ---------- phase 2: count cliques of size exactly best ---------- */
static void countmax(uint64_t *P, int cur) {
    if (cur == best) { cnt++; return; }
    /* every remaining candidate already forms a clique of size cur+1 = best;
       the canonical (decreasing order) discipline counts each such clique
       exactly once, so the whole layer can be added at once. */
    if (cur + 1 == best) { cnt += PC(P); return; }
    int k = colour_sort(P), i, w;
    for (i = k - 1; i >= 0; i--) {
        if (cur + color_[i] < best) return;
        int v = order_[i];
        uint64_t np[MAXW];
        for (w = 0; w < MAXW; w++) np[w] = P[w] & ADJ[v][w];
        countmax(np, cur + 1);
        CLRB(P, v);
    }
}

/* ---------- minimum blocking set ---------- */
static int budget_g;
static long long block_cnt;
static int block_witness[MAXN];
static int block_have;

static void hit(uint64_t *unc, int used, uint64_t *ban) {
    int w;
    if (!PC(unc)) {
        block_cnt++;
        if (!block_have) { memcpy(block_witness, stamp, sizeof(int) * used); block_have = 1; }
        return;
    }
    int r = budget_g - used;
    if (r <= 0) return;
    if (PC(unc) > 6 * r) return;
    /* pick the uncovered line with the fewest allowed (non-banned) points */
    int bl = -1, bc = 99, li, t;
    for (li = 0; li < NL; li++) {
        if (!GET(unc, li)) continue;
        int c = 0;
        for (t = 0; t < 6; t++) if (!GET(ban, LP[li][t])) c++;
        if (c == 0) return;
        if (c < bc) { bc = c; bl = li; if (c == 1) break; }
    }
    uint64_t ban2[MAXW];
    memcpy(ban2, ban, sizeof ban2);
    for (t = 0; t < 6; t++) {
        int p = LP[bl][t];
        if (GET(ban2, p)) continue;
        uint64_t nu[MAXW];
        for (w = 0; w < MAXW; w++) nu[w] = unc[w] & ~PLM[p][w];
        stamp[used] = p;
        if (used + 1 == budget_g) {
            if (!PC(nu)) {
                block_cnt++;
                if (!block_have) { memcpy(block_witness, stamp, sizeof(int) * (used + 1)); block_have = 1; }
            }
        } else {
            hit(nu, used + 1, ban2);
        }
        SETB(ban2, p);
    }
}

int main(int argc, char **argv) {
    const char *mode = (argc > 1) ? argv[1] : "mpo";
    FILE *f = fopen("board.txt", "r");
    if (!f) { fprintf(stderr, "board.txt missing\n"); return 1; }
    if (fscanf(f, "%d %d", &N, &NL) != 2) return 1;
    int i, j, k, w;
    for (i = 0; i < NL; i++) for (j = 0; j < 6; j++) if (fscanf(f, "%d", &LP[i][j]) != 1) return 1;
    fclose(f);

    /* incidence: point -> lines */
    for (i = 0; i < NL; i++) for (j = 0; j < 6; j++) SETB(PLM[LP[i][j]], i);
    /* collinearity + non-collinearity adjacency */
    for (i = 0; i < NL; i++) {
        for (j = 0; j < 6; j++) for (k = 0; k < 6; k++) if (j != k) SETB(COLL[LP[i][j]], LP[i][k]);
    }
    for (i = 0; i < N; i++) for (w = 0; w < MAXW; w++) {
        ADJ[i][w] = ~COLL[i][w];
        if (w == MAXW - 1 && (N & 63)) ADJ[i][w] &= (1ULL << (N & 63)) - 1ULL;
    }
    for (i = 0; i < N; i++) CLRB(ADJ[i], i);

    if (!strcmp(mode, "mpo")) {
        uint64_t P[MAXW];
        for (i = 0; i < N; i++) for (w = 0; w < MAXW; w++) P[w] = (uint64_t)-1;
        if (N & 63) P[MAXW - 1] &= (1ULL << (N & 63)) - 1ULL;
        best = 0; have_witness = 0;
        findmax(P, 0);
        printf("global_max %d\n", best);
        fflush(stdout);
        printf("global_witness");
        for (i = 0; i < best; i++) printf(" %d", witness[i]);
        printf("\n");
        fflush(stdout);
        if (!strcmp(mode, "max")) return 0;

        /* through a fixed point p = 0 */
        int p0 = 0;
        uint64_t Q[MAXW];
        for (w = 0; w < MAXW; w++) Q[w] = ADJ[p0][w];
        best = 0; have_witness = 0;
        findmax(Q, 0);
        int through = best + 1;
        printf("through_p %d\n", through);

        /* count cliques of size (through-1) inside Q */
        for (w = 0; w < MAXW; w++) Q[w] = ADJ[p0][w];
        best = through - 1; cnt = 0;
        countmax(Q, 0);
        printf("count_through_p %lld\n", cnt);
        printf("count_total_formula %lld\n", (long long)((double)156.0 * (double)cnt / (double)through + 0.5));
        printf("divisibility %lld %d\n", cnt * 156, through);
    } else {
        int b;
        for (b = 27; b <= 40; b++) {
            uint64_t unc[MAXW], ban[MAXW];
            for (w = 0; w < MAXW; w++) { unc[w] = 0; ban[w] = 0; }
            for (i = 0; i < NL; i++) SETB(unc, i);
            int p0 = 0;
            for (w = 0; w < MAXW; w++) unc[w] &= ~PLM[p0][w];
            budget_g = b; block_cnt = 0; block_have = 0;
            stamp[0] = p0;
            hit(unc, 1, ban);
            printf("budget %d count %lld\n", b, block_cnt);
            if (block_cnt > 0) {
                printf("tau %d\n", b);
                printf("count_min_through_p %lld\n", block_cnt);
                printf("count_min_formula %lld\n", (long long)((double)156.0 * (double)block_cnt / (double)b + 0.5));
                printf("witness");
                for (i = 0; i < b; i++) printf(" %d", block_witness[i]);
                printf("\n");
                break;
            }
        }
    }
    return 0;
}
