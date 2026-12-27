// exactcover.cpp -- exact #model counter for the round40 residual exact-cover CNF.
// Custom multi-cover DPLL: point-demand propagation, forced selections,
// connected-component decomposition, residual-state memoization.
// No external solver; reads instance.txt derived independently from tracked CNF/meta.
#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = unsigned __int128;
using chrono::high_resolution_clock;

static const int NV = 372;
static const int NP = 400;
static const int NW = 6;
static const int D0LIM = 400;

int varPts[NV][8];
u64 incMaskArr[NP][NW];
int targetDem[NP];

static inline int pc(u64 x) { return __builtin_popcountll(x); }

struct State {
    u64 avail[NW];
    unsigned char rem[NP];
    u64 sel[NW]; // only for optional model emission / debugging
};

struct Stats {
    unsigned long long nodes = 0, leaves = 0, conflicts = 0, cacheHits = 0, cacheLookups = 0, comps = 0, forced = 0;
    unsigned long long maxDepth = 0;
    high_resolution_clock::time_point t0 = high_resolution_clock::now();
};

static Stats ST;
static double nodeLimit = -1;
static bool emit = false;
static size_t emitMax = 0;
vector<array<u64, NW>> leafSels;

// ---------- cache ----------
struct Key { u64 a, b; bool operator==(const Key &o) const { return a == o.a && b == o.b; } };
struct KeyHash { size_t operator()(const Key &k) const { return (size_t)(k.a ^ (k.b * 0x9e3779b97f4a7c15ULL)); } };
static unordered_map<Key, u128, KeyHash> CACHE;
static bool useCache = true;
static size_t cacheCap = 8000000;

static inline u64 mix(u64 x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; return x ^ (x >> 31); }

static inline Key stateKey(const State &s) {
    u64 h1 = 0x123456789abcdef0ULL, h2 = 0xfedcba9876543210ULL;
    // rem packed 2 bits per point (values only 0..2)
    for (int i = 0; i < NP; ++i) {
        u64 r = s.rem[i];
        if (i % 32 == 0) { h1 = mix(h1 ^ (r + (u64)i * 0x100000001b3ULL)); h2 = mix(h2 + r + (u64)i); }
        h1 ^= (r + 0x9e3779b9ULL * (u64)(i + 1));
        h2 = mix(h2 ^ (r * 0x100000001b3ULL + (u64)i * 0x517cc1b727220a95ULL));
    }
    for (int w = 0; w < NW; ++w) {
        h1 = mix(h1 ^ s.avail[w] ^ (0x9e3779b97f4a7c15ULL * (u64)(w + 1)));
        h2 = mix(h2 + s.avail[w] + 0xbf58476d1ce4e5b9ULL * (u64)(w + 3));
    }
    return Key{h1, h2};
}

static inline bool getBit(const u64 *a, int v) { return (a[v >> 6] >> (v & 63)) & 1ULL; }
static inline void clearBit(u64 *a, int v) { a[v >> 6] &= ~(1ULL << (v & 63)); }
static inline void setBit(u64 *a, int v) { a[v >> 6] |= 1ULL << (v & 63); }

static inline bool selectVar(State &s, int v) {
    if (!getBit(s.avail, v)) return false;
    clearBit(s.avail, v);
    setBit(s.sel, v);
    for (int k = 0; k < 8; ++k) {
        int q = varPts[v][k];
        if (s.rem[q] == 0) return false;
        --s.rem[q];
    }
    return true;
}

static bool propagate(State &s) {
    bool again = true;
    while (again) {
        again = false;
        for (int p = 0; p < NP; ++p) {
            int r = s.rem[p];
            u64 tmp[NW];
            int cnt = 0;
            bool any = false;
            for (int w = 0; w < NW; ++w) {
                tmp[w] = s.avail[w] & incMaskArr[p][w];
                if (tmp[w]) any = true;
                cnt += pc(tmp[w]);
            }
            if (!any) {
                if (r > 0) { ST.conflicts++; return false; }
                continue;
            }
            if (r == 0) {
                for (int w = 0; w < NW; ++w) s.avail[w] &= ~incMaskArr[p][w];
                again = true;
            } else if (cnt < r) {
                ST.conflicts++;
                return false;
            } else if (cnt == r) {
                // all currently available vars hitting p must be selected
                for (int w = 0; w < NW; ++w) {
                    u64 m = tmp[w];
                    while (m) {
                        int b = __builtin_ctzll(m);
                        m &= m - 1;
                        int v = (w << 6) + b;
                        ST.forced++;
                        if (!selectVar(s, v)) { ST.conflicts++; return false; }
                    }
                }
                again = true;
                break; // restart scan because state changed
            }
        }
    }
    return true;
}

// DSU for component decomposition
static int dsuPar[NP];
static inline int dfind(int x) { while (dsuPar[x] != x) { dsuPar[x] = dsuPar[dsuPar[x]]; x = dsuPar[x]; } return x; }
static inline void dunion(int a, int b) { a = dfind(a); b = dfind(b); if (a != b) dsuPar[a] = b; }

