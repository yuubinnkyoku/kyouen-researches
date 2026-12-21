// Kyouen (q=4) pairing census.
//
// Implements, in one C++17 file:
//  T1 forbidden 4-set counts by the 4x4 determinant test,
//  T2 a LITERAL danger test (no precomputed quad table inside it; the
//     safety of U and U+{x} is tested by evaluating the determinant
//     on the fly for every 4-subset),
//  T3 the LITERAL criterion, exactly as stated in the brief,
//  T4/T5 lemma self-tests (static test == literal criterion),
//  T6 exhaustive zero-danger census by DFS with the PRUNING FACT,
//     always branching on the LARGEST-index unmatched point and
//     trying mates in DESCENDING index order,
//  T7 opening theory by memoized game search over safe positions,
//  T8 results.json.
//
// Determinant: for points p1..p4 the matrix M has rows
// [x*x+y*y, x, y, 1].  Subtracting row 1 from rows 2..4 (which does
// not change the determinant) and expanding along the last column
// (whose only nonzero entry is the 1 in row 1) reduces det(M), up to
// sign, to the 3x3 determinant of
//    [ s_i-s_1, x_i-x_1, y_i-y_1 ]   (i = 2,3,4),  s_i = x_i^2+y_i^2.
// The 4-set is forbidden iff this determinant is 0.  All arithmetic
// is exact integer arithmetic (values are tiny; long long is ample).

#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <chrono>
#include <climits>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <thread>
#include <unordered_map>
#include <utility>
#include <vector>

