// Kyouen adaptive pairing (depth-1) solver, C++17, standard library only.
// Exact determinant test for forbidden 4-sets; zero-danger test per PAIRING SPEC;
// exhaustive perfect-matching search with the PRUNING FACT (danger evaluated as
// soon as the points of a forbidden set other than y are matched).
#include <bits/stdc++.h>
using namespace std;

static inline uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

struct Pt { int x, y; };

static __int128 det3(const __int128 m[3][3]) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
         - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
         + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
}
// det of rows [x^2+y^2, x, y, 1]; zero iff collinear or cocircular.
static __int128 det4pts(const array<Pt,4> &p) {
    __int128 a[4][4];
    for (int i = 0; i < 4; i++) {
        a[i][0] = (__int128)(p[i].x * p[i].x + p[i].y * p[i].y);
        a[i][1] = p[i].x; a[i][2] = p[i].y; a[i][3] = 1;
    }
    __int128 d = 0;
    for (int c = 0; c < 4; c++) {
        __int128 m[3][3]; int ri = 0;
        for (int r = 1; r < 4; r++) {
            int ci = 0;
            for (int k = 0; k < 4; k++) if (k != c) m[ri][ci++] = a[r][k];
            ri++;
        }
        __int128 cof = det3(m);
        d += (c % 2 == 0) ? a[0][c] * cof : -a[0][c] * cof;
    }
    return d;
}

struct Game {
    int n = 0, N = 0;
    vector<Pt> pts;
    vector<array<int,4>> forb;
    vector<uint64_t> forbMask;             // only if N<=64
    vector<vector<int>> forbByPoint;
    vector<uint64_t> htab;                 // open-addressing set of forbMask
    int hmask = 0;
    Game() {}
    explicit Game(int n_) { build(n_); }
    void build(int n_) {
        n = n_; N = n * n; pts.resize(N);
        for (int y = 0; y < n; y++) for (int x = 0; x < n; x++) pts[x + n * y] = {x, y};
        for (int a = 0; a < N; a++) for (int b = a+1; b < N; b++)
        for (int c = b+1; c < N; c++) for (int d = c+1; d < N; d++) {
            array<Pt,4> q = {pts[a], pts[b], pts[c], pts[d]};
            if (det4pts(q) == 0) forb.push_back({a,b,c,d});
        }
        forbByPoint.assign(N, {});
        for (int i = 0; i < (int)forb.size(); i++)
            for (int k = 0; k < 4; k++) forbByPoint[forb[i][k]].push_back(i);
        if (N <= 64) buildHash();
    }
    void buildHash() {
        forbMask.reserve(forb.size());
        for (auto &T : forb) {
            uint64_t m = 0; for (int k = 0; k < 4; k++) m |= (1ULL << T[k]);
            forbMask.push_back(m);
        }
        int sz = 1; while (sz < (int)forb.size() * 4 + 16) sz <<= 1;
        htab.assign(sz, UINT64_MAX); hmask = sz - 1;
        for (uint64_t m : forbMask) {
            size_t i = (size_t)splitmix64(m) & (size_t)hmask;
            while (htab[i] != UINT64_MAX) i = (i + 1) & (size_t)hmask;
            htab[i] = m;
        }
    }
    inline bool inForbMask(uint64_t m) const {
        size_t i = (size_t)splitmix64(m) & (size_t)hmask;
        while (true) {
            uint64_t v = htab[i];
            if (v == m) return true;
            if (v == UINT64_MAX) return false;
            i = (i + 1) & (size_t)hmask;
        }
    }
    bool safeMask(uint64_t mask) const {
        int pp[64]; int cnt = 0; uint64_t t = mask;
        while (t) { int b = __builtin_ctzll(t); pp[cnt++] = b; t &= t - 1; }
        for (int i = 0; i < cnt; i++) for (int j = i+1; j < cnt; j++)
        for (int k = j+1; k < cnt; k++) for (int l = k+1; l < cnt; l++) {
            uint64_t m = (1ULL<<pp[i]) | (1ULL<<pp[j]) | (1ULL<<pp[k]) | (1ULL<<pp[l]);
            if (inForbMask(m)) return false;
        }
        return true;
    }
};

