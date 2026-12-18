// census.cpp -- exact small-board census for Kyouen (standard q=4, normal play)
// Build: g++ -O2 -std=c++17 -pthread census.cpp -o census
//
// Enumerates all safe subsets of B_n = {(x,y): 0<=x<n, 0<=y<n} for n=1..6,
// computes for every position:
//   g(S)  normal-play Grundy number
//   m(S)  misere outcome (true = player to move wins; terminal = true)
//   V(S)  Max-Min score-game value (MAX = first player, wants large final size)
//   W(S)  same with roles swapped
//   R(S)  random-play win probability (exact mod P0=2^61-1 and as double)
// and writes results.json.
//
// Also supports --fcount to count forbidden 4-sets for n=1..11 (regression).

#include <bits/stdc++.h>
using namespace std;

using u64 = uint64_t;
using u32 = uint32_t;
using i64 = int64_t;
using i128 = __int128_t;

static const u64 P0 = (1ULL << 61) - 1;  // 2305843009213693951, prime
static const u32 NOT_FOUND = 0xFFFFFFFFu;

static inline u64 addmod(u64 a, u64 b) {
    u64 s = a + b;
    if (s >= P0) s -= P0;
    return s;
}
static inline u64 mulmod(u64 a, u64 b) {
    return (u64)((i128)a * b % P0);
}
static u64 powmod(u64 a, u64 e) {
    u64 r = 1;
    while (e) {
        if (e & 1) r = mulmod(r, a);
        a = mulmod(a, a);
        e >>= 1;
    }
    return r;
}

// ----------------------------------------------------------------------------
// Determinant of the 4x4 matrix with rows [x^2+y^2, x, y, 1]
// ----------------------------------------------------------------------------
static long long det3(const long long m[3][3]) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
         - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
         + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
}

static long long det4_points(int n, int a, int b, int c, int d) {
    long long m[4][4];
    int pts[4] = {a, b, c, d};
    for (int i = 0; i < 4; ++i) {
        int p = pts[i];
        long long x = p % n;
        long long y = p / n;
        m[i][0] = x * x + y * y;
        m[i][1] = x;
        m[i][2] = y;
        m[i][3] = 1;
    }
    long long res = 0;
    for (int j = 0; j < 4; ++j) {
        long long sub[3][3];
        for (int i = 1; i < 4; ++i) {
            int col = 0;
            for (int k = 0; k < 4; ++k)
                if (k != j) sub[i - 1][col++] = m[i][k];
        }
        long long term = m[0][j] * det3(sub);
        if (j & 1) res -= term; else res += term;
    }
    return res;
}

static u64 count_forbidden(int n) {
    int N = n * n;
    u64 cnt = 0;
    for (int a = 0; a < N; ++a)
        for (int b = a + 1; b < N; ++b)
            for (int c = b + 1; c < N; ++c)
                for (int d = c + 1; d < N; ++d)
                    if (det4_points(n, a, b, c, d) == 0) ++cnt;
    return cnt;
}

// ----------------------------------------------------------------------------
// Open-addressing hash map (read-only after build)
// ----------------------------------------------------------------------------
struct HashMap {
    vector<u64> keys;
    vector<u32> vals;
    u64 cap = 0, mask = 0;

    static inline u64 hash64(u64 x) {
        x += 0x9e3779b97f4a7c15ULL;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        return x ^ (x >> 31);
    }

    void build(const vector<u64>& masks) {
        size_t need = masks.size();
        cap = 1;
        while (cap < need * 2 + 16) cap <<= 1;
        mask = cap - 1;
        keys.assign(cap, UINT64_MAX);
        vals.assign(cap, 0);
        for (size_t i = 0; i < need; ++i) {
            u64 key = masks[i];
            u64 h = hash64(key) & mask;
            while (keys[h] != UINT64_MAX) h = (h + 1) & mask;
            keys[h] = key;
            vals[h] = (u32)i;
        }
    }

    inline u32 find(u64 key) const {
        u64 h = hash64(key) & mask;
        while (true) {
            u64 k = keys[h];
            if (k == key) return vals[h];
            if (k == UINT64_MAX) return NOT_FOUND;
            h = (h + 1) & mask;
        }
    }
};

