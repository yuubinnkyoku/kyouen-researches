// Kyouen (q=4, normal play): minimal winning-strategy tree sizes T(S).
// Build: g++ -O2 -std=c++17 treesize.cpp -o treesize.exe
// Usage: treesize.exe [max_n] [threads]    (defaults: max_n=6, threads=hardware)
// Writes results.json incrementally (keyed by n) and progress to stdout.
// Boost was test-compiled before writing this file and is NOT installed, so
// the arbitrary-precision unsigned integer below (BigUint) is used for all T.
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <thread>
#include <utility>
#include <vector>

// ---------------------------------------------------------------------------
// Minimal arbitrary-precision unsigned integer: base 1e9 limbs, little-endian.
// Values with <=4 limbs are stored inline (covers <1e36, so most T values
// need no allocation); larger values spill to a heap buffer.
// Operations needed here: add (in place), add small, compare, decimal print.
// ---------------------------------------------------------------------------
class BigUint {
public:
    static constexpr uint32_t BASE = 1000000000u;

    BigUint() = default;
    explicit BigUint(uint64_t v) { setU64(v); }
    BigUint(const BigUint& o) { assign(o); }
    BigUint(BigUint&& o) noexcept : len_(o.len_), cap_(o.cap_), ptr_(o.ptr_) {
        std::memcpy(small_, o.small_, sizeof(small_));
        o.len_ = 0; o.cap_ = 4; o.ptr_ = nullptr;
        std::memset(o.small_, 0, sizeof(o.small_));
    }
    ~BigUint() { delete[] ptr_; }
    BigUint& operator=(const BigUint& o) { if (this != &o) assign(o); return *this; }
    BigUint& operator=(BigUint&& o) noexcept {
        if (this != &o) {
            delete[] ptr_;
            len_ = o.len_; cap_ = o.cap_; ptr_ = o.ptr_;
            std::memcpy(small_, o.small_, sizeof(small_));
            o.len_ = 0; o.cap_ = 4; o.ptr_ = nullptr;
            std::memset(o.small_, 0, sizeof(o.small_));
        }
        return *this;
    }

