// Full zero-pruning ascending DFS over ALL safe subsets of standard n x n (n <= 8, q = 4).
// Uses exact integer 4x4 determinant (collinear or cocircular) and uint64_t bitboards.
// Emits exact layer counts N_k, maximal counts M_k, canonical D4 orbit masks,
// stabilizer/symmetry distributions, and order-independent SHA-256 digests.
//
// Build: g++ -O3 -std=c++20 -march=native -pthread enum_n7_maximal.cpp -o enum_n7_maximal
// Usage: ./enum_n7_maximal <n> [out_dir] [threads]

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

namespace fs = std::filesystem;

static inline int64_t det3(
    int64_t a00, int64_t a01, int64_t a02,
    int64_t a10, int64_t a11, int64_t a12,
    int64_t a20, int64_t a21, int64_t a22) {
    return a00 * (a11 * a22 - a12 * a21)
         - a01 * (a10 * a22 - a12 * a20)
         + a02 * (a10 * a21 - a11 * a20);
}

static inline bool is_forbidden4(int n, int a, int b, int c, int d) {
    int64_t x0 = a % n, y0 = a / n, z0 = x0 * x0 + y0 * y0;
    int64_t x1 = b % n, y1 = b / n, z1 = x1 * x1 + y1 * y1;
    int64_t x2 = c % n, y2 = c / n, z2 = x2 * x2 + y2 * y2;
    int64_t x3 = d % n, y3 = d / n, z3 = x3 * x3 + y3 * y3;
    return det3(
        z1 - z0, x1 - x0, y1 - y0,
        z2 - z0, x2 - x0, y2 - y0,
        z3 - z0, x3 - x0, y3 - y0) == 0;
}

static inline size_t triple_idx(int a, int b, int c) {
    // requires 0 <= a < b < c
    return static_cast<size_t>(c) * (c - 1) * (c - 2) / 6
         + static_cast<size_t>(b) * (b - 1) / 2
         + static_cast<size_t>(a);
}

// D4 group on {0..n-1}^2:
// 0: id     (x, y)
// 1: r90    (n-1-y, x)
// 2: r180   (n-1-x, n-1-y)
// 3: r270   (y, n-1-x)
// 4: flipX  (n-1-x, y)
// 5: flipY  (x, n-1-y)
// 6: diag   (y, x)
// 7: anti   (n-1-y, n-1-x)

struct Board {
    int n = 0;
    int N = 0;
    uint64_t all_bits = 0;
    uint64_t forb_count = 0;
    std::array<std::array<uint64_t, 64>, 64> adj_mask{};
    std::vector<uint64_t> fourth_mask;
    std::array<std::array<int, 64>, 8> d4_perm{};

    explicit Board(int n_) : n(n_), N(n_ * n_) {
        all_bits = (N == 64) ? ~0ULL : ((1ULL << N) - 1ULL);
        size_t nt = static_cast<size_t>(N) * (N - 1) * (N - 2) / 6;
        fourth_mask.assign(nt, 0ULL);

        for (int a = 0; a < N; ++a) {
            for (int b = a + 1; b < N; ++b) {
                for (int c = b + 1; c < N; ++c) {
                    uint64_t m = 0;
                    for (int d = 0; d < N; ++d) {
                        if (d == a || d == b || d == c) continue;
                        if (is_forbidden4(n, a, b, c, d)) {
                            m |= (1ULL << d);
                            if (d > c) ++forb_count;
                        }
                    }
                    if (m) {
                        fourth_mask[triple_idx(a, b, c)] = m;
                        adj_mask[a][b] |= (1ULL << c);
                        adj_mask[b][a] |= (1ULL << c);
                        adj_mask[a][c] |= (1ULL << b);
                        adj_mask[c][a] |= (1ULL << b);
                        adj_mask[b][c] |= (1ULL << a);
                        adj_mask[c][b] |= (1ULL << a);
                    }
                }
            }
        }

        for (int g = 0; g < 8; ++g) {
            for (int p = 0; p < N; ++p) {
                int x = p % n, y = p / n;
                int nx = x, ny = y;
                switch (g) {
                    case 0: nx = x;         ny = y;         break;
                    case 1: nx = n - 1 - y; ny = x;         break;
                    case 2: nx = n - 1 - x; ny = n - 1 - y; break;
                    case 3: nx = y;         ny = n - 1 - x; break;
                    case 4: nx = n - 1 - x; ny = y;         break;
                    case 5: nx = x;         ny = n - 1 - y; break;
                    case 6: nx = y;         ny = x;         break;
                    case 7: nx = n - 1 - y; ny = n - 1 - x; break;
                }
                d4_perm[g][p] = ny * n + nx;
            }
        }
    }