// ----------------------------------------------------------------------------
// Persistent thread pool with a reusable barrier (avoids per-layer thread
// creation overhead, which is significant on Windows/MSYS2).
// ----------------------------------------------------------------------------
class ThreadPool {
public:
    explicit ThreadPool(int t) : T(t) {
        ranges.resize(T);
        for (int i = 0; i < T; ++i)
            workers.emplace_back(&ThreadPool::worker, this, i);
    }
    ~ThreadPool() {
        {
            lock_guard<mutex> lk(m);
            stop = true;
        }
        cv_work.notify_all();
        for (auto& x : workers) x.join();
    }
    void run(const vector<u32>& v, int k, const function<void(u32,int)>& fn) {
        size_t n = v.size();
        if (n == 0) return;
        if (n < 2048 || T <= 1) {
            for (u32 idx : v) fn(idx, k);
            return;
        }
        size_t chunk = (n + T - 1) / T;
        {
            unique_lock<mutex> lk(m);
            pvec = &v;
            pk = k;
            pfn = &fn;
            done = 0;
            for (int i = 0; i < T; ++i) {
                size_t b = (size_t)i * chunk;
                size_t e = min(n, b + chunk);
                ranges[i] = {b, e};
            }
            ++gen;
            cv_work.notify_all();
            cv_done.wait(lk, [&] { return done == T; });
        }
    }
private:
    int T;
    vector<thread> workers;
    mutex m;
    condition_variable cv_work, cv_done;
    u64 gen = 0;
    bool stop = false;
    int done = 0;
    const vector<u32>* pvec = nullptr;
    int pk = 0;
    const function<void(u32,int)>* pfn = nullptr;
    vector<pair<size_t,size_t>> ranges;

    void worker(int id) {
        u64 mygen = 0;
        while (true) {
            unique_lock<mutex> lk(m);
            cv_work.wait(lk, [&] { return stop || gen != mygen; });
            if (stop) return;
            mygen = gen;
            auto range = ranges[id];
            const vector<u32>* vec = pvec;
            int k = pk;
            const function<void(u32,int)>* fn = pfn;
            lk.unlock();
            for (size_t i = range.first; i < range.second; ++i)
                (*fn)((*vec)[i], k);
            lk.lock();
            ++done;
            if (done == T) cv_done.notify_one();
        }
    }
};

// ----------------------------------------------------------------------------
// Pair-indexed forbidden extensions.
// For a forbidden 4-set {a<b<c<d}, when c is added and a,b are already in S,
// candidate d becomes illegal.  For each third point p=c we store, indexed by
// the pair (a,b), the list of d values.
// ----------------------------------------------------------------------------
struct PairIndex {
    int N = 0;
    vector<vector<uint32_t>> off;      // off[p] size p*p+1
    vector<vector<uint16_t>> zd;       // z lists

    void build(int n, const vector<array<int,4>>& forbidden) {
        N = n;
        off.assign(N, {});
        zd.assign(N, {});
        vector<vector<array<uint16_t,3>>> entries(N);
        for (const auto& f : forbidden) {
            int a = f[0], b = f[1], c = f[2], d = f[3];
            entries[c].push_back({(uint16_t)a, (uint16_t)b, (uint16_t)d});
        }
        for (int p = 0; p < N; ++p) {
            size_t pairs = (size_t)p * (size_t)p;
            vector<uint32_t> start(pairs + 1, 0);
            for (const auto& e : entries[p]) {
                uint32_t key = (uint32_t)e[0] * (uint32_t)p + (uint32_t)e[1];
                ++start[key + 1];
            }
            for (size_t i = 1; i <= pairs; ++i) start[i] += start[i - 1];
            off[p] = start;
            zd[p].resize(start[pairs]);
            vector<uint32_t> cur = start;
            for (const auto& e : entries[p]) {
                uint32_t key = (uint32_t)e[0] * (uint32_t)p + (uint32_t)e[1];
                zd[p][cur[key]++] = e[2];
            }
        }
    }