static inline string u128str(u128 x) {
    if (x == 0) return "0";
    string s;
    while (x) { s.push_back('0' + (int)(x % 10)); x /= 10; }
    reverse(s.begin(), s.end());
    return s;
}

static u128 solve(State &s, int depth);

static u128 solveSingle(State &s, int depth) {
    // assumes propagated and single connected component (or trivial)
    if (useCache) {
        Key k = stateKey(s);
        auto it = CACHE.find(k);
        if (it != CACHE.end()) { ST.cacheHits++; return it->second; }
    }
    // choose branching point
    int bestP = -1;
    long long bestScore = LLONG_MAX;
    int bestCnt = 0, bestR = 0;
    for (int p = 0; p < NP; ++p) {
        int r = s.rem[p];
        if (r == 0) continue;
        int cnt = 0;
        for (int w = 0; w < NW; ++w) cnt += pc(s.avail[w] & incMaskArr[p][w]);
        if (cnt < r) { ST.conflicts++; return 0; } // should not occur after propagate
        long long score = (r == 1) ? (long long)cnt : (long long)cnt * (cnt - 1) / 2;
        if (score < bestScore || (score == bestScore && (r > bestR || (r == bestR && cnt > bestCnt)))) {
            bestScore = score; bestP = p; bestCnt = cnt; bestR = r;
        }
    }
    if (bestP < 0) { ST.leaves++; return 1; }
    // collect available vars at bestP
    int vs[64]; int nv = 0;
    {
        int p = bestP;
        for (int w = 0; w < NW; ++w) {
            u64 m = s.avail[w] & incMaskArr[p][w];
            while (m) { int b = __builtin_ctzll(m); m &= m - 1; vs[nv++] = (w << 6) + b; }
        }
    }
    u128 total = 0;
    if (bestR == 1) {
        for (int i = 0; i < nv; ++i) {
            State c = s;
            if (!selectVar(c, vs[i])) { ST.conflicts++; continue; }
            total += solve(c, depth + 1);
        }
    } else { // bestR == 2
        for (int i = 0; i < nv; ++i) {
            for (int j = i + 1; j < nv; ++j) {
                State c = s;
                bool ok = selectVar(c, vs[i]);
                if (ok) ok = selectVar(c, vs[j]);
                if (!ok) { ST.conflicts++; continue; }
                total += solve(c, depth + 1);
            }
        }
    }
    if (useCache && CACHE.size() < cacheCap) CACHE.emplace(stateKey(s), total);
    return total;
}

static u128 solve(State &s, int depth) {
    ST.nodes++;
    if ((unsigned long long)depth > ST.maxDepth) ST.maxDepth = depth;
    if (nodeLimit >= 0 && (double)ST.nodes > nodeLimit) { fprintf(stderr, "NODE_LIMIT_REACHED\n"); exit(3); }
    if (!propagate(s)) return 0;
    // check any residual
    bool anyRem = false;
    for (int p = 0; p < NP; ++p) if (s.rem[p] > 0) { anyRem = true; break; }
    if (!anyRem) {
        ST.leaves++;
        // sanity: no available var should remain
        for (int w = 0; w < NW; ++w) if (s.avail[w]) { fprintf(stderr, "BUG avail nonzero at leaf\n"); abort(); }
        if (emit && leafSels.size() < emitMax) {
            leafSels.push_back({});
            for (int w = 0; w < NW; ++w) leafSels.back()[w] = s.sel[w];
        }
        return 1;
    }
    // component decomposition over residual points + available vars
    for (int p = 0; p < NP; ++p) dsuPar[p] = p;
    for (int v = 0; v < NV; ++v) {
        if (!getBit(s.avail, v)) continue;
        int p0 = varPts[v][0];
        for (int k = 1; k < 8; ++k) {
            int q = varPts[v][k];
            dunion(p0, q);
        }
    }
    int roots[NP]; int nroots = 0;
    // map root point -> component index
    int compId[NP]; for (int p = 0; p < NP; ++p) compId[p] = -1;
    int compPts[NP][NW * 64]; // not used
    vector<vector<int>> compPointList;
    for (int p = 0; p < NP; ++p) {
        if (s.rem[p] == 0) continue;
        int rt = dfind(p);
        if (compId[rt] < 0) { compId[rt] = (int)compPointList.size(); compPointList.push_back({}); }
        compPointList[compId[rt]].push_back(p);
    }
    if (compPointList.size() > 1) {
        ST.comps++;
        u128 prod = 1;
        for (auto &pts : compPointList) {
            int rt = dfind(pts[0]);
            State sub;
            memset(&sub, 0, sizeof(sub));
            for (int p : pts) sub.rem[p] = s.rem[p];
            for (int w = 0; w < NW; ++w) sub.avail[w] = s.avail[w];
            // restrict avail to variables whose first point belongs to this component
            // build point->component mask: zero out vars connected to other roots
            for (int w = 0; w < NW; ++w) {
                u64 m = sub.avail[w];
                u64 keep = 0;
                while (m) { int b = __builtin_ctzll(m); m &= m - 1; int v = (w << 6) + b; if (dfind(varPts[v][0]) == rt) keep |= 1ULL << b; }
                sub.avail[w] = keep;
            }
            u128 c = solve(sub, depth + 1);
            if (c == 0) return 0;
            prod *= c;
        }
        return prod;
    }
    return solveSingle(s, depth);
}