namespace {

// ---------------------------------------------------------------- board
struct Board {
    int n = 0;
    int N = 0;                       // n*n points
    std::vector<int> xs, ys, ss;     // ss[p] = x*x + y*y
    explicit Board(int n_) : n(n_), N(n_ * n_) {
        xs.resize(N); ys.resize(N); ss.resize(N);
        for (int p = 0; p < N; ++p) {
            int x = p % n, y = p / n;
            xs[p] = x; ys[p] = y; ss[p] = x * x + y * y;
        }
    }
    int idx(int x, int y) const { return x + n * y; }
};

inline bool forbiddenByDet(const Board& b, int a, int p2, int p3, int p4) {
    // det of the 3x3 reduction described in the header comment.
    long long ds2 = (long long)b.ss[p2] - b.ss[a];
    long long dx2 = (long long)b.xs[p2] - b.xs[a];
    long long dy2 = (long long)b.ys[p2] - b.ys[a];
    long long ds3 = (long long)b.ss[p3] - b.ss[a];
    long long dx3 = (long long)b.xs[p3] - b.xs[a];
    long long dy3 = (long long)b.ys[p3] - b.ys[a];
    long long ds4 = (long long)b.ss[p4] - b.ss[a];
    long long dx4 = (long long)b.xs[p4] - b.xs[a];
    long long dy4 = (long long)b.ys[p4] - b.ys[a];
    long long det3 = ds2 * (dx3 * dy4 - dx4 * dy3)
                   - dx2 * (ds3 * dy4 - ds4 * dy3)
                   + dy2 * (ds3 * dx4 - ds4 * dx3);
    return det3 == 0;
}

// Safety tested purely by the determinant, on the fly.
inline bool isSafeByDet(const Board& b, const int* pts, int m) {
    for (int i = 0; i < m; ++i)
        for (int j = i + 1; j < m; ++j)
            for (int k = j + 1; k < m; ++k)
                for (int l = k + 1; l < m; ++l)
                    if (forbiddenByDet(b, pts[i], pts[j], pts[k], pts[l]))
                        return false;
    return true;
}
inline bool isSafeByDet(const Board& b, const std::vector<int>& pts) {
    return isSafeByDet(b, pts.data(), (int)pts.size());
}

// All forbidden 4-sets, by the determinant over all 4-subsets (T1).
std::vector<std::array<int, 4>> allForbiddenQuads(const Board& b) {
    std::vector<std::array<int, 4>> out;
    int N = b.N;
    for (int i = 0; i < N; ++i)
        for (int j = i + 1; j < N; ++j)
            for (int k = j + 1; k < N; ++k)
                for (int l = k + 1; l < N; ++l)
                    if (forbiddenByDet(b, i, j, k, l))
                        out.push_back({i, j, k, l});
    return out;
}

// ------------------------------------------------- T2: literal danger test
// Zero-danger test exactly as in the LEMMA.  Inside this function no
// precomputed quad table is used anywhere: the forbidden sets T are
// enumerated by evaluating the determinant on every 4-subset of the
// board, U is built exactly as specified (pairs(p) deduplicated into
// U together with S0), and "U safe" / "U+{x} safe" are tested by
// evaluating the determinant on the fly for every 4-subset of U / U+{x}.
bool zeroDangerLiteral(const Board& b, const std::vector<int>& S0,
                       const std::vector<int>& mate) {
    const int N = b.N;
    std::vector<char> inS0(N, 0);
    for (int s : S0) inS0[s] = 1;

    int U[81];
    int Ux[82];
    bool inU[81];

    for (int a = 0; a < N; ++a)
        for (int c2 = a + 1; c2 < N; ++c2)
            for (int d = c2 + 1; d < N; ++d)
                for (int e = d + 1; e < N; ++e) {
                    if (!forbiddenByDet(b, a, c2, d, e)) continue;
                    const int T[4] = {a, c2, d, e};
                    for (int ti = 0; ti < 4; ++ti) {
                        int y = T[ti];
                        if (inS0[y]) continue;
                        int x = mate[y];
                        assert(x >= 0);
                        // Build U exactly as in the LEMMA.
                        int ulen = 0;
                        std::memset(inU, 0, (size_t)N);
                        auto addPoint = [&](int p) {
                            if (!inU[p]) { inU[p] = true; U[ulen++] = p; }
                        };
                        auto addPair = [&](int r) {
                            if (inS0[r]) return;          // pairs(p) = {} if p in S0
                            addPoint(r);
                            addPoint(mate[r]);
                        };
                        for (int s : S0) addPoint(s);
                        bool xInT = (x == T[0] || x == T[1] || x == T[2] || x == T[3]);
                        if (xInT) {
                            for (int r : T)
                                if (r != x && r != y) addPair(r);
                        } else {
                            for (int r : T)
                                if (r != y) addPair(r);
                        }
                        assert(!inU[x]);  // x is never an element of U
                        if (!isSafeByDet(b, U, ulen)) continue;
                        std::memcpy(Ux, U, sizeof(int) * (size_t)ulen);
                        Ux[ulen] = x;
                        if (isSafeByDet(b, Ux, ulen + 1))
                            return false;  // a DANGER (T,y)
                    }
                }
    return true;
}

// ---------------------------------------------- T3: literal criterion
// For every S = S0 + (union of ANY subset of M's pairs) that is safe,
// and every x not in S with S+{x} safe: S + {x, M(x)} must be safe.
bool literalPass(const Board& b, const std::vector<int>& S0,
                 const std::vector<int>& mate,
                 const std::vector<std::pair<int,int>>& pairs) {
    const int N = b.N;
    const int P = (int)pairs.size();

    int Slist[81];
    bool inS[81];
    int Sx[82];
    int SxM[83];

    int total = 1 << P;
    for (int mask = 0; mask < total; ++mask) {
        int len = 0;
        std::memset(inS, 0, (size_t)N);
        auto add = [&](int p) {
            if (!inS[p]) { inS[p] = true; Slist[len++] = p; }
        };
        for (int s : S0) add(s);
        for (int i = 0; i < P; ++i)
            if (mask & (1 << i)) {
                add(pairs[i].first);
                add(pairs[i].second);
            }
        if (!isSafeByDet(b, Slist, len)) continue;
        for (int x = 0; x < N; ++x) {
            if (inS[x]) continue;
            assert(mate[x] >= 0);  // x not in S0 (S0 subset of S), so x is free
            std::memcpy(Sx, Slist, sizeof(int) * (size_t)len);
            Sx[len] = x;
            if (!isSafeByDet(b, Sx, len + 1)) continue;
            std::memcpy(SxM, Sx, sizeof(int) * (size_t)(len + 1));
            SxM[len + 1] = mate[x];
            if (!isSafeByDet(b, SxM, len + 2)) return false;
        }
    }
    return true;
}

// Pairs (as sorted index pairs) and mate array from a mate array.
std::vector<std::pair<int,int>> pairsFromMate(const Board& b,
                                              const std::vector<int>& S0,
                                              const std::vector<int>& mate) {
    std::vector<char> inS0(b.N, 0);
    for (int s : S0) inS0[s] = 1;
    std::vector<std::pair<int,int>> pairs;
    for (int p = 0; p < b.N; ++p)
        if (!inS0[p] && mate[p] > p) pairs.emplace_back(p, mate[p]);
    return pairs;
}

bool checkBothAgree(const Board& b, const std::vector<int>& S0,
                    const std::vector<int>& mate, long long& agreements) {
    bool st = zeroDangerLiteral(b, S0, mate);
    auto pairs = pairsFromMate(b, S0, mate);
    bool lit = literalPass(b, S0, mate, pairs);
    if (st == lit) { ++agreements; return true; }
    return false;
}

// ------------------------------------------------------- census (T6)
// Context for the census.  The forbidden quads (found by the
// determinant test) are listed once per case and indexed by point;
// they are used only to *enumerate candidate dangers* (T, y)
// efficiently.  The safety of U and U+{x} inside every census
// danger evaluation below is tested exactly as in T2: by evaluating
// the determinant on the fly for every 4-subset, with no quad-table
// lookup.  The census uses the PRUNING FACT to evaluate a danger
// as soon as the mates it depends on are all known.
struct CensusContext {
    Board board;
    std::vector<int> S0pts;
    std::vector<char> inS0;
    std::vector<std::array<int,4>> quads;
    std::vector<std::vector<int>> quadsByPoint;
    explicit CensusContext(int n, std::vector<int> s0)
        : board(n), S0pts(std::move(s0)) {
        int N = board.N;
        inS0.assign(N, 0);
        for (int s : S0pts) inS0[s] = 1;
        quads = allForbiddenQuads(board);
        quadsByPoint.assign(N, {});
        for (int qi = 0; qi < (int)quads.size(); ++qi)
            for (int p : quads[qi]) quadsByPoint[p].push_back(qi);
    }
    int N() const { return board.N; }
};

// Danger test for one pair (T, y): U is built exactly as in the
// LEMMA (as a bitmask used only as a set representation, then
// listed), and "U safe" / "U+{x} safe" are tested by evaluating
// the determinant on the fly for every 4-subset.  Caller guarantees
// the danger is evaluable (y matched, and every r in T\{y} in S0
// or matched) -- by the PRUNING FACT its truth value then never
// changes as the matching is completed.
inline bool isDangerCensus(const CensusContext& ctx, const std::vector<int>& mate,
                           const std::array<int,4>& T, int y) {
    int x = mate[y];
    uint32_t mask = 0;
    for (int s : ctx.S0pts) mask |= (1u << s);
    bool xInT = (x == T[0] || x == T[1] || x == T[2] || x == T[3]);
    for (int r : T) {
        if (xInT) { if (r == x || r == y) continue; }
        else      { if (r == y) continue; }
        if (ctx.inS0[r]) continue;
        mask |= (1u << r);
        mask |= (1u << mate[r]);
    }
    assert(!(mask & (1u << x)));
    int pts[26];
    int m = 0;
    for (int p = 0; p < ctx.N(); ++p)
        if (mask & (1u << p)) pts[m++] = p;
    if (!isSafeByDet(ctx.board, pts, m)) return false;
    pts[m++] = x;
    return isSafeByDet(ctx.board, pts, m);
}

// After the assignment mate[p]=q, mate[q]=p, check every danger
// (T,y) that this assignment could have made evaluable: exactly the
// dangers whose T contains p or q (p/q is y or one of the r in
// T\{y}; before this assignment that point was unmatched, so the
// danger could not have been evaluable earlier, and by the PRUNING
// FACT its truth value will never change later).  Returns true iff
// some such danger exists, i.e. the current partial matching is dead.
inline bool dangerDueToAssignment(const CensusContext& ctx,
                                  const std::vector<int>& mate, int p, int q) {
    auto checkQuad = [&](int qi) -> bool {
        const auto& T = ctx.quads[qi];
        for (int y : T) {
            if (ctx.inS0[y]) continue;
            if (mate[y] < 0) continue;              // y unmatched
            bool evaluable = true;
            for (int r : T) {
                if (r == y || ctx.inS0[r]) continue;
                if (mate[r] < 0) { evaluable = false; break; }
            }
            if (!evaluable) continue;
            if (isDangerCensus(ctx, mate, T, y)) return true;
        }
        return false;
    };
    for (int qi : ctx.quadsByPoint[p])
        if (checkQuad(qi)) return true;
    for (int qi : ctx.quadsByPoint[q]) {
        const auto& T = ctx.quads[qi];
        if (T[0] == p || T[1] == p || T[2] == p || T[3] == p) continue;  // already done
        if (checkQuad(qi)) return true;
    }
    return false;
}

struct CensusSearch {
    const CensusContext& ctx;
    std::vector<int> mate;   // -1 in S0, -2 unmatched free, >=0 matched partner
    long long nodes = 0;
    long long solutions = 0;
    std::vector<std::vector<std::pair<int,int>>> stored;
    long long storedCap = LLONG_MAX;
    bool progress = false;
    std::chrono::steady_clock::time_point t0;

