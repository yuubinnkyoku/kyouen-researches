/* Independent direct-mask cross-check of apply_trades.exe (task-62).
 *
 * Deliberately does NOT use the cover-line containment bitsets.  For every
 * trade and every pool cover it directly tests the two predicates on 400-bit
 * masks:
 *   forward: (C & P)==P and (C & N)==0
 *   reverse: (C & N)==N and (C & P)==0
 * and writes direct_events.bin in the same packed format as apply_trades.c.
 * compare_events.py checks that the two event sets are identical.
 *
 * Build: gcc -O3 -march=native -fopenmp -Wall -Wextra -o verify_direct.exe verify_direct.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
#define NLINES 400
#define NWORDS 7
#define MAXPOOL 1621
#define MAXTHREADS 256
typedef uint64_t u64;
typedef uint32_t u32;
typedef struct { u32 *v; size_t n, cap; u64 f,r; } Buf;
static Buf bufs[MAXTHREADS];
static int nth = 1;
static void die(const char *s){ fprintf(stderr,"FATAL: %s\n",s); exit(1); }
static inline void push(Buf *b,u32 ev){
    if(b->n==b->cap){ size_t nc=b->cap?b->cap*2:65536; u32 *nv=(u32*)realloc(b->v,nc*sizeof(u32)); if(!nv) die("realloc"); b->v=nv;b->cap=nc; }
    b->v[b->n++]=ev;
}
int main(int argc,char **argv){
    const char *dir=argc>1?argv[1]:".";
    char path[1024]; FILE *f;
    snprintf(path,sizeof path,"%s/pool.bin",dir);
    f=fopen(path,"rb"); if(!f) die("open pool.bin");
    u32 n=0; if(fread(&n,4,1,f)!=1) die("read n"); if(n!=MAXPOOL) die("n != 1621");
    u64 pool[MAXPOOL][NWORDS];
    if(fread(pool,sizeof(u64),(size_t)n*NWORDS,f)!=(size_t)n*NWORDS) die("read pool");
    fclose(f);
    for(u32 i=0;i<n;i++){ int pc=0; for(int k=0;k<NWORDS;k++) pc+=__builtin_popcountll(pool[i][k]); if(pc!=100) die("pool pc"); }
    snprintf(path,sizeof path,"%s/trades.bin",dir);
    f=fopen(path,"rb"); if(!f) die("open trades.bin");
    u32 nt=0; if(fread(&nt,4,1,f)!=1||nt!=282813u) die("bad nt");
    size_t nwords=(size_t)nt*2*NWORDS;
    u64 *tr=(u64*)malloc(nwords*sizeof(u64)); if(!tr) die("malloc");
    if(fread(tr,sizeof(u64),nwords,f)!=nwords) die("read trades");
    fclose(f);

    u64 checks=2ULL*(u64)nt*(u64)n;
    printf("direct_check pool_n=%u trades=%u directed_tests=%llu\n",n,nt,(unsigned long long)checks);
#ifdef _OPENMP
#pragma omp parallel
    {
#pragma omp master
        nth=omp_get_num_threads();
        int tid=omp_get_thread_num();
        Buf *b=&bufs[tid];
        u64 fwd=0,rev=0;
#pragma omp for schedule(dynamic,32)
        for(int t=0;t<(int)nt;t++){
            const u64 *pw=tr+(size_t)t*2*NWORDS;
            const u64 *q= pw+NWORDS;
            for(u32 c=0;c<n;c++){
                const u64 *C=pool[c];
                int fw=1, rv=1;
                for(int k=0;k<NWORDS;k++){
                    u64 cw=C[k];
                    if(fw && (((cw & pw[k]) != pw[k]) || (cw & q[k]))) fw=0;
                    if(rv && (((cw & q[k]) != q[k]) || (cw & pw[k]))) rv=0;
                    if(!fw && !rv) break;
                }
                if(fw){ push(b,((u32)t<<12)|(c<<1)|0u); fwd++; }
                if(rv){ push(b,((u32)t<<12)|(c<<1)|1u); rev++; }
            }
        }
        b->f=fwd; b->r=rev;
    }
#else
    for(int t=0;t<(int)nt;t++){
        const u64 *pw=tr+(size_t)t*2*NWORDS;
        const u64 *q=pw+NWORDS;
        for(u32 c=0;c<n;c++){
            const u64 *C=pool[c];
            int fw=1,rv=1;
            for(int k=0;k<NWORDS;k++){
                u64 cw=C[k];
                if(fw && (((cw&pw[k])!=pw[k]) || (cw&q[k]))) fw=0;
                if(rv && (((cw&q[k])!=q[k]) || (cw&pw[k]))) rv=0;
                if(!fw && !rv) break;
            }
            if(fw){ push(&bufs[0],((u32)t<<12)|(c<<1)|0u); bufs[0].f++; }
            if(rv){ push(&bufs[0],((u32)t<<12)|(c<<1)|1u); bufs[0].r++; }
        }
    }
#endif
    u64 total=0,tf=0,trv=0;
    for(int i=0;i<nth;i++){ total+=bufs[i].n; tf+=bufs[i].f; trv+=bufs[i].r; }
    printf("threads=%d forward_hits=%llu reverse_hits=%llu total_events=%llu\n",nth,
           (unsigned long long)tf,(unsigned long long)trv,(unsigned long long)total);
    snprintf(path,sizeof path,"%s/direct_events.bin",dir);
    f=fopen(path,"wb"); if(!f) die("open direct_events.bin");
    u32 total32=(u32)total;
    if((u64)total32!=total) die("events overflow");
    if(fwrite(&total32,4,1,f)!=1) die("write count");
    for(int i=0;i<nth;i++) if(bufs[i].n && fwrite(bufs[i].v,4,bufs[i].n,f)!=bufs[i].n) die("write events");
    fclose(f);
    printf("wrote %s (%zu bytes)\n",path,4+(size_t)total*4);
    return 0;
}
