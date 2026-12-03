/* ---------------- exact m-ovoid counting: line-branching search ---------- */
typedef struct { int o, c; } Inc;
static Inc incL[MAXL][8]; static int nIncL[MAXL];
static Inc incO[NP][MAXL]; static int nIncO[NP];
static int orbW[NP];
static int mOrb;
static int xv[NP];
static int lRem[MAXL], lFree[MAXL], lUnc[MAXL];
static int gNeed, gFree, gUnc;
static int targetM;
static unsigned long long solCount;
static long long nodeCount, nodeCap;
static double tStart, tCap;
static int aborted;
static int trailV[NP], trailN;

static int cyclePartition(const unsigned char *p, int *oid, int *osize) {
    int mark[NP]; memset(mark, 0, sizeof mark);
    int cid[NP], ncyc = 0;
    for (int s = 0; s < NP; s++) {
        if (mark[s]) continue;
        int x = s;
        while (!mark[x]) { mark[x] = 1; cid[x] = ncyc; x = p[x]; }
        ncyc++;
    }
    int cycMin[NP];
    for (int i = 0; i < ncyc; i++) cycMin[i] = NP + 1;
    for (int x = 0; x < NP; x++) if (cycMin[cid[x]] > x) cycMin[cid[x]] = x;
    int perm[NP]; for (int i = 0; i < ncyc; i++) perm[i] = i;
    for (int i = 0; i < ncyc; i++) for (int j = i+1; j < ncyc; j++)
        if (cycMin[perm[j]] < cycMin[perm[i]]) { int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    int cycId[NP];
    for (int i = 0; i < ncyc; i++) cycId[perm[i]] = i;
    int sz[NP]; memset(sz, 0, sizeof sz);
    for (int x = 0; x < NP; x++) { oid[x] = cycId[cid[x]]; sz[oid[x]]++; }
    for (int i = 0; i < ncyc; i++) osize[i] = sz[i];
    return ncyc;
}

static void setupOrbits(const unsigned char *rep) {
    int oid[NP], osize[NP];
    mOrb = cyclePartition(rep, oid, osize);
    for (int i = 0; i < mOrb; i++) { orbW[i] = osize[i]; nIncO[i] = 0; xv[i] = -1; }
    for (int L = 0; L < nLines; L++) nIncL[L] = 0;
    for (int L = 0; L < nLines; L++) {
        int used[8], cnt[8], nu = 0;
        for (int z = 0; z < 6; z++) {
            int o = oid[lines[L][z]];
            int at = -1;
            for (int q = 0; q < nu; q++) if (used[q] == o) at = q;
            if (at < 0) { used[nu] = o; cnt[nu] = 1; nu++; } else cnt[at]++;
        }
        for (int q = 0; q < nu; q++) {
            incL[L][q].o = used[q]; incL[L][q].c = cnt[q];
            int o = used[q];
            incO[o][nIncO[o]].o = L; incO[o][nIncO[o]].c = cnt[q]; nIncO[o]++;
        }
        nIncL[L] = nu;
    }
    for (int L = 0; L < nLines; L++) { lRem[L] = targetM; lFree[L] = 6; lUnc[L] = nIncL[L]; }
    gNeed = targetM * 26; gFree = 156; gUnc = mOrb;
    trailN = 0;
}

static void assignO(int o, int v) {
    xv[o] = v;
    trailV[trailN++] = o;
    for (int k = 0; k < nIncO[o]; k++) {
        int L = incO[o][k].o, c = incO[o][k].c;
        lRem[L] -= c*v; lFree[L] -= c; lUnc[L]--;
    }
    gNeed -= orbW[o]*v; gFree -= orbW[o]; gUnc--;
}

static void undoTo(int mark) {
    while (trailN > mark) {
        int o = trailV[--trailN];
        int v = xv[o]; xv[o] = -1;
        for (int k = 0; k < nIncO[o]; k++) {
            int L = incO[o][k].o, c = incO[o][k].c;
            lRem[L] += c*v; lFree[L] += c; lUnc[L]++;
        }
        gNeed += orbW[o]*v; gFree += orbW[o]; gUnc++;
    }
}

static int propagate(void) {
    int changed = 1;
    while (changed) {
        changed = 0;
        if (gNeed < 0 || gNeed > gFree) return 0;
        if (gNeed == 0) {
            for (int o = 0; o < mOrb; o++) if (xv[o] < 0) { assignO(o, 0); changed = 1; }
        } else if (gNeed == gFree) {
            for (int o = 0; o < mOrb; o++) if (xv[o] < 0) { assignO(o, 1); changed = 1; }
        }
        for (int L = 0; L < nLines; L++) {
            if (lUnc[L] == 0) { if (lRem[L] != 0) return 0; continue; }
            if (lRem[L] < 0 || lRem[L] > lFree[L]) return 0;
            if (lRem[L] == 0) {
                for (int q = 0; q < nIncL[L]; q++) {
                    int o = incL[L][q].o;
                    if (xv[o] < 0) { assignO(o, 0); changed = 1; }
                }
            } else if (lRem[L] == lFree[L]) {
                for (int q = 0; q < nIncL[L]; q++) {
                    int o = incL[L][q].o;
                    if (xv[o] < 0) { assignO(o, 1); changed = 1; }
                }
            } else if (lUnc[L] == 1) {
                int o = -1, c = 0;
                for (int q = 0; q < nIncL[L]; q++)
                    if (xv[incL[L][q].o] < 0) { o = incL[L][q].o; c = incL[L][q].c; }
                if (o < 0) return 0;
                if (lRem[L] % c) return 0;
                int t = lRem[L] / c;
                if (t != 0 && t != 1) return 0;
                assignO(o, t); changed = 1;
            }
        }
    }
    return 1;
}

static void countRec(void) {
    if (aborted) return;
    if (++nodeCount > nodeCap) { aborted = 1; return; }
    if ((nodeCount & 0x3FFFF) == 0 && now() - tStart > tCap) { aborted = 1; return; }
    if (!propagate()) return;
    int best = -1, bestUnc = 99, bestRem = 99;
    for (int L = 0; L < nLines; L++) if (lUnc[L] > 0) {
        if (lUnc[L] < bestUnc || (lUnc[L] == bestUnc && lRem[L] < bestRem)) {
            best = L; bestUnc = lUnc[L]; bestRem = lRem[L];
        }
    }
    if (best < 0) { solCount++; return; }
    int k = 0, os[8], cs[8];
    for (int q = 0; q < nIncL[best]; q++) {
        int o = incL[best][q].o;
        if (xv[o] < 0) { os[k] = o; cs[k] = incL[best][q].c; k++; }
    }
    int need = lRem[best];
    for (int mask = 0; mask < (1 << k); mask++) {
        int s = 0;
        for (int b = 0; b < k; b++) if (mask & (1 << b)) s += cs[b];
        if (s != need) continue;
        int mark = trailN;
        for (int b = 0; b < k; b++) assignO(os[b], (mask >> b) & 1);
        countRec();
        undoTo(mark);
        if (aborted) return;
    }
}

static unsigned long long countOvoids(const unsigned char *rep, int m,
                                      long long cap, double tcap, int *wasAborted,
                                      long long *nodes, double *secs) {
    targetM = m;
    setupOrbits(rep);
    solCount = 0; nodeCount = 0; nodeCap = cap;
    tStart = now(); tCap = tcap; aborted = 0;
    countRec();
    *wasAborted = aborted;
    *nodes = nodeCount;
    *secs = now() - tStart;
    return solCount;
}

/* ---------------- classes: dump / load ---------------- */
static int saveReps(const char *path) {
    FILE *f = fopen(path, "w");
    if (!f) return 0;
    fprintf(f, "%d\n", nCls);
    for (int c = 0; c < nCls; c++) {
        fprintf(f, "%d %llu", cls[c].order, cls[c].size);
        for (int i = 0; i < NP; i++) fprintf(f, " %d", (int)cls[c].rep[i]);
        fprintf(f, "\n");
    }
    fclose(f);
    return 1;
}
static int loadReps(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) return 0;
    if (fscanf(f, "%d", &nCls) != 1) { fclose(f); return 0; }
    for (int c = 0; c < nCls; c++) {
        unsigned long long sz;
        if (fscanf(f, "%d %llu", &cls[c].order, &sz) != 2) { fclose(f); return 0; }
        cls[c].size = sz;
        for (int i = 0; i < NP; i++) { int t; if (fscanf(f, "%d", &t) != 1) { fclose(f); return 0; } cls[c].rep[i] = (unsigned char)t; }
        cls[c].status = 0;
    }
    fclose(f);
    return 1;
}