    inline uint64_t apply_d4(int g, uint64_t mask) const {
        uint64_t out = 0;
        const auto& perm = d4_perm[g];
        while (mask) {
            int p = __builtin_ctzll(mask);
            mask &= mask - 1;
            out |= (1ULL << perm[p]);
        }
        return out;
    }

    inline uint64_t canonical(uint64_t mask, int* stab_mask_out = nullptr, int* stab_size_out = nullptr) const {
        uint64_t best = mask;
        int sm = 1;
        int ss = 1;
        for (int g = 1; g < 8; ++g) {
            uint64_t t = apply_d4(g, mask);
            if (t == mask) {
                sm |= (1 << g);
                ++ss;
            }
            if (t < best) best = t;
        }
        if (stab_mask_out) *stab_mask_out = sm;
        if (stab_size_out) *stab_size_out = ss;
        return best;
    }
};

struct WorkerData {
    std::array<uint64_t, 65> safe_cnt{};
    std::array<uint64_t, 65> max_cnt{};
    std::array<std::vector<uint64_t>, 65> max_canon;
    // Periodically deduplicate each k bucket if it grows large to bound RAM.
    void push_max(int k, uint64_t canon) {
        auto& v = max_canon[k];
        v.push_back(canon);
        if (v.size() >= (1u << 20)) {
            std::sort(v.begin(), v.end());
            v.erase(std::unique(v.begin(), v.end()), v.end());
        }
    }
};

static inline uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

static std::string hex64(uint64_t v) {
    std::ostringstream oss;
    oss << std::hex << std::setfill('0') << std::setw(16) << v;
    return oss.str();
}

static const char* classify_stab_mask(int sm) {
    switch (sm) {
        case 0x01: return "C1";
        case 0x05: return "C2_rot";
        case 0x11: return "D1_flipX";
        case 0x21: return "D1_flipY";
        case 0x41: return "D1_diag";
        case 0x81: return "D1_anti";
        case 0x0f: return "C4";
        case 0x35: return "D2_hv";
        case 0xc5: return "D2_da";
        case 0xff: return "D4";
        default:   return "OTHER";
    }
}

