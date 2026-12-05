/* search_fast.c -- same search tree as search.c, faster propagation.
 *
 * Identical branching rule and identical child order, so the node counts must
 * match search.c exactly on every instance (this is enforced by compare_runs.py).
 *
 * Speedups: per-line 8-bit masks of unknown points (popcount-based checks, no
 * 8-scan) and a maintained list of unsatisfied lines (min-C scan touches only
 * those instead of all NL lines).
 *
 * Build: gcc -O2 -march=native -o search_fast search_fast.c
 * Usage: identical to search.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 512
#define MAXL 512
#define KMAX 16

static int NP, NL, LSZ, M;
static int lpts[MAXL][KMAX], plines[MAXN][KMAX], pdeg[MAXN];
static unsigned char bitpos[MAXN][KMAX];
static signed char val[MAXN];
static unsigned char unk[MAXL];          /* bit j = lpts[l][j] is unassigned */
static int inc[MAXL];
static int trail[MAXN], tsz, assigned;
static unsigned long long nodes, sols;
static int maxdepth;
static long long maxnodes = 0;
static double timelimit = 0.0;
static int firstonly = 0;
static long long maxsol = -1;
static unsigned long long rngstate = 88172645463325252ULL;
static int randmode = 0, binarymode = 0;
static char outfile[512] = "";
static double t0;
static int stopflag = 0, early = 0;
static int solution[MAXN], solsize = 0, nsaved = 0;

/* unsatisfied lines (inc < M) */
static int unsat[MAXL], upos[MAXL], nunsat = 0;

static double now(void){ return (double)clock() / CLOCKS_PER_SEC; }
static unsigned long long rnd(void){
    rngstate ^= rngstate << 13; rngstate ^= rngstate >> 7; rngstate ^= rngstate << 17;
    return rngstate;
}

static int choose_table[17][17];
static unsigned char subsets[9][9][256][8];
static int subcnt[9][9];
static void build_tables(void){
    for (int n = 0; n <= 16; n++){ choose_table[n][0] = 1;
        for (int k = 1; k <= n; k++) choose_table[n][k] = choose_table[n-1][k-1] + choose_table[n-1][k]; }
    for (int n = 0; n <= 8; n++) for (int k = 0; k <= n; k++){
        int c = 0;
        for (int mask = 0; mask < (1 << n); mask++){
            if (__builtin_popcount(mask) != k) continue;
            int t = 0; for (int b = 0; b < n; b++) if (mask >> b & 1) subsets[n][k][c][t++] = (unsigned char)b;
            c++;
        }
        subcnt[n][k] = c;
    }
}

static int load(const char *fn){
    FILE *f = fopen(fn, "r");
    if (!f){ perror(fn); return 0; }
    if (fscanf(f, "%d %d %d", &NP, &NL, &LSZ) != 3) return 0;
    if (NP > MAXN || NL > MAXL || LSZ > 8){ fprintf(stderr, "too big (LSZ<=8)\n"); return 0; }
    for (int l = 0; l < NL; l++) for (int i = 0; i < LSZ; i++)
        if (fscanf(f, "%d", &lpts[l][i]) != 1) return 0;
    fclose(f);
    for (int l = 0; l < NL; l++) for (int i = 0; i < LSZ; i++){
        int p = lpts[l][i];
        bitpos[p][pdeg[p]] = (unsigned char)i;
        plines[p][pdeg[p]++] = l;
    }
    return 1;
}

static inline void set_unsat(int l, int is_unsat){
    if (is_unsat && upos[l] < 0){ upos[l] = nunsat; unsat[nunsat++] = l; }
    else if (!is_unsat && upos[l] >= 0){ int i = upos[l]; unsat[i] = unsat[--nunsat]; upos[unsat[i]] = i; upos[l] = -1; }
}