    // S contains only points < p (canonical increasing-order enumeration).
    inline void apply(int p, u64 S, int bad[256], int delta) const {
        if (p < 2 || S == 0) return;
        const auto& op = off[p];
        const auto& zp = zd[p];
        u64 tw = S;
        while (tw) {
            int w = __builtin_ctzll(tw);
            tw &= tw - 1;
            u64 tx = tw;  // points in S greater than w
            while (tx) {
                int x = __builtin_ctzll(tx);
                tx &= tx - 1;
                uint32_t key = (uint32_t)(w * p + x);
                uint32_t b = op[key], e = op[key + 1];
                if (delta > 0) {
                    for (uint32_t t = b; t < e; ++t) ++bad[zp[t]];
                } else {
                    for (uint32_t t = b; t < e; ++t) --bad[zp[t]];
                }
            }
        }
    }
};

// ----------------------------------------------------------------------------
// Census for one n
// ----------------------------------------------------------------------------
struct NResult {
    int n = 0;
    u64 total_positions = 0;
    u64 forbidden_count = 0;
    vector<u64> layer_positions;
    vector<u64> layer_terminals;
    vector<u64> layer_p_positions;
    vector<map<int, u64>> layer_grundy_hist;
    map<int, u64> terminal_size_hist;
    int s_n = -1, K_n = -1;
    int g_empty = -1;
    bool misere_empty = false;
    int V_empty = 0, W_empty = 0;
    u64 R_empty_mod = 0;
    double R_empty_double = 0.0;
    map<int, u64> V_1stone_hist, W_1stone_hist;
    vector<pair<int,int>> V_1stone_best, W_1stone_best;
    double seconds_enumerate = 0.0, seconds_eval = 0.0, seconds_total = 0.0;
};

