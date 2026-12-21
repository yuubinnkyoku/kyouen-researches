/* audit105: independent group / orbit audit for the point-line geometry
 *
 * usage: audit_group lines.txt spread.txt gens.txt mode [nodecap]
 *   mode = genonly | group | spread
 *
 * checks
 *   1. every generator: bijection, maps all NL lines onto lines, preserves the spread
 *   2. BFS closure of <gens> over all permutations -> |K| (and: all elements preserve the spread)
 *   3. orbits of unordered triples -> count, size histogram, canonical (min-index) reps
 *   4. count all spreads by canonical DFS (mode=spread)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int NP = 400, NL = 400, DEG = 8, NG = 10;
static int (*line)[8];
static int *spread, nspread;
static uint16_t **gen;

static long long now_ms(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return (long long)ts.tv_sec * 1000 + ts.tv_nsec / 1000000;
}
static int keycmp(const int *a, const int *b) {
    for (int j = 0; j < DEG; j++) if (a[j] != b[j]) return a[j] - b[j];
    return 0;
}
static int *lsorted;
static int cmp_lidx(const void *A, const void *B) {
    return keycmp(line[*(const int *)A], line[*(const int *)B]);
}
static int find_line(const int *key) {
    int lo = 0, hi = NL - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        int c = keycmp(line[lsorted[mid]], key);
        if (c == 0) return lsorted[mid];
        if (c < 0) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
static void sortkey(int *k) {
    for (int i = 0; i < DEG; i++) for (int j = i + 1; j < DEG; j++) if (k[j] < k[i]) { int t = k[i]; k[i] = k[j]; k[j] = t; }
}

/* ---------------- group BFS ---------------- */
static uint16_t *grp;
static int gcount = 0, gcap = 260000;
static int32_t *htab; static int hsize = 1 << 20;

