/* Exact enumeration of 3-ovoids of W(3,5) through a fixed point p, using the
 * point-stabilizer symmetry to reduce the 10^6 top-level configurations to orbits.
 *
 * Modes:
 *   m3g.exe orbits                      -> print group order + orbit stats, write orbits.txt
 *   m3g.exe count <lo> <hi> <maxsec> <out>  -> per-orbit solution counts (orbits [lo,hi))
 *   m3g.exe slice <lo> <hi> <out>       -> per-config counts for config idx in [lo,hi)
 *   m3g.exe one <idx> <maxsec>          -> single config
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define Q 5
#define NB 156
#define NL 200
#define WORDS 3
#define NIDX 1000000
#define MAXG 200000

static int pts[NB][4];
static int npts = 0;
static int code2idx[625];
static int lines[NL][6];
static int nlines = 0;
static int ptlines[NB][6];
static int nptl[NB];
static uint64_t adjm[NB][WORDS];
static int pthrough[6];
static int pfree[6][5];
static int loc_k[NB], loc_j[NB];

static int mod5(int x) { x %= Q; if (x < 0) x += Q; return x; }
static int bil(const int *a, const int *b) { return mod5(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]); }
static int inv5(int a) { if (a==1) return 1; if (a==2) return 3; if (a==3) return 2; return 4; }
static int pcode(const int *v) { return v[0]*125+v[1]*25+v[2]*5+v[3]; }
static int canon(int v[4]) {
    int i; for (i = 0; i < 4; i++) if (v[i]) break;
    if (i == 4) return -1;
    int s = inv5(v[i]);
    for (int j = 0; j < 4; j++) v[j] = mod5(v[j]*s);
    return 0;
}

static void build_board(void) {
    for (int c = 0; c < 625; c++) code2idx[c] = -1;
    static int found[625][4], fcodes[625]; int nf = 0;
    for (int c = 0; c < 625; c++) {
        int v[4], t = c;
        for (int j = 3; j >= 0; j--) { v[j] = t % 5; t /= 5; }
        if (canon(v)) continue;
        int code = pcode(v);
        if (code2idx[code] == 0) continue;
        code2idx[code] = 0; fcodes[nf] = code;
        memcpy(found[nf], v, sizeof v); nf++;
    }
    for (int i = 1; i < nf; i++) {
        int c = fcodes[i], v[4]; memcpy(v, found[i], sizeof v); int j = i - 1;
        while (j >= 0 && fcodes[j] > c) { fcodes[j+1] = fcodes[j]; memcpy(found[j+1], found[j], sizeof v); j--; }
        fcodes[j+1] = c; memcpy(found[j+1], v, sizeof v);
    }
    npts = nf;
    for (int i = 0; i < npts; i++) memcpy(pts[i], found[i], sizeof pts[i]);
    int target = pcode((int[]){1,0,0,0}); int ti = -1;
    for (int i = 0; i < npts; i++) if (pcode(pts[i]) == target) ti = i;
    if (ti < 0) { fprintf(stderr, "FATAL target\n"); exit(1); }
    if (ti) { int t[4]; memcpy(t, pts[0], sizeof t); memcpy(pts[0], pts[ti], sizeof t); memcpy(pts[ti], t, sizeof t); }
    for (int c = 0; c < 625; c++) code2idx[c] = -1;
    for (int i = 0; i < npts; i++) code2idx[pcode(pts[i])] = i;

    nlines = 0;
    for (int i = 0; i < npts; i++) for (int j = i+1; j < npts; j++) {
        if (bil(pts[i], pts[j]) != 0) continue;
        int set[6], ns = 0, seen[625];
        memset(seen, 0, sizeof seen);
        for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) {
            if (!a && !b) continue;
            int w[4];
            for (int k = 0; k < 4; k++) w[k] = mod5(a*pts[i][k] + b*pts[j][k]);
            if (canon(w)) continue;
            int c = pcode(w);
            if (seen[c]) continue;
            seen[c] = 1; set[ns++] = code2idx[c];
        }
        if (ns != 6) { fprintf(stderr, "FATAL span\n"); exit(1); }
        for (int x = 1; x < 6; x++) { int v = set[x], y = x-1; while (y >= 0 && set[y] > v) { set[y+1] = set[y]; y--; } set[y+1] = v; }
        int dup = 0;
        for (int l = 0; l < nlines && !dup; l++) if (!memcmp(lines[l], set, sizeof set)) dup = 1;
        if (!dup) { memcpy(lines[nlines], set, sizeof set); nlines++; }
    }
    for (int i = 0; i < npts; i++) nptl[i] = 0;
    for (int l = 0; l < nlines; l++) for (int j = 0; j < 6; j++) ptlines[lines[l][j]][nptl[lines[l][j]]++] = l;
    memset(adjm, 0, sizeof adjm);
    for (int i = 0; i < npts; i++) for (int j = 0; j < npts; j++) if (i != j && bil(pts[i], pts[j]) == 0)
        adjm[i][j >> 6] |= (uint64_t)1 << (j & 63);
    for (int k = 0; k < 6; k++) pthrough[k] = ptlines[0][k];
    for (int k = 0; k < 6; k++) {
        int m = 0;
        for (int j = 0; j < 6; j++) if (lines[pthrough[k]][j]) pfree[k][m++] = lines[pthrough[k]][j];
        if (m != 5) { fprintf(stderr, "FATAL pfree\n"); exit(1); }
    }
    for (int i = 0; i < NB; i++) loc_k[i] = loc_j[i] = -1;
    for (int k = 0; k < 6; k++) for (int j = 0; j < 5; j++) { loc_k[pfree[k][j]] = k; loc_j[pfree[k][j]] = j; }
}

static void verify_board(void) {
    int bad = 0;
    for (int i = 0; i < npts; i++) {
        if (nptl[i] != 6) bad = 1;
        int pc = __builtin_popcountll(adjm[i][0])+__builtin_popcountll(adjm[i][1])+__builtin_popcountll(adjm[i][2]);
        if (pc != 30) bad = 1;
    }
    for (int l = 0; l < nlines; l++) for (int a = 0; a < 6; a++) for (int b = a+1; b < 6; b++)
        if (bil(pts[lines[l][a]], pts[lines[l][b]]) != 0) bad = 1;
    printf("board: points=%d lines=%d verify=%s\n", npts, nlines, bad ? "FAIL" : "OK");
    if (bad || npts != 156 || nlines != 156) { fprintf(stderr, "FATAL board\n"); exit(1); }
}

/* ---------------- group: transvections t_u(x)=x+B(x,u)u ------------- */
static uint8_t *gset; static int ng; static int32_t *gh; static const int GHSZ = 1 << 19;
static void perm_from_matrix(const int M[4][4], uint8_t *out) {
    for (int i = 0; i < npts; i++) {
        int w[4] = {0,0,0,0};
        for (int r = 0; r < 4; r++) { int s = 0; for (int c = 0; c < 4; c++) s += M[r][c]*pts[i][c]; w[r] = mod5(s); }
        if (canon(w)) { fprintf(stderr, "FATAL matrix singular on point\n"); exit(1); }
        int idx = code2idx[pcode(w)];
        if (idx < 0) { fprintf(stderr, "FATAL perm lookup\n"); exit(1); }
        out[i] = (uint8_t)idx;
    }
}
static uint32_t hashperm(const uint8_t *p) {
    uint32_t h = 2166136261u;
    for (int i = 0; i < NB; i++) { h ^= p[i]; h *= 16777619u; }
    return h;
}
static int perm_find(const uint8_t *p) {
    uint32_t h = hashperm(p) & (GHSZ-1);
    for (;;) {
        int32_t v = gh[h];
        if (v < 0) return -1;
        if (!memcmp(gset + (size_t)v*NB, p, NB)) return v;
        h = (h+1) & (GHSZ-1);
    }
}
static int perm_add(const uint8_t *p) {
    if (ng >= MAXG) { fprintf(stderr, "group too large\n"); exit(1); }
    int ex = perm_find(p);
    if (ex >= 0) return ex;
    memcpy(gset + (size_t)ng*NB, p, NB);
    uint32_t h = hashperm(p) & (GHSZ-1);
    while (gh[h] >= 0) h = (h+1) & (GHSZ-1);
    gh[h] = ng;
    return ng++;
}