// Danger evaluation for one (T,y); mate[] must be known for y and for needed others.
static bool evalDanger(const Game &g, uint64_t rootMask, const vector<int> &mate,
                       const array<int,4> &T, int y, uint64_t *outU = nullptr) {
    int x = mate[y];
    if (x < 0) return false;
    bool xInT = false;
    for (int k = 0; k < 4; k++) if (T[k] == x) xInT = true;
    uint64_t U = rootMask;
    if (xInT) {
        for (int k = 0; k < 4; k++) { int a = T[k]; if (a == x || a == y) continue;
            if ((rootMask >> a) & 1ULL) continue; U |= (1ULL<<a) | (1ULL<<mate[a]); }
    } else {
        for (int k = 0; k < 4; k++) { int z = T[k]; if (z == y) continue;
            if ((rootMask >> z) & 1ULL) continue; U |= (1ULL<<z) | (1ULL<<mate[z]); }
    }
    if (outU) *outU = U;
    int pp[64]; int cnt = 0; uint64_t t = U;
    while (t) { int b = __builtin_ctzll(t); pp[cnt++] = b; t &= t - 1; }
    for (int i = 0; i < cnt; i++) for (int j = i+1; j < cnt; j++)
    for (int k = j+1; k < cnt; k++) for (int l = k+1; l < cnt; l++) {
        uint64_t m = (1ULL<<pp[i]) | (1ULL<<pp[j]) | (1ULL<<pp[k]) | (1ULL<<pp[l]);
        if (g.inForbMask(m)) return false;
    }
    uint64_t xb = 1ULL << x;
    for (int i = 0; i < cnt; i++) for (int j = i+1; j < cnt; j++)
    for (int k = j+1; k < cnt; k++) {
        uint64_t m = (1ULL<<pp[i]) | (1ULL<<pp[j]) | (1ULL<<pp[k]) | xb;
        if (g.inForbMask(m)) return false;
    }
    return true;
}

static bool zeroDangerFull(const Game &g, uint64_t rootMask, const vector<int> &mate,
                           array<int,4> *witT = nullptr, int *witY = nullptr) {
    for (auto &T : g.forb) {
        for (int k = 0; k < 4; k++) { int y = T[k]; if ((rootMask >> y) & 1ULL) continue;
            if (evalDanger(g, rootMask, mate, T, y)) {
                if (witT) *witT = T; if (witY) *witY = y; return false;
            }
        }
    }
    return true;
}

// LITERAL criterion (independent formulation) for self-tests on small instances.
static bool literalOK(const Game &g, uint64_t rootMask, const vector<int> &mate) {
    vector<pair<int,int>> pairs;
    for (int p = 0; p < g.N; p++) if (!((rootMask >> p) & 1ULL) && p < mate[p]) pairs.push_back({p, mate[p]});
    int P = (int)pairs.size();
    if (P > 20) return true; // not used there
    uint32_t total = 1u << P;
    vector<int> freePts;
    for (int p = 0; p < g.N; p++) if (!((rootMask >> p) & 1ULL)) freePts.push_back(p);
    for (uint32_t s = 0; s < total; s++) {
        uint64_t S = rootMask;
        for (int i = 0; i < P; i++) if (s >> i & 1u) S |= (1ULL<<pairs[i].first) | (1ULL<<pairs[i].second);
        if (!g.safeMask(S)) continue;
        for (int x : freePts) {
            if ((S >> x) & 1ULL) continue;
            if (!g.safeMask(S | (1ULL<<x))) continue;
            if (!g.safeMask(S | (1ULL<<x) | (1ULL<<mate[x]))) return false;
        }
    }
    return true;
}

enum class Status { FOUND, UNSAT, UNKNOWN };
struct SearchResult {
    Status st = Status::UNKNOWN;
    vector<int> mate;
    long long nodes = 0;
    string reason;
};

struct Matcher {
    const Game &g; uint64_t rootMask;
    int N, F;
    vector<char> isRoot;
    vector<int> freePts;
    vector<int> mate;
    vector<int> forbFreeCnt;
    vector<int> matchedCnt;
    vector<int> scoreVar;      // dynamic variable-order score (heuristic only)
    vector<int> pairAff;       // dynamic partner-affinity (heuristic only)
    vector<int> rootAff;       // static partner-affinity (heuristic only)
    vector<int> staticDeg;
    vector<int> seenA, seenC;
    int tokA = 1, tokC = 1;
    vector<int> coScratch, candScratch;
    vector<int> solution;
    long long nodes = 0;
    long long nodeLimit = 0;
    atomic<bool> *cancelPtr = nullptr;
    bool useDeadline = false;
    chrono::steady_clock::time_point deadline;
    bool aborted = false;
    int partnerMode = 1;
    mt19937 rng;
    int freeSize = 0;