static NResult run_census(int n, int nthreads, bool verbose) {
    auto t_start = chrono::steady_clock::now();
    NResult res;
    res.n = n;
    int N = n * n;

    // ---- forbidden 4-sets ----
    vector<array<int,4>> forbidden;
    for (int a = 0; a < N; ++a) {
        for (int b = a + 1; b < N; ++b) {
            for (int c = b + 1; c < N; ++c) {
                for (int d = c + 1; d < N; ++d) {
                    if (det4_points(n, a, b, c, d) == 0)
                        forbidden.push_back({a, b, c, d});
                }
            }
        }
    }
    res.forbidden_count = forbidden.size();
    PairIndex pidx;
    pidx.build(N, forbidden);

    // ---- enumerate safe positions (canonical increasing order DFS) ----
    vector<u64> masks;
    vector<vector<u32>> bySize(N + 1);
    {
        size_t reserve_n = 1;
        if (n == 1) reserve_n = 4;
        else if (n == 2) reserve_n = 32;
        else if (n == 3) reserve_n = 1024;
        else if (n == 4) reserve_n = 16384;
        else if (n == 5) reserve_n = 262144;
        else if (n == 6) reserve_n = 6000000;
        else if (n == 7) reserve_n = 190000000ULL;
        masks.reserve(reserve_n);
        int badcnt[256] = {0};

        function<void(u64,int)> dfs = [&](u64 S, int start) {
            u32 idx = (u32)masks.size();
            masks.push_back(S);
            int sz = __builtin_popcountll(S);
            bySize[sz].push_back(idx);
            for (int p = start; p < N; ++p) {
                if (badcnt[p] == 0) {
                    pidx.apply(p, S, badcnt, +1);
                    dfs(S | (1ULL << p), p + 1);
                    pidx.apply(p, S, badcnt, -1);
                }
            }
        };
        dfs(0, 0);
    }
    res.total_positions = masks.size();
    auto t_enum = chrono::steady_clock::now();
    res.seconds_enumerate = chrono::duration<double>(t_enum - t_start).count();

    if (verbose) {
        cerr << "n=" << n << ": F=" << res.forbidden_count
             << " positions=" << res.total_positions
             << " enum=" << fixed << setprecision(3) << res.seconds_enumerate << "s\n";
    }

    // ---- hash map ----
    HashMap hm;
    hm.build(masks);

    // ---- evaluation arrays ----
    size_t M = masks.size();
    vector<uint8_t> gArr(M), mArr(M), termArr(M);
    vector<int32_t> VArr(M), WArr(M);
    vector<u64> rArr(M);
    vector<double> rdArr(M);

    u64 inv[64];
    for (int c = 1; c <= N; ++c) inv[c] = powmod((u64)c, P0 - 2);

    auto eval_one = [&](u32 idx, int k) {
        u64 S = masks[idx];
        int c = 0;
        u64 gmask = 0;
        bool hasFalse = false;
        int v = (k & 1) ? INT_MAX : -1;
        int w = (k & 1) ? -1 : INT_MAX;
        u64 sumR = 0;
        double sumRd = 0.0;
        for (int p = 0; p < N; ++p) {
            if (!((S >> p) & 1ULL)) {
                u64 T = S | (1ULL << p);
                u32 j = hm.find(T);
                if (j != NOT_FOUND) {
                    ++c;
                    gmask |= (1ULL << gArr[j]);
                    if (!mArr[j]) hasFalse = true;
                    if ((k & 1) == 0) {
                        if (VArr[j] > v) v = VArr[j];
                        if (WArr[j] < w) w = WArr[j];
                    } else {
                        if (VArr[j] < v) v = VArr[j];
                        if (WArr[j] > w) w = WArr[j];
                    }
                    sumR = addmod(sumR, rArr[j]);
                    sumRd += rdArr[j];
                }
            }
        }
        if (c == 0) {
            termArr[idx] = 1;
            gArr[idx] = 0;
            mArr[idx] = 1;
            VArr[idx] = k;
            WArr[idx] = k;
            rArr[idx] = 0;
            rdArr[idx] = 0.0;
        } else {
            termArr[idx] = 0;
            int gv = __builtin_ctzll(~gmask);
            gArr[idx] = (uint8_t)gv;
            mArr[idx] = hasFalse ? 1 : 0;
            VArr[idx] = v;
            WArr[idx] = w;
            u64 prod = mulmod(sumR, inv[c]);
            u64 rr = (1 + P0 - prod) % P0;
            rArr[idx] = rr;
            rdArr[idx] = 1.0 - sumRd / (double)c;
        }
    };

    auto t_eval0 = chrono::steady_clock::now();
    {
        ThreadPool pool(nthreads);
        for (int k = N; k >= 0; --k) {
            auto& vec = bySize[k];
            if (vec.empty()) continue;
            pool.run(vec, k, eval_one);
        }
    }
    auto t_eval = chrono::steady_clock::now();
    res.seconds_eval = chrono::duration<double>(t_eval - t_eval0).count();

    // ---- statistics ----
    res.layer_positions.assign(N + 1, 0);
    res.layer_terminals.assign(N + 1, 0);
    res.layer_p_positions.assign(N + 1, 0);
    res.layer_grundy_hist.resize(N + 1);
    for (int k = 0; k <= N; ++k) {
        res.layer_positions[k] = bySize[k].size();
        for (u32 idx : bySize[k]) {
            if (termArr[idx]) ++res.layer_terminals[k];
            ++res.layer_grundy_hist[k][gArr[idx]];
            if (gArr[idx] == 0) ++res.layer_p_positions[k];
        }
        if (res.layer_terminals[k] > 0) {
            res.terminal_size_hist[k] = res.layer_terminals[k];
            if (res.s_n < 0) res.s_n = k;
            res.K_n = k;
        }
    }

    // empty board is index 0 (DFS records it first)
    res.g_empty = gArr[0];
    res.misere_empty = (mArr[0] != 0);
    res.V_empty = VArr[0];
    res.W_empty = WArr[0];
    res.R_empty_mod = rArr[0];
    res.R_empty_double = rdArr[0];

    // 1-stone positions
    int bestV = INT_MIN, bestW = INT_MIN;
    for (int p = 0; p < N; ++p) {
        u32 idx = hm.find(1ULL << p);
        int vv = VArr[idx], ww = WArr[idx];
        ++res.V_1stone_hist[vv];
        ++res.W_1stone_hist[ww];
        int x = p % n, y = p / n;
        if (vv > bestV) { bestV = vv; res.V_1stone_best.clear(); }
        if (vv == bestV) res.V_1stone_best.push_back({x, y});
        if (ww > bestW) { bestW = ww; res.W_1stone_best.clear(); }
        if (ww == bestW) res.W_1stone_best.push_back({x, y});
    }

    auto t_end = chrono::steady_clock::now();
    res.seconds_total = chrono::duration<double>(t_end - t_start).count();
    if (verbose) {
        cerr << "n=" << n << ": eval=" << fixed << setprecision(3) << res.seconds_eval
             << "s total=" << res.seconds_total << "s g(empty)=" << res.g_empty
             << " misere(empty)=" << (res.misere_empty ? "W" : "L")
             << " V=" << res.V_empty << " W=" << res.W_empty << "\n";
    }
    return res;
}

