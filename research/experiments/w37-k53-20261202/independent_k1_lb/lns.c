/* independent_k1_lb / lns.c
 *
 * Tabu search on k-subsets (minimise internal edges) + a large-neighbourhood repair:
 *   1. take the best k-set found (few internal edges),
 *   2. delete a vertex cover C of those edges  ->  S' is independent of size k-|C|,
 *   3. F = { x not in S' : x has no neighbour in S' }   (the freed vertices),
 *   4. exact search for an independent set in H[F] of size >= |C|  (+ as many extra as possible).
 *   Any success is an independent set of size >= k, i.e. a NEW WITNESS.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define N 343
#define W 6

static uint64_t adj[N][W];
static uint8_t  cnt[N];
static uint64_t sel[W];
static int      ecount, slist[N], spos[N];
static uint64_t rng_state;
static inline uint64_t rnd64(void){ rng_state^=rng_state<<13; rng_state^=rng_state>>7; rng_state^=rng_state<<17; return rng_state; }
static inline int rndn(int n){ return (int)(rnd64()%(uint64_t)n); }
static inline double now_ms(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec*1000.0+t.tv_nsec/1e6; }
static inline int is_sel(int v){ return (sel[v>>6]>>(v&63))&1; }
static inline uint64_t lastmask(void){ return (N%64==0)?~0ULL:((1ULL<<(N%64))-1); }

static void sel_add(int v){ sel[v>>6]|=1ULL<<(v&63); spos[v]=ecount; slist[ecount++]=v;
    for(int w=0;w<W;w++){ uint64_t m=adj[v][w]; while(m){ int u=__builtin_ctzll(m)+(w<<6); m&=m-1; cnt[u]++; } } }
static void sel_del(int v){ sel[v>>6]&=~(1ULL<<(v&63)); int p=spos[v], last=slist[--ecount]; slist[p]=last; spos[last]=p;
    for(int w=0;w<W;w++){ uint64_t m=adj[v][w]; while(m){ int u=__builtin_ctzll(m)+(w<<6); m&=m-1; cnt[u]--; } } }
static inline int energy(void){ int e=0; for(int i=0;i<ecount;i++) e+=cnt[slist[i]]; return e/2; }
static void dump_set(const char *tag, FILE *f){
    fprintf(f,"%s",tag); for(int i=0;i<ecount;i++) fprintf(f,"%d ",slist[i]); fprintf(f,"\n"); fflush(f);
}

/* ---- exact: independent set of size t inside the local set F (|F| = nf <= 60) ---- */
static int nf, Floc[60], chosen[16]; static uint64_t locadj[60]; static long nodes, nodecap;
static int dfs_ind(int depth, uint64_t cand, int t){
    if (depth==t) return 1;
    if ((int)__builtin_popcountll(cand)+depth < t) return 0;
    if (++nodes > nodecap) return 0;
    int v = __builtin_ctzll(cand);
    uint64_t rest = cand & ~(1ULL<<v);
    chosen[depth]=v;
    if (dfs_ind(depth+1, rest & ~locadj[v], t)) return 1;
    return dfs_ind(depth, rest, t);
}
/* returns size of largest independent subset of F found (>= tmin), fills out[] with local idx */
static int mis_local(const int *F, int m, int tmin, int tmax, int *out){
    nf = m; if (nf > 60) nf = 60;              /* heuristic cap */
    for (int i=0;i<nf;i++){ Floc[i]=F[i]; locadj[i]=0; }
    for (int i=0;i<nf;i++) for (int j=0;j<nf;j++) if (i!=j)
        if ((adj[Floc[i]][Floc[j]>>6]>>(Floc[j]&63))&1) locadj[i]|=1ULL<<j;
    uint64_t all = (nf==64)?~0ULL:((1ULL<<nf)-1);
    for (int t=tmax;t>=tmin;t--){
        nodes=0; nodecap=4000000;
        if (dfs_ind(0, all, t)) { for(int i=0;i<t;i++) out[i]=Floc[chosen[i]]; return t; }
    }
    return -1;
}