    Matcher(const Game &g_, uint64_t root_, int partnerMode_, uint32_t seed,
            atomic<bool> *cancel_, long long nodeLimit_, bool useDeadline_,
            chrono::steady_clock::time_point deadline_)
        : g(g_), rootMask(root_), N(g_.N), F((int)g_.forb.size()), cancelPtr(cancel_),
          nodeLimit(nodeLimit_), useDeadline(useDeadline_), deadline(deadline_),
          partnerMode(partnerMode_), rng(seed) {
        isRoot.assign(N, 0); mate.assign(N, -2);
        for (int p = 0; p < N; p++) if ((rootMask >> p) & 1ULL) { isRoot[p] = 1; mate[p] = -1; }
        for (int p = 0; p < N; p++) if (!isRoot[p]) freePts.push_back(p);
        freeSize = (int)freePts.size();
        forbFreeCnt.assign(F, 0);
        for (int i = 0; i < F; i++) { int c = 0; for (int k = 0; k < 4; k++) if (!isRoot[g.forb[i][k]]) c++; forbFreeCnt[i] = c; }
        matchedCnt.assign(F, 0);
        seenA.assign(F, 0); seenC.assign(F, 0);
        scoreVar.assign(N, 0); pairAff.assign(N, 0); rootAff.assign(N, 0); staticDeg.assign(N, 0);
        coScratch.assign(N, 0); candScratch.assign(N, 0);
        for (int p = 0; p < N; p++) staticDeg[p] = (int)g.forbByPoint[p].size();
        for (int p : freePts) {
            int s = 0, ra = 0;
            for (int fi : g.forbByPoint[p]) {
                int fc = forbFreeCnt[fi]; if (!fc) continue;
                s += contribScore(fc, 0);
                int rootsInT = 4 - fc; if (rootsInT > 0) ra += rootsInT * 60 / fc;
            }
            scoreVar[p] = s; rootAff[p] = ra;
        }
    }
    static int contribScore(int fc, int mc) {
        int u = fc - mc - 1;
        if (u <= 0) return 10000 / fc;
        if (u == 1) return 1000 / fc;
        if (u == 2) return 100 / fc;
        return 10 / fc;
    }
    void buildAffected(int y, int x, vector<int> &out) {
        out.clear();
        if (++tokA == INT_MAX) { fill(seenA.begin(), seenA.end(), 0); tokA = 1; }
        for (int fi : g.forbByPoint[y]) if (seenA[fi] != tokA) { seenA[fi] = tokA; out.push_back(fi); }
        for (int fi : g.forbByPoint[x]) if (seenA[fi] != tokA) { seenA[fi] = tokA; out.push_back(fi); }
    }
    void assignPair(int y, int x) {
        mate[y] = x; mate[x] = y;
        vector<int> aff; buildAffected(y, x, aff);
        for (int fi : aff) {
            int fc = forbFreeCnt[fi]; if (!fc) continue;
            const auto &T = g.forb[fi];
            int delta = 0; for (int k = 0; k < 4; k++) if (T[k] == y || T[k] == x) delta++;
            int mcB = matchedCnt[fi]; int wAff = 100 / fc;
            for (int k = 0; k < 4; k++) { int p = T[k];
                if (isRoot[p] || mate[p] != -2) continue;
                scoreVar[p] -= contribScore(fc, mcB);
                scoreVar[p] += contribScore(fc, mcB + delta);
                pairAff[p] += delta * wAff;
            }
            matchedCnt[fi] = mcB + delta;
        }
    }
    void unassignPair(int y, int x) {
        vector<int> aff; buildAffected(y, x, aff);
        for (int fi : aff) {
            int fc = forbFreeCnt[fi]; if (!fc) continue;
            const auto &T = g.forb[fi];
            int delta = 0; for (int k = 0; k < 4; k++) if (T[k] == y || T[k] == x) delta++;
            int mcB = matchedCnt[fi]; int wAff = 100 / fc;
            for (int k = 0; k < 4; k++) { int p = T[k];
                if (isRoot[p] || mate[p] != -2) continue;
                pairAff[p] -= delta * wAff;
                scoreVar[p] -= contribScore(fc, mcB);
                scoreVar[p] += contribScore(fc, mcB - delta);
            }
            matchedCnt[fi] = mcB - delta;
        }
        mate[y] = -2; mate[x] = -2;
    }
    bool hasConflict(int y, int x) {
        if (++tokC == INT_MAX) { fill(seenC.begin(), seenC.end(), 0); tokC = 1; }
        for (int rep = 0; rep < 2; rep++) {
            int src = rep ? x : y;
            for (int fi : g.forbByPoint[src]) {
                if (seenC[fi] == tokC) continue; seenC[fi] = tokC;
                if (matchedCnt[fi] != forbFreeCnt[fi]) continue;
                const auto &T = g.forb[fi];
                for (int k = 0; k < 4; k++) { int yp = T[k]; if (isRoot[yp]) continue;
                    if (evalDanger(g, rootMask, mate, T, yp)) return true; }
            }
        }
        return false;
    }
    int selectNext() {
        int best = -1, bs = -1, bd = -1;
        for (int p : freePts) if (mate[p] == -2) {
            int s = scoreVar[p], d = staticDeg[p];
            if (s > bs || (s == bs && d > bd)) { bs = s; bd = d; best = p; }
        }
        return best;
    }
    vector<int> orderedCandidates(int y) {
        fill(coScratch.begin(), coScratch.end(), 0);
        for (int fi : g.forbByPoint[y]) {
            int fc = forbFreeCnt[fi]; if (!fc) continue;
            int w = 1000 / fc + (matchedCnt[fi] > 0 ? 500 / fc : 0);
            const auto &T = g.forb[fi];
            for (int k = 0; k < 4; k++) { int p = T[k];
                if (p != y && !isRoot[p] && mate[p] == -2) coScratch[p] += w; }
        }
        vector<int> cand;
        for (int p : freePts) if (p != y && mate[p] == -2) cand.push_back(p);
        for (int p : cand) {
            int s;
            if (partnerMode == 0) s = -p;
            else if (partnerMode == 2) s = (int)(rng() & 0x7fffffff);
            else s = coScratch[p] + pairAff[p] + rootAff[p];
            candScratch[p] = s;
        }
        sort(cand.begin(), cand.end(), [&](int a, int b) {
            if (candScratch[a] != candScratch[b]) return candScratch[a] > candScratch[b];
            return a < b;
        });
        return cand;
    }
    bool dfs(int matchedCount) {
        if (aborted) return false;
        if ((++nodes & 1023LL) == 0) {
            if (cancelPtr && cancelPtr->load(memory_order_relaxed)) { aborted = true; return false; }
            if (nodeLimit && nodes > nodeLimit) { aborted = true; return false; }
            if (useDeadline && chrono::steady_clock::now() > deadline) { aborted = true; return false; }
        }
        if (matchedCount == freeSize) {
            if (zeroDangerFull(g, rootMask, mate)) { solution = mate; return true; }
            return false; // incremental check should have caught this; leaf filter protects soundness
        }
        int y = selectNext();
        if (y < 0) return false;
        vector<int> cand = orderedCandidates(y);
        for (int x : cand) {
            if (mate[x] != -2) continue;
            assignPair(y, x);
            if (!hasConflict(y, x)) { if (dfs(matchedCount + 2)) return true; }
            unassignPair(y, x);
            if (aborted) return false;
        }
        return false;
    }
    SearchResult run() {
        SearchResult R;
        if (freeSize % 2 == 1) { R.st = Status::UNSAT; R.reason = "parity: |free| odd, no perfect matching"; R.nodes = 0; return R; }
        if (!g.safeMask(rootMask)) { R.st = Status::UNSAT; R.reason = "root unsafe (precondition violated)"; return R; }
        bool found = dfs(0);
        R.nodes = nodes;
        if (aborted) { R.st = Status::UNKNOWN; R.reason = "aborted (cancel/limit/deadline)"; return R; }
        if (found) {
            R.st = Status::FOUND; R.mate = solution;
            if (!zeroDangerFull(g, rootMask, solution)) { R.st = Status::UNKNOWN; R.reason = "internal verify failed"; }
            return R;
        }
        R.st = Status::UNSAT; R.reason = "exhaustive search completed"; return R;
    }
};

