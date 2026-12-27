// Direct exact BFS of the PSp(4,7) orbit of the tracked 100-line 2-cover Y0
// under five explicit symplectic transvections (tracked K3554 / round30).
// Compact pool: 7 x uint64 = 56 bytes per 400-bit line mask.
// Open-addressed hash set stores uint32 pool indices; capacity 2^24.
// No approximation, no canonicalization, no hash-only equality: every hit
// compares all seven words.  Generation of five images per frontier element
// is parallel; merging into the exact set is single-threaded and deterministic
// up to BFS order.
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <thread>
#include <vector>
#include <algorithm>

struct Mask { uint64_t w[7]; };
static_assert(sizeof(Mask) == 56, "Mask must be 56 bytes");

#ifndef HASH_BITS
#define HASH_BITS 24
#endif
#ifndef MAX_POOL
#define MAX_POOL 9000000
#endif
static constexpr uint32_t HASH_SIZE = 1u << HASH_BITS;
static constexpr uint32_t HASH_MASK = HASH_SIZE - 1;
static constexpr size_t MAX_POOL_C = MAX_POOL;

static inline uint64_t mix64(uint64_t x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return x;
}
static inline uint64_t hash_mask(const Mask& m) {
    uint64_t h = 0x9e3779b97f4a7c15ULL;
    for (int i = 0; i < 7; ++i) {
        uint64_t z = m.w[i] + 0x9e3779b97f4a7c15ULL * (uint64_t)(i + 1);
        h ^= mix64(z);
        h = (h << 17) | (h >> 47);
        h *= 0x94d049bb133111ebULL;
    }
    return mix64(h);
}
static inline bool equal_mask(const Mask& a, const Mask& b) {
    return ((a.w[0] ^ b.w[0]) | (a.w[1] ^ b.w[1]) | (a.w[2] ^ b.w[2]) |
            (a.w[3] ^ b.w[3]) | (a.w[4] ^ b.w[4]) | (a.w[5] ^ b.w[5]) |
            (a.w[6] ^ b.w[6])) == 0;
}
static inline int popcount_mask(const Mask& a) {
    int s = 0;
    for (int i = 0; i < 7; ++i) s += __builtin_popcountll(a.w[i]);
    return s;
}

static inline void apply_perm(const Mask& src, const uint16_t* perm, Mask& dst) {
    uint64_t out[7] = {0, 0, 0, 0, 0, 0, 0};
    for (int wi = 0; wi < 7; ++wi) {
        uint64_t x = src.w[wi];
        const int base = wi * 64;
        while (x) {
            int b = __builtin_ctzll(x);
            x &= x - 1;
            uint16_t d = perm[base + b];
            out[d >> 6] |= 1ULL << (d & 63);
        }
    }
    for (int j = 0; j < 7; ++j) dst.w[j] = out[j];
}