    CensusSearch(const CensusContext& c, std::vector<int> mateInit,
                 long long cap, bool prog)
        : ctx(c), mate(std::move(mateInit)), storedCap(cap), progress(prog) {
        t0 = std::chrono::steady_clock::now();
    }

    int largestUnmatched() const {
        for (int p = ctx.N() - 1; p >= 0; --p)
            if (!ctx.inS0[p] && mate[p] == -2) return p;
        return -1;
    }

    // countEntry=false only for a parallel task root (already counted
    // during task generation), so the total node count over task
    // generation + workers equals the sequential DFS call count.
    void dfs(bool countEntry) {
        if (countEntry) {
            ++nodes;
            if (progress && (nodes & 0xFFFFF) == 0) {
                double el = std::chrono::duration<double>(
                    std::chrono::steady_clock::now() - t0).count();
                std::cerr << "  [progress] nodes=" << nodes
                          << " solutions=" << solutions
                          << " elapsed=" << std::fixed << std::setprecision(1)
                          << el << "s\n";
            }
        }
        int a = largestUnmatched();
        if (a < 0) {
            ++solutions;
            if ((long long)stored.size() < storedCap) {
                std::vector<std::pair<int,int>> pairs;
                for (int p = 0; p < ctx.N(); ++p)
                    if (!ctx.inS0[p] && mate[p] > p) pairs.emplace_back(p, mate[p]);
                stored.push_back(std::move(pairs));
            }
            return;
        }
        const int N = ctx.N();
        for (int b = N - 1; b >= 0; --b) {           // mates in DESCENDING order
            if (b == a || ctx.inS0[b] || mate[b] != -2) continue;
            mate[a] = b; mate[b] = a;
            if (!dangerDueToAssignment(ctx, mate, a, b)) dfs(true);
            mate[a] = -2; mate[b] = -2;
        }
    }
};

struct CensusResult {
    long long count = 0;
    long long nodes = 0;
    double seconds = 0.0;
    std::vector<std::vector<std::pair<int,int>>> examples;  // point-index pairs
};

int autoThreads() {
    unsigned hc = std::thread::hardware_concurrency();
    int t = hc == 0 ? 4 : (int)hc;
    if (t > 16) t = 16;
    if (t < 1) t = 1;
    return t;
}

CensusResult runCensus(int n, const std::vector<int>& S0, int threadsOpt,
                       int prefixOpt, bool progress) {
    // threadsOpt <= 0: auto.  prefixOpt < 0: auto.
    int N = n * n;
    CensusContext ctx(n, S0);
    int freeCount = 0;
    for (int p = 0; p < N; ++p) if (!ctx.inS0[p]) ++freeCount;
    int freePairs = freeCount / 2;

    int threads = threadsOpt > 0 ? threadsOpt : autoThreads();
    int prefixPairs;
    if (prefixOpt >= 0) prefixPairs = std::min(prefixOpt, freePairs);
    else if (threads <= 1) prefixPairs = 0;
    else if (freePairs >= 12) prefixPairs = 4;
    else if (freePairs >= 8) prefixPairs = 3;
    else prefixPairs = 0;

    // Stored-example caps: full storage for n=3 (spec: full list);
    // bounded storage otherwise (counting is unaffected).
    long long perTaskCap = (n == 3) ? LLONG_MAX : 1000LL;

    auto start = std::chrono::steady_clock::now();

    // --- sequential prefix expansion (same branching order) -> tasks
    std::vector<int> mate0(N);
    for (int p = 0; p < N; ++p) mate0[p] = ctx.inS0[p] ? -1 : -2;
    std::vector<std::vector<int>> tasks;
    long long prefixNodes = 0;
    {
        std::vector<int> mate = mate0;
        std::function<void(int)> gen = [&](int assignedPairs) {
            ++prefixNodes;
            if (assignedPairs >= prefixPairs) { tasks.push_back(mate); return; }
            int a = -1;
            for (int p = N - 1; p >= 0; --p)
                if (!ctx.inS0[p] && mate[p] == -2) { a = p; break; }
            if (a < 0) { tasks.push_back(mate); return; }
            for (int b = N - 1; b >= 0; --b) {
                if (b == a || ctx.inS0[b] || mate[b] != -2) continue;
                mate[a] = b; mate[b] = a;
                if (!dangerDueToAssignment(ctx, mate, a, b)) gen(assignedPairs + 1);
                mate[a] = -2; mate[b] = -2;
            }
        };
        gen(0);
    }

    CensusResult res;
    struct TaskOut {
        long long nodes = 0, solutions = 0;
        std::vector<std::vector<std::pair<int,int>>> examples;
    };
    std::vector<TaskOut> outs(tasks.size());
    if (!tasks.empty()) {
        std::atomic<size_t> nextTask(0);
        auto worker = [&]() {
            for (;;) {
                size_t ti = nextTask.fetch_add(1, std::memory_order_relaxed);
                if (ti >= tasks.size()) break;
                CensusSearch s(ctx, tasks[ti], perTaskCap, progress && threads == 1);
                s.dfs(false);
                outs[ti].nodes = s.nodes;
                outs[ti].solutions = s.solutions;
                outs[ti].examples = std::move(s.stored);
            }
        };
        if (threads <= 1 || tasks.size() == 1) {
            worker();
        } else {
            std::vector<std::thread> pool;
            int nw = std::min<long long>(threads, (long long)tasks.size());
            for (int i = 0; i < nw; ++i) pool.emplace_back(worker);
            for (auto& th : pool) th.join();
        }
    }

    res.nodes = prefixNodes;
    for (auto& o : outs) {
        res.nodes += o.nodes;
        res.count += o.solutions;
        for (auto& e : o.examples) res.examples.push_back(std::move(e));
    }
    res.seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start).count();

