// Round43 independent fixed-P exact completion counter.
// Multi-cover DPLL with point-demand propagation, hint-guided candidate order,
// fixed pair-line subset. Single-threaded, exact integer count, optional leaf emission.
#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using chrono::high_resolution_clock;

static const int NV = 372, NP = 400, NW = 6;
int varPts[NV][8];
u64 incMask[NP][NW];
int dem[NP];
int pairVar[12];
bool inHint[NV];
struct State {
    u64 avail[NW];
    u64 sel[NW];
    unsigned char rem[NP];
};
struct Stat {
    unsigned long long nodes = 0, leaves = 0, conflicts = 0, forced = 0, branches = 0;
    int maxDepth = 0;
    high_resolution_clock::time_point t0 = high_resolution_clock::now();
    double limit = -1;
    bool timedOut = false;
    double elapsed() const { return chrono::duration<double>(high_resolution_clock::now() - t0).count(); }
};
static Stat ST;
FILE *emitF = nullptr;
static inline bool getBit(const u64 *a, int v) { return (a[v >> 6] >> (v & 63)) & 1ULL; }
static inline void clearBit(u64 *a, int v) { a[v >> 6] &= ~(1ULL << (v & 63)); }
static inline void setBit(u64 *a, int v) { a[v >> 6] |= 1ULL << (v & 63); }

static int Q[4096];
static bool inq[NP];
struct Prop {
    State &s;
    int qh = 0, qt = 0;
    Prop(State &st) : s(st) { memset(inq, 0, sizeof(inq)); }
    inline void push(int p) {
        if (!inq[p]) { inq[p] = 1; Q[qt++] = p; }
    }
    inline bool selectVar(int v) {
        if (!getBit(s.avail, v)) return false;
        clearBit(s.avail, v); setBit(s.sel, v);
        for (int k = 0; k < 8; ++k) {
            int p = varPts[v][k];
            if (s.rem[p] == 0) return false;
            --s.rem[p];
            push(p);
        }
        return true;
    }
    inline void forbidVar(int v) {
        if (!getBit(s.avail, v)) return;
        clearBit(s.avail, v);
        for (int k = 0; k < 8; ++k) push(varPts[v][k]);
    }
    bool run() {
        while (qh < qt) {
            int p = Q[qh++]; inq[p] = 0;
            int r = s.rem[p];
            u64 m[NW]; int cnt = 0;
            for (int w = 0; w < NW; ++w) {
                m[w] = s.avail[w] & incMask[p][w];
                cnt += __builtin_popcountll(m[w]);
            }
            if (r == 0) {
                if (cnt) {
                    for (int w = 0; w < NW; ++w) {
                        u64 x = m[w];
                        while (x) { int b = __builtin_ctzll(x); x &= x - 1; forbidVar((w << 6) + b); }
                    }
                }
            } else {
                if (cnt < r) { ++ST.conflicts; return false; }
                if (cnt == r) {
                    for (int w = 0; w < NW; ++w) {
                        u64 x = m[w];
                        while (x) {
                            int b = __builtin_ctzll(x); x &= x - 1;
                            int v = (w << 6) + b;
                            ++ST.forced;
                            if (!selectVar(v)) { ++ST.conflicts; return false; }
                        }
                    }
                }
            }
            if (qt > 4000) { fprintf(stderr, "queue overflow\n"); abort(); }
        }
        return true;
    }
};

static inline bool rawSelect(State &c, int v) {
    if (!getBit(c.avail, v)) return false;
    clearBit(c.avail, v); setBit(c.sel, v);
    for (int k = 0; k < 8; ++k) {
        int p = varPts[v][k];
        if (c.rem[p] == 0) return false;
        --c.rem[p];
    }
    return true;
}

