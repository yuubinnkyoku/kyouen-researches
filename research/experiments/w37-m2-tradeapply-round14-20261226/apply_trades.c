/* Exhaustive application of all regenerated m2 difference trades to the
 * explicit 1621-cover pool, using per-line cover bitsets.
 *
 * Input : pool.bin (uint32 n, n*7 uint64), trades.bin (uint32 nt,
 *         nt*14 uint64: P[7],N[7]).
 * Output: events.bin (uint32 total, then packed uint32 events).
 * Event = (trade_id << 12) | (source_cover_idx << 1) | dir,
 *   dir=0: P subset C and N disjoint C -> C' = C xor (P|N)
 *   dir=1: N subset C and P disjoint C -> C' = C xor (P|N)
 * Since P,N are disjoint balanced equal-size incidence trades, every emitted
 * target is itself a valid 100-line 2-cover.  Classification/dedup/profile is
 * done independently in Python (classify_events.py).
 *
 * Build (MSYS2 gcc): gcc -O3 -march=native -fopenmp -o apply_trades.exe apply_trades.c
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
#define MAXW ((MAXPOOL + 63) / 64)
#define MAXTHREADS 256

typedef uint64_t u64;
typedef uint32_t u32;

static u64 pool[MAXPOOL][NWORDS];
static u64 contain[NLINES][MAXW];
static u64 validm[MAXW];

typedef struct {
    u32 *v;
    size_t n, cap;
    u64 forward, reverse;
} Buf;

static Buf bufs[MAXTHREADS];
static int nth = 1;

static void die(const char *msg) {
    fprintf(stderr, "FATAL: %s\n", msg);
    exit(1);
}

static void push_event(Buf *b, u32 ev) {
    if (b->n == b->cap) {
        size_t nc = b->cap ? b->cap * 2 : 65536;
        u32 *nv = (u32 *)realloc(b->v, nc * sizeof(u32));
        if (!nv) die("realloc event buffer");
        b->v = nv;
        b->cap = nc;
    }
    b->v[b->n++] = ev;
}

static inline void emit_hits(Buf *b, int tid, const u64 *hits, int nw, int dir) {
    for (int w = 0; w < nw; w++) {
        u64 h = hits[w];
        while (h) {
            int bit = __builtin_ctzll(h);
            h &= h - 1;
            int sid = (w << 6) + bit;
            /* tid < 2^19, sid < 2^11, dir < 2^1 -> 31 bits. */
            push_event(b, ((u32)tid << 12) | ((u32)sid << 1) | (u32)dir);
        }
    }
}