static void dfs(
    const Board& B,
    WorkerData& W,
    uint64_t S,
    uint64_t blocked,
    int k,
    int start) {
    W.safe_cnt[k]++;
    if (blocked == B.all_bits) {
        W.max_cnt[k]++;
        W.push_max(k, B.canonical(S));
        return;
    }
    uint64_t avail = B.all_bits & ~blocked;
    if (start >= B.N) return;
    avail &= (~0ULL << start);
    while (avail) {
        int p = __builtin_ctzll(avail);
        avail &= avail - 1;

        uint64_t nb = blocked | (1ULL << p);
        uint64_t m1 = S;
        while (m1) {
            int u = __builtin_ctzll(m1);
            m1 &= m1 - 1;
            uint64_t m2 = m1 & B.adj_mask[u][p];
            while (m2) {
                int v = __builtin_ctzll(m2);
                m2 &= m2 - 1;
                nb |= B.fourth_mask[triple_idx(u, v, p)];
            }
        }
        dfs(B, W, S | (1ULL << p), nb, k + 1, p + 1);
    }
}

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "Usage: " << argv[0] << " <n> [out_dir] [threads]\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    if (n < 2 || n > 8) {
        std::cerr << "n must be in 2..8\n";
        return 1;
    }
    std::string out_dir = (argc >= 3) ? argv[2] : "";
    int threads = (argc >= 4) ? std::atoi(argv[3]) : static_cast<int>(std::thread::hardware_concurrency());
    if (threads < 1) threads = 1;
    if (!out_dir.empty()) fs::create_directories(out_dir);

    auto t0 = std::chrono::steady_clock::now();
    Board B(n);
    auto t1 = std::chrono::steady_clock::now();
    double build_s = std::chrono::duration<double>(t1 - t0).count();

    std::cout << "n=" << n << " N=" << B.N << " F_n=" << B.forb_count
              << " build_s=" << std::fixed << std::setprecision(4) << build_s
              << " threads=" << threads << std::endl;

    // Build tasks for all pairs (p0, p1) with 0 <= p0 < p1 < N.
    // Count k=0 (1) and k=1 (N) directly (note: for n>=2, no 1-stone set is maximal).
    std::vector<std::pair<int, int>> tasks;
    tasks.reserve(B.N * (B.N - 1) / 2);
    for (int p0 = 0; p0 < B.N; ++p0)
        for (int p1 = p0 + 1; p1 < B.N; ++p1)
            tasks.emplace_back(p0, p1);

    std::vector<WorkerData> workers(threads);
    std::atomic<size_t> next_task{0};

    auto run_worker = [&](int tid) {
        WorkerData& W = workers[tid];
        while (true) {
            size_t idx = next_task.fetch_add(1, std::memory_order_relaxed);
            if (idx >= tasks.size()) break;
            auto [p0, p1] = tasks[idx];
            uint64_t S = (1ULL << p0) | (1ULL << p1);
            uint64_t blocked = S;
            dfs(B, W, S, blocked, 2, p1 + 1);
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < threads; ++t) pool.emplace_back(run_worker, t);
    for (auto& th : pool) th.join();

    auto t2 = std::chrono::steady_clock::now();
    double enum_s = std::chrono::duration<double>(t2 - t1).count();

    std::array<uint64_t, 65> safe_cnt{};
    std::array<uint64_t, 65> max_cnt{};
    safe_cnt[0] = 1;
    safe_cnt[1] = B.N;
    uint64_t total_safe = 1 + B.N;
    uint64_t total_max = 0;
    uint64_t total_orbits = 0;

    for (const auto& W : workers) {
        for (int k = 0; k <= B.N; ++k) {
            safe_cnt[k] += W.safe_cnt[k];
            max_cnt[k] += W.max_cnt[k];
        }
    }

    int max_k = 0;
    for (int k = 0; k <= B.N; ++k) {
        if (safe_cnt[k] > 0) max_k = k;
        if (k >= 2) {
            total_safe += safe_cnt[k];
            total_max += max_cnt[k];
        }
    }

    std::ostringstream json;
    json << "{\n";
    json << "  \"n\": " << n << ",\n";
    json << "  \"N\": " << B.N << ",\n";
    json << "  \"forbidden_quads\": " << B.forb_count << ",\n";
    json << "  \"total_safe\": " << total_safe << ",\n";
    json << "  \"total_maximal_configs\": " << total_max << ",\n";
    json << "  \"max_k\": " << max_k << ",\n";
    json << "  \"build_s\": " << std::fixed << std::setprecision(4) << build_s << ",\n";
    json << "  \"enum_s\": " << std::fixed << std::setprecision(4) << enum_s << ",\n";
    json << "  \"safe_by_k\": {";
    bool first_kv = true;
    for (int k = 0; k <= max_k; ++k) {
        if (!first_kv) json << ", ";
        first_kv = false;
        json << "\"" << k << "\": " << safe_cnt[k];
    }
    json << "},\n";
    json << "  \"rows\": [\n";

    std::cout << "enum_s=" << std::fixed << std::setprecision(4) << enum_s
              << " total_safe=" << total_safe
              << " total_max=" << total_max
              << " max_k=" << max_k << std::endl;

    bool first_row = true;
    for (int k = 0; k <= max_k; ++k) {
        if (max_cnt[k] == 0) continue;
        std::vector<uint64_t> all_canon;
        size_t est = 0;
        for (const auto& W : workers) est += W.max_canon[k].size();
        all_canon.reserve(est);
        for (auto& W : workers) {
            all_canon.insert(all_canon.end(), W.max_canon[k].begin(), W.max_canon[k].end());
            std::vector<uint64_t>().swap(W.max_canon[k]);
        }
        std::sort(all_canon.begin(), all_canon.end());
        all_canon.erase(std::unique(all_canon.begin(), all_canon.end()), all_canon.end());

        std::array<uint64_t, 9> orb_size_hist{};
        uint64_t sum_configs = 0;
        uint64_t xor_hash = 0;
        uint64_t sum_hash = 0;
        std::array<uint64_t, 256> stab_mask_hist{};

        for (uint64_t m : all_canon) {
            int sm = 0, ss = 0;
            uint64_t c = B.canonical(m, &sm, &ss);
            if (c != m) {
                std::cerr << "INTERNAL ERROR: non-canonical mask!\n";
                return 2;
            }
            int osz = 8 / ss;
            orb_size_hist[osz]++;
            sum_configs += osz;
            stab_mask_hist[sm]++;
            uint64_t h = splitmix64(m);
            xor_hash ^= h;
            sum_hash += h;
        }
        if (sum_configs != max_cnt[k]) {
            std::cerr << "MISMATCH at k=" << k << ": sum_configs=" << sum_configs
                      << " max_cnt=" << max_cnt[k] << "\n";
            return 3;
        }
        total_orbits += all_canon.size();

        std::cout << "  k=" << k
                  << " orbits=" << all_canon.size()
                  << " configs=" << sum_configs
                  << " orb_sizes={1:" << orb_size_hist[1]
                  << ",2:" << orb_size_hist[2]
                  << ",4:" << orb_size_hist[4]
                  << ",8:" << orb_size_hist[8] << "}"
                  << " xor=" << hex64(xor_hash)
                  << " sum=" << hex64(sum_hash) << std::endl;

        if (!out_dir.empty()) {
            std::string bpath = out_dir + "/orbits_n" + std::to_string(n) + "_k" + std::to_string(k) + ".bin";
            std::ofstream bf(bpath, std::ios::binary);
            bf.write(reinterpret_cast<const char*>(all_canon.data()),
                     static_cast<std::streamsize>(all_canon.size() * sizeof(uint64_t)));
        }

        if (!first_row) json << ",\n";
        first_row = false;
        json << "    {\n";
        json << "      \"k\": " << k << ",\n";
        json << "      \"orbits\": " << all_canon.size() << ",\n";
        json << "      \"configs\": " << sum_configs << ",\n";
        json << "      \"orbit_size_hist\": {";
        bool f2 = true;
        for (int osz : {1, 2, 4, 8}) {
            if (orb_size_hist[osz] == 0) continue;
            if (!f2) json << ", ";
            f2 = false;
            json << "\"" << osz << "\": " << orb_size_hist[osz];
        }
        json << "},\n";
        json << "      \"stab_type_hist\": {";
        bool f3 = true;
        for (int sm = 0; sm < 256; ++sm) {
            if (stab_mask_hist[sm] == 0) continue;
            if (!f3) json << ", ";
            f3 = false;
            json << "\"" << classify_stab_mask(sm) << "\": " << stab_mask_hist[sm];
        }
        json << "},\n";
        json << "      \"canon_xor_splitmix64\": \"" << hex64(xor_hash) << "\",\n";
        json << "      \"canon_sum_splitmix64\": \"" << hex64(sum_hash) << "\"\n";
        json << "    }";
    }

    auto t3 = std::chrono::steady_clock::now();
    double total_s = std::chrono::duration<double>(t3 - t0).count();

    json << "\n  ],\n";
    json << "  \"total_orbits\": " << total_orbits << ",\n";
    json << "  \"total_s\": " << std::fixed << std::setprecision(4) << total_s << "\n";
    json << "}\n";

    if (!out_dir.empty()) {
        std::string jpath = out_dir + "/enum_n" + std::to_string(n) + ".json";
        std::ofstream jf(jpath);
        jf << json.str();
    }
    std::cout << "total_orbits=" << total_orbits
              << " total_s=" << std::fixed << std::setprecision(4) << total_s << std::endl;
    return 0;
}