static SearchResult runMatcher(const Game &g, uint64_t rootMask, int partnerMode, uint32_t seed,
                               atomic<bool> *cancelPtr, long long nodeLimit, double secondsLimit) {
    bool useDl = secondsLimit > 0;
    auto dl = chrono::steady_clock::now() + chrono::duration_cast<chrono::steady_clock::duration>(chrono::duration<double>(secondsLimit));
    Matcher m(g, rootMask, partnerMode, seed, cancelPtr, nodeLimit, useDl, dl);
    return m.run();
}

// ---------------- self-test ----------------
static long long countForbiddensOnly(int n) {
    vector<Pt> pts(n*n);
    for (int y = 0; y < n; y++) for (int x = 0; x < n; x++) pts[x + n*y] = {x, y};
    long long cnt = 0; int N = n*n;
    for (int a = 0; a < N; a++) for (int b = a+1; b < N; b++)
    for (int c = b+1; c < N; c++) for (int d = c+1; d < N; d++) {
        array<Pt,4> q = {pts[a], pts[b], pts[c], pts[d]};
        if (det4pts(q) == 0) cnt++;
    }
    return cnt;
}
struct SafeCounter {
    const Game &g; vector<int> chosen; long long count = 0;
    explicit SafeCounter(const Game &g_) : g(g_) {}
    bool canAdd(int p) {
        int k = (int)chosen.size(); uint64_t pb = 1ULL << p;
        for (int i = 0; i < k; i++) for (int j = i+1; j < k; j++) for (int l = j+1; l < k; l++) {
            uint64_t m = (1ULL<<chosen[i]) | (1ULL<<chosen[j]) | (1ULL<<chosen[l]) | pb;
            if (g.inForbMask(m)) return false;
        }
        return true;
    }
    void dfs(int start) {
        count++;
        for (int p = start; p < g.N; p++) if (canAdd(p)) { chosen.push_back(p); dfs(p+1); chosen.pop_back(); }
    }
};
static int doSelftest() {
    bool ok = true;
    map<int,long long> expF = {{3,14},{4,194},{5,826},{6,2491},{7,6364},{8,14564},{9,29152},{10,54441},{11,95670}};
    cout << "== F_n (forbidden 4-sets) ==\n";
    for (auto &kv : expF) {
        auto t0 = chrono::steady_clock::now();
        long long c = countForbiddensOnly(kv.first);
        double s = chrono::duration<double>(chrono::steady_clock::now()-t0).count();
        bool good = (c == kv.second); ok &= good;
        cout << "F_" << kv.first << " = " << c << " expected " << kv.second << (good?" OK":" FAIL") << " (" << fixed << setprecision(2) << s << "s)\n";
    }
    map<int,long long> expSafe = {{2,15},{3,298},{4,5811},{5,151394},{6,5081289}};
    cout << "== safe position counts (n=2..6; n=7,8 totals not enumerated here) ==\n";
    for (auto &kv : expSafe) {
        auto t0 = chrono::steady_clock::now();
        Game g(kv.first); SafeCounter sc(g); sc.dfs(0);
        double s = chrono::duration<double>(chrono::steady_clock::now()-t0).count();
        bool good = (sc.count == kv.second); ok &= good;
        cout << "safe_" << kv.first << " = " << sc.count << " expected " << kv.second << (good?" OK":" FAIL") << " (" << fixed << setprecision(2) << s << "s)\n";
    }
    cout << "== lemma vs literal criterion (random perfect matchings, seeded) ==\n";
    struct Inst { int n; vector<int> root; int samples; };
    vector<Inst> insts = {{4,{},160},{4,{0,5},160},{5,{12,0,24},60},{5,{7,3,20},60}};
    mt19937 rng(12345);
    for (auto &in : insts) {
        Game g(in.n); uint64_t rm = 0; for (int p : in.root) rm |= 1ULL<<p;
        vector<int> freePts; for (int p = 0; p < g.N; p++) if (!((rm>>p)&1ULL)) freePts.push_back(p);
        int mism = 0, nTrue = 0;
        for (int t = 0; t < in.samples; t++) {
            vector<int> fp = freePts; shuffle(fp.begin(), fp.end(), rng);
            vector<int> mate(g.N, -1); for (int p : in.root) mate[p] = -1;
            for (size_t i = 0; i + 1 < fp.size(); i += 2) { mate[fp[i]] = fp[i+1]; mate[fp[i+1]] = fp[i]; }
            bool lem = zeroDangerFull(g, rm, mate);
            bool lit = literalOK(g, rm, mate);
            if (lem) nTrue++;
            if (lem != lit) mism++;
        }
        bool good = (mism == 0); ok &= good;
        cout << "n=" << in.n << " rootSize=" << in.root.size() << " samples=" << in.samples
             << " zeroDangerTrue=" << nTrue << " mismatches=" << mism << (good?" OK":" FAIL") << "\n";
    }
    cout << (ok ? "SELFTEST PASS\n" : "SELFTEST FAIL\n");
    return ok ? 0 : 1;
}