/* ------------------------------------------------------------------ repair */
/* returns new size (>= k) on success, -1 otherwise; writes witness into wset[] */
static int repair(int k, const int *S, int e, int *wset, int *wcov, int *wt){
    if (e == 0) { for (int i=0;i<k;i++) wset[i]=S[i]; return k; }
    /* conflict edges */
    int eu[512], ev[512], ne=0;
    for (int i=0;i<k;i++) for (int j=i+1;j<k;j++){
        int a=S[i], b=S[j];
        if ((adj[a][b>>6]>>(b&63))&1) { if (ne<512){ eu[ne]=a; ev[ne]=b; ne++; } }
    }
    if (ne != e) { /* recount is authoritative */ e = ne; }
    /* endpoints */
    int ep[64], nep=0;
    for (int i=0;i<ne;i++){
        int found;
        found=0; for(int t=0;t<nep;t++) if(ep[t]==eu[i]) found=1; if(!found && nep<64) ep[nep++]=eu[i];
        found=0; for(int t=0;t<nep;t++) if(ep[t]==ev[i]) found=1; if(!found && nep<64) ep[nep++]=ev[i];
    }
    /* try covers of size 1..4 (all subsets when small) */
    int bestsz = -1;
    for (int cs=1; cs<=4 && cs<=nep; cs++){
        /* iterate subsets of size cs (nep <= 2e <= 8 typically) */
        if (nep > 20) break;
        int idx[20]; for(int i=0;i<cs;i++) idx[i]=i;
        for(;;){
            /* does this subset cover all edges? */
            int cov=1;
            for (int i2=0;i2<ne && cov;i2++){
                int c=0; for(int t=0;t<cs;t++) if(idx[t]==eu[i2]||idx[t]==ev[i2]) c=1;
                if(!c) cov=0;
            }
            if (cov){
                /* S' = S minus cover */
                uint64_t selp[W]; memset(selp,0,sizeof selp);
                int covv[4]; for(int t=0;t<cs;t++) covv[t]=idx[t];
                int kp=0;
                for (int i2=0;i2<k;i2++){ int v=S[i2], inc=0;
                    for(int t=0;t<cs;t++) if(covv[t]==v) inc=1;
                    if(!inc){ selp[v>>6]|=1ULL<<(v&63); kp++; } }
                /* free set */
                int F[N], m=0;
                for (int x=0;x<N;x++){
                    if ((selp[x>>6]>>(x&63))&1) continue;
                    int hit=0;
                    for (int w=0;w<W && !hit;w++) if (adj[x][w]&selp[w]) hit=1;
                    if(!hit && m<N) F[m++]=x;
                }
                int out[16];
                int t = mis_local(F, m, cs, cs+6, out);
                if (t >= cs) {
                    int sz=0; int newset[N];
                    for (int i2=0;i2<k;i2++){ int v=S[i2], inc=0; for(int q=0;q<cs;q++) if(covv[q]==v) inc=1; if(!inc) newset[sz++]=v; }
                    for (int q=0;q<t;q++) newset[sz++]=out[q];
                    if (sz > bestsz){
                        bestsz = sz;
                        for (int q=0;q<sz;q++) wset[q]=newset[q];
                        *wcov = cs; *wt = t;
                        if (sz > k) return sz;     /* strictly bigger: done */
                    }
                }
            }
            /* next subset */
            int i2=cs-1;
            while (i2>=0 && idx[i2]==nep-cs+i2) i2--;
            if (i2<0) break;
            idx[i2]++;
            for (int q=i2+1;q<cs;q++) idx[q]=idx[q-1]+1;
        }
    }
    return bestsz >= k ? bestsz : -1;
}