static int force_rec(int p, int v){
    if (val[p] >= 0) return val[p] == v;
    val[p] = (signed char)v; trail[tsz++] = p; assigned++;
    int ok = 1;
    for (int i = 0; i < pdeg[p]; i++){
        int l = plines[p][i];
        unk[l] &= (unsigned char)~(1u << bitpos[p][i]);
        if (v) inc[l]++;
        int rem = M - inc[l];
        int pc = __builtin_popcount(unk[l]);
        if (rem < 0 || pc < rem){ ok = 0; set_unsat(l, 1); continue; }
        set_unsat(l, rem != 0);
        if (!ok || pc == 0) continue;
        if (rem == 0 || pc == rem){
            unsigned char m = unk[l];
            int want = (rem == 0) ? 0 : 1;
            while (m){
                int b = __builtin_ctz(m);
                m &= (unsigned char)(m - 1);
                int q = lpts[l][b];
                if (val[q] < 0) if (!force_rec(q, want)) ok = 0;
            }
        }
    }
    return ok;
}

static void raw_undo(int mark){
    while (tsz > mark){
        int p = trail[--tsz]; int v = val[p];
        val[p] = -1; assigned--;
        for (int i = 0; i < pdeg[p]; i++){
            int l = plines[p][i];
            unk[l] |= (unsigned char)(1u << bitpos[p][i]);
            if (v) inc[l]--;
            set_unsat(l, inc[l] != M);
        }
    }
}

static int force(int p, int v){
    if (val[p] >= 0) return val[p] == v;
    int mark = tsz;
    if (force_rec(p, v)) return 1;
    raw_undo(mark);
    return 0;
}

static void record_solution(void){
    sols++;
    if (nsaved == 0){
        int k = 0; for (int p = 0; p < NP; p++) if (val[p] == 1) solution[k++] = p;
        solsize = k; nsaved = 1;
    }
}

