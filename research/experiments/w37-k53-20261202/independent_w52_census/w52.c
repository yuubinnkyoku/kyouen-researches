/* w52.c -- W(5,2) census: m-ovoids w.r.t. LINES (def a) and PLANES (def b).
   Points: nonzero vectors v in 1..63 of F_2^6 ; point index = bit = v-1 (0..62).
   B(x,y) = sum_i (x_{2i} y_{2i+1} + x_{2i+1} y_{2i})  over F_2.
   A set S is an m-ovoid wrt a block system iff every block meets S in exactly m points.
   Output: sols_<tag>_m<m>.txt  (header comment + hex masks, 63-bit). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NP 63

static int Bf(int x, int y) {              /* x,y in 1..63 as bit vectors (bit i = coord i) */
    int s = 0;
    for (int i = 0; i < 3; i++) {
        int a = 2*i, b = 2*i+1;
        s ^= ((x>>a)&1) & ((y>>b)&1);
        s ^= ((x>>b)&1) & ((y>>a)&1);
    }
    return s;
}
static uint64_t bmask(int v) { return 1ULL << (v-1); }   /* vector -> bit */
static int pc(uint64_t v){ return __builtin_popcountll(v); }

static int cmpu(const void *a, const void *b) {
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x<y)?-1:((x>y)?1:0);
}
static void uniq(uint64_t *arr, int n, int *out) {
    qsort(arr, n, sizeof(uint64_t), cmpu);
    int k = 0;
    for (int i = 0; i < n; i++) if (i==0 || arr[i]!=arr[i-1]) arr[k++] = arr[i];
    *out = k;
}

static uint64_t lines[8192];  static int nlines;
static uint64_t planes[8192]; static int nplanes;

static void build(void) {
    int n = 0;
    for (int x = 1; x <= 63; x++) for (int y = x+1; y <= 63; y++) {
        if (Bf(x,y)) continue;
        lines[n++] = bmask(x) | bmask(y) | bmask(x^y);        /* x^y != 0 since x != y */
    }
    uniq(lines, n, &nlines);
    n = 0;
    for (int x = 1; x <= 63; x++) for (int y = x+1; y <= 63; y++) {
        if (Bf(x,y)) continue;
        for (int z = y+1; z <= 63; z++) {
            if (Bf(x,z) || Bf(y,z)) continue;
            if (z == (x^y)) continue;                          /* dependent triple -> that is a line */
            uint64_t m = bmask(x)|bmask(y)|bmask(x^y)|bmask(z)|bmask(z^x)|bmask(z^y)|bmask(z^x^y);
            if (pc(m) != 7) { fprintf(stderr,"BAD plane mask pc=%d\n", pc(m)); exit(2); }
            planes[n++] = m;
        }
    }
    uniq(planes, n, &nplanes);
}

/* ---------------- generic exact-m DFS over a block system ---------------- */
static int nb;
static int npb[8192], pb[8192][16];
static int nbpt[NP], bpt[NP][1024];
static int cnt[8192], forb[NP];
static int suf[NP+1][8192];
static int *trail; static long long tlen, tcap;
static uint64_t *sols; static long long nsol, scap;
static int M; static long long nodes;
static uint64_t cur;

static void push(int v){ if(tlen>=tcap){ tcap*=2; trail=realloc(trail,(size_t)tcap*sizeof(int)); } trail[tlen++]=v; }

static void dfs(int k){
    nodes++;
    if (k==NP){
        for (int i=0;i<nb;i++) if (cnt[i]!=M) return;      /* final exactness check */
        if(nsol>=scap){ fprintf(stderr,"OVERFLOW cap=%lld\n",scap); exit(3);} sols[nsol++]=cur; return;
    }
    for (int i=0;i<nb;i++){ if(cnt[i]>M) return; if(cnt[i]+suf[k][i]<M) return; }
    int p=k;
    if (forb[p]>0){ dfs(k+1); return; }
    dfs(k+1);                          /* exclude p */
    long long start=tlen;              /* include p */
    for (int j=0;j<nbpt[p];j++){
        int i=bpt[p][j]; cnt[i]++; push(-(i+1));
        if (cnt[i]==M) for (int q=0;q<npb[i];q++){ int v=pb[i][q]; if (v>k){ forb[v]++; push(v); } }
    }
    cur |= (1ULL<<p);
    dfs(k+1);
    cur &= ~(1ULL<<p);
    for (long long t=tlen-1;t>=start;t--){ int v=trail[t]; if(v>=0) forb[v]--; else cnt[-(v+1)]--; }
    tlen=start;
}

static void setup(uint64_t *blocks, int n){
    nb=n;
    memset(nbpt,0,sizeof(nbpt));
    for (int i=0;i<nb;i++){
        npb[i]=0;
        for (int q=0;q<NP;q++) if ((blocks[i]>>q)&1ULL){ pb[i][npb[i]++]=q; bpt[q][nbpt[q]++]=i; }
    }
    for (int i=0;i<nb;i++) suf[NP][i]=0;
    for (int k=NP-1;k>=0;k--) for (int i=0;i<nb;i++)
        suf[k][i] = suf[k+1][i] + (int)((blocks[i]>>k)&1ULL);
}

static void run(const char *tag, uint64_t *blocks, int n, int m, long long cap, FILE *log){
    setup(blocks,n);
    M=m; nsol=0; nodes=0; cur=0; tlen=0;
    memset(cnt,0,sizeof(cnt)); memset(forb,0,sizeof(forb));
    scap=cap; sols=malloc((size_t)scap*sizeof(uint64_t));
    dfs(0);
    char fn[256]; snprintf(fn,sizeof(fn),"sols_%s_m%d.txt",tag,m);
    FILE *f=fopen(fn,"w");
    fprintf(f,"# %s m=%d count=%lld nodes=%lld\n",tag,m,nsol,nodes);
    for (long long i=0;i<nsol;i++) fprintf(f,"%016llx\n",(unsigned long long)sols[i]);
    fclose(f);
    printf("%-5s m=%d  count=%lld  nodes=%lld  -> %s\n",tag,m,nsol,nodes,fn);
    if (log){ fprintf(log,"%s %d %lld %lld\n",tag,m,nsol,nodes); }
    fflush(stdout);
    free(sols);
}

int main(int argc,char**argv){
    build();
    int sizes_ok = 1;
    for (int i=0;i<nlines;i++) if (pc(lines[i])!=3) sizes_ok=0;
    for (int i=0;i<nplanes;i++) if (pc(planes[i])!=7) sizes_ok=0;
    printf("points=%d lines=%d planes=%d sizes_ok=%d\n", NP, nlines, nplanes, sizes_ok);
    if (!sizes_ok) return 2;
    tcap = 1<<20; trail = malloc((size_t)tcap*sizeof(int));
    FILE *log = fopen("counts.txt","w");
    fprintf(log,"# tag m count nodes\n");
    int maxm_b = (argc>1)? 7 : 7;
    /* def (b): PLANES.  |S| = 9m  =>  m = 0..7 */
    for (int m=0;m<=maxm_b;m++) run("defb",planes,nplanes,m, (m==0||m==7)?16:4000000, log);
    /* def (a): LINES.   |S| = 21m =>  m = 0..3 */
    for (int m=0;m<=3;m++) run("defa",lines,nlines,m, (m==0||m==3)?16:4000000, log);
    fclose(log);
    return 0;
}