    // Canonical (sorted) order of the stored examples, independent of
    // thread scheduling / task completion order.
    std::sort(res.examples.begin(), res.examples.end());
    res.examples.erase(std::unique(res.examples.begin(), res.examples.end()),
                       res.examples.end());
    if (n != 3 && (long long)res.examples.size() > 1000)
        res.examples.resize(1000);
    return res;
}

// ---------------------------------------------------- game solver (T7)
struct GameSolver {
    Board board;
    std::vector<uint32_t> quadMasksAll;
    std::vector<std::vector<uint32_t>> quadMasksByPoint;
    std::unordered_map<uint32_t, unsigned char> memo;

    explicit GameSolver(int n) : board(n) {
        auto quads = allForbiddenQuads(board);
        quadMasksByPoint.assign(board.N, {});
        for (auto& q : quads) {
            uint32_t m = (1u << q[0]) | (1u << q[1]) | (1u << q[2]) | (1u << q[3]);
            quadMasksAll.push_back(m);
            for (int p : q) quadMasksByPoint[p].push_back(m);
        }
        memo.reserve(300000);
        memo.max_load_factor(0.7f);
    }
    bool safeMask(uint32_t mask) const {
        for (uint32_t qm : quadMasksAll)
            if ((qm & mask) == qm) return false;
        return true;
    }
    bool safeAfterAdd(uint32_t mask, int p) const {
        uint32_t nm = mask | (1u << p);
        for (uint32_t qm : quadMasksByPoint[p])
            if ((qm & nm) == qm) return false;
        return true;
    }
    // true iff the player to move from safe position `mask` wins (N).
    bool win(uint32_t mask) {
        auto it = memo.find(mask);
        if (it != memo.end()) return it->second != 0;
        bool w = false;
        for (int p = 0; p < board.N; ++p) {
            if (mask & (1u << p)) continue;
            if (!safeAfterAdd(mask, p)) continue;
            if (!win(mask | (1u << p))) { w = true; break; }
        }
        memo[mask] = w ? 1 : 0;
        return w;
    }
};