static int dfs(void){
    if (stopflag) return 0;
    nodes++;
    if (assigned > maxdepth) maxdepth = assigned;
    if (maxnodes > 0 && (long long)nodes > maxnodes) stopflag = 1;
    if ((nodes & 0xFFFULL) == 0 && timelimit > 0 && now() - t0 > timelimit) stopflag = 1;
    if (stopflag) return 0;
    int best = -1, bestscore = 1 << 30;
    for (int t = 0; t < nunsat; t++){
        int l = unsat[t];
        int rem = M - inc[l];
        int f = __builtin_popcount(unk[l]);
        int sc = choose_table[f][rem];
        if (sc < bestscore || (sc == bestscore && l < best) ||
            (randmode && sc == bestscore && (rnd() & 3) == 0)){ bestscore = sc; best = l; }
    }
    if (best < 0){
        record_solution();
        if (firstonly || (maxsol >= 0 && (long long)sols >= maxsol)){ early = 1; return 1; }
        return 0;
    }
    int rem = M - inc[best];
    int free_[8], nf = 0;
    {
        unsigned char m = unk[best];
        while (m){ int b = __builtin_ctz(m); m &= (unsigned char)(m - 1); free_[nf++] = lpts[best][b]; }
    }
    if (binarymode){
        int order[8]; for (int i = 0; i < nf; i++) order[i] = i;
        if (randmode) for (int i = nf - 1; i > 0; i--){ int j = (int)(rnd() % (unsigned)(i + 1)); int t = order[i]; order[i] = order[j]; order[j] = t; }
        for (int t = 0; t < nf; t++){
            int q = free_[order[t]];
            int mark = tsz;
            if (force(q, 1)){ if (dfs()){ raw_undo(mark); return 1; } }
            raw_undo(mark);
            if (stopflag) return 0;
            mark = tsz;
            if (force(q, 0)){ if (dfs()){ raw_undo(mark); return 1; } }
            raw_undo(mark);
            if (stopflag) return 0;
        }
        return 0;
    }
    int total = subcnt[nf][rem];
    int perm[256];
    for (int i = 0; i < total; i++) perm[i] = i;
    if (randmode) for (int i = total - 1; i > 0; i--){ int j = (int)(rnd() % (unsigned)(i + 1)); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    for (int t = 0; t < total; t++){
        int idx = perm[t];
        int mark = tsz, ok = 1;
        for (int i = 0; i < rem && ok; i++) ok = force(free_[subsets[nf][rem][idx][i]], 1);
        if (ok){
            unsigned char m = unk[best];
            while (m && ok){ int b = __builtin_ctz(m); m &= (unsigned char)(m - 1); ok = force(lpts[best][b], 0); }
        }
        if (ok){ if (dfs()){ raw_undo(mark); return 1; } }
        raw_undo(mark);
        if (stopflag) return 0;
    }
    return 0;
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s geom M [opts]\n", argv[0]); return 2; }
    build_tables();
    if (!load(argv[1])) return 1;
    M = atoi(argv[2]);
    int fixpt = -1, fixout = -1;
    int fin[KMAX + 2], nfin = 0, fout[KMAX + 2], nfout = 0;
    for (int i = 3; i < argc; i++){
        if (!strcmp(argv[i], "--fix-point")) fixpt = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--fix-out")) fixout = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--max-nodes")) maxnodes = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--time")) timelimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--first")) firstonly = 1;
        else if (!strcmp(argv[i], "--max-sol")) maxsol = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--random")){ rngstate = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[++i]); randmode = 1; }
        else if (!strcmp(argv[i], "--binary")) binarymode = 1;
        else if (!strcmp(argv[i], "--out")) strncpy(outfile, argv[++i], 500);
        else if (!strcmp(argv[i], "--fix-in")){ char *t = strtok(argv[++i], ","); while (t){ fin[nfin++] = atoi(t); t = strtok(NULL, ","); } }
        else if (!strcmp(argv[i], "--fix-out2")){ char *t = strtok(argv[++i], ","); while (t){ fout[nfout++] = atoi(t); t = strtok(NULL, ","); } }
        else { fprintf(stderr, "unknown %s\n", argv[i]); return 2; }
    }
    for (int p = 0; p < NP; p++) val[p] = -1;
    for (int l = 0; l < NL; l++){ inc[l] = 0; unk[l] = (unsigned char)((1u << LSZ) - 1); upos[l] = -1; }
    nunsat = 0;
    for (int l = 0; l < NL; l++) set_unsat(l, inc[l] != M);
    tsz = 0; assigned = 0; nodes = 0; sols = 0; maxdepth = 0;
    t0 = now();
    int ok = 1;
    for (int i = 0; i < nfin && ok; i++) ok = force(fin[i], 1);
    for (int i = 0; i < nfout && ok; i++) ok = force(fout[i], 0);
    if (ok && fixout >= 0) ok = force(fixout, 0);
    if (ok && fixpt >= 0) ok = force(fixpt, 1);
    if (ok) dfs();
    double el = now() - t0;
    printf("{\"M\":%d,\"NP\":%d,\"NL\":%d,\"LSZ\":%d,\"nodes\":%llu,\"solutions\":%llu,"
           "\"maxdepth\":%d,\"complete\":%s,\"seconds\":%.3f,\"fix_point\":%d,\"fix_out\":%d,"
           "\"random\":%d,\"binary\":%d,\"max_nodes\":%lld}\n",
           M, NP, NL, LSZ, nodes, sols, maxdepth,
           (!stopflag && !early) ? "true" : "false", el, fixpt, fixout, randmode, binarymode, maxnodes);
    if (outfile[0] && nsaved > 0){
        FILE *f = fopen(outfile, "w");
        fprintf(f, "[");
        for (int i = 0; i < solsize; i++) fprintf(f, "%s%d", i ? "," : "", solution[i]);
        fprintf(f, "]\n"); fclose(f);
        fprintf(stderr, "wrote %s (%d points)\n", outfile, solsize);
    }
    return 0;
}
