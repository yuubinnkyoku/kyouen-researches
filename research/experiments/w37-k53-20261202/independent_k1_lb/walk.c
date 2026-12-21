/* independent_k1_lb / walk.c
 *
 * Plateau walk over maximum independent sets of size k (k = 32), with the exact
 * augmentation tests at every visited set:
 *   (0,1)  a vertex outside S with no neighbour in S            -> size k+1
 *   (1,2)  s in S and two vertices u,v outside S, both with S as unique neighbour s,
 *          u not adjacent v                                      -> size k+1
 * The (1,2) test is complete in this sense: if an independent (k+1)-set T exists, then
 * for every v in T the set T\{v} passes the (0,1) test, so a plateau walk that visits it
 * finds a witness.  Equal-size moves: swap s out for a vertex whose only neighbour is s.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define N 343
#define W 6
static uint64_t adj[N][W];
static uint8_t cnt[N];
static uint64_t sel[W];
static int ecount, slist[N], spos[N];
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

static long long nodes_visits=0;
static int try_augment(FILE *out, long long it){
    /* (0,1) */
    for (int w=0;w<W;w++){
        uint64_t m = ~sel[w] & (w==W-1?lastmask():~0ULL);
        while (m){ int u=__builtin_ctzll(m)+(w<<6); m&=m-1;
            if (cnt[u]==0){ printf("*** (0,1) SUCCESS: add %d -> %d\n",u,ecount+1);
                sel_add(u); fprintf(out,"WITNESS size=%d :",ecount); for(int i=0;i<ecount;i++) fprintf(out," %d",slist[i]);
                fprintf(out,"\nSTATS it=%lld\n",it); fflush(out); return 1; } }
    }
    /* (1,2) */
    int F[N], nf=0;
    for (int w=0;w<W;w++){
        uint64_t m = ~sel[w] & (w==W-1?lastmask():~0ULL);
        while (m){ int u=__builtin_ctzll(m)+(w<<6); m&=m-1; if (cnt[u]==1) F[nf++]=u; }
    }
    for (int i=0;i<ecount;i++){
        int s=slist[i];
        int C[N], nc=0;
        for (int t=0;t<nf;t++){
            int u=F[t];
            if ((adj[s][u>>6]>>(u&63))&1) C[nc++]=u;
        }
        for (int a=0;a<nc;a++) for (int b=a+1;b<nc;b++)
            if (!((adj[C[a]][C[b]>>6]>>(C[b]&63))&1)) {
                printf("*** (1,2) SUCCESS: out %d, in %d %d -> %d\n",s,C[a],C[b],ecount+1);
                sel_del(s); sel_add(C[a]); sel_add(C[b]);
                fprintf(out,"WITNESS size=%d :",ecount); for(int q=0;q<ecount;q++) fprintf(out," %d",slist[q]);
                fprintf(out,"\nSTATS it=%lld\n",it); fflush(out); return 1;
            }
    }
    return 0;
}

int main(int argc,char**argv){
    FILE *fa=fopen("adj.bin","rb");
    if(!fa){ printf("adj.bin missing\n"); return 1; }
    if(fread(adj,sizeof(uint64_t),(size_t)N*W,fa)!=(size_t)N*W){ printf("bad\n"); return 1; }
    fclose(fa);
    const char *startfile = argv[1];
    rng_state = (uint64_t)atoll(argv[2])*2862933555777941757ULL+3037000493ULL;
    long long ms = atoll(argv[3]);
    char outf[128]; snprintf(outf,sizeof outf,"out_walk_%s.txt",argv[2]);
    FILE *out=fopen(outf,"w");
    FILE *f=fopen(startfile,"r");
    if(!f){ printf("no startfile\n"); return 1; }
    int v; while (fscanf(f,"%d",&v)==1) if(!is_sel(v)) sel_add(v);
    fclose(f);
    printf("start size=%d energy=%d\n",ecount,energy());
    if (energy()!=0){ printf("start not independent\n"); return 1; }
    if (try_augment(out,0)) return 0;
    double t0=now_ms(); long long it=0;
    while (now_ms()-t0 < ms){
        it++; nodes_visits++;
        /* equal-size move: pick a random vertex whose unique neighbour is s, swap */
        int F[N], nf=0;
        for (int w=0;w<W;w++){
            uint64_t m = ~sel[w] & (w==W-1?lastmask():~0ULL);
            while (m){ int u=__builtin_ctzll(m)+(w<<6); m&=m-1; if (cnt[u]==1) F[nf++]=u; }
        }
        if (nf==0){ /* stuck component: fresh 32-set by a short tabu descent */
            printf("stuck at it=%lld, restarting\n",it); fflush(stdout);
            while (ecount>0) sel_del(slist[ecount-1]);
            while (ecount<32){ int x=rndn(N); if(!is_sel(x)) sel_add(x); }
            int ecur=energy();
            static int tb[N]; for(int i=0;i<N;i++) tb[i]=0;
            for (long long q=0; q<200000 && ecur>0; q++){
                it++;
                int bd=1<<30,nb=0,bu=-1,bv=-1;
                for (int i=0;i<ecount;i++){ int u2=slist[i], cu=cnt[u2];
                    for (int w=0;w<W;w++){ uint64_t m=~sel[w]&(w==W-1?lastmask():~0ULL);
                        while(m){ int v2=__builtin_ctzll(m)+(w<<6); m&=m-1;
                            int d=cnt[v2]-cu-(int)((adj[u2][v2>>6]>>(v2&63))&1);
                            if (!((it>=tb[v2])||(ecur+d<0))) continue;
                            if (d<bd){bd=d;nb=1;bu=u2;bv=v2;} else if(d==bd){nb++; if(rndn(nb)==0){bu=u2;bv=v2;}}
                        } } }
                if (bu<0){ for(int i=0;i<N;i++) tb[i]=0; continue; }
                sel_del(bu); sel_add(bv); ecur+=bd; tb[bu]=(int)(it+7+rndn(17));
            }
            if (ecur!=0){ printf("restart failed to find a 32-set (e=%d)\n",ecur); return 3; }
            if (try_augment(out,it)) return 0;
            continue;
        }
        int u=F[rndn(nf)], s=-1;
        for (int w=0;w<W && s<0;w++){ uint64_t m=adj[u][w]&sel[w]; if(m) s=__builtin_ctzll(m)+(w<<6); }
        if (s>=0){ sel_del(s); sel_add(u); }
        if (energy()!=0){ printf("BUG: not independent after swap\n"); return 1; }
        if (try_augment(out,it)) return 0;
        if ((it & 0x1FFFFF)==0){ printf("it=%lld |F1|=%d t=%.0fs\n",it,nf,(now_ms()-t0)/1000); fflush(stdout); }
    }
    printf("walk done it=%lld, no augmentation found\n",it);
    fprintf(out,"NONE it=%lld\n",it); fclose(out);
    return 2;
}