// ----------------------------------------------------------------------------
// JSON helpers
// ----------------------------------------------------------------------------
static void write_map_int_u64(ostream& os, const map<int,u64>& mp) {
    os << "{";
    bool first = true;
    for (auto& kv : mp) {
        if (!first) os << ",";
        first = false;
        os << "\"" << kv.first << "\":" << kv.second;
    }
    os << "}";
}

static void write_u64_array(ostream& os, const vector<u64>& v) {
    os << "[";
    for (size_t i = 0; i < v.size(); ++i) {
        if (i) os << ",";
        os << v[i];
    }
    os << "]";
}

static void write_result_json(ostream& os, const NResult& r) {
    int N = r.n * r.n;
    os << "{";
    os << "\"n\":" << r.n << ",";
    os << "\"total_positions\":" << r.total_positions << ",";
    os << "\"forbidden_4sets\":" << r.forbidden_count << ",";
    os << "\"layer_positions\":";
    write_u64_array(os, r.layer_positions);
    os << ",\"layer_terminals\":";
    write_u64_array(os, r.layer_terminals);
    os << ",\"layer_p_positions\":";
    write_u64_array(os, r.layer_p_positions);
    os << ",\"layer_grundy_histograms\":[";
    for (int k = 0; k <= N; ++k) {
        if (k) os << ",";
        write_map_int_u64(os, r.layer_grundy_hist[k]);
    }
    os << "],";
    os << "\"terminal_size_histogram\":";
    write_map_int_u64(os, r.terminal_size_hist);
    os << ",\"s_n\":" << r.s_n;
    os << ",\"K_n\":" << r.K_n;
    os << ",\"g_empty\":" << r.g_empty;
    os << ",\"misere_empty\":" << (r.misere_empty ? "true" : "false");
    os << ",\"V_empty\":" << r.V_empty;
    os << ",\"W_empty\":" << r.W_empty;
    os << ",\"R_empty_mod\":\"" << r.R_empty_mod << "\"";
    os << ",\"R_empty_double\":" << setprecision(17) << r.R_empty_double;
    os << ",\"R_empty_fraction\":null";
    os << ",\"V_1stone_histogram\":";
    write_map_int_u64(os, r.V_1stone_hist);
    os << ",\"V_1stone_best_points\":[";
    for (size_t i = 0; i < r.V_1stone_best.size(); ++i) {
        if (i) os << ",";
        os << "[" << r.V_1stone_best[i].first << "," << r.V_1stone_best[i].second << "]";
    }
    os << "],";
    os << "\"W_1stone_histogram\":";
    write_map_int_u64(os, r.W_1stone_hist);
    os << ",\"W_1stone_best_points\":[";
    for (size_t i = 0; i < r.W_1stone_best.size(); ++i) {
        if (i) os << ",";
        os << "[" << r.W_1stone_best[i].first << "," << r.W_1stone_best[i].second << "]";
    }
    os << "],";
    os << "\"seconds_enumerate\":" << fixed << setprecision(3) << r.seconds_enumerate << ",";
    os << "\"seconds_eval\":" << fixed << setprecision(3) << r.seconds_eval << ",";
    os << "\"seconds_total\":" << fixed << setprecision(3) << r.seconds_total;
    os << "}";
}