static unsigned long long solve(State &s, int depth) {
    ++ST.nodes;
    if (depth > ST.maxDepth) ST.maxDepth = depth;
    if ((ST.nodes & 8191) == 0 && ST.limit > 0 && ST.elapsed() > ST.limit) { ST.timedOut = true; return 0; }
    if (ST.timedOut) return 0;
    Prop prop(s);
    // Queue every point (including rem==0): propagation forbids available vars hitting saturated points.
    for (int p = 0; p < NP; ++p) prop.push(p);
    if (!prop.run()) return 0;
    int bestP = -1; long long bestScore = LLONG_MAX; int bestR = 0, bestCnt = 0;
    bool any = false;
    for (int p = 0; p < NP; ++p) {
        int r = s.rem[p];
        if (!r) continue;
        any = true;
        int cnt = 0;
        for (int w = 0; w < NW; ++w) cnt += __builtin_popcountll(s.avail[w] & incMask[p][w]);
        if (cnt < r) { ++ST.conflicts; return 0; }
        long long score = (r == 1) ? (long long)cnt : (long long)cnt * (cnt - 1) / 2;
        if (score < bestScore || (score == bestScore && (r > bestR || (r == bestR && cnt > bestCnt)))) {
            bestScore = score; bestP = p; bestR = r; bestCnt = cnt;
        }
    }
    if (!any) {
        for (int w = 0; w < NW; ++w) if (s.avail[w]) { fprintf(stderr, "BUG: avail nonzero at leaf\n"); abort(); }
        int pc = 0; for (int w = 0; w < NW; ++w) pc += __builtin_popcountll(s.sel[w]);
        if (pc != 96) { fprintf(stderr, "BUG: selected count %d at leaf\n", pc); abort(); }
        ++ST.leaves;
        if (emitF) { if (fwrite(s.sel, sizeof(u64), NW, emitF) != (size_t)NW) abort(); }
        return 1;
    }
    int vs[8]; int nv = 0;
    for (int w = 0; w < NW; ++w) {
        u64 x = s.avail[w] & incMask[bestP][w];
        while (x) { int b = __builtin_ctzll(x); x &= x - 1; vs[nv++] = (w << 6) + b; }
    }
    if (nv != bestCnt) { fprintf(stderr, "BUG cnt mismatch\n"); abort(); }
    // hint-selected candidates first (stable)
    int ord[8], no = 0;
    for (int i = 0; i < nv; ++i) if (inHint[vs[i]]) ord[no++] = vs[i];
    for (int i = 0; i < nv; ++i) if (!inHint[vs[i]]) ord[no++] = vs[i];
    unsigned long long total = 0;
    ++ST.branches;
    if (bestR == 1) {
        for (int i = 0; i < nv; ++i) {
            State c = s;
            if (rawSelect(c, ord[i])) total += solve(c, depth + 1);
            else ++ST.conflicts;
            if (ST.timedOut) return total;
        }
    } else { // bestR == 2
        for (int i = 0; i < nv; ++i) {
            for (int j = i + 1; j < nv; ++j) {
                State c = s;
                bool ok = rawSelect(c, ord[i]);
                if (ok) ok = rawSelect(c, ord[j]);
                if (ok) total += solve(c, depth + 1);
                else ++ST.conflicts;
                if (ST.timedOut) return total;
            }
        }
    }
    return total;
}