// ---------------- helpers ----------------
static vector<int> parseInts(const string &s) {
    vector<int> v; if (s.empty()) return v;
    stringstream ss(s); string tok;
    while (getline(ss, tok, ',')) { if (!tok.empty()) v.push_back(stoi(tok)); }
    return v;
}
static string ptStr(const Game &g, int p) { return "[" + to_string(g.pts[p].x) + "," + to_string(g.pts[p].y) + "]"; }
static uint64_t maskOf(const vector<int> &v) { uint64_t m = 0; for (int p : v) m |= 1ULL << p; return m; }
static vector<array<int,2>> matePairs(const vector<int> &mate, uint64_t rootMask, int N) {
    vector<array<int,2>> v;
    for (int p = 0; p < N; p++) if (!((rootMask>>p)&1ULL) && mate[p] > p) v.push_back({p, mate[p]});
    return v;
}

// ---------------- find mode ----------------
static int doFind(const map<string,string> &A) {
    auto getS = [&](const char *k, const char *d){ auto it=A.find(k); return it==A.end()?string(d):it->second; };
    int n = stoi(getS("n","4"));
    vector<int> root = parseInts(getS("root",""));
    long long nodeLimit = stoll(getS("nodeLimit","0"));
    double secs = stod(getS("seconds","0"));
    int pm = stoi(getS("partnerMode","1"));
    uint32_t seed = (uint32_t)stoul(getS("seed","1"));
    Game g(n);
    uint64_t rm = maskOf(root);
    auto t0 = chrono::steady_clock::now();
    auto R = runMatcher(g, rm, pm, seed, nullptr, nodeLimit, secs);
    double s = chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    cout << "n=" << n << " root:";
    for (int p : root) cout << " " << ptStr(g,p);
    cout << "\nstatus=" << (R.st==Status::FOUND?"FOUND":R.st==Status::UNSAT?"UNSAT":"UNKNOWN")
         << " reason=" << R.reason << " nodes=" << R.nodes << " seconds=" << fixed << setprecision(3) << s << "\n";
    if (R.st == Status::FOUND) {
        cout << "zeroDangerVerify=" << (zeroDangerFull(g, rm, R.mate) ? "true" : "false") << "\n";
        cout << "mate_pairs:";
        for (auto &pr : matePairs(R.mate, rm, g.N)) cout << " [" << pr[0] << "," << pr[1] << "]";
        cout << "\n";
    }
    return 0;
}

