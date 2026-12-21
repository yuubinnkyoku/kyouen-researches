// verify_flat.cpp
//
// Independent flat (non-DFS, from-scratch) verification of the layer counts.
//
// Enumerates ALL k-subsets of B_n in lexicographic order (no DFS, no incremental
// propagation of bad masks, no pruning) and for every k-subset computes from scratch
//
//     badMask(S) = OR over all C(k,3) triples T subset S of bad[T]
//
// where bad[T] is the bitmask of points x such that T + {x} is a forbidden 4-set.
// (bad[T] contains every orientation of each forbidden 4-set, so a subset S is safe
// iff badMask(S) & S_mask == 0.)
//
// For safe k-subsets it adds popcount(above[max(S)+1] & ~badMask(S)) to layer[k+1]
// and counts the number of safe k-subsets itself (which must equal layer[k]).
//
// The forbidden 4-sets are enumerated here independently with the same exact
// integer determinant test (translated 3x3 form).
//
// Usage: verify_flat <n> <k> <threads>      (k = 4, 5, 6 or 7)
// K = 7 added by the orchestrator (2026-12-19): identical loop nest, one level deeper; n > 8 dispatch only.
// Output: n=.. k=.. total_k_subsets=.. safe_k_subsets=.. layer_next=.. elapsed_seconds=..

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <iostream>
#include <string>
#include <thread>
#include <vector>

using namespace std;
using u64 = uint64_t;
using u128 = unsigned __int128;

template <typename Mask>
struct MaskOps;
template <>
struct MaskOps<u64> {
    static inline int popcount(u64 x) { return __builtin_popcountll(x); }
};
template <>
struct MaskOps<u128> {
    static inline int popcount(u128 x) {
        return __builtin_popcountll((u64)x) + __builtin_popcountll((u64)(x >> 64));
    }
};

template <typename Mask>
struct FlatTables {
    int n, N;
    uint64_t forbidden = 0;
    vector<uint32_t> C2, C3;
    vector<Mask> bad;
    vector<Mask> above;

    explicit FlatTables(int n_) : n(n_), N(n_ * n_) {
        C2.resize(N + 1);
        C3.resize(N + 1);
        for (int i = 0; i <= N; ++i) {
            C2[i] = (uint32_t)((long long)i * (i - 1) / 2);
            C3[i] = (uint32_t)((long long)i * (i - 1) * (i - 2) / 6);
        }
        above.assign(N + 1, Mask(0));
        Mask acc = 0;
        for (int i = N - 1; i >= 0; --i) {
            acc |= (Mask(1) << i);
            above[i] = acc;
        }
        bad.assign((size_t)C3[N], Mask(0));
        vector<long long> xs(N), ys(N), qs(N);
        for (int p = 0; p < N; ++p) {
            int x = p % n, y = p / n;
            xs[p] = x;
            ys[p] = y;
            qs[p] = (long long)x * x + (long long)y * y;
        }
        for (int a = 0; a < N - 3; ++a) {
            long long xa = xs[a], ya = ys[a], qa = qs[a];
            for (int b = a + 1; b < N - 2; ++b) {
                long long dx1 = xs[b] - xa, dy1 = ys[b] - ya, dq1 = qs[b] - qa;
                uint32_t c2b = C2[b];
                for (int c = b + 1; c < N - 1; ++c) {
                    long long dx2 = xs[c] - xa, dy2 = ys[c] - ya, dq2 = qs[c] - qa;
                    for (int d = c + 1; d < N; ++d) {
                        long long dx3 = xs[d] - xa, dy3 = ys[d] - ya, dq3 = qs[d] - qa;
                        long long det = dq1 * (dx2 * dy3 - dy2 * dx3)
                                      - dx1 * (dq2 * dy3 - dy2 * dq3)
                                      + dy1 * (dq2 * dx3 - dx2 * dq3);
                        if (det == 0) {
                            ++forbidden;
                            bad[C3[c] + c2b + (uint32_t)a] |= (Mask(1) << d);
                            bad[C3[d] + c2b + (uint32_t)a] |= (Mask(1) << c);
                            bad[C3[d] + C2[c] + (uint32_t)a] |= (Mask(1) << b);
                            bad[C3[d] + C2[c] + (uint32_t)b] |= (Mask(1) << a);
                        }
                    }
                }
            }
        }
    }
};

struct Counters {
    uint64_t safe = 0;
    uint64_t next = 0;
};