int main(int argc, char **argv) {
    string inst = "instance.txt";
    string emitPath;
    double timeLimit = -1;
    for (int i = 1; i < argc; ++i) {
        string a = argv[i];
        if (a == "--instance" && i + 1 < argc) inst = argv[++i];
        else if (a == "--node-limit" && i + 1 < argc) nodeLimit = stod(argv[++i]);
        else if (a == "--time-limit" && i + 1 < argc) timeLimit = stod(argv[++i]);
        else if (a == "--emit" && i + 1 < argc) emitPath = argv[++i];
        else if (a == "--emit-max" && i + 1 < argc) emitMax = stoull(argv[++i]);
        else if (a == "--no-cache") useCache = false;
        else if (a == "--cache-cap" && i + 1 < argc) cacheCap = stoull(argv[++i]);
        else if (a == "--cache-seed" && i + 1 < argc) { /* reserved */ }
        else { fprintf(stderr, "unknown arg %s\n", a.c_str()); return 2; }
    }
    if (!emitPath.empty()) emit = true;
    FILE *f = fopen(inst.c_str(), "r");
    if (!f) { perror("instance"); return 1; }
    int nv, np; if (fscanf(f, "%d %d", &nv, &np) != 2 || nv != NV || np != NP) { fprintf(stderr, "bad dims\n"); return 1; }
    for (int p = 0; p < NP; ++p) if (fscanf(f, "%d", &targetDem[p]) != 1) return 1;
    for (int v = 0; v < NV; ++v) for (int k = 0; k < 8; ++k) { if (fscanf(f, "%d", &varPts[v][k]) != 1) return 1; }
    fclose(f);
    memset(incMaskArr, 0, sizeof(incMaskArr));
    for (int v = 0; v < NV; ++v) for (int k = 0; k < 8; ++k) incMaskArr[varPts[v][k]][v >> 6] |= 1ULL << (v & 63);
    // sanity: each point covered only by vars hitting positive demand
    for (int p = 0; p < NP; ++p) {
        int c = 0; for (int w = 0; w < NW; ++w) c += pc(incMaskArr[p][w]);
        if ((targetDem[p] == 0 && c != 0) || (targetDem[p] > 0 && c < targetDem[p])) { fprintf(stderr, "incidence sanity fail point %d dem %d cnt %d\n", p, targetDem[p], c); return 1; }
    }
    State s;
    memset(&s, 0, sizeof(s));
    for (int w = 0; w < NW; ++w) s.avail[w] = ~0ULL;
    // clear bits >= NV in last words
    for (int v = NV; v < NW * 64; ++v) clearBit(s.avail, v);
    for (int p = 0; p < NP; ++p) s.rem[p] = (unsigned char)targetDem[p];

    auto t0 = high_resolution_clock::now();
    if (timeLimit > 0) {
        // watchdog: print stats and exit with code 4
        thread([timeLimit]() {
            this_thread::sleep_for(chrono::duration<double>(timeLimit));
            double el = chrono::duration<double>(high_resolution_clock::now() - ST.t0).count();
            fprintf(stderr, "TIME_LIMIT after %.2fs nodes=%llu leaves=%llu conflicts=%llu force=%llu comps=%llu cacheHits=%llu cacheSize=%zu maxDepth=%llu\n", el, ST.nodes, ST.leaves, ST.conflicts, ST.forced, ST.comps, ST.cacheHits, CACHE.size(), ST.maxDepth);
            fflush(stderr);
            _exit(4);
        }).detach();
    }
    u128 ans = solve(s, 0);
    double el = chrono::duration<double>(high_resolution_clock::now() - ST.t0).count();
    string as = u128str(ans);
    printf("ANSWER %s\n", as.c_str());
    printf("STATS elapsed=%.3f nodes=%llu leaves=%llu conflicts=%llu force=%llu comps=%llu cacheHits=%llu cacheSize=%zu maxDepth=%llu rate=%.1f nodes/s\n", el, ST.nodes, ST.leaves, ST.conflicts, ST.forced, ST.comps, ST.cacheHits, CACHE.size(), ST.maxDepth, ST.nodes / max(el, 1e-9));
    if (ans != 0 && ans == (u128)(unsigned long long)ans) printf("ANSWER_U64 %llu\n", (unsigned long long)ans);
    if (!emitPath.empty()) {
        FILE *of = fopen(emitPath.c_str(), "w");
        for (auto &m : leafSels) {
            // write 6 hex words big-endian? simple hex words separated by space: words 0..5 little significance
            for (int w = NW - 1; w >= 0; --w) fprintf(of, "%016llx", (unsigned long long)m[w]);
            fprintf(of, "\n");
        }
        fclose(of);
        fprintf(stderr, "emitted %zu leaf selections to %s\n", leafSels.size(), emitPath.c_str());
    }
    return 0;
}