    void assign(const BigUint& o) {
        if (o.len_ == 0) { len_ = 0; return; }
        ensureCapacity(o.len_);
        std::memcpy(dataPtr(), o.dataPtr(), o.len_ * sizeof(uint32_t));
        len_ = o.len_;
    }
    void setU64(uint64_t v) {
        len_ = 0;
        if (v == 0) return;
        ensureCapacity(3);
        uint32_t* d = dataPtr();
        while (v > 0) { d[len_++] = (uint32_t)(v % BASE); v /= BASE; }
    }
    // *this += v  (v arbitrary uint64)
    void addU64(uint64_t v) {
        if (v == 0) return;
        uint64_t carry = v;
        uint32_t i = 0;
        while (carry > 0) {
            ensureCapacity(std::max(len_, i + 1) + 1);
            uint32_t* d = dataPtr();
            uint64_t cur = (uint64_t)(i < len_ ? d[i] : 0u) + (carry % BASE);
            if (cur >= BASE) { cur -= BASE; carry = carry / BASE + 1; }
            else carry /= BASE;
            d[i] = (uint32_t)cur;
            if (i >= len_) len_ = i + 1;
            ++i;
        }
        trim();
    }
    // *this += o   (o may be *this)
    void add(const BigUint& o) {
        if (o.len_ == 0) return;
        if (len_ == 0) { assign(o); return; }
        uint32_t maxLen = std::max(len_, o.len_);
        ensureCapacity(maxLen + 1);
        uint32_t* d = dataPtr();
        const uint32_t* od = o.dataPtr();  // valid after ensureCapacity; == d if self-add
        uint64_t carry = 0;
        for (uint32_t i = 0; i < maxLen; ++i) {
            uint64_t cur = carry + (i < len_ ? d[i] : 0u) + (i < o.len_ ? od[i] : 0u);
            d[i] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        if (carry) { d[maxLen] = (uint32_t)carry; len_ = maxLen + 1; }
        else len_ = maxLen;
        trim();
    }
    int compare(const BigUint& o) const {
        if (len_ != o.len_) return len_ < o.len_ ? -1 : 1;
        const uint32_t* d = dataPtr();
        const uint32_t* od = o.dataPtr();
        for (uint32_t i = len_; i-- > 0;) {
            if (d[i] != od[i]) return d[i] < od[i] ? -1 : 1;
        }
        return 0;
    }
    bool operator<(const BigUint& o) const { return compare(o) < 0; }
    bool operator==(const BigUint& o) const { return compare(o) == 0; }
    bool isZero() const { return len_ == 0; }
    uint32_t limbCount() const { return len_; }
    bool needsHeap() const { return len_ > 4; }

    std::string toString() const {
        if (len_ == 0) return "0";
        const uint32_t* d = dataPtr();
        std::string s = std::to_string(d[len_ - 1]);
        char buf[16];
        for (uint32_t i = len_ - 1; i-- > 0;) {
            std::snprintf(buf, sizeof(buf), "%09u", d[i]);
            s += buf;
        }
        return s;
    }

private:
    uint32_t len_ = 0;
    uint32_t cap_ = 4;              // valid only when ptr_ != nullptr
    uint32_t small_[4] = {0, 0, 0, 0};
    uint32_t* ptr_ = nullptr;

    uint32_t capacity() const { return ptr_ ? cap_ : 4u; }
    uint32_t* dataPtr() { return ptr_ ? ptr_ : small_; }
    const uint32_t* dataPtr() const { return ptr_ ? ptr_ : small_; }
    void ensureCapacity(uint32_t need) {
        if (capacity() >= need) return;
        uint32_t newCap = std::max(capacity() * 2, need);
        uint32_t* np = new uint32_t[newCap]();
        std::memcpy(np, dataPtr(), len_ * sizeof(uint32_t));
        delete[] ptr_;
        ptr_ = np; cap_ = newCap;
    }
    void trim() { while (len_ > 0 && dataPtr()[len_ - 1] == 0) --len_; }
};

static bool bigUintSelfTest(std::string& pow2_127_out) {
    // 18446744073709551615 * 10 via repeated addition, and 2^127 by doubling.
    BigUint a(18446744073709551615ULL);
    BigUint ten = a;
    for (int i = 1; i < 10; ++i) ten.add(a);
    if (ten.toString() != "184467440737095516150") return false;
    BigUint p(1);
    for (int i = 0; i < 127; ++i) p.add(p);   // self-add
    pow2_127_out = p.toString();
    if (pow2_127_out != "170141183460469231731687303715884105728") return false;
    BigUint q(1); q.addU64(18446744073709551615ULL);
    if (q.toString() != "18446744073709551616") return false;
    BigUint z; if (!z.isZero() || z.toString() != "0") return false;
    if (!(a < ten) || !(ten == ten) || (a.compare(ten) >= 0)) return false;
    return true;
}

// ---------------------------------------------------------------------------
// Exact determinant of the 4x4 matrix with rows [x^2+y^2, x, y, 1]
// (Leibniz formula over 24 permutations; all values are small integers).
// ---------------------------------------------------------------------------
static long long det4(const std::array<std::array<long long, 4>, 4>& m) {
    static const int PERMS[24][4] = {
        {0,1,2,3},{0,1,3,2},{0,2,1,3},{0,2,3,1},{0,3,1,2},{0,3,2,1},
        {1,0,2,3},{1,0,3,2},{1,2,0,3},{1,2,3,0},{1,3,0,2},{1,3,2,0},
        {2,0,1,3},{2,0,3,1},{2,1,0,3},{2,1,3,0},{2,3,0,1},{2,3,1,0},
        {3,0,1,2},{3,0,2,1},{3,1,0,2},{3,1,2,0},{3,2,0,1},{3,2,1,0}};
    __int128 total = 0;
    for (int t = 0; t < 24; ++t) {
        int inv = 0;
        for (int i = 0; i < 4; ++i)
            for (int j = i + 1; j < 4; ++j)
                if (PERMS[t][i] > PERMS[t][j]) ++inv;
        __int128 prod = 1;
        for (int i = 0; i < 4; ++i) prod *= m[i][PERMS[t][i]];
        total += (inv % 2 == 0 ? prod : -prod);
    }
    return (long long)total;
}

// ---------------------------------------------------------------------------
// Safe-set enumeration.
// completeMask[a][b][c] (a<b<c) = bitmask of points p such that {a,b,c,p}
// is forbidden.  A point p can be added to S iff p is not in S and p is not
// in the union of completeMask over triples of S (the "illegal" mask).
// DFS adds points in increasing index order; the child's illegal mask is the
// parent's plus, for each pair (a,b) in S, completeMask[a][b][p].
// ---------------------------------------------------------------------------
struct EnumCtx {
    int npts = 0;
    const uint64_t* complete = nullptr;  // size npts^3
    std::vector<uint64_t>* out = nullptr;
    int pts[64] = {0};
};

static void dfsEnum(EnumCtx& ctx, int start, uint64_t mask, uint64_t illegal, int sz) {
    ctx.out->push_back(mask);
    const int N = ctx.npts;
    for (int p = start; p < N; ++p) {
        if (illegal & (1ULL << p)) continue;
        uint64_t childIllegal = illegal;
        for (int i = 0; i < sz; ++i)
            for (int j = i + 1; j < sz; ++j)
                childIllegal |= ctx.complete[((ctx.pts[i] * N) + ctx.pts[j]) * N + p];
        ctx.pts[sz] = p;
        dfsEnum(ctx, p + 1, mask | (1ULL << p), childIllegal, sz + 1);
    }
}

static std::vector<uint64_t> enumerateSafe(int npts, const uint64_t* complete,
                                           int numThreads, uint64_t& totalOut) {
    std::vector<uint64_t> result;
    if (numThreads > 1 && npts >= 36) {
        // Parallel split by the two smallest points (p1<p2): 630 tasks,
        // grabbed atomically. Empty set and singletons are added separately.
        std::vector<std::pair<int, int>> tasks;
        for (int a = 0; a < npts; ++a)
            for (int b = a + 1; b < npts; ++b) tasks.emplace_back(a, b);
        std::vector<std::vector<uint64_t>> locals((size_t)numThreads);
        std::atomic<size_t> nextTask{0};
        std::vector<std::thread> pool;
        for (int t = 0; t < numThreads; ++t) {
            pool.emplace_back([&, t]() {
                EnumCtx ctx;
                ctx.npts = npts; ctx.complete = complete; ctx.out = &locals[(size_t)t];
                locals[(size_t)t].reserve(1 << 16);
                for (;;) {
                    size_t ti = nextTask.fetch_add(1, std::memory_order_relaxed);
                    if (ti >= tasks.size()) break;
                    int a = tasks[ti].first, b = tasks[ti].second;
                    ctx.pts[0] = a; ctx.pts[1] = b;
                    uint64_t mask = (1ULL << a) | (1ULL << b);
                    EnumCtx sub = ctx;  // shares out/complete, own pts copy
                    dfsEnum(sub, b + 1, mask, 0, 2);
                }
            });
        }
        for (auto& th : pool) th.join();
        size_t tot = 1 + (size_t)npts;
        for (auto& v : locals) tot += v.size();
        result.reserve(tot);
        result.push_back(0);
        for (int p = 0; p < npts; ++p) result.push_back(1ULL << p);
        for (auto& v : locals) result.insert(result.end(), v.begin(), v.end());
        totalOut = result.size();
        return result;
    }
    result.reserve(1 << 20);
    EnumCtx ctx;
    ctx.npts = npts; ctx.complete = complete; ctx.out = &result;
    dfsEnum(ctx, 0, 0, 0, 0);
    totalOut = result.size();
    return result;
}

// ---------------------------------------------------------------------------
// Open-addressing hash table: mask -> position index. Load factor <= 1/2.
// ---------------------------------------------------------------------------
struct HashTable {
    std::vector<uint64_t> keys;
    std::vector<uint32_t> vals;
    size_t maskAll = 0;
    int shift = 0;
    void build(const std::vector<uint64_t>& items) {
        size_t sz = 1;
        while (sz < items.size() * 2) sz <<= 1;
        keys.assign(sz, UINT64_MAX);
        vals.assign(sz, 0);
        maskAll = sz - 1;
        int lg = 0; while ((size_t(1) << lg) < sz) ++lg;
        shift = 64 - lg;
        for (uint32_t i = 0; i < items.size(); ++i) insert(items[i], i);
    }
    static inline uint64_t hash64(uint64_t x) { return x * 11400714819323198485ULL; }
    void insert(uint64_t key, uint32_t val) {
        size_t i = (size_t)(hash64(key) >> shift);
        while (keys[i] != UINT64_MAX) i = (i + 1) & maskAll;
        keys[i] = key; vals[i] = val;
    }
    inline uint32_t lookup(uint64_t key) const {
        size_t i = (size_t)(hash64(key) >> shift);
        for (;;) {
            uint64_t k = keys[i];
            if (k == key) return vals[i];
            if (k == UINT64_MAX) return UINT32_MAX;
            i = (i + 1) & maskAll;
        }
    }
    size_t bytes() const { return keys.size() * (sizeof(uint64_t) + sizeof(uint32_t)); }
};

// ---------------------------------------------------------------------------
struct LayerStat {
    uint64_t numN = 0, numP = 0, numCriticalN = 0;
    uint32_t maxWinningMoves = 0;
    BigUint maxT;
    uint64_t bigHeapPositions = 0;
};
struct PerN {
    int n = 0, npts = 0;
    uint64_t numForbidden = 0;
    uint64_t totalSafe = 0;
    int emptyOutcomeNormal = 0;      // 1 = N (first player wins), 0 = P
    int emptyGrundy = 0;
    bool emptyMisereWin = false;     // player to move wins under misere rules
    BigUint tEmpty;
    int maxK = 0;
    std::vector<LayerStat> layers;   // index = stone count k, 0..maxK
    uint64_t hashErrors = 0, consistencyViolations = 0, bigHeapPositions = 0;
    double secForbidden = 0, secEnumerate = 0, secHash = 0, secDP = 0, secTotal = 0;
    size_t hashTableSlots = 0;
    uint64_t memoryEstimateBytes = 0;
    int threadsUsed = 1;
};

static const int EXPECTED_F[7]      = {-1, 0, 1, 14, 194, 826, 2491};
static const long long EXPECTED_TOTAL[7] = {0, 2, 15, 298, 5811, 151394, 5081289LL};
static const int EXPECTED_EMPTY_OUTCOME[7] = {-1, 1, 1, 1, 0, 1, 1};  // 1=N, 0=P
static const int EXPECTED_GRUNDY[7] = {-1, 1, 1, 1, 0, 1, 1};

static PerN processN(int n, int numThreadsRequested) {
    auto tStart = std::chrono::steady_clock::now();
    auto nowSec = [&]() {
        return std::chrono::duration<double>(std::chrono::steady_clock::now() - tStart).count();
    };
    PerN R;
    R.n = n;
    const int N = n * n;
    R.npts = N;
    int hw = (int)std::thread::hardware_concurrency();
    int threads = numThreadsRequested > 0 ? numThreadsRequested : (hw > 0 ? hw : 1);
    if (n <= 4) threads = 1;  // tiny boards: spawning overhead not worthwhile
    R.threadsUsed = threads;

    std::vector<int> xs(N), ys(N);
    for (int p = 0; p < N; ++p) { xs[p] = p % n; ys[p] = p / n; }

    // Forbidden 4-sets and completion masks.
    std::vector<uint64_t> complete((size_t)N * N * N, 0);
    uint64_t F = 0;
    for (int a = 0; a < N; ++a) for (int b = a + 1; b < N; ++b)
    for (int c = b + 1; c < N; ++c) for (int d = c + 1; d < N; ++d) {
        const int idx[4] = {a, b, c, d};
        std::array<std::array<long long, 4>, 4> m{};
        for (int i = 0; i < 4; ++i) {
            long long x = xs[idx[i]], y = ys[idx[i]];
            m[i] = {x * x + y * y, x, y, 1};
        }
        if (det4(m) == 0) {
            ++F;
            for (int omit = 0; omit < 4; ++omit) {
                int t[3]; int w = 0;
                for (int i = 0; i < 4; ++i) if (i != omit) t[w++] = idx[i];
                size_t base = ((size_t)t[0] * N + t[1]) * N + t[2];
                complete[base] |= (1ULL << idx[omit]);
            }
        }
    }
    R.numForbidden = F;
    double tForbid = nowSec();
    R.secForbidden = tForbid;
    std::cout << "n=" << n << " points=" << N << " forbidden F=" << F
              << " (" << tForbid << "s) threads=" << threads << std::endl;

    // Enumerate all safe positions.
    uint64_t totalSafe = 0;
    std::vector<uint64_t> masks = enumerateSafe(N, complete.data(), threads, totalSafe);
    R.totalSafe = totalSafe;
    double tEnum = nowSec();
    R.secEnumerate = tEnum - tForbid;
    std::cout << "  enumerated safe positions: " << totalSafe
              << " (" << R.secEnumerate << "s)" << std::endl;

    const uint32_t NUM = (uint32_t)totalSafe;

    // Sizes and counting sort by stone count (ascending); DP goes descending.
    std::vector<uint8_t> sz(NUM);
    std::vector<uint32_t> cntSize((size_t)N + 1, 0);
    int maxK = 0;
    for (uint32_t i = 0; i < NUM; ++i) {
        uint8_t s = (uint8_t)__builtin_popcountll(masks[i]);
        sz[i] = s; cntSize[s]++; if (s > maxK) maxK = s;
    }
    R.maxK = maxK;
    std::vector<uint32_t> offset((size_t)N + 2, 0);
    for (int k = 0; k <= N; ++k) offset[(size_t)k + 1] = offset[(size_t)k] + cntSize[k];
    std::vector<uint32_t> order(NUM);
    {
        std::vector<uint32_t> cursor = offset;
        for (uint32_t i = 0; i < NUM; ++i) order[cursor[sz[i]]++] = i;
    }

    // Hash table mask -> index.
    HashTable table;
    table.build(masks);
    R.hashTableSlots = table.keys.size();
    double tHash = nowSec();
    R.secHash = tHash - tEnum;
    std::cout << "  hash table slots=" << table.keys.size()
              << " built (" << R.secHash << "s)" << std::endl;

    // DP arrays. state bit0: normal N; bit1: misere win for player to move.
    std::vector<uint8_t> state(NUM, 0);
    std::vector<uint8_t> grundy(NUM, 0);
    std::vector<BigUint> Tval(NUM);
    R.layers.assign((size_t)maxK + 1, LayerStat());
    uint64_t totalHashErrors = 0, totalViolations = 0, totalBigHeap = 0;

    // Per-position work; writes only its own slot, reads children (already done).
    auto processRange = [&](uint32_t begin, uint32_t end, LayerStat& local,
                            uint64_t& hashErr, uint64_t& viol) {
        int childs[64];
        int ptsIn[64];
        for (uint32_t oi = begin; oi < end; ++oi) {
            uint32_t idx = order[oi];
            uint64_t mask = masks[idx];
            int k = 0;
            for (int p = 0; p < N; ++p) if (mask & (1ULL << p)) ptsIn[k++] = p;
            uint64_t illegal = 0;
            for (int i = 0; i < k; ++i)
                for (int j = i + 1; j < k; ++j)
                    for (int l = j + 1; l < k; ++l)
                        illegal |= complete[((size_t)ptsIn[i] * N + ptsIn[j]) * N + ptsIn[l]];
            int legalCount = 0;
            for (int p = 0; p < N; ++p) {
                uint64_t bit = 1ULL << p;
                if ((mask & bit) || (illegal & bit)) continue;
                childs[legalCount++] = p;  // temporarily store points, converted below
            }
            // Convert legal points to child indices (in place, same array).
            int nChild = legalCount;
            for (int t = 0; t < nChild; ++t) {
                uint32_t ci = table.lookup(mask | (1ULL << childs[t]));
                if (ci == UINT32_MAX) { ++hashErr; ci = idx; }
                childs[t] = (int)ci;
            }
            uint64_t seenGrundy = 0;
            uint32_t winningMoves = 0;
            const BigUint* best = nullptr;
            bool hasMisereLosingChild = false;
            for (int t = 0; t < nChild; ++t) {
                uint32_t ci = (uint32_t)childs[t];
                uint8_t cs = state[ci];
                if (!(cs & 1u)) {  // child is a P-position: winning move
                    ++winningMoves;
                    if (!best || Tval[ci].compare(*best) < 0) best = &Tval[ci];
                }
                if (!(cs & 2u)) hasMisereLosingChild = true;
                uint8_t g = grundy[ci];
                if (g < 64) seenGrundy |= (1ULL << g);
            }
            bool isN = winningMoves > 0;
            uint8_t myState = 0;
            if (isN) myState |= 1u;
            bool misereWin = (nChild == 0) ? true : hasMisereLosingChild;
            if (misereWin) myState |= 2u;
            state[idx] = myState;
            grundy[idx] = (uint8_t)__builtin_ctzll(~seenGrundy);
            if (nChild == 0) {
                // terminal: T = 0 (already), P-position
            } else if (isN) {
                Tval[idx].assign(*best);
                Tval[idx].addU64(1);
            } else {
                BigUint sum;
                for (int t = 0; t < nChild; ++t) sum.add(Tval[(uint32_t)childs[t]]);
                Tval[idx] = std::move(sum);
            }
            // Consistency: N iff at least one winning move.
            if ((isN && winningMoves == 0) || (!isN && nChild > 0 && winningMoves > 0)) ++viol;
            if (isN) {
                local.numN++;
                if (winningMoves == 1) local.numCriticalN++;
                if (winningMoves > local.maxWinningMoves) local.maxWinningMoves = winningMoves;
            } else {
                local.numP++;
            }
            if (Tval[idx].compare(local.maxT) > 0) local.maxT.assign(Tval[idx]);
            if (Tval[idx].needsHeap()) local.bigHeapPositions++;
        }
    };

    for (int k = maxK; k >= 0; --k) {
        uint32_t begin = offset[(size_t)k];
        uint32_t end = offset[(size_t)k + 1];
        LayerStat local;
        uint64_t hashErr = 0, viol = 0;
        uint32_t range = end - begin;
        if (threads > 1 && range >= 100000) {  // thread spawn cost dominates small layers
            int T = threads;
            std::vector<LayerStat> locals((size_t)T);
            std::vector<uint64_t> herr((size_t)T, 0), vio((size_t)T, 0);
            std::vector<std::thread> pool;
            pool.reserve((size_t)T);
            for (int t = 0; t < T; ++t) {
                uint32_t b = begin + (uint32_t)(((uint64_t)range * t) / (uint64_t)T);
                uint32_t e = begin + (uint32_t)(((uint64_t)range * (t + 1)) / (uint64_t)T);
                pool.emplace_back([&, t, b, e]() {
                    processRange(b, e, locals[(size_t)t], herr[(size_t)t], vio[(size_t)t]);
                });
            }
            for (auto& th : pool) th.join();
            for (int t = 0; t < T; ++t) {
                hashErr += herr[(size_t)t]; viol += vio[(size_t)t];
                local.numN += locals[(size_t)t].numN;
                local.numP += locals[(size_t)t].numP;
                local.numCriticalN += locals[(size_t)t].numCriticalN;
                local.bigHeapPositions += locals[(size_t)t].bigHeapPositions;
                if (locals[(size_t)t].maxWinningMoves > local.maxWinningMoves)
                    local.maxWinningMoves = locals[(size_t)t].maxWinningMoves;
                if (locals[(size_t)t].maxT.compare(local.maxT) > 0) local.maxT.assign(locals[(size_t)t].maxT);
            }
        } else {
            processRange(begin, end, local, hashErr, viol);
        }
        totalHashErrors += hashErr;
        totalViolations += viol;
        totalBigHeap += local.bigHeapPositions;
        R.layers[(size_t)k] = local;

        std::string mt = local.maxT.toString();
        std::string mtShow = mt.size() > 80
            ? mt.substr(0, 40) + "...[" + std::to_string(mt.size()) + " digits]..." + mt.substr(mt.size() - 20)
            : mt;
        std::cout << "  k=" << k << " N=" << local.numN << " P=" << local.numP
                  << " criticalN=" << local.numCriticalN
                  << " maxWinMoves=" << local.maxWinningMoves
                  << " maxT=" << mtShow << std::endl;
    }
    double tDP = nowSec();
    R.secDP = tDP - tHash;
    R.secTotal = tDP;
    R.hashErrors = totalHashErrors;
    R.consistencyViolations = totalViolations;
    R.bigHeapPositions = totalBigHeap;

    // Empty board is index 0 (enumeration puts mask 0 first in both paths).
    R.emptyOutcomeNormal = (state[0] & 1u) ? 1 : 0;
    R.emptyMisereWin = (state[0] & 2u) != 0;
    R.emptyGrundy = grundy[0];
    R.tEmpty.assign(Tval[0]);

    R.memoryEstimateBytes =
        (uint64_t)masks.size() * 8 + table.bytes() +
        (uint64_t)order.size() * 4 + (uint64_t)sz.size() +
        (uint64_t)Tval.size() * sizeof(BigUint) +
        (uint64_t)state.size() + (uint64_t)grundy.size() +
        (uint64_t)complete.size() * 8;

    std::cout << "  DP done (" << R.secDP << "s) empty="
              << (R.emptyOutcomeNormal ? "N" : "P")
              << " grundy=" << R.emptyGrundy
              << " misere_empty=" << (R.emptyMisereWin ? "wins" : "loses")
              << " T_empty=" << R.tEmpty.toString()
              << " hashErrors=" << totalHashErrors
              << " violations=" << totalViolations << std::endl;
    return R;
}

static std::string jsonEscapeNumT(const BigUint& v) { return v.toString(); }

static void writeEntry(std::ofstream& out, const PerN& R, bool first) {
    if (!first) out << ",\n";
    int n = R.n;
    std::string mtEmpty = R.tEmpty.toString();
    out << "  \"" << n << "\": {\n";
    out << "    \"n\": " << n << ",\n";
    out << "    \"num_points\": " << R.npts << ",\n";
    out << "    \"num_forbidden_4sets\": " << R.numForbidden << ",\n";
    out << "    \"num_forbidden_4sets_expected\": " << EXPECTED_F[n] << ",\n";
    out << "    \"total_safe_positions\": " << R.totalSafe << ",\n";
    out << "    \"total_safe_positions_expected\": " << EXPECTED_TOTAL[n] << ",\n";
    out << "    \"empty_board_outcome_normal\": \"" << (R.emptyOutcomeNormal ? "N" : "P") << "\",\n";
    out << "    \"empty_board_outcome_normal_expected\": \"" << (EXPECTED_EMPTY_OUTCOME[n] ? "N" : "P") << "\",\n";
    out << "    \"empty_board_outcome_misere_player_to_move\": \"" << (R.emptyMisereWin ? "wins" : "loses") << "\",\n";
    out << "    \"grundy_empty\": " << R.emptyGrundy << ",\n";
    out << "    \"grundy_empty_expected\": " << EXPECTED_GRUNDY[n] << ",\n";
    out << "    \"T_empty\": " << mtEmpty << ",\n";
    out << "    \"T_empty_decimal\": \"" << mtEmpty << "\",\n";
    out << "    \"layers\": [\n";
    for (int k = 0; k <= R.maxK; ++k) {
        const LayerStat& L = R.layers[(size_t)k];
        std::string mt = L.maxT.toString();
        out << "      {\"k\": " << k
            << ", \"num_N_positions\": " << L.numN
            << ", \"num_P_positions\": " << L.numP
            << ", \"num_critical_N_positions\": " << L.numCriticalN
            << ", \"max_winning_moves\": " << L.maxWinningMoves
            << ", \"max_T\": " << mt
            << ", \"max_T_decimal\": \"" << mt << "\"}";
        out << (k == R.maxK ? "\n" : ",\n");
    }
    out << "    ],\n";
    uint64_t layerSum = 0;
    for (auto& L : R.layers) layerSum += L.numN + L.numP;
    bool fOk = (R.numForbidden == (uint64_t)EXPECTED_F[n]);
    bool tOk = (R.totalSafe == (uint64_t)EXPECTED_TOTAL[n]);
    bool eOk = (R.emptyOutcomeNormal == EXPECTED_EMPTY_OUTCOME[n]);
    bool gOk = (R.emptyGrundy == EXPECTED_GRUNDY[n]);
    bool cOk = (R.consistencyViolations == 0 && R.hashErrors == 0 && layerSum == R.totalSafe);
    out << "    \"checks\": {\n";
    out << "      \"num_forbidden_matches_ground_truth\": " << (fOk ? "true" : "false") << ",\n";
    out << "      \"total_safe_positions_matches_ground_truth\": " << (tOk ? "true" : "false") << ",\n";
    out << "      \"empty_board_outcome_matches_ground_truth\": " << (eOk ? "true" : "false") << ",\n";
    out << "      \"grundy_empty_matches_ground_truth\": " << (gOk ? "true" : "false") << ",\n";
    out << "      \"N_iff_at_least_one_winning_move\": " << (R.consistencyViolations == 0 ? "true" : "false") << ",\n";
    out << "      \"hash_lookup_errors\": " << R.hashErrors << ",\n";
    out << "      \"consistency_violations\": " << R.consistencyViolations << ",\n";
    out << "      \"layer_counts_sum_to_total\": " << (layerSum == R.totalSafe ? "true" : "false") << ",\n";
    out << "      \"all_checks_pass\": " << (fOk && tOk && eOk && gOk && cOk ? "true" : "false") << "\n";
    out << "    },\n";
    out << "    \"timing_seconds\": {\"forbidden_sets\": " << R.secForbidden
        << ", \"enumeration\": " << R.secEnumerate
        << ", \"hash_build\": " << R.secHash
        << ", \"dp\": " << R.secDP
        << ", \"total\": " << R.secTotal << "},\n";
    out << "    \"memory_estimate_bytes\": " << R.memoryEstimateBytes << ",\n";
    out << "    \"hash_table_slots\": " << R.hashTableSlots << ",\n";
    out << "    \"big_integer_heap_positions\": " << R.bigHeapPositions << ",\n";
    out << "    \"threads_used\": " << R.threadsUsed << "\n";
    out << "  }";
    out.flush();
    std::cout << "  checks: F=" << (fOk ? "PASS" : "FAIL")
              << " total=" << (tOk ? "PASS" : "FAIL")
              << " empty=" << (eOk ? "PASS" : "FAIL")
              << " grundy=" << (gOk ? "PASS" : "FAIL")
              << " N/P consistency violations=" << R.consistencyViolations
              << " hashErrors=" << R.hashErrors << std::endl;
}

int main(int argc, char** argv) {
    int maxN = 6;
    int threadsReq = 0;
    if (argc > 1) maxN = std::atoi(argv[1]);
    if (argc > 2) threadsReq = std::atoi(argv[2]);
    if (maxN < 1 || maxN > 6) {
        std::cerr << "usage: treesize [max_n=6] [threads]  (this run covers n=1..6; n=7 is a memory-gated stretch)\n";
        return 2;
    }
    std::string pow2;
    if (!bigUintSelfTest(pow2)) {
        std::cerr << "BigUint self-test FAILED\n";
        return 1;
    }
    std::cout << "BigUint self-test PASS (2^127=" << pow2 << ")" << std::endl;
    std::cout << "Kyouen minimal winning-strategy tree sizes; max_n=" << maxN << std::endl;

    std::ofstream out("results.json", std::ios::trunc);
    if (!out) { std::cerr << "cannot open results.json\n"; return 1; }
    out << "{\n";
    bool first = true;
    auto wallStart = std::chrono::steady_clock::now();
    for (int n = 1; n <= maxN; ++n) {
        PerN R = processN(n, threadsReq);
        writeEntry(out, R, first);
        first = false;
    }
    double wall = std::chrono::duration<double>(std::chrono::steady_clock::now() - wallStart).count();
    out << "\n}\n";
    out.close();
    std::cout << "Wrote results.json; wall time for n=1.." << maxN << " = " << wall << "s" << std::endl;
    return 0;
}