int main(int argc, char **argv){
    FILE *fa=fopen("adj.bin","rb");
    if(!fa){ printf("adj.bin missing\n"); return 1; }
    if(fread(adj,sizeof(uint64_t),(size_t)N*W,fa)!=(size_t)N*W){ printf("bad\n"); return 1; }
    fclose(fa);
    int k = atoi(argv[1]);
    rng_state = (uint64_t)atoll(argv[2])*2862933555777941757ULL+3037000493ULL;
    long long ms = atoll(argv[3]);
    char outf[128]; snprintf(outf,sizeof outf,"out_lns_%d_%s.txt",k,argv[2]);
    FILE *out=fopen(outf,"w");
    double t0=now_ms();
    long long it=0, repairs=0, att=0;
    static int tabu[N];
    int best_e=1<<30, bestS[N], bestk=0;
    int restart_every = 2000;
    while (now_ms()-t0 < ms){
        /* ---- random start of a k-set ---- */
        for (int i=0;i<N;i++) tabu[i]=0;
        while (ecount>0) sel_del(slist[ecount-1]);
        while (ecount<k){ int v=rndn(N); if(!is_sel(v)) sel_add(v); }
        int ecur = energy();
        int loc_best = ecur, loc_last = 0;
        for (int iter=0; iter<restart_every; iter++){
            it++;
            int bd=1<<30, nb=0, bu=-1, bv=-1;
            for (int i=0;i<ecount;i++){
                int u=slist[i], cu=cnt[u];
                for (int w=0;w<W;w++){
                    uint64_t m = ~sel[w] & (w==W-1?lastmask():~0ULL);
                    while (m){ int v=__builtin_ctzll(m)+(w<<6); m&=m-1;
                        int d = cnt[v]-cu-(int)((adj[u][v>>6]>>(v&63))&1);
                        if (!((it>=tabu[v]) || (ecur+d < loc_best))) continue;
                        if (d<bd){ bd=d; nb=1; bu=u; bv=v; }
                        else if (d==bd){ nb++; if (rndn(nb)==0){ bu=u; bv=v; } }
                    }
                }
            }
            if (bu<0){ for(int i=0;i<N;i++) tabu[i]=0; continue; }
            sel_del(bu); sel_add(bv); ecur+=bd;
            tabu[bu]=(int)(it+7+rndn(10+k/3));
            if (ecur < loc_best){ loc_best=ecur; loc_last=iter; }
            if (ecur <= 0){ /* independent k-set */
                printf("[k=%d] INDEPENDENT SET OF SIZE %d at it=%lld\n",k,ecount,it);
                dump_set("WITNESS ",out); fprintf(out,"STATS it=%lld repairs=%lld\n",it,repairs); fclose(out);
                return 0;
            }
            if (iter - loc_last > 220) break;   /* stalled -> repair */
        }
        /* ---- repair on the best of this run ---- */
        int curS[N]; int curk=ecount; for(int i=0;i<curk;i++) curS[i]=slist[i];
        int cur_e = energy();
        if (cur_e < best_e){ best_e=cur_e; bestk=curk; memcpy(bestS,curS,sizeof(int)*curk); }
        for (int rep=0; rep<2; rep++){
            int wset[N], wcov=0, wt=0;
            const int *S = (rep==0)? curS : bestS;
            int Sk = (rep==0)? curk : bestk;
            int Se = (rep==0)? cur_e : best_e;
            repairs++;
            int sz = repair(Sk, S, Se, wset, &wcov, &wt);
            att++;
            if (sz >= Sk){
                /* verify */
                int ok=1;
                for (int i=0;i<sz && ok;i++) for (int j=i+1;j<sz;j++)
                    if ((adj[wset[i]][wset[j]>>6]>>(wset[j]&63))&1){ ok=0; break; }
                if (ok){
                    printf("[k=%d] REPAIR SUCCESS size=%d (cover %d, freed-MIS %d) at it=%lld\n",k,sz,wcov,wt,it);
                    fprintf(out,"WITNESS size=%d cover=%d mis=%d :",sz,wcov,wt);
                    for(int i=0;i<sz;i++) fprintf(out," %d",wset[i]);
                    fprintf(out,"\nSTATS it=%lld repairs=%lld\n",it,repairs); fflush(out); fclose(out);
                    return 0;
                } else printf("[k=%d] repair produced non-independent set?!\n",k);
            }
        }
        if ((att & 63)==0) { printf("[k=%d] it=%lld repairs=%lld best_e=%d t=%.0fs\n",k,it,repairs,best_e,(now_ms()-t0)/1000); fflush(stdout); }
    }
    printf("[k=%d] done it=%lld repairs=%lld best_e=%d\n",k,it,repairs,best_e);
    fclose(out);
    return 2;
}