/* config helpers */
static const int pairtab[10][2] = {{0,1},{0,2},{1,2},{0,3},{1,3},{2,3},{0,4},{1,4},{2,4},{3,4}};
static int pairindex(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    for (int i = 0; i < 10; i++) if (pairtab[i][0]==a && pairtab[i][1]==b) return i;
    return -1;
}
static int pow10[7];
static int cfg_decode(long long idx, int d[6]) { for (int k=0;k<6;k++){ d[k]=(int)(idx%10); idx/=10; } return 0; }
static long long cfg_encode(const int d[6]) { long long s=0; for (int k=5;k>=0;k--) s = s*10 + d[k]; return s; }

/* generator action on configs */
#define MAXGEN 24
static int ngen = 0;
static int gen_idx[MAXGEN];
static int gline[MAXGEN][6];
static int gpair[MAXGEN][6][10];

static int mk_transvection(const int u[4]) {
    /* t_u(x) = x + B(x,u) u ; M[r][c] = delta + u[r]*(Ju)[c], (Ju) = (u1,-u0,u3,-u2) */
    int M[4][4] = {{0}};
    int Ju[4] = {u[1], mod5(-u[0]), u[3], mod5(-u[2])};
    for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) M[r][c] = (r==c?1:0) + mod5(u[r]*Ju[c]);
    for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) M[r][c] = mod5(M[r][c]);
    static uint8_t p[NB];
    perm_from_matrix(M, p);
    return perm_add(p);
}