static uint64_t hashp(const uint16_t *p) {
    uint64_t h = 1469598103934665603ULL;
    const unsigned char *b = (const unsigned char *)p;
    for (int i = 0; i < NP * 2; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}
static int hfind(const uint16_t *p, uint64_t h) {
    int m = hsize - 1, i = (int)(h & m);
    while (htab[i] >= 0) {
        if (memcmp(grp + (size_t)htab[i] * NP, p, (size_t)NP * 2) == 0) return htab[i];
        i = (i + 1) & m;
    }
    return -1;
}
static void hins(int idx, uint64_t h) {
    int m = hsize - 1, i = (int)(h & m);
    while (htab[i] >= 0) i = (i + 1) & m;
    htab[i] = idx;
}

/* ---------------- spread DFS ---------------- */
static int (*ptl)[16]; static int *nptl;
static unsigned char *lbl;
static long long n_spreads, dfs_nodes, dfs_cap; static int dfs_abort;
static int spchosen[512]; static int dump_mode = 0; static FILE *dumpf = NULL;
static void dfs_spread(int depth) {
    if (++dfs_nodes > dfs_cap) { dfs_abort = 1; return; }
    int p0 = -1;
    for (int p = 0; p < NP; p++) if (!lbl[p]) { p0 = p; break; }
    if (p0 < 0) {
        n_spreads++;
        if (dump_mode && dumpf) {
            for (int t = 0; t < depth; t++) fprintf(dumpf, "%d%c", spchosen[t], (t + 1 < depth) ? ' ' : '\n');
        }
        return;
    }
    for (int ci = 0; ci < nptl[p0] && !dfs_abort; ci++) {
        int l = ptl[p0][ci], ok = 1;
        for (int j = 0; j < DEG; j++) if (lbl[line[l][j]]) { ok = 0; break; }
        if (!ok) continue;
        for (int j = 0; j < DEG; j++) lbl[line[l][j]] = 1;
        spchosen[depth] = l;
        dfs_spread(depth + 1);
        for (int j = 0; j < DEG; j++) lbl[line[l][j]] = 0;
    }
}

static void run_spread_search(int dump) {
    ptl = malloc(sizeof(int[16]) * NP);
    nptl = calloc(NP, sizeof(int));
    for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) {
        int p = line[l][j];
        if (nptl[p] < 16) ptl[p][nptl[p]++] = l;
    }
    lbl = calloc(NP, 1);
    int degok = 1;
    for (int p = 0; p < NP; p++) if (nptl[p] != 8) degok = 0;
    dump_mode = dump;
    if (dump) { dumpf = fopen("spreads_all.txt", "w"); if (!dumpf) { printf("cannot write spreads_all.txt\n"); return; } }
    dfs_nodes = 0; n_spreads = 0; dfs_abort = 0;
    long long t0 = now_ms();
    dfs_spread(0);
    if (dumpf) { fclose(dumpf); dumpf = NULL; }
    printf("SPREAD_COUNT %lld nodes=%lld aborted=%d degok=%d wall=%lld ms\n",
           n_spreads, dfs_nodes, dfs_abort, degok, now_ms() - t0);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s lines spread gens mode [nodecap]\n", argv[0]); return 2; }
    const char *fl = argv[1], *fs = argv[2], *fg = argv[3], *mode = argv[4];
    dfs_cap = (argc > 5) ? atoll(argv[5]) : 200000000LL;

    /* ---- lines ---- */
    FILE *f = fopen(fl, "r"); if (!f) { perror(fl); return 1; }
    int *buf = malloc(sizeof(int) * 4000000), nb = 0, v;
    while (fscanf(f, "%d", &v) == 1) buf[nb++] = v;
    fclose(f);
    NL = nb / DEG;
    line = malloc(sizeof(int[8]) * NL);
    int maxp = -1;
    for (int l = 0; l < NL; l++) { for (int j = 0; j < DEG; j++) { line[l][j] = buf[l * DEG + j]; if (buf[l * DEG + j] > maxp) maxp = buf[l * DEG + j]; } sortkey(line[l]); }
    free(buf);
    NP = maxp + 1;
    lsorted = malloc(sizeof(int) * NL);
    for (int l = 0; l < NL; l++) lsorted[l] = l;
    qsort(lsorted, NL, sizeof(int), cmp_lidx);

    /* ---- spread ---- */
    nspread = 0;
    f = fopen(fs, "r");
    spread = malloc(sizeof(int) * 4096);
    if (f) { while (fscanf(f, "%d", &v) == 1 && nspread < 4096) spread[nspread++] = v; fclose(f); }

    /* ---- generators: skip '#' lines, then read all ints, chunk by NP ---- */
    f = fopen(fg, "r"); if (!f) { perror(fg); return 1; }
    {
        int *gbuf = malloc(sizeof(int) * 4000000), ng = 0;
        char lbuf[400000];
        while (fgets(lbuf, sizeof lbuf, f)) {
            if (lbuf[0] == '#' || lbuf[0] == '\n' || lbuf[0] == '\r') continue;
            char *p = lbuf; int adv = 0, x;
            while (sscanf(p, "%d%n", &x, &adv) == 1) { gbuf[ng++] = x; p += adv; }
        }
        fclose(f);
        if (ng % NP) { printf("gens: %d ints not a multiple of NP=%d\n", ng, NP); return 1; }
        NG = ng / NP;
        gen = malloc(sizeof(uint16_t *) * NG);
        for (int g = 0; g < NG; g++) {
            gen[g] = malloc((size_t)NP * 2);
            for (int p = 0; p < NP; p++) gen[g][p] = (uint16_t)gbuf[(size_t)g * NP + p];
        }
        free(gbuf);
    }
    printf("NP=%d NL=%d DEG=%d NG=%d nspread=%d\n", NP, NL, DEG, NG, nspread);
    fflush(stdout);

    /* ---- 1. generator checks ---- */
    unsigned char *cover = malloc(NP);
    unsigned char *spmark = malloc(NL);
    int *key = malloc(sizeof(int) * DEG);
    for (int g = 0; g < NG; g++) {
        memset(cover, 0, NP);
        int bij = 1;
        for (int p = 0; p < NP; p++) { int q = gen[g][p];
            if (q >= NP || cover[q]) { bij = 0; break; } cover[q] = 1; }
        int ncoll = 0;
        for (int l = 0; l < NL && bij; l++) {
            for (int j = 0; j < DEG; j++) key[j] = gen[g][line[l][j]];
            sortkey(key);
            if (find_line(key) < 0) ncoll++;
        }
        int sp_ok = 1;
        if (nspread) {
            memset(spmark, 0, NL);
            for (int i = 0; i < nspread; i++) spmark[spread[i]] = 1;
            for (int i = 0; i < nspread; i++) {
                int l = spread[i];
                for (int j = 0; j < DEG; j++) key[j] = gen[g][line[l][j]];
                sortkey(key);
                int im = find_line(key);
                if (im < 0 || !spmark[im]) { sp_ok = 0; break; }
            }
        }
        printf("GEN %d bijection=%s lines_onto_lines=%s (%d/%d) spread_invariant=%s\n",
               g, bij ? "OK" : "BAD", (bij && ncoll == 0) ? "OK" : "BAD", NL - ncoll, NL,
               sp_ok ? "OK" : "BAD");
    }
    fflush(stdout);
    if (!strcmp(mode, "genonly")) return 0;
    if (!strcmp(mode, "dump")) { run_spread_search(1); return 0; }

    /* ---- 2. BFS closure ---- */
    grp = malloc((size_t)gcap * NP * 2);
    if (!grp) { printf("alloc fail\n"); return 1; }
    htab = malloc(sizeof(int32_t) * hsize);
    memset(htab, 0xff, sizeof(int32_t) * hsize);
    for (int p = 0; p < NP; p++) grp[p] = (uint16_t)p;
    gcount = 1; hins(0, hashp(grp));
    uint16_t *tmp = malloc((size_t)NP * 2);
    long long t0 = now_ms();
    for (int i = 0; i < gcount; i++) {
        uint16_t *a = grp + (size_t)i * NP;
        for (int g = 0; g < NG; g++) {
            uint16_t *pg = gen[g];
            for (int p = 0; p < NP; p++) tmp[p] = pg[a[p]];
            uint64_t h = hashp(tmp);
            if (hfind(tmp, h) < 0) {
                if (gcount >= gcap) { printf("GROUP CAP HIT at %d\n", gcount); return 1; }
                memcpy(grp + (size_t)gcount * NP, tmp, (size_t)NP * 2);
                hins(gcount, h); gcount++;
            }
        }
        if ((i & 0x3FFFF) == 0) { printf("  bfs i=%d |K|so_far=%d (%lld ms)\n", i, gcount, now_ms() - t0); fflush(stdout); }
    }
    printf("GROUP_ORDER %d products=%lld wall=%lld ms\n", gcount, (long long)gcount * NG, now_ms() - t0);
    if (nspread) {
        memset(spmark, 0, NL);
        for (int i = 0; i < nspread; i++) spmark[spread[i]] = 1;
        int bad = 0;
        for (int i = 0; i < gcount && !bad; i++) {
            uint16_t *a = grp + (size_t)i * NP;
            for (int s = 0; s < nspread && !bad; s++) {
                int l = spread[s];
                for (int j = 0; j < DEG; j++) key[j] = a[line[l][j]];
                sortkey(key);
                int im = find_line(key);
                if (im < 0 || !spmark[im]) bad = 1;
            }
        }
        printf("ALL_%d_ELEMENTS_PRESERVE_SPREAD %s (x %d lines)\n", gcount, bad ? "NO" : "YES", nspread);
    }
    fflush(stdout);
    if (!strcmp(mode, "group")) return 0;

    /* ---- 3. triple orbits ---- */
    size_t nbits = (size_t)NP * NP * NP;
    unsigned char *vis = calloc((nbits + 7) / 8, 1);
    int *queue = malloc(sizeof(int) * ((size_t)gcap + 8));
    int *szs = malloc(sizeof(int) * 200000);
    int *reps = malloc(sizeof(int) * 200000);
    int norb = 0; long long tot = 0;
    t0 = now_ms();
    for (int a = 0; a < NP; a++) for (int b = a + 1; b < NP; b++) for (int c = b + 1; c < NP; c++) {
        size_t id = ((size_t)a * NP + b) * NP + c;
        if (vis[id >> 3] & (1 << (id & 7))) continue;
        int qh = 0, qt = 0;
        queue[qt++] = (int)id; vis[id >> 3] |= (unsigned char)(1 << (id & 7));
        int sz = 0, mn = (int)id;
        while (qh < qt) {
            int cur = queue[qh++]; sz++;
            if (cur < mn) mn = cur;
            int x = cur / (NP * NP), y = (cur / NP) % NP, z = cur % NP;
            for (int g = 0; g < NG; g++) {
                uint16_t *pg = gen[g];
                int nx = pg[x], ny = pg[y], nz = pg[z], t;
                if (nx > ny) { t = nx; nx = ny; ny = t; }
                if (ny > nz) { t = ny; ny = nz; nz = t; }
                if (nx > ny) { t = nx; nx = ny; ny = t; }
                size_t nid = ((size_t)nx * NP + ny) * NP + nz;
                if (!(vis[nid >> 3] & (1 << (nid & 7)))) { vis[nid >> 3] |= (unsigned char)(1 << (nid & 7)); queue[qt++] = (int)nid; }
            }
        }
        szs[norb] = sz; reps[norb] = mn; norb++; tot += sz;
    }
    printf("TRIPLE_ORBITS %d total=%lld C(400,3)=10586800 wall=%lld ms\n", norb, tot, now_ms() - t0);
    int *sc = malloc(sizeof(int) * norb);
    memcpy(sc, szs, sizeof(int) * norb);
    for (int i = 0; i < norb; i++) for (int j = i + 1; j < norb; j++) if (sc[j] < sc[i]) { int t = sc[i]; sc[i] = sc[j]; sc[j] = t; }
    printf("ORBIT_SIZE_HISTOGRAM");
    int run = 1;
    for (int i = 1; i <= norb; i++) {
        if (i < norb && sc[i] == sc[i - 1]) { run++; continue; }
        printf(" %dx%d", run, sc[i - 1]); run = 1;
    }
    printf("\n");
    FILE *fo = fopen("reps_found.txt", "w");
    for (int i = 0; i < norb; i++) {
        int id = reps[i], x = id / (NP * NP), y = (id / NP) % NP, z = id % NP;
        fprintf(fo, "%d %d %d %d\n", x, y, z, szs[i]);
    }
    fclose(fo);
    fflush(stdout);

    /* ---- 4. count spreads ---- */
    if (!strcmp(mode, "spread")) {
        run_spread_search(0);
    }
    return 0;
}