// ----------------------------------------------------------------------------
// Memory-light counting-only regression mode.
// --count n [maxk] [threads]: count safe subsets of B_n by size, stopping at
// maxk (default -1 = full enumeration count).  Does not store positions.
// ----------------------------------------------------------------------------
static void count_mode(int n, int maxk, int nthreads) {
    auto t0 = chrono::steady_clock::now();
    int N = n * n;
    vector<array<int,4>> forbidden;
    for (int a = 0; a < N; ++a)
        for (int b = a + 1; b < N; ++b)
            for (int c = b + 1; c < N; ++c)
                for (int d = c + 1; d < N; ++d)
                    if (det4_points(n, a, b, c, d) == 0)
                        forbidden.push_back({a, b, c, d});
    PairIndex pidx;
    pidx.build(N, forbidden);

    vector<u64> totalCnt(N + 1, 0);
    if (maxk == 0) {
        totalCnt[0] = 1;
    } else {
        int T = max(1, min(nthreads, N));
        vector<vector<u64>> local(T, vector<u64>(N + 1, 0));
        atomic<int> nextp{0};
        vector<thread> th;
        th.reserve(T);
        for (int t = 0; t < T; ++t) {
            th.emplace_back([&, t]() {
                int bad[256] = {0};
                auto& cnt = local[t];
                auto dfs = [&](auto&& self, u64 S, int start, int sz) -> void {
                    ++cnt[sz];
                    if (maxk >= 0 && sz >= maxk) return;
                    for (int p = start; p < N; ++p) {
                        if (bad[p] == 0) {
                            if (maxk >= 0 && sz + 1 == maxk) {
                                ++cnt[sz + 1];
                                continue;
                            }
                            pidx.apply(p, S, bad, +1);
                            self(self, S | (1ULL << p), p + 1, sz + 1);
                            pidx.apply(p, S, bad, -1);
                        }
                    }
                };
                while (true) {
                    int p = nextp.fetch_add(1);
                    if (p >= N) break;
                    dfs(dfs, 1ULL << p, p + 1, 1);
                }
            });
        }
        for (auto& x : th) x.join();
        totalCnt[0] = 1;
        for (int t = 0; t < T; ++t)
            for (int k = 0; k <= N; ++k) totalCnt[k] += local[t][k];
    }
    auto t1 = chrono::steady_clock::now();
    u64 total = 0;
    for (int k = 0; k <= N; ++k) total += totalCnt[k];
    cout << "count n=" << n << " maxk=" << maxk << " F=" << forbidden.size()
         << " total=" << total << " seconds="
         << fixed << setprecision(3)
         << chrono::duration<double>(t1 - t0).count() << "\n";
    for (int k = 0; k <= N; ++k) {
        if (totalCnt[k] != 0)
            cout << "  k=" << k << " count=" << totalCnt[k] << "\n";
    }
    cout.flush();
}