/* ---------------- DFS engine (identical logic to m3.c) --------------- */
static uint8_t st[NB];
static uint8_t cin_[NL], cfree_[NL];
static int trail[NB]; static int ntrail;
static int qbuf[4096]; static uint8_t inq_[NL]; static int qh_, qt_;
static long long nodes = 0, sols = 0;

static void push(int l) { if (!inq_[l]) { inq_[l] = 1; qbuf[qt_++] = l; } }
static void setin(int i) {
    st[i] = 1; trail[ntrail++] = i;
    for (int k = 0; k < 6; k++) { int l = ptlines[i][k]; cin_[l]++; cfree_[l]--; push(l); }
}
static void setout(int i) {
    st[i] = 2; trail[ntrail++] = i;
    for (int k = 0; k < 6; k++) { int l = ptlines[i][k]; cfree_[l]--; push(l); }
}
static void undo(int mark) {
    for (int k = ntrail - 1; k >= mark; k--) {
        int i = trail[k];
        for (int t = 0; t < 6; t++) { int l = ptlines[i][t]; cfree_[l]++; if (st[i] == 1) cin_[l]--; }
        st[i] = 0;
    }
    ntrail = mark; qh_ = qt_ = 0; memset(inq_, 0, sizeof inq_);
}
static int propagate(void) {
    while (qh_ < qt_) {
        int l = qbuf[qh_++]; inq_[l] = 0;
        if (cin_[l] > 3) return 0;
        int s = cin_[l] + cfree_[l];
        if (s < 3) return 0;
        if (cfree_[l] == 0) continue;
        if (cin_[l] == 3) {
            for (int j = 0; j < 6; j++) { int x = lines[l][j]; if (st[x] == 0) { setout(x); if (cin_[l] > 3 || cin_[l] + cfree_[l] < 3) return 0; } }
        } else if (s == 3) {
            for (int j = 0; j < 6; j++) { int x = lines[l][j]; if (st[x] == 0) { setin(x); if (cin_[l] > 3 || cin_[l] + cfree_[l] < 3) return 0; } }
        }
    }
    return 1;
}
/* invariant accumulation */
static int inv_on = 0;
static long long inv_sols = 0;
typedef struct { uint64_t key; uint64_t cyc4; long long E; uint32_t hist[16]; long long cnt; int used; } Sig;
#define SIGHASH 262144
static Sig sigtab[SIGHASH];
static long long sig_n = 0;
static uint64_t g_cyc4; static uint32_t g_hist[16]; static long long g_E;
static void solution_invariants(void) {
    uint64_t S[WORDS] = {0,0,0};
    int list[NB], ns = 0;
    for (int i = 0; i < npts; i++) if (st[i] == 1) { S[i>>6] |= (uint64_t)1<<(i&63); list[ns++] = i; }
    if (ns != 78) { fprintf(stderr, "FATAL: solution size %d\n", ns); exit(1); }
    uint64_t hist[16]; memset(hist, 0, sizeof hist);
    uint64_t cyc = 0; long long E = 0;
    for (int a = 0; a < ns; a++) {
        int i = list[a];
        E += __builtin_popcountll(adjm[i][0]&S[0]) + __builtin_popcountll(adjm[i][1]&S[1]) + __builtin_popcountll(adjm[i][2]&S[2]);
        for (int b = a+1; b < ns; b++) {
            int j = list[b];
            int c = __builtin_popcountll(adjm[i][0]&adjm[j][0]&S[0])
                  + __builtin_popcountll(adjm[i][1]&adjm[j][1]&S[1])
                  + __builtin_popcountll(adjm[i][2]&adjm[j][2]&S[2]);
            hist[c]++; cyc += (uint64_t)c*(c-1)/2;
        }
    }
    g_E = E/2; g_cyc4 = cyc/2;
    for (int c = 0; c < 16; c++) g_hist[c] = (uint32_t)hist[c];
}
static uint64_t sighash(uint64_t cyc4, long long E, const uint32_t *h) {
    uint64_t x = cyc4*1000003ULL + (uint64_t)E*31ULL;
    for (int c = 0; c < 16; c++) x = x*1000003ULL + h[c];
    x ^= x>>29; x *= 0xbf58476d1ce4e5b9ULL; x ^= x>>32; return x;
}
static long long sig_hits = 0;
static void record_sig(long long mult) {
    uint64_t key = sighash(g_cyc4, g_E, g_hist), h = key;
    for (;;) {
        Sig *s = &sigtab[h & (SIGHASH-1)];
        if (!s->used) { s->used=1; s->key=key; s->cyc4=g_cyc4; s->E=g_E; memcpy(s->hist,g_hist,sizeof s->hist); s->cnt=mult; sig_n++; return; }
        if (s->key==key && s->cyc4==g_cyc4 && s->E==g_E && !memcmp(s->hist,g_hist,sizeof s->hist)) { s->cnt += mult; return; }
        h++;
    }
}
static long long inv_this = 0, inv_cap = 0;
static long long dfs(long long mult) {
    nodes++;
    int best = -1, bestf = 99;
    for (int l = 0; l < nlines; l++) if (cfree_[l] > 0 && cfree_[l] < bestf) { bestf = cfree_[l]; best = l; if (bestf == 1) break; }
    if (best < 0) {
        sols += mult;
        if (inv_on && (inv_cap <= 0 || inv_this < inv_cap)) { solution_invariants(); record_sig(1); inv_this++; inv_sols++; }
        return mult;
    }
    int p = -1;
    for (int j = 0; j < 6; j++) { int x = lines[best][j]; if (st[x] == 0) { p = x; break; } }
    if (p < 0) { fprintf(stderr, "FATAL open line\n"); exit(1); }
    long long r = 0; int mark = ntrail;
    setin(p); if (propagate()) r += dfs(mult); undo(mark);
    mark = ntrail;
    setout(p); if (propagate()) r += dfs(mult); undo(mark);
    return r;
}
static void reset_state(void) {
    memset(st, 0, sizeof st);
    for (int l = 0; l < nlines; l++) { cin_[l] = 0; cfree_[l] = 6; }
    ntrail = 0; qh_ = qt_ = 0; memset(inq_, 0, sizeof inq_);
}
/* seed config idx; returns 1 if consistent, else 0 */
static int seed_config(long long idx) {
    reset_state();
    int d[6]; cfg_decode(idx, d);
    setin(0);
    for (int k = 0; k < 6; k++) {
        int l = pthrough[k];
        int inmask = (1 << pairtab[d[k]][0]) | (1 << pairtab[d[k]][1]);
        for (int j = 0; j < 5; j++) {
            if (!(inmask & (1 << j))) continue;
            int x = pfree[k][j];
            if (st[x] == 0) setin(x);
            else if (st[x] != 1) return 0;
        }
        for (int j = 0; j < 5; j++) {
            if (inmask & (1 << j)) continue;
            int x = pfree[k][j];
            if (st[x] == 0) setout(x);
            else if (st[x] != 2) return 0;
        }
        if (!propagate()) return 0;
    }
    return 1;
}
static long long count_config(long long idx, long long mult) {
    reset_state();
    int d[6]; cfg_decode(idx, d);
    setin(0);
    for (int k = 0; k < 6; k++) {
        int inmask = (1 << pairtab[d[k]][0]) | (1 << pairtab[d[k]][1]);
        for (int j = 0; j < 5; j++) {
            int x = pfree[k][j];
            int want = (inmask >> j) & 1;
            if (st[x] == 0) { if (want) setin(x); else setout(x); }
            else if ((st[x] == 1) != (want != 0)) return 0;
        }
        if (!propagate()) return 0;
    }
    return dfs(mult);
}