// ---------------- brute mode (independent check on small n) ----------------
struct Brute {
    const Game &g; uint64_t rootMask; vector<int> mate; long long leaves = 0, sols = 0;
    bool stopFirst = false, done = false; vector<int> firstMate;
    Brute(const Game &g_, uint64_t rm) : g(g_), rootMask(rm) { mate.assign(g.N, -1); for (int p=0;p<g.N;p++) if ((rm>>p)&1ULL) mate[p]=-1; else mate[p]=-2; }
    bool dfs() {
        int p = -1; for (int i = 0; i < g.N; i++) if (mate[i] == -2) { p = i; break; }
        if (p < 0) {
            leaves++;
            if (zeroDangerFull(g, rootMask, mate)) { sols++; if (sols == 1) firstMate = mate; if (stopFirst) { done = true; return true; } }
            return false;
        }
        for (int q = p+1; q < g.N; q++) if (mate[q] == -2) {
            mate[p] = q; mate[q] = p;
            if (dfs()) return true;
            mate[p] = -2; mate[q] = -2;
        }
        return false;
    }
};
static int doBrute(const map<string,string> &A) {
    auto getS = [&](const char *k, const char *d){ auto it=A.find(k); return it==A.end()?string(d):it->second; };
    int n = stoi(getS("n","4"));
    vector<int> root = parseInts(getS("root",""));
    Game g(n); uint64_t rm = maskOf(root);
    Brute b(g, rm); b.stopFirst = getS("stopFirst","0") == "1";
    auto t0 = chrono::steady_clock::now();
    b.dfs();
    double s = chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    cout << "brute n=" << n << " solutions=" << b.sols << " leaves=" << b.leaves << " seconds=" << fixed << setprecision(3) << s << "\n";
    if (b.sols && !b.firstMate.empty()) {
        cout << "first_mate_pairs:";
        for (auto &pr : matePairs(b.firstMate, rm, g.N)) cout << " [" << pr[0] << "," << pr[1] << "]";
        cout << "\n";
    }
    return 0;
}