template <typename Mask, int K>
static inline void eval_leaf(const FlatTables<Mask>& T, const int* e, Counters& c) {
    const uint32_t* C2 = T.C2.data();
    const uint32_t* C3 = T.C3.data();
    const Mask* bad = T.bad.data();
    Mask bm = 0;
    for (int i = 0; i < K - 2; ++i) {
        for (int j = i + 1; j < K - 1; ++j) {
            for (int k = j + 1; k < K; ++k) {
                bm |= bad[C3[e[k]] + C2[e[j]] + (uint32_t)e[i]];
            }
        }
    }
    Mask sm = 0;
    for (int i = 0; i < K; ++i) sm |= (Mask(1) << e[i]);
    if ((bm & sm) == 0) {
        c.safe += 1;
        c.next += (uint64_t)MaskOps<Mask>::popcount(T.above[e[K - 1] + 1] & ~bm);
    }
}

template <typename Mask, int K>
static void flat_parallel(const FlatTables<Mask>& T, int threads, Counters& out, double& secs) {
    const int N = T.N;
    atomic<int> nextA(0);
    vector<Counters> results(threads);
    auto t0 = chrono::steady_clock::now();
    vector<thread> workers;
    for (int tid = 0; tid < threads; ++tid) {
        workers.emplace_back([&, tid]() {
            Counters c;
            while (true) {
                int a = nextA.fetch_add(1, memory_order_relaxed);
                if (a > N - K) break;
                if constexpr (K == 4) {
                    for (int b = a + 1; b <= N - 3; ++b)
                        for (int cc = b + 1; cc <= N - 2; ++cc)
                            for (int d = cc + 1; d <= N - 1; ++d) {
                                int e[4] = {a, b, cc, d};
                                eval_leaf<Mask, 4>(T, e, c);
                            }
                } else if constexpr (K == 5) {
                    for (int b = a + 1; b <= N - 4; ++b)
                        for (int cc = b + 1; cc <= N - 3; ++cc)
                            for (int d = cc + 1; d <= N - 2; ++d)
                                for (int ee = d + 1; ee <= N - 1; ++ee) {
                                    int e[5] = {a, b, cc, d, ee};
                                    eval_leaf<Mask, 5>(T, e, c);
                                }
                } else if constexpr (K == 6) {
                    for (int b = a + 1; b <= N - 5; ++b)
                        for (int cc = b + 1; cc <= N - 4; ++cc)
                            for (int d = cc + 1; d <= N - 3; ++d)
                                for (int ee = d + 1; ee <= N - 2; ++ee)
                                    for (int f = ee + 1; f <= N - 1; ++f) {
                                        int e[6] = {a, b, cc, d, ee, f};
                                        eval_leaf<Mask, 6>(T, e, c);
                                    }
                }
                if constexpr (K == 7) {
                    for (int b = a + 1; b <= N - 6; ++b)
                        for (int cc = b + 1; cc <= N - 5; ++cc)
                            for (int d = cc + 1; d <= N - 4; ++d)
                                for (int ee = d + 1; ee <= N - 3; ++ee)
                                    for (int f = ee + 1; f <= N - 2; ++f)
                                        for (int gg = f + 1; gg <= N - 1; ++gg) {
                                            int e[7] = {a, b, cc, d, ee, f, gg};
                                            eval_leaf<Mask, 7>(T, e, c);
                                        }
                }
            }
            results[tid] = c;
        });
    }
    for (auto& th : workers) th.join();
    secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    out.safe = 0;
    out.next = 0;
    for (auto& c : results) {
        out.safe += c.safe;
        out.next += c.next;
    }
}

int main(int argc, char** argv) {
    if (argc < 4) {
        cerr << "usage: " << argv[0] << " <n> <k> <threads>   (k in {4,5,6})\n";
        return 2;
    }
    int n = atoi(argv[1]);
    int k = atoi(argv[2]);
    int threads = atoi(argv[3]);
    if (n < 1 || n > 11 || (k < 4 || k > 7) || threads < 1) return 2;
    Counters c;
    double secs = 0.0;
    uint64_t forbidden = 0;
    if (n <= 8) {
        FlatTables<u64> T(n);
        forbidden = T.forbidden;
        if (k == 4) flat_parallel<u64, 4>(T, threads, c, secs);
        else if (k == 5) flat_parallel<u64, 5>(T, threads, c, secs);
        else flat_parallel<u64, 6>(T, threads, c, secs);
    } else {
        FlatTables<u128> T(n);
        forbidden = T.forbidden;
        if (k == 4) flat_parallel<u128, 4>(T, threads, c, secs);
        else if (k == 5) flat_parallel<u128, 5>(T, threads, c, secs);
        else if (k == 6) flat_parallel<u128, 6>(T, threads, c, secs);
        else flat_parallel<u128, 7>(T, threads, c, secs);
    }
    cout << "verify_flat n=" << n << " k=" << k << " threads=" << threads
         << " forbidden_4sets=" << forbidden
         << " safe_k_subsets=" << c.safe
         << " layer_next=" << c.next << " elapsed_seconds=" << secs << endl;
    return 0;
}
