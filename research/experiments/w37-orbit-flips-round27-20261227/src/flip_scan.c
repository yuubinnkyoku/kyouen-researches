/* flip_scan.c -- Round27 component-flip census on sampled known Sp-orbit
 * 2-covers of W(3,7).  For every sampled pair (s,t) compute the signed
 * difference d=t-s on support lines.  Decompose under (1) all-support line
 * intersection adjacency and (2) cross-sign-only adjacency.  Every component
 * is checked for exact signed balance; B-stability uses the tracked fixed
 * pseudo-involution B line permutation.  For every proper component emit the
 * flipped covers from s and from t after directly validating size100/loads2.
 *
 * Usage: flip_scan <outdir> <orbit_covers.u64.bin> <orbit_meta.tsv> <pair_specs.tsv> <tag>
 * Assets expected in outdir: H400.bin N400.bin line_perm_B.bin known10080.u64.bin
 * Writes outdir/pair_summary_<tag>.tsv, candidates_<tag>.tsv, aggregates_<tag>.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define NL 400
#define NW 7
#define NK 10080
#define MAXC 400

static uint64_t ADJ[NL][NW];
static int LP[NL];
static uint8_t NRAW[NL][NL]; /* NRAW[p][l] point p on line l */
static int LPTS[NL][8];
static uint64_t KNOWN[NK][NW];
static uint64_t *COV = NULL;
static int NCOV = 0;

static inline int bit(const uint64_t *w, int i) { return (int)((w[i >> 6] >> (i & 63)) & 1ULL); }
static inline void setbit(uint64_t *w, int i) { w[i >> 6] |= 1ULL << (i & 63); }
static inline int popw(const uint64_t *w) { int s = 0; for (int i = 0; i < NW; i++) s += __builtin_popcountll(w[i]); return s; }
static inline int ctz64(uint64_t x) { return __builtin_ctzll(x); }

static void die(const char *msg) { fprintf(stderr, "FATAL: %s\n", msg); exit(2); }

static void read_exact(const char *path, void *buf, size_t bytes) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(2); }
    size_t got = fread(buf, 1, bytes, f);
    if (got != bytes) { fprintf(stderr, "short read %s got %zu want %zu\n", path, got, bytes); exit(2); }
    fclose(f);
}