int main(int argc, char** argv) {
    const char* base = (argc > 1) ? argv[1] : ".";
    int T = (argc > 2) ? std::atoi(argv[2]) : 4;
    size_t CHUNK = (argc > 3) ? (size_t)std::strtoull(argv[3], nullptr, 10) : 262144;
    const char* start_rel = (argc > 4) ? argv[4] : "out/start_y0.u64";
    const char* output_dir = (argc > 5) ? argv[5] : "out";
    if (T < 1 || T > 64) { std::fprintf(stderr, "bad threads\n"); return 2; }
    if (CHUNK < 1 || CHUNK > 2000000) { std::fprintf(stderr, "bad chunk\n"); return 2; }
    char path[1024];
    auto make_path = [&](const char* rel, char* out, size_t n) {
        std::snprintf(out, n, "%s/%s", base, rel);
    };
    auto t0 = std::chrono::steady_clock::now();
    auto elapsed = [&]() {
        return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    };

    // Five generator line permutations, uint16 little-endian (native here).
    uint16_t gens[5][400];
    make_path("out/generators_5x400.u16", path, sizeof(path));
    FILE* fg = std::fopen(path, "rb");
    if (!fg || std::fread(gens, sizeof(gens), 1, fg) != 1) {
        std::fprintf(stderr, "cannot read generators %s\n", path); return 2;
    }
    std::fclose(fg);
    for (int g = 0; g < 5; ++g) {
        bool seen_line[400] = {false};
        for (int i = 0; i < 400; ++i) {
            if (gens[g][i] >= 400 || seen_line[gens[g][i]]) {
                std::fprintf(stderr, "generator %d not a permutation\n", g); return 2;
            }
            seen_line[gens[g][i]] = true;
        }
        // images of set bits in word 6 must stay within bits 384..399
        for (int i = 0; i < 400; ++i) {
            uint16_t d = gens[g][i];
            if (d >> 6 > 6 || (d >> 6 == 6 && (d & 63) >= 16)) {
                std::fprintf(stderr, "generator image out of range\n"); return 2;
            }
        }
    }

    Mask start;
    make_path(start_rel, path, sizeof(path));
    FILE* fs = std::fopen(path, "rb");
    if (!fs || std::fread(&start, sizeof(Mask), 1, fs) != 1) {
        std::fprintf(stderr, "cannot read start %s\n", path); return 2;
    }
    std::fclose(fs);
    if (popcount_mask(start) != 100 || (start.w[6] >> 16)) {
        std::fprintf(stderr, "bad start mask\n"); return 2;
    }

    std::vector<Mask> pool;
    pool.reserve(MAX_POOL_C);
    pool.push_back(start);
    std::vector<uint32_t> table(HASH_SIZE, 0);
    // Root slot.
    table[hash_mask(start) & HASH_MASK] = 1;
    std::vector<uint32_t> frontier, next;
    frontier.push_back(0);
    uint64_t new_by_gen[5] = {0, 0, 0, 0, 0};
    uint64_t total_by_gen[5] = {0, 0, 0, 0, 0};
    bool aborted = false;
    int depth = 0;
    std::printf("BFS_START threads=%d chunk=%zu hash_slots=%u max_pool=%zu\n",
                T, CHUNK, HASH_SIZE, MAX_POOL_C);
    std::fflush(stdout);
    while (!frontier.empty() && !aborted) {
        next.clear();
        size_t nf = frontier.size();
        // Optional rough next reserve bounded to avoid huge transient allocations.
        size_t est = std::min<size_t>(MAX_POOL_C - pool.size(), nf * 2 + 1024);
        if (next.capacity() < est) next.reserve(est);
        for (size_t st = 0; st < nf && !aborted; st += CHUNK) {
            const size_t len = std::min(CHUNK, nf - st);
            std::vector<std::vector<Mask>> cand((size_t)T * 5);
            for (int t = 0; t < T; ++t) {
                size_t cnt = (len + (size_t)T - 1 - (size_t)t) / (size_t)T;
                for (int g = 0; g < 5; ++g) cand[(size_t)t * 5 + g].reserve(cnt);
            }
            std::vector<std::thread> workers;
            workers.reserve(T);
            for (int t = 0; t < T; ++t) {
                workers.emplace_back([&, t]() {
                    for (size_t ii = (size_t)t; ii < len; ii += (size_t)T) {
                        const Mask& src = pool[frontier[st + ii]];
                        for (int g = 0; g < 5; ++g) {
                            Mask dst;
                            apply_perm(src, gens[g], dst);
                            cand[(size_t)t * 5 + g].push_back(dst);
                        }
                    }
                });
            }
            for (auto& th : workers) th.join();
            // Single-threaded deterministic merge into exact pool/hash set.
            for (int g = 0; g < 5; ++g) {
                for (int t = 0; t < T; ++t) {
                    for (const Mask& m : cand[(size_t)t * 5 + g]) {
                        ++total_by_gen[g];
                        uint64_t h = hash_mask(m);
                        uint32_t pos = (uint32_t)(h & HASH_MASK);
                        bool found = false;
                        uint32_t found_idx = 0;
                        while (true) {
                            uint32_t v = table[pos];
                            if (v == 0) break;
                            uint32_t idx = v - 1;
                            if (equal_mask(pool[idx], m)) { found = true; found_idx = idx; break; }
                            pos = (pos + 1) & HASH_MASK;
                        }
                        if (!found) {
                            if (pool.size() >= MAX_POOL_C) { aborted = true; break; }
                            uint32_t idx = (uint32_t)pool.size();
                            pool.push_back(m);
                            table[pos] = idx + 1;
                            next.push_back(idx);
                            ++new_by_gen[g];
                        }
                    }
                    if (aborted) break;
                }
                if (aborted) break;
            }
            std::printf("LAYER %d st=%zu/%zu pool=%zu next=%zu elapsed=%.3f rate=%.0f/s\n",
                        depth, std::min(st + len, nf), nf, pool.size(), next.size(),
                        elapsed(), (double)pool.size() / std::max(0.001, elapsed()));
            std::fflush(stdout);
        }
        if (aborted) break;
        frontier.swap(next);
        ++depth;
    }
    double bfs_wall = elapsed();
    size_t N = pool.size();
    std::printf("BFS_END complete=%d aborted=%d layers=%d count=%zu bfs_wall=%.3f\n",
                aborted ? 0 : 1, aborted ? 1 : 0, depth, N, bfs_wall);
    std::printf("GEN_SUMMARY");
    for (int g = 0; g < 5; ++g)
        std::printf(" %d:%llu/%llu/%llu", g, (unsigned long long)total_by_gen[g],
                    (unsigned long long)new_by_gen[g],
                    (unsigned long long)(total_by_gen[g] - new_by_gen[g]));
    std::printf("\n");
    std::fflush(stdout);

    // Structural checks over every stored mask.
    uint64_t bad_pop = 0, bad_hi = 0, bad_hash = 0, occupied = 0;
    uint64_t y0_hist[101] = {0};
    for (size_t i = 0; i < N; ++i) {
        const Mask& m = pool[i];
        if (popcount_mask(m) != 100) ++bad_pop;
        if (m.w[6] >> 16) ++bad_hi;
        int ov = 0;
        for (int j = 0; j < 7; ++j) ov += __builtin_popcountll(m.w[j] & start.w[j]);
        if (ov < 0 || ov > 100) ++bad_pop; else ++y0_hist[ov];
        uint32_t pos = (uint32_t)(hash_mask(m) & HASH_MASK);
        bool ok = false;
        while (table[pos]) {
            uint32_t idx = table[pos] - 1;
            if (idx == i && equal_mask(pool[idx], m)) { ok = true; break; }
            pos = (pos + 1) & HASH_MASK;
        }
        if (!ok) ++bad_hash;
    }
    for (uint32_t v : table) if (v) ++occupied;
    std::printf("POOL_CHECKS bad_pop=%llu bad_hi=%llu bad_hash=%llu occupied=%llu\n",
                (unsigned long long)bad_pop, (unsigned long long)bad_hi,
                (unsigned long long)bad_hash, (unsigned long long)occupied);
    std::printf("Y0_OVERLAP_HIST");
    for (int k = 0; k <= 100; ++k) if (y0_hist[k]) std::printf(" %d:%llu", k, (unsigned long long)y0_hist[k]);
    std::printf("\n");
    std::fflush(stdout);

    // Retain raw complete BFS-order pool for independent downstream use.
    if (!aborted) {
        char outrel[512];
        std::snprintf(outrel, sizeof(outrel), "%s/orbit_masks_56.bin", output_dir);
        make_path(outrel, path, sizeof(path));
        FILE* fo = std::fopen(path, "wb");
        if (!fo) { std::fprintf(stderr, "cannot open output %s\n", path); return 3; }
        size_t written = std::fwrite(pool.data(), sizeof(Mask), N, fo);
        std::fclose(fo);
        if (written != N) { std::fprintf(stderr, "short write %zu/%zu\n", written, N); return 3; }
        std::printf("WROTE %s masks=%zu bytes=%zu\n", path, N, N * sizeof(Mask));
        std::fflush(stdout);
    }

    // Exact membership lookup for materialized tracked target sets.
    make_path("out/targets_56.bin", path, sizeof(path));
    FILE* ft = std::fopen(path, "rb");
    if (!ft) { std::fprintf(stderr, "cannot read targets %s\n", path); return 3; }
    std::fseek(ft, 0, SEEK_END);
    long tbytes = std::ftell(ft);
    std::fseek(ft, 0, SEEK_SET);
    if (tbytes < 0 || tbytes % (long)sizeof(Mask)) { std::fprintf(stderr, "bad targets bytes\n"); return 3; }
    size_t NT = (size_t)tbytes / sizeof(Mask);
    std::vector<Mask> targets(NT);
    if (std::fread(targets.data(), sizeof(Mask), NT, ft) != NT) { std::fprintf(stderr, "short targets read\n"); return 3; }
    std::fclose(ft);
    std::vector<uint8_t> flags(NT, 0);
    std::vector<uint32_t> target_idx(NT, 0xffffffffu);
    uint64_t found_total = 0;
    for (size_t ti = 0; ti < NT; ++ti) {
        const Mask& m = targets[ti];
        uint32_t pos = (uint32_t)(hash_mask(m) & HASH_MASK);
        while (table[pos]) {
            uint32_t idx = table[pos] - 1;
            if (equal_mask(pool[idx], m)) { flags[ti] = 1; target_idx[ti] = idx; ++found_total; break; }
            pos = (pos + 1) & HASH_MASK;
        }
    }
    char tsvrel[512];
    std::snprintf(tsvrel, sizeof(tsvrel), "%s/targets_membership.tsv", output_dir);
    make_path(tsvrel, path, sizeof(path));
    FILE* fm = std::fopen(path, "w");
    if (!fm) { std::fprintf(stderr, "cannot write membership tsv\n"); return 3; }
    std::fprintf(fm, "row\tfound\tpool_index\n");
    for (size_t ti = 0; ti < NT; ++ti)
        std::fprintf(fm, "%zu\t%d\t%u\n", ti, (int)flags[ti], target_idx[ti]);
    std::fclose(fm);
    std::printf("TARGETS rows=%zu found=%llu missing=%llu membership_tsv=%s\n",
                NT, (unsigned long long)found_total, (unsigned long long)(NT - found_total), path);
    std::printf("TOTAL_WALL %.3f\n", elapsed());
    std::fflush(stdout);
    return 0;
}