// Maximum matching size in a general graph by DP over subsets
// (V <= 24 here, so at most 2^24 states).  dp[mask] = size of a
// maximum matching inside the vertex set `mask`, computed in
// increasing mask order (removing bits lowers the numeric value).
int maxMatchingSizeDP(const std::vector<uint32_t>& adjMask, int V) {
    int SZ = 1 << V;
    std::vector<unsigned char> dp((size_t)SZ, 0);
    for (int mask = 1; mask < SZ; ++mask) {
        int i = __builtin_ctz((unsigned)mask);
        int withoutI = mask ^ (1 << i);
        unsigned char best = dp[(size_t)withoutI];
        int maxPossible = __builtin_popcount((unsigned)mask) / 2;
        if (best < maxPossible) {
            uint32_t cand = adjMask[(size_t)i] & (uint32_t)withoutI;
            while (cand) {
                unsigned j = __builtin_ctz(cand);
                unsigned char c = (unsigned char)(dp[(size_t)(withoutI ^ (1 << (int)j))] + 1);
                if (c > best) { best = c; if (best >= maxPossible) break; }
                cand &= cand - 1;
            }
        }
        dp[(size_t)mask] = best;
    }
    return dp[(size_t)SZ - 1];
}

// ---------------------------------------------------------------- JSON
std::string pointJson(const Board& b, int p) {
    std::ostringstream os;
    os << "[" << b.xs[p] << "," << b.ys[p] << "]";
    return os.str();
}
std::string pointsJson(const Board& b, const std::vector<int>& pts) {
    std::ostringstream os;
    os << "[";
    for (size_t i = 0; i < pts.size(); ++i) {
        if (i) os << ",";
        os << pointJson(b, pts[i]);
    }
    os << "]";
    return os.str();
}
std::string coordJson(int x, int y) {
    std::ostringstream os;
    os << "[" << x << "," << y << "]";
    return os.str();
}
std::string examplesJson(const Board& b,
                         const std::vector<std::vector<std::pair<int,int>>>& exs) {
    std::ostringstream os;
    os << "[";
    for (size_t i = 0; i < exs.size(); ++i) {
        if (i) os << ",";
        os << "[";
        for (size_t j = 0; j < exs[i].size(); ++j) {
            if (j) os << ",";
            os << "[" << pointJson(b, exs[i][j].first) << ","
               << pointJson(b, exs[i][j].second) << "]";
        }
        os << "]";
    }
    os << "]";
    return os.str();
}
std::string fmtSeconds(double s) {
    std::ostringstream os;
    os << std::fixed << std::setprecision(6) << s;
    return os.str();
}