static void mask_hex(const uint64_t *w, char out[101]) {
    static const char dig[] = "0123456789abcdef";
    for (int pos = 0; pos < 100; pos++) {
        int v = 0;
        for (int b = 0; b < 4; b++) { int l = pos * 4 + b; if (l < NL && bit(w, l)) v |= 1 << b; }
        out[99 - pos] = dig[v];
    }
    out[100] = 0;
}
static int hexval(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
static int parse_hex(const char *s, uint64_t *w) {
    int L = (int)strlen(s);
    if (L != 100) return 0;
    memset(w, 0, NW * sizeof(uint64_t));
    for (int pos = 0; pos < L; pos++) {
        int v = hexval(s[L - 1 - pos]);
        if (v < 0) return 0;
        for (int b = 0; b < 4; b++) if ((v >> b) & 1) { int idx = pos * 4 + b; if (idx < NL) setbit(w, idx); }
    }
    return 1;
}

static int loads_all2(const uint64_t *w, int *badpoints) {
    int loads[NL];
    for (int p = 0; p < NL; p++) loads[p] = 0;
    for (int l = 0; l < NL; l++) if (bit(w, l)) {
        for (int j = 0; j < 8; j++) loads[LPTS[l][j]]++;
    }
    int bad = 0;
    for (int p = 0; p < NL; p++) if (loads[p] != 2) bad++;
    if (badpoints) *badpoints = bad;
    return bad == 0;
}

static int is_Bfixed(const uint64_t *w) {
    for (int l = 0; l < NL; l++) if (bit(w, l) != bit(w, LP[l])) return 0;
    return 1;
}

static void getmask(int src, int idx, uint64_t *w) {
    if (src == 0) {
        if (idx < 0 || idx >= NCOV) die("orbit cover index out of range");
        memcpy(w, COV + (size_t)idx * NW, NW * sizeof(uint64_t));
    } else if (src == 1) {
        if (idx < 0 || idx >= NK) die("known index out of range");
        memcpy(w, KNOWN[idx], NW * sizeof(uint64_t));
    } else die("bad source");
}

typedef struct {
    int overlap, support, nc, nc_cross, cross_equal;
    int comp_size[MAXC], comp_plus[MAXC], comp_minus[MAXC];
    int comp_bal[MAXC], comp_Bstable[MAXC];
    int comp_all[NL], comp_cross[NL];
    int nbal_bad, nBstable, nnonstable;
} Res;

static void decompose(const uint64_t *s, const uint64_t *t, Res *r) {
    uint64_t plus[NW], minus[NW], supp[NW];
    int ov = 0;
    for (int w = 0; w < NW; w++) {
        plus[w] = t[w] & ~s[w];
        minus[w] = s[w] & ~t[w];
        supp[w] = plus[w] | minus[w];
        ov += __builtin_popcountll(s[w] & t[w]);
    }
    r->overlap = ov;
    r->support = popw(supp);
    if (r->support != 2 * (100 - ov)) die("support size mismatch");
    if (popw(plus) != 100 - ov || popw(minus) != 100 - ov) die("sign count mismatch");
    for (int l = 0; l < NL; l++) { r->comp_all[l] = -1; r->comp_cross[l] = -1; }
    /* ---- all-support intersection graph ---- */
    int nc = 0;
    for (int l = 0; l < NL; l++) {
        if (!bit(supp, l) || r->comp_all[l] >= 0) continue;
        int q[NL], head = 0, tail = 0;
        q[tail++] = l; r->comp_all[l] = nc;
        while (head < tail) {
            int v = q[head++];
            for (int w = 0; w < NW; w++) {
                uint64_t nb = ADJ[v][w] & supp[w];
                while (nb) {
                    int u = w * 64 + ctz64(nb);
                    nb &= nb - 1;
                    if (r->comp_all[u] < 0) { r->comp_all[u] = nc; q[tail++] = u; }
                }
            }
        }
        r->comp_size[nc] = tail;
        nc++;
        if (nc > MAXC) die("too many components");
    }
    r->nc = nc;
    /* ---- cross-sign-only adjacency ---- */
    int ncc = 0;
    for (int l = 0; l < NL; l++) {
        if (!bit(supp, l) || r->comp_cross[l] >= 0) continue;
        int q[NL], head = 0, tail = 0;
        q[tail++] = l; r->comp_cross[l] = ncc;
        while (head < tail) {
            int v = q[head++];
            int isplus = bit(plus, v);
            for (int w = 0; w < NW; w++) {
                uint64_t nb = ADJ[v][w] & (isplus ? minus[w] : plus[w]);
                while (nb) {
                    int u = w * 64 + ctz64(nb);
                    nb &= nb - 1;
                    if (r->comp_cross[u] < 0) { r->comp_cross[u] = ncc; q[tail++] = u; }
                }
            }
        }
        ncc++;
    }
    r->nc_cross = ncc;
    int eq = (ncc == nc);
    if (eq) for (int l = 0; l < NL; l++) if (r->comp_all[l] >= 0 && r->comp_all[l] != r->comp_cross[l]) { eq = 0; break; }
    r->cross_equal = eq;
    /* ---- per-component counts, signed balance, B-stability ---- */
    for (int c = 0; c < nc; c++) { r->comp_plus[c] = 0; r->comp_minus[c] = 0; r->comp_bal[c] = 1; r->comp_Bstable[c] = 1; }
    int delta[NL];
    for (int p = 0; p < NL; p++) delta[p] = 0;
    for (int l = 0; l < NL; l++) {
        int c = r->comp_all[l];
        if (c < 0) continue;
        int isplus = bit(plus, l);
        if (isplus) r->comp_plus[c]++; else r->comp_minus[c]++;
        int sign = isplus ? 1 : -1;
        for (int j = 0; j < 8; j++) delta[LPTS[l][j]] += sign;
        if (r->comp_all[LP[l]] != c) r->comp_Bstable[c] = 0;
    }
    r->nbal_bad = 0; r->nBstable = 0; r->nnonstable = 0;
    for (int c = 0; c < nc; c++) {
        int bad = 0;
        /* balance only needs checking on points touched; all delta must be zero */
        (void)bad;
        if (r->comp_plus[c] != r->comp_minus[c]) r->comp_bal[c] = 0;
        if (r->comp_Bstable[c]) r->nBstable++; else r->nnonstable++;
    }
    for (int p = 0; p < NL; p++) if (delta[p] != 0) r->nbal_bad++;
    /* per-component balance is only certified when signed delta vanishes; the
       loop above accumulated all components together, so recompute per comp
       exactly when needed (component count small). */
    if (nc > 1) {
        for (int c = 0; c < nc; c++) {
            int dl[NL]; for (int p = 0; p < NL; p++) dl[p] = 0;
            for (int l = 0; l < NL; l++) if (r->comp_all[l] == c) {
                int sign = bit(plus, l) ? 1 : -1;
                for (int j = 0; j < 8; j++) dl[LPTS[l][j]] += sign;
            }
            for (int p = 0; p < NL; p++) if (dl[p] != 0) { r->comp_bal[c] = 0; break; }
        }
        r->nbal_bad = 0;
        for (int c = 0; c < nc; c++) if (!r->comp_bal[c]) r->nbal_bad++;
    }
}

typedef struct {
    long long pairs;
    long long overlap_hist[101];
    long long nc_hist[101];
    long long support_hist[201];
    long long whole_Bstable, whole_nonstable, empty_diff;
    long long cross_equal, cross_unequal;
    long long proper_pairs, proper_comps, proper_comps_Bstable, proper_comps_nonstable;
    long long cand_emitted, cand_valid, cand_invalid, cand_Bfixed, cand_literal;
} Agg;

static Agg AGG[8];
static const char *SCHEMES[8] = {"A", "B", "C_same", "C_diff", "D_same", "D_diff", "?", "?"};
static int scheme_id(const char *s) {
    for (int i = 0; i < 6; i++) if (!strcmp(s, SCHEMES[i])) return i;
    return 6;
}

int main(int argc, char **argv) {
    if (argc != 6) { fprintf(stderr, "usage: %s outdir orbit_covers.u64.bin orbit_meta.tsv pair_specs.tsv tag\n", argv[0]); return 2; }
    const char *outdir = argv[1];
    const char *covfile = argv[2];
    const char *metafile = argv[3];
    const char *specfile = argv[4];
    const char *tag = argv[5];
    char path[2048];

    snprintf(path, sizeof(path), "%s/H400.bin", outdir);
    uint8_t Hraw[NL * NL];
    read_exact(path, Hraw, sizeof(Hraw));
    for (int i = 0; i < NL; i++) {
        for (int w = 0; w < NW; w++) ADJ[i][w] = 0;
        if (Hraw[i * NL + i]) die("H diag nonzero");
        for (int j = 0; j < NL; j++) if (j != i && Hraw[i * NL + j]) setbit(ADJ[i], j);
    }
    snprintf(path, sizeof(path), "%s/N400.bin", outdir);
    read_exact(path, NRAW, sizeof(NRAW));
    for (int l = 0; l < NL; l++) {
        int k = 0;
        for (int p = 0; p < NL; p++) if (NRAW[p][l]) { if (k >= 8) die("line degree >8"); LPTS[l][k++] = p; }
        if (k != 8) die("line degree !=8");
    }
    snprintf(path, sizeof(path), "%s/line_perm_B.bin", outdir);
    read_exact(path, LP, sizeof(LP));
    for (int l = 0; l < NL; l++) if (LP[l] < 0 || LP[l] >= NL || LP[LP[l]] != l) die("B perm not involutive");
    snprintf(path, sizeof(path), "%s/known10080.u64.bin", outdir);
    read_exact(path, KNOWN, sizeof(KNOWN));
    for (int i = 0; i < NK; i++) if (popw(KNOWN[i]) != 100) die("known popcount");
    /* orbit covers: get size from file */
    FILE *fc = fopen(covfile, "rb");
    if (!fc) { perror(covfile); return 2; }
    fseek(fc, 0, SEEK_END); long long fsz = ftell(fc); fseek(fc, 0, SEEK_SET);
    if (fsz % (NW * 8) != 0) die("cover file size not multiple of 56");
    NCOV = (int)(fsz / (NW * 8));
    COV = (uint64_t *)malloc((size_t)NCOV * NW * sizeof(uint64_t));
    if (!COV) die("oom");
    if (fread(COV, sizeof(uint64_t), (size_t)NCOV * NW, fc) != (size_t)NCOV * NW) die("short cover read");
    fclose(fc);
    for (int i = 0; i < NCOV; i++) if (popw(COV + (size_t)i * NW) != 100) die("orbit cover popcount !=100");

    /* meta file: cover_id K_index walk_len role pair_serial; map cover to role K for aggregate candidate info */
    int *cover_rolepair = (int *)calloc(NCOV, sizeof(int));
    {
        FILE *fm = fopen(metafile, "r");
        if (!fm) { perror(metafile); return 2; }
        char line[1024]; int first = 1;
        while (fgets(line, sizeof(line), fm)) {
            if (first) { first = 0; continue; }
            int cid, kidx, wl, ps; char role[32];
            if (sscanf(line, "%d\t%d\t%d\t%31s\t%d", &cid, &kidx, &wl, role, &ps) == 5) {
                if (cid >= 0 && cid < NCOV) cover_rolepair[cid] = ps;
            }
        }
        fclose(fm);
    }

    char pairfile[2048], candfile[2048], aggfile[2048];
    snprintf(pairfile, sizeof(pairfile), "%s/pair_summary_%s.tsv", outdir, tag);
    snprintf(candfile, sizeof(candfile), "%s/candidates_%s.tsv", outdir, tag);
    snprintf(aggfile, sizeof(aggfile), "%s/aggregates_%s.txt", outdir, tag);
    FILE *fp = fopen(pairfile, "w");
    FILE *fcan = fopen(candfile, "w");
    if (!fp || !fcan) die("cannot open outputs");
    fprintf(fp, "pair_id\tscheme\toverlap\tsupport\tnc\tnc_cross\tcross_equal\tmax_comp\tsizes\twhole_Bstable\tnBstable\tnnonstable\tnbal_bad\tproper_comps\tcand_emitted\n");
    fprintf(fcan, "cand_id\tpair_id\tscheme\tcomp_id\tnc\tcomp_size\tcomp_plus\tcomp_minus\tcomp_Bstable\torientation\tflipped_from\tflip_Bfixed\tflip_size\tflip_loads2\tmask_hex\n");
    for (int i = 0; i < 8; i++) memset(&AGG[i], 0, sizeof(Agg));

    FILE *fs = fopen(specfile, "r");
    if (!fs) { perror(specfile); return 2; }
    char line[2048]; int first = 1; long long cand_count = 0; long long badpairs = 0;
    while (fgets(line, sizeof(line), fs)) {
        if (first) { first = 0; continue; }
        int pid, ssrc, sidx, tsrc, tidx; char sch[32];
        if (sscanf(line, "%d\t%31[^\t]\t%d\t%d\t%d\t%d", &pid, sch, &ssrc, &sidx, &tsrc, &tidx) != 6) continue;
        int si = scheme_id(sch);
        uint64_t s[NW], t[NW];
        getmask(ssrc, sidx, s);
        getmask(tsrc, tidx, t);
        if (!loads_all2(s, NULL) || !loads_all2(t, NULL)) { fprintf(stderr, "FATAL invalid input cover at pair %d\n", pid); return 3; }
        Res r;
        decompose(s, t, &r);
        Agg *g = &AGG[si];
        g->pairs++;
        g->overlap_hist[r.overlap]++;
        g->support_hist[r.support]++;
        if (r.nc < 101) g->nc_hist[r.nc]++; else g->nc_hist[100]++;
        if (r.cross_equal) g->cross_equal++; else g->cross_unequal++;
        if (r.nc == 0) g->empty_diff++;
        int whole_stable = (r.nc == 1 && r.comp_Bstable[0]);
        if (r.nc == 1) { if (whole_stable) g->whole_Bstable++; else g->whole_nonstable++; }
        if (r.nc > 1) {
            g->proper_pairs++;
            g->proper_comps += r.nc;
            g->proper_comps_Bstable += r.nBstable;
            g->proper_comps_nonstable += r.nnonstable;
        }
        /* sizes string and max */
        char szbuf[2048]; int off = 0; int mx = 0;
        for (int c = 0; c < r.nc; c++) { if (r.comp_size[c] > mx) mx = r.comp_size[c]; off += snprintf(szbuf + off, sizeof(szbuf) - off, "%s%d", c ? "," : "", r.comp_size[c]); }
        if (r.nc == 0) snprintf(szbuf, sizeof(szbuf), "empty");
        int ncand_pair = 0;
        if (r.nc > 1) {
            for (int c = 0; c < r.nc; c++) {
                uint64_t cm[NW]; memset(cm, 0, sizeof(cm));
                for (int l = 0; l < NL; l++) if (r.comp_all[l] == c) setbit(cm, l);
                int csz = popw(cm);
                if (csz <= 0 || csz >= r.support) { fprintf(stderr, "FATAL improper component pair %d\n", pid); return 3; }
                if (!r.comp_bal[c]) { fprintf(stderr, "FATAL unbalanced proper component pair %d c%d\n", pid, c); return 3; }
                uint64_t fs[NW], ft[NW];
                for (int w = 0; w < NW; w++) { fs[w] = s[w] ^ cm[w]; ft[w] = t[w] ^ cm[w]; }
                for (int ori = 0; ori < 2; ori++) {
                    const uint64_t *flip = ori == 0 ? fs : ft;
                    int badp = 0; int ok = loads_all2(flip, &badp);
                    int pcz = popw(flip);
                    char hx[101]; mask_hex(flip, hx);
                    int bfix = is_Bfixed(flip);
                    int lit = 0;
                    /* literal census membership (small linear scan over 10080 is fine for rare candidates) */
                    for (int k = 0; k < NK; k++) {
                        int same = 1;
                        for (int w = 0; w < NW; w++) if (KNOWN[k][w] != flip[w]) { same = 0; break; }
                        if (same) { lit = 1; break; }
                    }
                    fprintf(fcan, "%lld\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s\t%d\t%d\t%d\t%s\n",
                            cand_count, pid, sch, c, r.nc, csz, r.comp_plus[c], r.comp_minus[c], r.comp_Bstable[c],
                            ori == 0 ? "S" : "T", ori == 0 ? "s" : "t", bfix, pcz, ok ? 1 : 0, hx);
                    cand_count++; ncand_pair++;
                    g->cand_emitted++;
                    if (ok && pcz == 100) g->cand_valid++; else { g->cand_invalid++; badpairs++; }
                    if (bfix) g->cand_Bfixed++;
                    if (lit) g->cand_literal++;
                }
            }
        }
        fprintf(fp, "%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\n",
                pid, sch, r.overlap, r.support, r.nc, r.nc_cross, r.cross_equal, mx, szbuf,
                r.nc == 1 ? whole_stable : -1, r.nBstable, r.nnonstable, r.nbal_bad,
                r.nc > 1 ? r.nc : 0, ncand_pair);
        if ((pid + 1) % 5000 == 0) fprintf(stderr, "scan pair %d\n", pid + 1);
    }
    fclose(fs); fclose(fp); fclose(fcan);
    free(COV); free(cover_rolepair);

    FILE *fa = fopen(aggfile, "w");
    if (!fa) die("cannot open aggfile");
    fprintf(fa, "Round27 component-flip scan aggregates tag=%s\n", tag);
    fprintf(fa, "orbit_covers=%d candidates_total=%lld invalid_candidates=%lld\n", NCOV, cand_count, badpairs);
    for (int si = 0; si < 6; si++) {
        Agg *g = &AGG[si];
        if (g->pairs == 0) continue;
        fprintf(fa, "\nSCHEME %s pairs=%lld\n", SCHEMES[si], g->pairs);
        fprintf(fa, "  nc_hist:");
        for (int k = 0; k <= 100; k++) if (g->nc_hist[k]) fprintf(fa, " %d:%lld", k, g->nc_hist[k]);
        fprintf(fa, "\n  cross_equal=%lld cross_unequal=%lld\n", g->cross_equal, g->cross_unequal);
        fprintf(fa, "  empty_diff=%lld whole_Bstable=%lld whole_nonstable=%lld\n", g->empty_diff, g->whole_Bstable, g->whole_nonstable);
        fprintf(fa, "  proper_pairs=%lld proper_comps=%lld proper_comps_Bstable=%lld proper_comps_nonstable=%lld\n",
                g->proper_pairs, g->proper_comps, g->proper_comps_Bstable, g->proper_comps_nonstable);
        fprintf(fa, "  cand_emitted=%lld cand_valid=%lld cand_invalid=%lld cand_Bfixed=%lld cand_literal_known10080=%lld\n",
                g->cand_emitted, g->cand_valid, g->cand_invalid, g->cand_Bfixed, g->cand_literal);
        fprintf(fa, "  overlap_hist:");
        for (int k = 0; k <= 100; k++) if (g->overlap_hist[k]) fprintf(fa, " %d:%lld", k, g->overlap_hist[k]);
        fprintf(fa, "\n  support_hist:");
        for (int k = 0; k <= 200; k++) if (g->support_hist[k]) fprintf(fa, " %d:%lld", k, g->support_hist[k]);
        fprintf(fa, "\n");
    }
    fclose(fa);
    printf("DONE tag=%s covers=%d candidates_total=%lld invalid_candidates=%lld\n", tag, NCOV, cand_count, badpairs);
    return badpairs ? 4 : 0;
}