int main(int argc, char **argv) {
    const char *dir = argc > 1 ? argv[1] : ".";
    char path[1024];
    FILE *f;

    /* ---- load pool.bin ---- */
    snprintf(path, sizeof path, "%s/pool.bin", dir);
    f = fopen(path, "rb");
    if (!f) die("open pool.bin");
    u32 n = 0;
    if (fread(&n, sizeof(u32), 1, f) != 1) die("read pool n");
    if (n != 1621) die("pool n != 1621");
    if (fread(pool, sizeof(u64), (size_t)n * NWORDS, f) != (size_t)n * NWORDS) die("read pool masks");
    fclose(f);

    int nw = (n + 63) / 64;
    if (nw > MAXW) die("nw > MAXW");
    memset(contain, 0, sizeof contain);
    for (int w = 0; w < nw; w++) {
        validm[w] = ~(u64)0;
        if (w == nw - 1 && (n & 63)) validm[w] = ((u64)1 << (n & 63)) - 1;
    }
    long long total_ones = 0;
    for (int i = 0; i < (int)n; i++) {
        int pc = 0;
        for (int k = 0; k < NWORDS; k++) {
            u64 x = pool[i][k];
            pc += __builtin_popcountll(x);
            while (x) {
                int bit = __builtin_ctzll(x);
                x &= x - 1;
                int l = 64 * k + bit;
                if (l < 0 || l >= NLINES) die("pool line index out of range");
                contain[l][i >> 6] |= (u64)1 << (i & 63);
            }
        }
        if (pc != 100) die("a pool mask does not have 100 lines");
        total_ones += pc;
    }
    if (total_ones != 100LL * (long long)n) die("pool popcount total");
    for (int l = 0; l < NLINES; l++) {
        int pc = 0;
        for (int w = 0; w < nw; w++) pc += __builtin_popcountll(contain[l][w] & validm[w]);
        if (pc <= 0) die("empty contain column");
    }

    /* ---- load trades.bin ---- */
    snprintf(path, sizeof path, "%s/trades.bin", dir);
    f = fopen(path, "rb");
    if (!f) die("open trades.bin");
    u32 nt = 0;
    if (fread(&nt, sizeof(u32), 1, f) != 1) die("read nt");
    if (nt != 282813u) die("trade count != 282813");
    size_t nwords = (size_t)nt * 2 * NWORDS;
    u64 *tr = (u64 *)malloc(nwords * sizeof(u64));
    if (!tr) die("malloc trades");
    if (fread(tr, sizeof(u64), nwords, f) != nwords) die("read trades");
    fclose(f);
    for (size_t t = 0; t < nt; t++) {
        u64 *pw = tr + t * 2 * NWORDS;
        u64 *nwv = pw + NWORDS;
        int cp = 0, cn = 0;
        for (int k = 0; k < NWORDS; k++) {
            if (pw[k] & nwv[k]) {
                /* P and N must be disjoint (wordwise check is sufficient). */
                die("trade P,N not disjoint");
            }
            cp += __builtin_popcountll(pw[k]);
            cn += __builtin_popcountll(nwv[k]);
        }
        if (cp != cn || cp < 44 || cp > 95) die("trade sizes unequal or out of range");
    }

    u64 checks = 2ULL * (u64)nt * (u64)n;
    printf("pool_n=%u words=%d trades=%u directed_checks=%llu\n", n, nw, nt,
           (unsigned long long)checks);
    fflush(stdout);

#ifdef _OPENMP
#pragma omp parallel
    {
#pragma omp master
        nth = omp_get_num_threads();
        int tid = omp_get_thread_num();
        Buf *b = &bufs[tid];
        u64 fwd = 0, rev = 0;
#pragma omp for schedule(dynamic, 64)
        for (int t = 0; t < (int)nt; t++) {
            const u64 *pw = tr + (size_t)t * 2 * NWORDS;
            const u64 *nwv = pw + NWORDS;
            u64 cP[MAXW], cN[MAXW], aP[MAXW], aN[MAXW], hF[MAXW], hR[MAXW];
            for (int w = 0; w < MAXW; w++) {
                cP[w] = cN[w] = validm[w];
                aP[w] = aN[w] = 0;
            }
            for (int k = 0; k < NWORDS; k++) {
                u64 x = pw[k];
                while (x) {
                    int bit = __builtin_ctzll(x);
                    x &= x - 1;
                    const u64 *row = contain[64 * k + bit];
                    for (int w = 0; w < nw; w++) {
                        cP[w] &= row[w];
                        aP[w] |= row[w];
                    }
                }
            }
            for (int k = 0; k < NWORDS; k++) {
                u64 x = nwv[k];
                while (x) {
                    int bit = __builtin_ctzll(x);
                    x &= x - 1;
                    const u64 *row = contain[64 * k + bit];
                    for (int w = 0; w < nw; w++) {
                        cN[w] &= row[w];
                        aN[w] |= row[w];
                    }
                }
            }
            for (int w = 0; w < nw; w++) {
                /* forward: contain P AND avoid N; reverse: contain N AND avoid P */
                hF[w] = cP[w] & (~aN[w]) & validm[w];
                hR[w] = cN[w] & (~aP[w]) & validm[w];
                fwd += __builtin_popcountll(hF[w]);
                rev += __builtin_popcountll(hR[w]);
            }
            emit_hits(b, t, hF, nw, 0);
            emit_hits(b, t, hR, nw, 1);
        }
#pragma omp atomic
        bufs[tid].forward += fwd;
#pragma omp atomic
        bufs[tid].reverse += rev;
    }
#else
    (void)checks;
    /* single-thread fallback mirrors the same logic without atomics */
    for (int t = 0; t < (int)nt; t++) {
        const u64 *pw = tr + (size_t)t * 2 * NWORDS;
        const u64 *nwv = pw + NWORDS;
        u64 cP[MAXW], cN[MAXW], aP[MAXW], aN[MAXW], hF[MAXW], hR[MAXW];
        for (int w = 0; w < MAXW; w++) {
            cP[w] = cN[w] = validm[w];
            aP[w] = aN[w] = 0;
        }
        for (int k = 0; k < NWORDS; k++) {
            u64 x = pw[k];
            while (x) {
                int bit = __builtin_ctzll(x);
                x &= x - 1;
                const u64 *row = contain[64 * k + bit];
                for (int w = 0; w < nw; w++) { cP[w] &= row[w]; aP[w] |= row[w]; }
            }
        }
        for (int k = 0; k < NWORDS; k++) {
            u64 x = nwv[k];
            while (x) {
                int bit = __builtin_ctzll(x);
                x &= x - 1;
                const u64 *row = contain[64 * k + bit];
                for (int w = 0; w < nw; w++) { cN[w] &= row[w]; aN[w] |= row[w]; }
            }
        }
        for (int w = 0; w < nw; w++) {
            hF[w] = cP[w] & (~aN[w]) & validm[w];
            hR[w] = cN[w] & (~aP[w]) & validm[w];
            bufs[0].forward += __builtin_popcountll(hF[w]);
            bufs[0].reverse += __builtin_popcountll(hR[w]);
        }
        emit_hits(&bufs[0], t, hF, nw, 0);
        emit_hits(&bufs[0], t, hR, nw, 1);
    }
#endif

    u64 total = 0, tf = 0, trv = 0;
    for (int i = 0; i < nth; i++) {
        tf += bufs[i].forward;
        trv += bufs[i].reverse;
        total += bufs[i].n;
    }
    printf("threads=%d forward_hits=%llu reverse_hits=%llu total_events=%llu\n", nth,
           (unsigned long long)tf, (unsigned long long)trv, (unsigned long long)total);
    for (int i = 0; i < nth; i++) {
        printf("thread[%d] forward=%llu reverse=%llu events=%zu\n", i,
               (unsigned long long)bufs[i].forward, (unsigned long long)bufs[i].reverse, bufs[i].n);
    }

    snprintf(path, sizeof path, "%s/events.bin", dir);
    f = fopen(path, "wb");
    if (!f) die("open events.bin for write");
    u32 total32 = (u32)total;
    if ((u64)total32 != total) die("too many events for uint32 header");
    if (fwrite(&total32, sizeof(u32), 1, f) != 1) die("write events count");
    for (int i = 0; i < nth; i++) {
        size_t want = bufs[i].n;
        if (want && fwrite(bufs[i].v, sizeof(u32), want, f) != want) die("write events");
    }
    fclose(f);
    printf("wrote %s (%zu bytes)\n", path, sizeof(u32) + (size_t)total * sizeof(u32));
    return 0;
}