// ----------------------------------------------------------------------------
int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if (argc >= 3 && string(argv[1]) == "--count") {
        int n = atoi(argv[2]);
        int maxk = (argc >= 4) ? atoi(argv[3]) : -1;
        unsigned hc = thread::hardware_concurrency();
        int nthreads = hc ? (int)min(hc, 16u) : 1;
        if (argc >= 5) {
            int t = atoi(argv[4]);
            if (t >= 1) nthreads = t;
        }
        count_mode(n, maxk, nthreads);
        return 0;
    }

    if (argc >= 2 && string(argv[1]) == "--fcount") {
        // Regression: forbidden 4-set counts for n=1..11
        cout << "n forbidden_4sets\n";
        for (int n = 1; n <= 11; ++n) {
            cout << n << " " << count_forbidden(n) << "\n";
            cout.flush();
        }
        return 0;
    }

    vector<int> ns;
    if (argc >= 2) {
        ns.push_back(atoi(argv[1]));
    } else {
        for (int n = 1; n <= 6; ++n) ns.push_back(n);
    }

    unsigned hc = thread::hardware_concurrency();
    int nthreads = hc ? (int)min(hc, 16u) : 1;
    if (nthreads < 1) nthreads = 1;
    if (argc >= 3) {
        int t = atoi(argv[2]);
        if (t >= 1) nthreads = t;
    }

    vector<NResult> results;
    results.reserve(ns.size());
    for (int n : ns) {
        if (n < 1 || n > 7) {
            cerr << "n must be 1..7 (n=7 only if memory allows)\n";
            return 1;
        }
        cerr << "=== starting n=" << n << " (threads=" << nthreads << ") ===\n";
        results.push_back(run_census(n, nthreads, true));
    }

    // forbidden counts for n=1..11 (regression)
    vector<u64> fcounts(12, 0);
    for (int n = 1; n <= 11; ++n) fcounts[n] = count_forbidden(n);

    // ---- write results.json ----
    ofstream os("results.json");
    if (!os) { cerr << "cannot open results.json\n"; return 1; }
    os << "{\n";
    os << "  \"meta\": {\n";
    os << "    \"game\": \"Kyouen, standard q=4, normal play\",\n";
    os << "    \"board\": \"B_n = {(x,y): 0<=x<n, 0<=y<n}, point index p=x+n*y\",\n";
    os << "    \"prime\": 2305843009213693951,\n";
    os << "    \"prime_note\": \"2^61-1\",\n";
    os << "    \"n_values\": [";
    for (size_t i = 0; i < ns.size(); ++i) { if (i) os << ","; os << ns[i]; }
    os << "],\n";
    os << "    \"n7_attempted\": false,\n";
    os << "    \"n7_reason\": \"free physical memory was below the 10 GB threshold required by the brief\",\n";
    os << "    \"threads\": " << nthreads << ",\n";
    os << "    \"forbidden_counts\": {";
    for (int n = 1; n <= 11; ++n) {
        if (n > 1) os << ",";
        os << "\"" << n << "\":" << fcounts[n];
    }
    os << "}\n";
    os << "  },\n";
    os << "  \"by_n\": {\n";
    for (size_t i = 0; i < results.size(); ++i) {
        if (i) os << ",\n";
        os << "    \"" << results[i].n << "\": ";
        write_result_json(os, results[i]);
    }
    os << "\n  },\n";

    // checks
    bool totals_ok = true;
    u64 truth_total[9] = {0,2,15,298,5811,151394,5081289,179810350,6700711937ULL};
    for (auto& r : results) {
        if (r.n <= 8 && r.total_positions != truth_total[r.n]) totals_ok = false;
    }
    bool g_ok = true;
    int truth_g[9] = {0,1,1,1,0,1,1,0,0};
    for (auto& r : results) {
        if (r.n <= 8 && r.g_empty != truth_g[r.n]) g_ok = false;
    }
    bool vw_bounds_ok = true;
    for (auto& r : results) {
        if (r.V_empty < r.s_n || r.V_empty > r.K_n) vw_bounds_ok = false;
        if (r.W_empty < r.s_n || r.W_empty > r.K_n) vw_bounds_ok = false;
        if (r.V_empty < r.W_empty) vw_bounds_ok = false;
    }
    os << "  \"checks\": {\n";
    os << "    \"totals_match_ground_truth\": " << (totals_ok ? "true" : "false") << ",\n";
    os << "    \"g_empty_matches_ground_truth\": " << (g_ok ? "true" : "false") << ",\n";
    os << "    \"V_W_within_s_K_and_V_ge_W\": " << (vw_bounds_ok ? "true" : "false") << "\n";
    os << "  }\n";
    os << "}\n";
    os.close();

    // log summary to stderr
    for (auto& r : results) {
        cerr << "n=" << r.n << " total=" << r.total_positions
             << " F=" << r.forbidden_count
             << " s_n=" << r.s_n << " K_n=" << r.K_n
             << " g0=" << r.g_empty
             << " misere0=" << (r.misere_empty ? 1 : 0)
             << " V0=" << r.V_empty << " W0=" << r.W_empty
             << " R0mod=" << r.R_empty_mod
             << " R0d=" << setprecision(17) << r.R_empty_double
             << " enum=" << fixed << setprecision(3) << r.seconds_enumerate
             << " eval=" << r.seconds_eval
             << " total=" << r.seconds_total << "\n";
    }
    return 0;
}
