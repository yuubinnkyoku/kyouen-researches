// Exact fault-tolerance (rho, minb, tau, b, guard G) analyzer for canonical D4 orbit files
// produced by enum_n7_maximal.
//
// Build: g++ -O3 -std=c++20 -march=native -pthread -Wall -Wextra rho_analyze.cpp -o rho_analyze
// Usage: ./rho_analyze <n> <k> <orbits.bin> <out.json> [threads]

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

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
    return static_cast<size_t>(c) * (c - 1) * (c - 2) / 6
         + static_cast<size_t>(b) * (b - 1) / 2
         + static_cast<size_t>(a);
}

struct Board {
    int n = 0;
    int N = 0;
    uint64_t all_bits = 0;
    std::vector<uint64_t> fourth_mask;
    std::array<std::array<int, 64>, 8> d4_perm{};

    explicit Board(int n_) : n(n_), N(n_ * n_) {
        all_bits = (N == 64) ? ~0ULL : ((1ULL << N) - 1ULL);
        size_t nt = static_cast<size_t>(N) * (N - 1) * (N - 2) / 6;
        fourth_mask.assign(nt, 0ULL);
        for (int a = 0; a < N; ++a)
            for (int b = a + 1; b < N; ++b)
                for (int c = b + 1; c < N; ++c) {
                    uint64_t m = 0;
                    for (int d = 0; d < N; ++d) {
                        if (d == a || d == b || d == c) continue;
                        if (is_forbidden4(n, a, b, c, d)) m |= (1ULL << d);
                    }
                    fourth_mask[triple_idx(a, b, c)] = m;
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

    int orbit_size(uint64_t mask) const {
        int ss = 1;
        for (int g = 1; g < 8; ++g) {
            uint64_t out = 0;
            uint64_t tmp = mask;
            const auto& perm = d4_perm[g];
            while (tmp) {
                int p = __builtin_ctzll(tmp);
                tmp &= tmp - 1;
                out |= (1ULL << perm[p]);
            }
            if (out == mask) ++ss;
        }
        return 8 / ss;
    }
};

// Exact minimum hitting set for a family of 3-element subsets encoded as uint64_t bitmasks.
static bool can_hit(const uint64_t* triples, int nt, uint64_t hit_mask, int limit, uint64_t& witness_out) {
    // Find first uncovered triple.
    int first_uncov = -1;
    for (int i = 0; i < nt; ++i) {
        if ((triples[i] & hit_mask) == 0) {
            first_uncov = i;
            break;
        }
    }
    if (first_uncov < 0) {
        witness_out = hit_mask;
        return true;
    }
    if (limit == 0) return false;

    // Pick uncovered triple and try its 3 stones, sorted by descending coverage of remaining triples.
    uint64_t t = triples[first_uncov];
    int cands[3];
    int degs[3];
    int nc = 0;
    while (t) {
        int s = __builtin_ctzll(t);
        t &= t - 1;
        uint64_t bit = 1ULL << s;
        int d = 0;
        for (int i = first_uncov; i < nt; ++i) {
            if ((triples[i] & hit_mask) == 0 && (triples[i] & bit)) ++d;
        }
        cands[nc] = s;
        degs[nc] = d;
        ++nc;
    }
    // Simple sort for 3 items.
    for (int i = 0; i < nc; ++i)
        for (int j = i + 1; j < nc; ++j)
            if (degs[j] > degs[i]) {
                std::swap(degs[i], degs[j]);
                std::swap(cands[i], cands[j]);
            }
    for (int i = 0; i < nc; ++i) {
        if (can_hit(triples, nt, hit_mask | (1ULL << cands[i]), limit - 1, witness_out)) return true;
    }
    return false;
}

static int min_hitting_set(const uint64_t* triples, int nt, uint64_t& witness_out) {
    if (nt == 0) { witness_out = 0; return 0; }
    // Fast tau=1 check via intersection.
    uint64_t inter = triples[0];
    for (int i = 1; i < nt; ++i) inter &= triples[i];
    if (inter) {
        int s = __builtin_ctzll(inter);
        witness_out = (1ULL << s);
        return 1;
    }
    // Filter out triples that are duplicates? Triples are already distinct.
    // Iterative deepening from 2 upward.
    for (int limit = 2; limit <= 16; ++limit) {
        if (can_hit(triples, nt, 0ULL, limit, witness_out)) return limit;
    }
    return -1;
}

static std::string mask_to_json_array(uint64_t m) {
    std::ostringstream oss;
    oss << "[";
    bool first = true;
    while (m) {
        int p = __builtin_ctzll(m);
        m &= m - 1;
        if (!first) oss << ",";
        first = false;
        oss << p;
    }
    oss << "]";
    return oss.str();
}

struct TauWitness {
    uint64_t mask;
    int p;
    int b;
    int tau;
    uint64_t hit;
};

struct RhoWitness {
    uint64_t mask;
    int osz;
    int rho;
    int minb;
};

struct ExcWitness {
    uint64_t mask;
    int p;
    int fam_size;
    int union_size;
    int tau;
};

struct Stats {
    std::array<uint64_t, 32> rho_orb{};
    std::array<uint64_t, 32> rho_cfg{};
    std::map<int, uint64_t> minb_orb;
    std::map<int, uint64_t> minb_cfg;
    std::map<std::pair<int, int>, uint64_t> rho_minb_orb;
    std::map<std::pair<int, int>, uint64_t> rho_minb_cfg;
    std::array<uint64_t, 32> tau_pt_orb{};
    std::array<uint64_t, 32> tau_pt_cfg{};
    std::map<int, uint64_t> b_pt_orb;
    std::map<int, uint64_t> b_pt_cfg;
    std::array<uint64_t, 4> g_size_orb{};
    std::array<uint64_t, 4> g_size_cfg{};
    uint64_t unsafe_cnt = 0;
    uint64_t nonmax_cnt = 0;
    uint64_t id1_fail = 0; // b==1 <-> |G|==3
    uint64_t id2_fail = 0; // tau==1 <-> |G|>=1
    uint64_t id3_fail = 0; // no-tau1 <-> rho>=2
    uint64_t univ_guard_orb = 0;
    uint64_t hard_pts_disjoint = 0;
    uint64_t hard_pts_intersecting = 0;
    std::map<int, uint64_t> exc_fam_size;
    std::map<int, uint64_t> exc_union_size;
    int max_rho = 0;
    int max_tau = 0;
    int max_b = 0;
    int max_minb = 0;
    std::vector<RhoWitness> rho_ge2_w;
    std::vector<RhoWitness> rho_ge3_w;
    std::vector<RhoWitness> minb_ge3_w;
    std::vector<TauWitness> tau_ge5_w;
    std::vector<TauWitness> max_b_w;
    std::vector<ExcWitness> exc_ge5_w;
};

static void merge_stats(Stats& dst, const Stats& src) {
    for (size_t i = 0; i < 32; ++i) {
        dst.rho_orb[i] += src.rho_orb[i];
        dst.rho_cfg[i] += src.rho_cfg[i];
        dst.tau_pt_orb[i] += src.tau_pt_orb[i];
        dst.tau_pt_cfg[i] += src.tau_pt_cfg[i];
    }
    for (auto& [k, v] : src.minb_orb) dst.minb_orb[k] += v;
    for (auto& [k, v] : src.minb_cfg) dst.minb_cfg[k] += v;
    for (auto& [k, v] : src.rho_minb_orb) dst.rho_minb_orb[k] += v;
    for (auto& [k, v] : src.rho_minb_cfg) dst.rho_minb_cfg[k] += v;
    for (auto& [k, v] : src.b_pt_orb) dst.b_pt_orb[k] += v;
    for (auto& [k, v] : src.b_pt_cfg) dst.b_pt_cfg[k] += v;
    for (size_t i = 0; i < 4; ++i) {
        dst.g_size_orb[i] += src.g_size_orb[i];
        dst.g_size_cfg[i] += src.g_size_cfg[i];
    }
    dst.unsafe_cnt += src.unsafe_cnt;
    dst.nonmax_cnt += src.nonmax_cnt;
    dst.id1_fail += src.id1_fail;
    dst.id2_fail += src.id2_fail;
    dst.id3_fail += src.id3_fail;
    dst.univ_guard_orb += src.univ_guard_orb;
    dst.hard_pts_disjoint += src.hard_pts_disjoint;
    dst.hard_pts_intersecting += src.hard_pts_intersecting;
    for (auto& [k, v] : src.exc_fam_size) dst.exc_fam_size[k] += v;
    for (auto& [k, v] : src.exc_union_size) dst.exc_union_size[k] += v;
    dst.max_rho = std::max(dst.max_rho, src.max_rho);
    dst.max_tau = std::max(dst.max_tau, src.max_tau);
    dst.max_b = std::max(dst.max_b, src.max_b);
    dst.max_minb = std::max(dst.max_minb, src.max_minb);

    auto append_cap = [](auto& d, const auto& s, size_t cap) {
        for (const auto& x : s) {
            if (d.size() >= cap) break;
            d.push_back(x);
        }
    };
    append_cap(dst.rho_ge2_w, src.rho_ge2_w, 200);
    append_cap(dst.rho_ge3_w, src.rho_ge3_w, 1000);
    append_cap(dst.minb_ge3_w, src.minb_ge3_w, 200);
    append_cap(dst.tau_ge5_w, src.tau_ge5_w, 200);
    append_cap(dst.exc_ge5_w, src.exc_ge5_w, 200);
    // Keep highest-b witnesses.
    dst.max_b_w.insert(dst.max_b_w.end(), src.max_b_w.begin(), src.max_b_w.end());
    if (!dst.max_b_w.empty()) {
        int mb = 0;
        for (auto& w : dst.max_b_w) mb = std::max(mb, w.b);
        std::vector<TauWitness> keep;
        for (auto& w : dst.max_b_w) if (w.b == mb && keep.size() < 50) keep.push_back(w);
        dst.max_b_w.swap(keep);
    }
}

int main(int argc, char** argv) {
    if (argc < 5) {
        std::cerr << "Usage: " << argv[0] << " <n> <k> <orbits.bin> <out.json> [threads]\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    int k = std::atoi(argv[2]);
    std::string bin_path = argv[3];
    std::string out_path = argv[4];
    int threads = (argc >= 6) ? std::atoi(argv[5]) : static_cast<int>(std::thread::hardware_concurrency());
    if (threads < 1) threads = 1;

    auto t0 = std::chrono::steady_clock::now();
    Board B(n);

    std::ifstream bf(bin_path, std::ios::binary | std::ios::ate);
    if (!bf) {
        std::cerr << "Failed to open " << bin_path << "\n";
        return 1;
    }
    size_t fsz = static_cast<size_t>(bf.tellg());
    if (fsz % sizeof(uint64_t) != 0) {
        std::cerr << "Invalid file size " << fsz << "\n";
        return 1;
    }
    size_t norb = fsz / sizeof(uint64_t);
    std::vector<uint64_t> orbits(norb);
    bf.seekg(0, std::ios::beg);
    bf.read(reinterpret_cast<char*>(orbits.data()), static_cast<std::streamsize>(fsz));

    std::vector<Stats> wstats(threads);
    std::atomic<size_t> next_chunk{0};
    const size_t CHUNK = 1024;

    auto run_worker = [&](int tid) {
        Stats& st = wstats[tid];
        std::array<int, 64> stones{};
        std::array<std::vector<uint64_t>, 64> triples_by_p;
        for (int p = 0; p < B.N; ++p) triples_by_p[p].reserve(64);
        int local_max_b = 0;

        while (true) {
            size_t start = next_chunk.fetch_add(CHUNK, std::memory_order_relaxed);
            if (start >= norb) break;
            size_t end = std::min(start + CHUNK, norb);

            for (size_t idx = start; idx < end; ++idx) {
                uint64_t mask = orbits[idx];
                int ns = 0;
                uint64_t tmp = mask;
                while (tmp) {
                    int s = __builtin_ctzll(tmp);
                    tmp &= tmp - 1;
                    stones[ns++] = s;
                }
                if (ns != k) { st.unsafe_cnt++; continue; }

                int osz = B.orbit_size(mask);
                for (int p = 0; p < B.N; ++p) triples_by_p[p].clear();

                bool safe = true;
                for (int i = 0; i < ns; ++i) {
                    int a = stones[i];
                    for (int j = i + 1; j < ns; ++j) {
                        int b = stones[j];
                        for (int l = j + 1; l < ns; ++l) {
                            int c = stones[l];
                            uint64_t fm = B.fourth_mask[triple_idx(a, b, c)];
                            if (fm & mask) { safe = false; break; }
                            uint64_t tm = (1ULL << a) | (1ULL << b) | (1ULL << c);
                            while (fm) {
                                int p = __builtin_ctzll(fm);
                                fm &= fm - 1;
                                triples_by_p[p].push_back(tm);
                            }
                        }
                        if (!safe) break;
                    }
                    if (!safe) break;
                }
                if (!safe) { st.unsafe_cnt++; continue; }

                uint64_t empty = B.all_bits & ~mask;
                bool maximal = true;
                int rho = 999;
                int minb = 999999;
                bool has_tau1 = false;
                uint64_t univ_g = mask;

                struct PtInfo { int p; int b; int tau; uint64_t g; };
                std::vector<PtInfo> pts;
                pts.reserve(B.N - ns);

                uint64_t et = empty;
                while (et) {
                    int p = __builtin_ctzll(et);
                    et &= et - 1;
                    const auto& tr = triples_by_p[p];
                    int b = static_cast<int>(tr.size());
                    if (b == 0) { maximal = false; break; }

                    uint64_t g = tr[0];
                    for (int i = 1; i < b; ++i) g &= tr[i];
                    int gsz = __builtin_popcountll(g);

                    uint64_t hit = 0;
                    int tau = min_hitting_set(tr.data(), b, hit);

                    if ((b == 1) != (gsz == 3)) st.id1_fail++;
                    if ((tau == 1) != (gsz >= 1)) st.id2_fail++;

                    if (tau == 1) has_tau1 = true;
                    univ_g &= g;
                    rho = std::min(rho, tau);
                    minb = std::min(minb, b);

                    st.tau_pt_orb[tau]++;
                    st.tau_pt_cfg[tau] += osz;
                    st.b_pt_orb[b]++;
                    st.b_pt_cfg[b] += osz;
                    st.g_size_orb[gsz]++;
                    st.g_size_cfg[gsz] += osz;
                    st.max_tau = std::max(st.max_tau, tau);
                    st.max_b = std::max(st.max_b, b);

                    if (tau >= 5 && st.tau_ge5_w.size() < 200) {
                        st.tau_ge5_w.push_back({mask, p, b, tau, hit});
                    }
                    if (b > local_max_b) {
                        local_max_b = b;
                        st.max_b_w.clear();
                        st.max_b_w.push_back({mask, p, b, tau, hit});
                    } else if (b == local_max_b && st.max_b_w.size() < 50) {
                        st.max_b_w.push_back({mask, p, b, tau, hit});
                    }

                    pts.push_back({p, b, tau, g});
                }

                if (!maximal) { st.nonmax_cnt++; continue; }
                if ((!has_tau1) != (rho >= 2)) st.id3_fail++;
                if (univ_g != 0) st.univ_guard_orb++;

                st.rho_orb[rho]++;
                st.rho_cfg[rho] += osz;
                st.minb_orb[minb]++;
                st.minb_cfg[minb] += osz;
                st.rho_minb_orb[{rho, minb}] += 1;
                st.rho_minb_cfg[{rho, minb}] += osz;
                st.max_rho = std::max(st.max_rho, rho);
                st.max_minb = std::max(st.max_minb, minb);

                if (rho >= 2) {
                    if (st.rho_ge2_w.size() < 200) st.rho_ge2_w.push_back({mask, osz, rho, minb});
                    if (rho >= 3 && st.rho_ge3_w.size() < 1000) st.rho_ge3_w.push_back({mask, osz, rho, minb});
                    // Classify hard points (all empty points in rho>=2 orbits).
                    for (const auto& pi : pts) {
                        const auto& tr = triples_by_p[pi.p];
                        int nt = static_cast<int>(tr.size());
                        bool has_disj = false;
                        uint64_t uni = 0;
                        for (int i = 0; i < nt; ++i) {
                            uni |= tr[i];
                            for (int j = i + 1; j < nt; ++j) {
                                if ((tr[i] & tr[j]) == 0) {
                                    has_disj = true;
                                    break;
                                }
                            }
                            if (has_disj) break;
                        }
                        if (has_disj) {
                            st.hard_pts_disjoint++;
                        } else {
                            st.hard_pts_intersecting++;
                            st.exc_fam_size[nt]++;
                            int usz = __builtin_popcountll(uni);
                            st.exc_union_size[usz]++;
                            if (nt >= 5 && st.exc_ge5_w.size() < 200) {
                                st.exc_ge5_w.push_back({mask, pi.p, nt, usz, pi.tau});
                            }
                        }
                    }
                }
                if (minb >= 3 && st.minb_ge3_w.size() < 200) {
                    st.minb_ge3_w.push_back({mask, osz, rho, minb});
                }
            }
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < threads; ++t) pool.emplace_back(run_worker, t);
    for (auto& th : pool) th.join();

    Stats tot;
    for (const auto& st : wstats) merge_stats(tot, st);

    auto t1 = std::chrono::steady_clock::now();
    double elapsed_s = std::chrono::duration<double>(t1 - t0).count();

    uint64_t total_cfg = 0;
    for (int r = 0; r < 32; ++r) total_cfg += tot.rho_cfg[r];

    auto emit_arr_map = [](std::ostringstream& oss, const std::array<uint64_t, 32>& arr) {
        oss << "{";
        bool f = true;
        for (int i = 0; i < 32; ++i) {
            if (arr[i] == 0) continue;
            if (!f) oss << ", ";
            f = false;
            oss << "\"" << i << "\": " << arr[i];
        }
        oss << "}";
    };
    auto emit_map = [](std::ostringstream& oss, const std::map<int, uint64_t>& mp) {
        oss << "{";
        bool f = true;
        for (auto& [key, val] : mp) {
            if (!f) oss << ", ";
            f = false;
            oss << "\"" << key << "\": " << val;
        }
        oss << "}";
    };
    auto emit_pair_map = [](std::ostringstream& oss, const std::map<std::pair<int, int>, uint64_t>& mp) {
        oss << "{";
        bool f = true;
        for (auto& [key, val] : mp) {
            if (!f) oss << ", ";
            f = false;
            oss << "\"" << key.first << "," << key.second << "\": " << val;
        }
        oss << "}";
    };

    std::ostringstream json;
    json << "{\n";
    json << "  \"n\": " << n << ",\n";
    json << "  \"k\": " << k << ",\n";
    json << "  \"orbits\": " << norb << ",\n";
    json << "  \"configs\": " << total_cfg << ",\n";
    json << "  \"unsafe_cnt\": " << tot.unsafe_cnt << ",\n";
    json << "  \"nonmax_cnt\": " << tot.nonmax_cnt << ",\n";
    json << "  \"id1_fail\": " << tot.id1_fail << ",\n";
    json << "  \"id2_fail\": " << tot.id2_fail << ",\n";
    json << "  \"id3_fail\": " << tot.id3_fail << ",\n";
    json << "  \"univ_guard_orb\": " << tot.univ_guard_orb << ",\n";
    json << "  \"max_rho\": " << tot.max_rho << ",\n";
    json << "  \"max_minb\": " << tot.max_minb << ",\n";
    json << "  \"max_tau\": " << tot.max_tau << ",\n";
    json << "  \"max_b\": " << tot.max_b << ",\n";
    json << "  \"rho_orbits\": "; emit_arr_map(json, tot.rho_orb); json << ",\n";
    json << "  \"rho_configs\": "; emit_arr_map(json, tot.rho_cfg); json << ",\n";
    json << "  \"minb_orbits\": "; emit_map(json, tot.minb_orb); json << ",\n";
    json << "  \"minb_configs\": "; emit_map(json, tot.minb_cfg); json << ",\n";
    json << "  \"rho_minb_orbits\": "; emit_pair_map(json, tot.rho_minb_orb); json << ",\n";
    json << "  \"rho_minb_configs\": "; emit_pair_map(json, tot.rho_minb_cfg); json << ",\n";
    json << "  \"tau_points_orbits\": "; emit_arr_map(json, tot.tau_pt_orb); json << ",\n";
    json << "  \"tau_points_configs\": "; emit_arr_map(json, tot.tau_pt_cfg); json << ",\n";
    json << "  \"b_points_orbits\": "; emit_map(json, tot.b_pt_orb); json << ",\n";
    json << "  \"b_points_configs\": "; emit_map(json, tot.b_pt_cfg); json << ",\n";
    json << "  \"guard_size_orbits\": {\"0\": " << tot.g_size_orb[0] << ", \"1\": " << tot.g_size_orb[1]
         << ", \"2\": " << tot.g_size_orb[2] << ", \"3\": " << tot.g_size_orb[3] << "},\n";
    json << "  \"guard_size_configs\": {\"0\": " << tot.g_size_cfg[0] << ", \"1\": " << tot.g_size_cfg[1]
         << ", \"2\": " << tot.g_size_cfg[2] << ", \"3\": " << tot.g_size_cfg[3] << "},\n";
    json << "  \"hard_pts_disjoint\": " << tot.hard_pts_disjoint << ",\n";
    json << "  \"hard_pts_intersecting\": " << tot.hard_pts_intersecting << ",\n";
    json << "  \"exc_fam_size\": "; emit_map(json, tot.exc_fam_size); json << ",\n";
    json << "  \"exc_union_size\": "; emit_map(json, tot.exc_union_size); json << ",\n";

    auto emit_rho_w = [&](const std::vector<RhoWitness>& ws) {
        json << "[";
        for (size_t i = 0; i < ws.size(); ++i) {
            if (i) json << ", ";
            json << "{\"mask\": " << mask_to_json_array(ws[i].mask)
                 << ", \"osz\": " << ws[i].osz
                 << ", \"rho\": " << ws[i].rho
                 << ", \"minb\": " << ws[i].minb << "}";
        }
        json << "]";
    };
    auto emit_tau_w = [&](const std::vector<TauWitness>& ws) {
        json << "[";
        for (size_t i = 0; i < ws.size(); ++i) {
            if (i) json << ", ";
            json << "{\"mask\": " << mask_to_json_array(ws[i].mask)
                 << ", \"p\": " << ws[i].p
                 << ", \"b\": " << ws[i].b
                 << ", \"tau\": " << ws[i].tau
                 << ", \"hit\": " << mask_to_json_array(ws[i].hit) << "}";
        }
        json << "]";
    };
    auto emit_exc_w = [&](const std::vector<ExcWitness>& ws) {
        json << "[";
        for (size_t i = 0; i < ws.size(); ++i) {
            if (i) json << ", ";
            json << "{\"mask\": " << mask_to_json_array(ws[i].mask)
                 << ", \"p\": " << ws[i].p
                 << ", \"fam_size\": " << ws[i].fam_size
                 << ", \"union_size\": " << ws[i].union_size
                 << ", \"tau\": " << ws[i].tau << "}";
        }
        json << "]";
    };

    json << "  \"rho_ge2_witnesses\": "; emit_rho_w(tot.rho_ge2_w); json << ",\n";
    json << "  \"rho_ge3_witnesses\": "; emit_rho_w(tot.rho_ge3_w); json << ",\n";
    json << "  \"minb_ge3_witnesses\": "; emit_rho_w(tot.minb_ge3_w); json << ",\n";
    json << "  \"tau_ge5_witnesses\": "; emit_tau_w(tot.tau_ge5_w); json << ",\n";
    json << "  \"max_b_witnesses\": "; emit_tau_w(tot.max_b_w); json << ",\n";
    json << "  \"exc_ge5_witnesses\": "; emit_exc_w(tot.exc_ge5_w); json << ",\n";
    json << "  \"elapsed_s\": " << std::fixed << std::setprecision(4) << elapsed_s << "\n";
    json << "}\n";

    std::ofstream jf(out_path);
    jf << json.str();

    std::cout << "n=" << n << " k=" << k
              << " orbits=" << norb << " configs=" << total_cfg
              << " unsafe=" << tot.unsafe_cnt << " nonmax=" << tot.nonmax_cnt
              << " idfail=(" << tot.id1_fail << "," << tot.id2_fail << "," << tot.id3_fail << ")"
              << " max_rho=" << tot.max_rho
              << " rho_orb={";
    bool f = true;
    for (int r = 0; r < 32; ++r) {
        if (!tot.rho_orb[r]) continue;
        if (!f) std::cout << ",";
        f = false;
        std::cout << r << ":" << tot.rho_orb[r];
    }
    std::cout << "} minb_orb={";
    f = true;
    for (auto& [m, c] : tot.minb_orb) {
        if (!f) std::cout << ",";
        f = false;
        std::cout << m << ":" << c;
    }
    std::cout << "} max_tau=" << tot.max_tau
              << " max_b=" << tot.max_b
              << " hard=(d:" << tot.hard_pts_disjoint << ",i:" << tot.hard_pts_intersecting << ")"
              << " s=" << std::fixed << std::setprecision(3) << elapsed_s
              << std::endl;
    return (tot.unsafe_cnt || tot.nonmax_cnt || tot.id1_fail || tot.id2_fail || tot.id3_fail) ? 2 : 0;
}