int main(int argc, char **argv) {
    gset = (uint8_t *)malloc((size_t)MAXG*NB);
    gh = (int32_t *)malloc(sizeof(int32_t)*GHSZ);
    if (!gset || !gh) { fprintf(stderr, "alloc\n"); return 1; }
    for (int i = 0; i < GHSZ; i++) gh[i] = -1;
    ng = 0;
    pow10[0] = 1; for (int i = 1; i < 7; i++) pow10[i] = pow10[i-1]*10;

    build_board();
    verify_board();

    /* generators: transvections with u in e0^perp = {x1=0}, plus diagonals fixing p projectively */
    int cand[][4] = {
        {1,0,0,0},{0,0,1,0},{0,0,0,1},{1,0,1,0},{1,0,0,1},{0,0,1,1},{1,0,1,1},{1,0,1,3},
        {2,0,0,0},{0,0,2,0},{0,0,2,1},{1,0,2,3},{3,0,1,2},{2,0,2,2}
    };
    int ngen_cand = sizeof(cand)/sizeof(cand[0]);
    for (int c = 0; c < ngen_cand; c++) {
        int u[4] = {cand[c][0],cand[c][1],cand[c][2],cand[c][3]};
        int z = 1; for (int k=0;k<4;k++) if (u[k]) z = 0;
        if (z) continue;
        int gi = mk_transvection(u);
        int dup = 0; for (int k = 0; k < ngen; k++) if (gen_idx[k] == gi) dup = 1;
        if (!dup && ngen < MAXGEN) gen_idx[ngen++] = gi;
    }
    /* diagonal g = diag(a, a^-1, 1, 1) and diag(1,1,b,b^-1) : fix p projectively */
    for (int t = 0; t < 2; t++) {
        for (int lam = 2; lam <= 4; lam++) {
            int il = inv5(lam);
            int M[4][4] = {{0}};
            if (t == 0) { M[0][0]=lam; M[1][1]=il; M[2][2]=1; M[3][3]=1; }
            else        { M[0][0]=1; M[1][1]=1; M[2][2]=lam; M[3][3]=il; }
            static uint8_t p[NB];
            perm_from_matrix(M, p);
            int gi = perm_add(p);
            int dup = 0; for (int k = 0; k < ngen; k++) if (gen_idx[k] == gi) dup = 1;
            if (!dup && ngen < MAXGEN) gen_idx[ngen++] = gi;
        }
    }
    printf("generators=%d\n", ngen);
    for (int k = 0; k < ngen; k++) {
        const uint8_t *p = gset + (size_t)gen_idx[k]*NB;
        if (p[0] != 0) { fprintf(stderr, "FATAL: generator does not fix p\n"); return 1; }
    }
    /* group closure */
    {
        int i = 0;
        while (i < ng) {
            static uint8_t prod[NB], tmp[NB];
            const uint8_t *a = gset + (size_t)i*NB;
            for (int k = 0; k < ngen; k++) {
                const uint8_t *g = gset + (size_t)gen_idx[k]*NB;
                for (int t = 0; t < NB; t++) tmp[t] = a[g[t]];
                perm_add(tmp);
                for (int t = 0; t < NB; t++) prod[t] = g[a[t]];
                perm_add(prod);
            }
            i++;
        }
    }
    printf("group order (on points, as permutations)=%d\n", ng);

    /* generator action tables on the 6 lines through p and the 10 pairs */
    for (int k = 0; k < ngen; k++) {
        const uint8_t *p = gset + (size_t)gen_idx[k]*NB;
        for (int l = 0; l < 6; l++) {
            int img = p[pfree[l][0]];
            if (loc_k[img] < 0) { fprintf(stderr, "FATAL: image off p-star\n"); return 1; }
            gline[k][l] = loc_k[img];
        }
        /* check line map is a permutation */
        int seen[6] = {0,0,0,0,0,0};
        for (int l = 0; l < 6; l++) seen[gline[k][l]]++;
        for (int l = 0; l < 6; l++) if (seen[l] != 1) { fprintf(stderr, "FATAL: line map not bijective\n"); return 1; }
        for (int l = 0; l < 6; l++) for (int d = 0; d < 10; d++) {
            int x = pfree[l][pairtab[d][0]], y = pfree[l][pairtab[d][1]];
            int jx = loc_j[p[x]], jy = loc_j[p[y]];
            if (loc_k[p[x]] != gline[k][l] || loc_k[p[y]] != gline[k][l]) { fprintf(stderr, "FATAL pair map\n"); return 1; }
            gpair[k][l][d] = pairindex(jx, jy);
        }
    }

    const char *mode = (argc > 1) ? argv[1] : "orbits";

    /* ---- orbit computation on the 1e6 configs ---- */
    int32_t *oid = NULL; int32_t *orep = NULL; int32_t *osize = NULL; int norbit = 0;
    int do_orbits = (strcmp(mode,"orbits")==0 || strcmp(mode,"count")==0 || strcmp(mode,"probe")==0 || strcmp(mode,"dumpoid")==0);
    if (do_orbits) {
        oid = (int32_t *)malloc(sizeof(int32_t)*NIDX);
        orep = (int32_t *)malloc(sizeof(int32_t)*NIDX);
        osize = (int32_t *)malloc(sizeof(int32_t)*NIDX);
        if (!oid) { fprintf(stderr, "alloc2\n"); return 1; }
        for (int i = 0; i < NIDX; i++) oid[i] = -1;
        int *queue = (int *)malloc(sizeof(int)*NIDX);
        clock_t t0 = clock();
        for (int s = 0; s < NIDX; s++) {
            if (oid[s] >= 0) continue;
            int qh = 0, qt = 0;
            queue[qt++] = s; oid[s] = norbit;
            while (qh < qt) {
                int cur = queue[qh++];
                int d[6], nd[6];
                cfg_decode(cur, d);
                for (int k = 0; k < ngen; k++) {
                    for (int l = 0; l < 6; l++) nd[gline[k][l]] = gpair[k][l][d[l]];
                    long long nx = cfg_encode(nd);
                    if (oid[nx] < 0) { oid[nx] = norbit; queue[qt++] = (int)nx; }
                }
            }
            orep[norbit] = s; osize[norbit] = qt; norbit++;
        }
        double el = (double)(clock()-t0)/CLOCKS_PER_SEC;
        printf("orbits=%d  (BFS %.2fs)\n", norbit, el);
        long long chk = 0; for (int i = 0; i < norbit; i++) chk += osize[i];
        printf("orbit size sum=%lld (should be %d)\n", chk, NIDX);
        int32_t *hist = (int32_t *)calloc(30001, sizeof(int32_t));
        for (int i = 0; i < norbit; i++) if (osize[i] <= 30000) hist[osize[i]]++;
        printf("orbit size histogram:");
        for (int i = 1; i <= 30000; i++) if (hist[i]) printf(" [%d x%d]", i, hist[i]);
        printf("\n");
        if (strcmp(mode,"count")==0) {
            FILE *f = fopen("orbits.txt","w");
            for (int i = 0; i < norbit; i++) fprintf(f, "%d %d\n", orep[i], osize[i]);
            fclose(f);
            printf("wrote orbits.txt\n");
        }
        free(queue); free(hist);
    }
    if (strcmp(mode,"orbits")==0) return 0;

    if (strcmp(mode,"count")==0) {
        long long lo = atoll(argv[2]), hi = atoll(argv[3]);
        double maxsec = atof(argv[4]);
        const char *outp = argv[5];
        long long invcap = (argc > 6) ? atoll(argv[6]) : 0;
        inv_cap = invcap;
        FILE *f = fopen(outp, "w");
        if (!f) { fprintf(stderr, "cannot open out\n"); return 1; }
        clock_t t0 = clock();
        long long total = 0, cfgs = 0, invcfg = 0;
        int ndone = 0;
        for (long long i = lo; i < hi; i++) {
            inv_on = (invcap > 0) ? 1 : 0;
            inv_this = 0;
            nodes = 0; sols = 0;
            clock_t c0 = clock();
            long long k = count_config(orep[i], (long long)osize[i]);
            double el = (double)(clock()-c0)/CLOCKS_PER_SEC;
            fprintf(f, "%lld rep=%d size=%d count=%lld nodes=%lld sec=%.3f inv=%lld\n",
                    i, orep[i], osize[i], k, nodes, el, inv_this);
            fflush(f);
            total += k; cfgs += osize[i]; ndone++;
            if (inv_this) invcfg += osize[i];
            if (((double)(clock()-t0)/CLOCKS_PER_SEC) > maxsec) {
                fprintf(f, "TIMELIMIT after %d orbits\n", ndone);
                break;
            }
        }
        fprintf(f, "TOTAL_COUNT=%lld orbits_done=%d configs_covered=%lld inv_configs=%lld inv_sols=%lld sec=%.3f\n",
                total, ndone, cfgs, invcfg, inv_sols, (double)(clock()-t0)/CLOCKS_PER_SEC);
        printf("TOTAL_COUNT=%lld orbits_done=%d configs_covered=%lld inv_sols=%lld sec=%.3f\n",
               total, ndone, cfgs, inv_sols, (double)(clock()-t0)/CLOCKS_PER_SEC);
        /* dump invariant signatures (weights are exact for the covered orbits) */
        if (argc > 7) {
            FILE *g = fopen(argv[7], "w");
            for (int i = 0; i < SIGHASH; i++) if (sigtab[i].used) {
                Sig *s = &sigtab[i];
                fprintf(g, "SIG cnt=%lld cyc4=%llu E=%lld hist=", s->cnt, (unsigned long long)s->cyc4, s->E);
                for (int c = 0; c < 16; c++) fprintf(g, "%u,", s->hist[c]);
                fprintf(g, "\n");
            }
            fclose(g);
        }
        fclose(f);
        return 0;
    }

    if (strcmp(mode,"slice")==0) {
        long long lo = atoll(argv[2]), hi = atoll(argv[3]);
        const char *outp = argv[5];
        FILE *f = fopen(outp, "w");
        if (!f) { fprintf(stderr, "cannot open out\n"); return 1; }
        clock_t t0 = clock();
        long long tot = 0;
        for (long long i = lo; i < hi; i++) {
            long long k = count_config(i, 1);
            fprintf(f, "%lld %lld\n", i, k);
            tot += k;
            if (((double)(clock()-t0)/CLOCKS_PER_SEC) > atof(argv[4])) { fprintf(f, "TIMELIMIT\n"); break; }
        }
        fprintf(f, "SLICE_TOTAL=%lld\n", tot);
        printf("SLICE_TOTAL=%lld\n", tot);
        fclose(f);
        return 0;
    }

    if (strcmp(mode,"one")==0) {
        long long idx = atoll(argv[2]);
        nodes = 0; sols = 0;
        inv_on = 1;
        clock_t t0 = clock();
        long long k = count_config(idx, 1);
        printf("config=%lld count=%lld nodes=%lld inv_sols=%lld sec=%.3f\n", idx, k, nodes, inv_sols,
               (double)(clock()-t0)/CLOCKS_PER_SEC);
        for (int i = 0; i < SIGHASH; i++) if (sigtab[i].used) {
            Sig *s = &sigtab[i];
            printf("SIG cnt=%lld cyc4=%llu E=%lld hist=", s->cnt, (unsigned long long)s->cyc4, s->E);
            for (int c = 0; c < 16; c++) printf("%u,", s->hist[c]);
            printf("\n");
        }
        return 0;
    }

    if (strcmp(mode,"probe")==0) {
        /* probe <n> <seed> : sample n configs, print idx oid count */
        long long n = atoll(argv[2]);
        unsigned long long seed = (argc > 3) ? (unsigned long long)atoll(argv[3]) : 12345ULL;
        for (long long t = 0; t < n; t++) {
            seed = seed*6364136223846793005ULL + 1442695040888963407ULL;
            long long idx = (long long)((seed >> 33) % (unsigned long long)NIDX);
            long long k = count_config(idx, 1);
            printf("PROBE idx=%lld oid=%d size=%d count=%lld nodes=%lld\n",
                   idx, oid[idx], osize[oid[idx]], k, nodes);
            fflush(stdout);
        }
        return 0;
    }

    if (strcmp(mode,"dumpoid")==0) {
        FILE *f = fopen(argv[2], "wb");
        if (!f) return 1;
        for (int i = 0; i < NIDX; i++) { uint16_t v = (uint16_t)oid[i]; fwrite(&v, 2, 1, f); }
        fclose(f);
        printf("wrote %s\n", argv[2]);
        return 0;
    }

    return 0;
}