int main(int argc, char **argv) {
    double t0 = now();
    const char *mode = (argc > 1) ? argv[1] : "burnside";
    int mArg = (argc > 2) ? atoi(argv[2]) : 3;
    long long capArg = (argc > 3) ? atoll(argv[3]) : 4000000000LL;
    double tcapArg = (argc > 4) ? atof(argv[4]) : 300.0;
    int useSaved = (argc > 5) ? atoi(argv[5]) : 0;

    buildBoard();
    printf("board: points=%d lines=%d (each line 6 points, each point on 6 lines)\n", nPts, nLines);
    if (nPts != NP || nLines != NP) { printf("FATAL: bad board size\n"); return 1; }
    for (int p = 0; p < nPts; p++) if (cntLineOfPt[p] != 6) { printf("FATAL: point %d on %d lines\n", p, cntLineOfPt[p]); return 1; }
    for (int L = 0; L < nLines; L++)
        for (int a = 0; a < 6; a++) for (int b = a+1; b < 6; b++)
            if (form(pts[lines[L][a]], pts[lines[L][b]]) != 0) { printf("FATAL: line %d not isotropic\n", L); return 1; }

    if (strcmp(mode, "count") == 0) {
        unsigned char idp[NP];
        for (int i = 0; i < NP; i++) idp[i] = (unsigned char)i;
        int ab; long long nd; double sc;
        unsigned long long cnt = countOvoids(idp, mArg, capArg, tcapArg, &ab, &nd, &sc);
        printf("ALL %d-ovoids of W(3,5) = %llu  (nodes %lld, %.1fs%s)\n",
               mArg, cnt, nd, sc, ab ? ", ABORTED" : "");
        return 0;
    }

    buildGens();
    if (useSaved) {
        if (!loadReps("reps.txt")) { printf("FATAL: cannot load reps.txt\n"); return 1; }
        printf("class reps loaded: %d classes (from a previous exact class computation)\n", nCls);
    } else {
        printf("generators: %d symplectic transvections verified (M^T J M = J, collineation)\n", nGens);
        double tg = enumerateGroup(7);
        printf("group order = %llu (expected %llu), %.2fs\n", (unsigned long long)nelem, (unsigned long long)EXP_ORDER, tg);
        if (nelem != (size_t)EXP_ORDER) { printf("FATAL: group order mismatch\n"); return 1; }
        useGens = 7;
        double tc = findClasses(7);
        unsigned long long csum = 0;
        for (int c = 0; c < nCls; c++) csum += cls[c].size;
        printf("conjugacy classes = %d, sizes sum = %llu (%.2fs)\n", nCls, csum, tc);
        if (csum != (unsigned long long)EXP_ORDER) { printf("FATAL: class sizes do not sum to |G|\n"); return 1; }
        saveReps("reps.txt");
    }

    unsigned long long knownTotal = (argc > 6) ? strtoull(argv[6], NULL, 10) : 0;
    unsigned long long burnside = 0;
    printf("\n%-4s %-6s %-9s %-7s %-12s %-16s %s\n",
           "#", "order", "class", "orbs", "Fix(g)", "class*Fix(g)", "secs/nodes");
    for (int c = 0; c < nCls; c++) {
        int ab; long long nd; double sc;
        unsigned long long fx;
        if (cls[c].order == 1 && knownTotal > 0) {
            printf("%-4d %-6d %-9llu %-7d %-12llu %-16llu  (identity: given total)\n",
                   c, cls[c].order, cls[c].size, NP, knownTotal, cls[c].size*knownTotal);
            burnside += cls[c].size * knownTotal;
            continue;
        }
        fx = countOvoids(cls[c].rep, mArg, capArg, tcapArg, &ab, &nd, &sc);
        if (ab) {
            /* fall back: keep going, flag it */
            printf("%-4d %-6d %-9llu %-7d %-12llu %-16llu %.1fs/%lld  ABORTED(LOWER BOUND)\n",
                   c, cls[c].order, cls[c].size, 0, fx, cls[c].size*fx, sc, nd);
            burnside += cls[c].size * fx;
            continue;
        }
        burnside += cls[c].size * fx;
        printf("%-4d %-6d %-9llu %-7d %-12llu %-16llu %.2fs/%lld\n",
               c, cls[c].order, cls[c].size, 0, fx, cls[c].size*fx, sc, nd);
        fflush(stdout);
    }
    printf("\nBurnside sum for m=%d : %llu\n", mArg, burnside);
    if (burnside % (unsigned long long)EXP_ORDER == 0)
        printf("number of PSp(4,5)-orbits on %d-ovoids = %llu\n", mArg, burnside / (unsigned long long)EXP_ORDER);
    else
        printf("NOT divisible by |G| = %llu (ratio %.6f)\n", (unsigned long long)EXP_ORDER,
               (double)burnside / (double)EXP_ORDER);
    printf("total elapsed %.1fs\n", now() - t0);
    return 0;
}