// ---------------- solve mode (one chunk) ----------------
struct Group {
    int x = -1;
    atomic<bool> cancel{false};
    bool found = false;
    int foundR = -1;
    vector<int> foundMate;
    atomic<int> rStarted{0};
    atomic<long long> nodesSum{0};
    mutex mu;
    double secondsSum = 0;
    int rTotal = 0;
};
struct Sub { int gi; int r; int rank; vector<int> root; };

static int doSolve(const map<string,string> &A) {
    auto getS = [&](const char *k, const char *d){ auto it=A.find(k); return it==A.end()?string(d):it->second; };
    int n = stoi(getS("n","4"));
    vector<int> S0 = parseInts(getS("S0",""));
    string xsSpec = getS("xs","ALL");
    int threads = stoi(getS("threads","16"));
    int pm = stoi(getS("partnerMode","1"));
    long long nodeLimit = stoll(getS("nodeLimit","0"));
    string outPath = getS("out","frag.json");
    Game g(n);
    vector<int> xs;
    if (xsSpec == "ALL") { for (int p = 0; p < g.N; p++) if (find(S0.begin(),S0.end(),p)==S0.end()) xs.push_back(p); }
    else if (xsSpec == "reps6") { vector<pair<int,int>> c = {{0,0},{1,0},{2,0},{3,0},{1,1},{2,1},{3,1},{2,2},{3,2},{3,3}};
        for (auto &pr : c) xs.push_back(pr.first + n*pr.second); }
    else if (xsSpec == "reps7") { vector<pair<int,int>> c = {{0,0},{1,0},{2,0},{3,0},{1,1},{2,1},{3,3}};
        for (auto &pr : c) xs.push_back(pr.first + n*pr.second); }
    else xs = parseInts(xsSpec);
    // preferred r order per x: board symmetries of x first, then ascending
    auto rot180 = [&](int p){ Pt q=g.pts[p]; return (n-1-q.x) + n*(n-1-q.y); };
    auto reflV = [&](int p){ Pt q=g.pts[p]; return (n-1-q.x) + n*q.y; };
    auto reflH = [&](int p){ Pt q=g.pts[p]; return q.x + n*(n-1-q.y); };
    auto reflD = [&](int p){ Pt q=g.pts[p]; return q.y + n*q.x; };
    auto reflD2 = [&](int p){ Pt q=g.pts[p]; return (n-1-q.y) + n*(n-1-q.x); };
    vector<unique_ptr<Group>> groups;
    vector<Sub> subs;
    for (int x : xs) {
        auto gr = make_unique<Group>(); gr->x = x;
        vector<int> candR;
        for (int p = 0; p < g.N; p++) if (p != x && find(S0.begin(),S0.end(),p)==S0.end()) candR.push_back(p);
        gr->rTotal = (int)candR.size();
        vector<int> order;
        for (int pref : {rot180(x), reflV(x), reflH(x), reflD(x), reflD2(x)})
            if (find(candR.begin(),candR.end(),pref)!=candR.end() && find(order.begin(),order.end(),pref)==order.end()) order.push_back(pref);
        for (int p : candR) if (find(order.begin(),order.end(),p)==order.end()) order.push_back(p);
        for (int i = 0; i < (int)order.size(); i++) {
            Sub s; s.gi = (int)groups.size(); s.r = order[i]; s.rank = i;
            s.root = S0; s.root.push_back(x); s.root.push_back(order[i]);
            subs.push_back(s);
        }
        groups.push_back(std::move(gr));
    }
    sort(subs.begin(), subs.end(), [](const Sub &a, const Sub &b){ if (a.rank!=b.rank) return a.rank<b.rank; return a.gi<b.gi; });
    cerr << "solve n=" << n << " |S0|=" << S0.size() << " groups=" << groups.size() << " subproblems=" << subs.size() << " threads=" << threads << "\n";
    atomic<size_t> nextIdx{0};
    atomic<long long> doneSubs{0};
    auto tAll0 = chrono::steady_clock::now();
    vector<thread> pool;
    for (int t = 0; t < threads; t++) {
        pool.emplace_back([&]() {
            while (true) {
                size_t idx = nextIdx.fetch_add(1);
                if (idx >= subs.size()) break;
                const Sub &s = subs[idx];
                Group &gr = *groups[s.gi];
                if (gr.cancel.load()) continue;
                gr.rStarted.fetch_add(1);
                uint32_t seed = 1000003u * (uint32_t)(s.gi + 1) + 9176u * (uint32_t)(s.r + 1) + 1u;
                auto t0 = chrono::steady_clock::now();
                auto R = runMatcher(g, maskOf(s.root), pm, seed, &gr.cancel, nodeLimit, 0);
                double el = chrono::duration<double>(chrono::steady_clock::now()-t0).count();
                {
                    lock_guard<mutex> lk(gr.mu);
                    gr.secondsSum += el;
                    gr.nodesSum.fetch_add(R.nodes);
                    if (R.st == Status::FOUND && !gr.found) {
                        gr.found = true; gr.foundR = s.r; gr.foundMate = R.mate;
                        gr.cancel.store(true);
                    }
                }
                long long d = doneSubs.fetch_add(1) + 1;
                if (d % 20 == 0) {
                    double tot = chrono::duration<double>(chrono::steady_clock::now()-tAll0).count();
                    cerr << "  subproblems done(started-processed)=" << d << "/" << subs.size() << " elapsed=" << fixed << setprecision(1) << tot << "s\n";
                }
            }
        });
    }
    for (auto &th : pool) th.join();
    double totSec = chrono::duration<double>(chrono::steady_clock::now()-tAll0).count();
    ofstream out(outPath);
    out << "{\n\"kind\":\"solve\",\"n\":" << n << ",\"S0\":[";
    for (size_t i = 0; i < S0.size(); i++) out << (i?",":"") << ptStr(g,S0[i]);
    out << "],\"threads\":" << threads << ",\"partnerMode\":" << pm
        << ",\"seconds_total\":" << fixed << setprecision(3) << totSec << ",\"per_x\":[\n";
    for (size_t gi = 0; gi < groups.size(); gi++) {
        Group &gr = *groups[gi];
        // determine completeness: found, or all r attempted and (no nodeLimit aborts expected in final runs)
        bool exists = gr.found;
        // if not found but some subproblems were cancelled-skipped, that only happens after a find; so unfound => all ran.
        // Guard: if nodeLimit>0 and not found, status may be unknown for some r; mark by rStarted<rTotal check is insufficient -> use nodeLimit flag.
        string status = exists ? "found" : (nodeLimit>0 ? "unknown_maybe" : "unsat");
        out << "{\"x\":" << ptStr(g,gr.x)
            << ",\"exists\":" << (status=="found"?"true":status=="unsat"?"false":"null")
            << ",\"status\":\"" << status << "\""
            << ",\"r\":" << (exists?ptStr(g,gr.foundR):string("null"))
            << ",\"r_tried\":" << gr.rStarted.load()
            << ",\"r_total\":" << gr.rTotal
            << ",\"nodes\":" << gr.nodesSum.load()
            << ",\"seconds\":" << fixed << setprecision(3) << gr.secondsSum << ",\"mate_pairs\":";
        if (exists) {
            uint64_t rm = maskOf(S0); rm |= 1ULL<<gr.x; rm |= 1ULL<<gr.foundR;
            out << "[";
            auto prs = matePairs(gr.foundMate, rm, g.N);
            for (size_t i = 0; i < prs.size(); i++) out << (i?",":"") << "[" << prs[i][0] << "," << prs[i][1] << "]";
            out << "]";
            // verify before writing
            if (!zeroDangerFull(g, rm, gr.foundMate)) cerr << "WARNING internal verify failed for x=" << gr.x << "\n";
        } else out << "null";
        out << "}" << (gi+1<groups.size()?",":"") << "\n";
    }
    out << "]\n}\n";
    cerr << "wrote " << outPath << " totalSeconds=" << totSec << "\n";
    for (auto &gr : groups) cerr << "  x=" << ptStr(g,gr->x) << " found=" << gr->found << " r_tried=" << gr->rStarted.load() << "/" << gr->rTotal << " nodes=" << gr->nodesSum.load() << "\n";
    return 0;
}

int main(int argc, char **argv) {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if (argc < 2) { cerr << "usage: adaptive_pairing <selftest|find|solve> [--k=v ...]\n"; return 2; }
    string mode = argv[1];
    map<string,string> A;
    for (int i = 2; i < argc; i++) {
        string s = argv[i];
        if (s.rfind("--",0)==0) { s = s.substr(2); auto eq = s.find('='); if (eq==string::npos) A[s]="1"; else A[s.substr(0,eq)] = s.substr(eq+1); }
        else A[s] = "1";
    }
    if (mode == "selftest") return doSelftest();
    if (mode == "find") return doFind(A);
    if (mode == "brute") return doBrute(A);
    if (mode == "solve") return doSolve(A);
    cerr << "unknown mode\n"; return 2;
}