void dieMismatch(const std::string& what, long long got, long long expected) {
    std::cerr << "FATAL: " << what << ": got " << got
              << ", expected " << expected << "\n";
    std::exit(1);
}

}  // namespace

int main(int argc, char** argv) {
    // ---- optional diagnostic flags (default run needs no arguments)
    int threadsOpt = 0;      // <=0: auto
    int prefixOpt = -1;      // <0: auto
    bool progress = false;
    bool censusOne = false;
    int coN = 5, coX = 2, coY = 2;
    for (int i = 1; i < argc; ++i) {
        std::string a = argv[i];
        if (a.rfind("--threads=", 0) == 0) threadsOpt = std::atoi(a.c_str() + 10);
        else if (a.rfind("--prefix=", 0) == 0) prefixOpt = std::atoi(a.c_str() + 9);
        else if (a == "--progress") progress = true;
        else if (a == "--census-one") censusOne = true;
        else if (a.rfind("--n=", 0) == 0) coN = std::atoi(a.c_str() + 4);
        else if (a.rfind("--x=", 0) == 0) coX = std::atoi(a.c_str() + 4);
        else if (a.rfind("--y=", 0) == 0) coY = std::atoi(a.c_str() + 4);
        else {
            std::cerr << "unknown argument: " << a << "\n";
            return 2;
        }
    }

    if (censusOne) {
        std::vector<int> S0;
        if (!(coX < 0 && coY < 0)) {
            Board b(coN);
            S0 = {b.idx(coX, coY)};
        }
        CensusResult r = runCensus(coN, S0, threadsOpt, prefixOpt, true);
        std::cout << "census n=" << coN << " S0points=";
        for (int s : S0) std::cout << s << " ";
        std::cout << "\nzero_danger=" << r.count << " nodes=" << r.nodes
                  << " seconds=" << fmtSeconds(r.seconds)
                  << " stored_examples=" << r.examples.size() << "\n";
        return 0;
    }

    auto tAll0 = std::chrono::steady_clock::now();
    int threadsUsed = threadsOpt > 0 ? threadsOpt : autoThreads();
    std::cout << "threads=" << threadsUsed << "\n";

    // ------------------------------------------------------------- T1
    std::cout << "[T1] forbidden counts by determinant ...\n";
    const long long expectedF[12] = {0,0,0,14,194,826,2491,6364,14564,29152,54441,95670};
    std::ostringstream forbiddenJson;
    forbiddenJson << "{";
    for (int n = 3; n <= 9; ++n) {
        Board b(n);
        long long cnt = 0;
        // Count directly over all 4-subsets (no list needed).
        for (int i = 0; i < b.N; ++i)
            for (int j = i + 1; j < b.N; ++j)
                for (int k = j + 1; k < b.N; ++k)
                    for (int l = k + 1; l < b.N; ++l)
                        if (forbiddenByDet(b, i, j, k, l)) ++cnt;
        std::cout << "  F_" << n << " = " << cnt << " (expected " << expectedF[n] << ")\n";
        if (cnt != expectedF[n]) dieMismatch("forbidden count n=" + std::to_string(n), cnt, expectedF[n]);
        if (n > 3) forbiddenJson << ",";
        forbiddenJson << "\"" << n << "\":" << cnt;
    }
    forbiddenJson << "}";

    // ------------------------------------------------------------- T4
    std::cout << "[T4] lemma self-test n=3 (all openings, all matchings) ...\n";
    long long st3Checked = 0, st3Agree = 0;
    {
        Board b(3);
        for (int c = 0; c < b.N; ++c) {
            std::vector<int> S0 = {c};
            std::vector<int> mate(b.N, -2);
            mate[c] = -1;
            std::function<void()> gen = [&]() {
                int a = -1;
                for (int p = 0; p < b.N; ++p) if (mate[p] == -2) { a = p; break; }
                if (a < 0) {
                    ++st3Checked;
                    if (!checkBothAgree(b, S0, mate, st3Agree)) {
                        std::cerr << "FATAL: T4 disagreement at c=" << c << "\n";
                        std::exit(1);
                    }
                    return;
                }
                for (int p = a + 1; p < b.N; ++p) {
                    if (mate[p] != -2) continue;
                    mate[a] = p; mate[p] = a;
                    gen();
                    mate[a] = -2; mate[p] = -2;
                }
            };
            gen();
        }
    }
    std::cout << "  checked=" << st3Checked << " agreements=" << st3Agree << "\n";
    if (st3Checked != 945 || st3Agree != 945)
        dieMismatch("T4 agreements", st3Agree, 945);

    // ------------------------------------------------------------- T5
    std::cout << "[T5] lemma self-test on random samples ...\n";
    struct SampleSpec { int n; std::vector<int> S0; std::string label; };
    std::vector<SampleSpec> sampleSpecs;
    {
        Board b5(5);
        sampleSpecs.push_back({4, {}, "n=4 S0={}"});
        sampleSpecs.push_back({5, {b5.idx(2,2)}, "n=5 S0={(2,2)}"});
        sampleSpecs.push_back({5, {b5.idx(0,0)}, "n=5 S0={(0,0)}"});
    }
    std::mt19937 rng(12345);
    std::ostringstream samplesJson;
    samplesJson << "[";
    bool firstSample = true;
    for (auto& spec : sampleSpecs) {
        Board b(spec.n);
        long long agree = 0;
        const int SAMPLED = 300;
        for (int s = 0; s < SAMPLED; ++s) {
            std::vector<char> inS0(b.N, 0);
            for (int p : spec.S0) inS0[p] = 1;
            std::vector<int> freePts;
            for (int p = 0; p < b.N; ++p) if (!inS0[p]) freePts.push_back(p);
            std::shuffle(freePts.begin(), freePts.end(), rng);
            std::vector<int> mate(b.N, -1);
            for (int p : spec.S0) mate[p] = -1;
            for (size_t i = 0; i + 1 < freePts.size(); i += 2) {
                mate[freePts[i]] = freePts[i + 1];
                mate[freePts[i + 1]] = freePts[i];
            }
            if (!checkBothAgree(b, spec.S0, mate, agree)) {
                std::cerr << "FATAL: T5 disagreement in " << spec.label << "\n";
                std::exit(1);
            }
        }
        std::cout << "  " << spec.label << ": sampled=" << SAMPLED
                  << " agreements=" << agree << "\n";
        if (agree != SAMPLED) dieMismatch("T5 agreements " + spec.label, agree, SAMPLED);
        if (!firstSample) samplesJson << ",";
        firstSample = false;
        samplesJson << "{\"n\":" << spec.n << ",\"S0\":" << pointsJson(b, spec.S0)
                    << ",\"sampled\":" << SAMPLED << ",\"agreements\":" << agree << "}";
    }
    samplesJson << "]";

    // ------------------------------------------------------------- T6
    std::cout << "[T6] exhaustive census (largest-index, descending mates) ...\n";
    struct CensusCase { int n; std::vector<int> S0; };
    std::vector<CensusCase> cases;
    {
        Board b3(3);
        for (int c = 0; c < b3.N; ++c) cases.push_back({3, {c}});
        cases.push_back({4, {}});
        Board b5(5);
        const int reps[6][2] = {{0,0},{1,0},{2,0},{1,1},{2,1},{2,2}};
        for (auto& r : reps) cases.push_back({5, {b5.idx(r[0], r[1])}});
    }
    std::ostringstream censusJson;
    censusJson << "[";
    bool firstCase = true;
    for (auto& cs : cases) {
        Board b(cs.n);
        CensusResult r = runCensus(cs.n, cs.S0, threadsOpt, prefixOpt, progress);
        // Verify every emitted example literally (independent check
        // of the fast census danger test, via T2/T3 code paths).
        for (auto& ex : r.examples) {
            std::vector<int> mate(b.N, -1);
            std::vector<char> seen(b.N, 0);
            for (int s : cs.S0) seen[s] = 1;
            for (auto& pr : ex) {
                if (seen[pr.first] || seen[pr.second] || mate[pr.first] != -1 || mate[pr.second] != -1) {
                    std::cerr << "FATAL: census example is not a matching on free points\n";
                    std::exit(1);
                }
                seen[pr.first] = seen[pr.second] = 1;
                mate[pr.first] = pr.second;
                mate[pr.second] = pr.first;
            }
            for (int p = 0; p < b.N; ++p)
                if (!seen[p]) { std::cerr << "FATAL: census example leaves a point unmatched\n"; std::exit(1); }
            if (!zeroDangerLiteral(b, cs.S0, mate)) {
                std::cerr << "FATAL: census example fails the literal danger test\n";
                std::exit(1);
            }
        }
        std::cout << "  n=" << cs.n << " S0=" << pointsJson(b, cs.S0)
                  << " zero_danger=" << r.count << " nodes=" << r.nodes
                  << " seconds=" << fmtSeconds(r.seconds)
                  << " examples_emitted=" << r.examples.size() << "\n";
        if (!firstCase) censusJson << ",";
        firstCase = false;
        censusJson << "{\"n\":" << cs.n
                   << ",\"S0\":" << pointsJson(b, cs.S0)
                   << ",\"zero_danger_matchings\":" << r.count
                   << ",\"nodes\":" << r.nodes
                   << ",\"seconds\":" << fmtSeconds(r.seconds)
                   << ",\"complete\":true"
                   << ",\"examples\":" << examplesJson(b, r.examples) << "}";
    }
    censusJson << "]";

    // ------------------------------------------------------------- T7
    std::cout << "[T7] opening theory (memoized game search) ...\n";
    struct OpeningSpec { int n; int c; };
    std::vector<OpeningSpec> openings;
    {
        Board b3(3);
        for (int c = 0; c < b3.N; ++c) openings.push_back({3, c});
        Board b5(5);
        const int reps[6][2] = {{0,0},{1,0},{2,0},{1,1},{2,1},{2,2}};
        for (auto& r : reps) openings.push_back({5, b5.idx(r[0], r[1])});
    }
    std::ostringstream openingJson;
    openingJson << "[";
    bool firstOpening = true;
    // One solver per board size; the memo (position -> N/P) is shared
    // across openings of the same size, since win(mask) does not
    // depend on which opening is being studied.
    GameSolver solver3(3), solver5(5);
    for (auto& op : openings) {
        Board b(op.n);
        GameSolver& solver = (op.n == 3) ? solver3 : solver5;
        int c = op.c;
        uint32_t rootMask = (1u << c);
        bool rootIsN = solver.win(rootMask);

        std::vector<int> verts;             // free points, ascending index
        std::vector<int> vIndex(b.N, -1);
        for (int p = 0; p < b.N; ++p)
            if (p != c) { vIndex[p] = (int)verts.size(); verts.push_back(p); }
        int V = (int)verts.size();

        std::vector<uint32_t> adjMask(V, 0);
        std::vector<int> degree(V, 0);
        long long edgeCount = 0;
        for (int i = 0; i < V; ++i) {
            for (int j = i + 1; j < V; ++j) {
                int x = verts[i], y = verts[j];
                uint32_t mask = rootMask | (1u << x) | (1u << y);
                if (!solver.safeMask(mask)) continue;      // unsafe: not a P-position
                if (!solver.win(mask)) {                   // {c,x,y} is P
                    adjMask[i] |= (1u << j);
                    adjMask[j] |= (1u << i);
                    degree[i]++; degree[j]++;
                    ++edgeCount;
                }
            }
        }
        std::vector<int> degreesDesc = degree;
        std::sort(degreesDesc.begin(), degreesDesc.end(), std::greater<int>());
        long long degSum = 0;
        for (int d : degree) degSum += d;
        assert(degSum == 2 * edgeCount);

        int maxMatch = maxMatchingSizeDP(adjMask, V);
        bool perfect = (maxMatch == V / 2);

        std::vector<int> deg0;
        for (int i = 0; i < V; ++i) if (degree[i] == 0) deg0.push_back(verts[i]);

        std::cout << "  n=" << op.n << " c=" << coordJson(b.xs[c], b.ys[c])
                  << " root_is_N=" << (rootIsN ? "true" : "false")
                  << " p_pair_edges=" << edgeCount
                  << " max_matching=" << maxMatch
                  << " perfect=" << (perfect ? "true" : "false")
                  << " degree0=" << deg0.size() << "\n";

        if (!firstOpening) openingJson << ",";
        firstOpening = false;
        openingJson << "{\"n\":" << op.n
                    << ",\"c\":" << coordJson(b.xs[c], b.ys[c])
                    << ",\"root_is_N\":" << (rootIsN ? "true" : "false")
                    << ",\"p_pair_edges\":" << edgeCount
                    << ",\"degrees_desc\":[";
        for (size_t i = 0; i < degreesDesc.size(); ++i) {
            if (i) openingJson << ",";
            openingJson << degreesDesc[i];
        }
        openingJson << "]"
                    << ",\"max_matching\":" << maxMatch
                    << ",\"perfect_matching_exists\":" << (perfect ? "true" : "false")
                    << ",\"degree0_points\":" << pointsJson(b, deg0)
                    << "}";
    }
    openingJson << "]";

    // ------------------------------------------------------------- T8
    std::ostringstream out;
    out << "{\n"
        << "\"forbidden_counts\":" << forbiddenJson.str() << ",\n"
        << "\"selftest_n3\":{\"openings\":9,\"matchings_checked\":" << st3Checked
        << ",\"agreements\":" << st3Agree << "},\n"
        << "\"selftest_samples\":" << samplesJson.str() << ",\n"
        << "\"census\":" << censusJson.str() << ",\n"
        << "\"opening_theory\":" << openingJson.str() << "\n"
        << "}\n";
    {
        std::ofstream f("results.json");
        if (!f) { std::cerr << "FATAL: cannot write results.json\n"; return 1; }
        f << out.str();
    }
    double totalSeconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - tAll0).count();
    std::cout << "Wrote results.json. Total seconds=" << fmtSeconds(totalSeconds) << "\n";
    return 0;
}