int main(int argc, char **argv) {
    string inst = "instance.txt", task = "task.txt", emitPath;
    double tlim = -1;
    bool noHint = false;
    int hintLine = 0;
    for (int i = 1; i < argc; ++i) {
        string a = argv[i];
        if (a == "--instance") inst = argv[++i];
        else if (a == "--task") task = argv[++i];
        else if (a == "--tlim") tlim = stod(argv[++i]);
        else if (a == "--emit") emitPath = argv[++i];
        else if (a == "--no-hint") noHint = true;
        else if (a == "--hint-line") hintLine = stoi(argv[++i]);
        else { fprintf(stderr, "unknown arg %s\n", a.c_str()); return 2; }
    }
    // instance
    FILE *f = fopen(inst.c_str(), "r");
    if (!f) { perror("instance"); return 1; }
    int nv, np; if (fscanf(f, "%d %d", &nv, &np) != 2 || nv != NV || np != NP) { fprintf(stderr, "bad dims\n"); return 1; }
    for (int p = 0; p < NP; ++p) if (fscanf(f, "%d", &dem[p]) != 1) return 1;
    for (int v = 0; v < NV; ++v) for (int k = 0; k < 8; ++k) if (fscanf(f, "%d", &varPts[v][k]) != 1) return 1;
    for (int i = 0; i < 12; ++i) if (fscanf(f, "%d", &pairVar[i]) != 1) return 1;
    fclose(f);
    memset(incMask, 0, sizeof(incMask));
    for (int v = 0; v < NV; ++v) for (int k = 0; k < 8; ++k) incMask[varPts[v][k]][v >> 6] |= 1ULL << (v & 63);
    // task file: first line integer mask, second line hint filename
    f = fopen(task.c_str(), "r");
    if (!f) { perror("task"); return 1; }
    int pmask = 0; char hintName[1024];
    if (fscanf(f, "%d", &pmask) != 1) return 1;
    if (fscanf(f, "%1023s", hintName) != 1) return 1;
    fclose(f);
    if (!noHint) {
        // hint path relative to task file's directory (or cwd if absolute)
        string taskStr(task);
        size_t sl = taskStr.find_last_of("/\\");
        string dir = (sl == string::npos) ? "" : taskStr.substr(0, sl + 1);
        string hp = (hintName[0] == '/' || hintName[0] == '\\' || (hintName[0] && hintName[1] == ':')) ? string(hintName) : dir + string(hintName);
        FILE *hf = fopen(hp.c_str(), "r");
        if (!hf) { perror(("hint " + hp).c_str()); return 1; }
        char line[8192]; int ln = 0, got = 0;
        while (fgets(line, sizeof(line), hf)) {
            if (ln == hintLine) {
                char *tok = strtok(line, " \t\r\n");
                while (tok) { int v = atoi(tok); if (v >= 0 && v < NV) { inHint[v] = true; ++got; } tok = strtok(nullptr, " \t\r\n"); }
                break;
            }
            ++ln;
        }
        fclose(hf);
        if (got != 96) { fprintf(stderr, "hint rows parsed %d (expected 96)\n", got); return 1; }
    }
    if (!emitPath.empty()) { emitF = fopen(emitPath.c_str(), "wb"); if (!emitF) { perror("emit"); return 1; } }
    State s;
    memset(&s, 0, sizeof(s));
    for (int v = 0; v < NV; ++v) setBit(s.avail, v);
    for (int p = 0; p < NP; ++p) s.rem[p] = (unsigned char)dem[p];
    {
        Prop init(s);
        for (int p = 0; p < NP; ++p) if (s.rem[p] > 0) init.push(p);
        bool ok = true;
        for (int i = 0; i < 12 && ok; ++i) {
            int v = pairVar[i];
            if ((pmask >> i) & 1) { if (!init.selectVar(v)) ok = false; }
            else init.forbidVar(v);
        }
        if (!ok || !init.run()) { fprintf(stderr, "initial propagation conflict\n"); return 3; }
    }
    ST.limit = tlim;
    ST.t0 = high_resolution_clock::now();
    unsigned long long ans = solve(s, 0);
    double el = ST.elapsed();
    if (emitF) fclose(emitF);
    printf("idx_unused pairmask=%d answer=%llu complete=%d timedout=%d elapsed=%.3f nodes=%llu branches=%llu leaves=%llu conflicts=%llu forced=%llu maxDepth=%d rate=%.0f\n",
           pmask, ans, ST.timedOut ? 0 : 1, ST.timedOut ? 1 : 0, el, ST.nodes, ST.branches, ST.leaves, ST.conflicts, ST.forced, ST.maxDepth, ST.nodes / max(el, 1e-9));
    if (ST.timedOut) return 4;
    return 0;
}
