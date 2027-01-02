#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <functional>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Mask = uint32_t;

constexpr uint64_t MAX_COMPONENTS = 2000;
constexpr uint64_t MAX_PAIRS = 1000000;
constexpr uint64_t MAX_SUM_STATES = 250000000;
constexpr int MAX_WALL_SECONDS = 300;
constexpr size_t MAX_WITNESSES = 20;

struct Family {
    int v;
    Mask safe;
    vector<uint8_t> g;
    vector<uint8_t> h;
};

struct Component {
    int family;
    int state;
};

struct Witness {
    int i, j;
    int x, big, has_a, f, h_sum, predicted_p, actual_p;
};

struct CapExceeded {
    string reason;
};

int tau(int x) {
    return x == 0 ? 1 : (x == 1 ? 0 : x);
}

int mex_mask(int seen) {
    int value = 0;
    while (seen & (1 << value)) ++value;
    return value;
}

void write_u8(ostream& out, uint8_t value) {
    out.put(static_cast<char>(value));
}

void write_u16(ostream& out, uint16_t value) {
    out.put(static_cast<char>(value & 0xff));
    out.put(static_cast<char>((value >> 8) & 0xff));
}

struct PairSolver {
    const Family& a;
    const Family& b;
    int sa, sb;
    vector<int8_t> memo;
    uint64_t& total_states;

    PairSolver(const Family& a, const Family& b, int sa, int sb, uint64_t& total_states)
        : a(a), b(b), sa(sa), sb(sb), memo(1 << (a.v + b.v), -1), total_states(total_states) {}

    int solve(int x, int y) {
        int key = (x << b.v) | y;
        if (memo[key] != -1) return memo[key];
        ++total_states;
        if (total_states > MAX_SUM_STATES) throw CapExceeded{"sum_states"};
        int seen = 0;
        bool move = false;
        for (int p = 0; p < a.v; ++p) {
            if (x & (1 << p)) continue;
            int child = x | (1 << p);
            if (!(a.safe & (1u << child))) continue;
            move = true;
            seen |= 1 << solve(child, y);
        }
        for (int p = 0; p < b.v; ++p) {
            if (y & (1 << p)) continue;
            int child = y | (1 << p);
            if (!(b.safe & (1u << child))) continue;
            move = true;
            seen |= 1 << solve(x, child);
        }
        int value = move ? mex_mask(seen) : 1;
        memo[key] = static_cast<int8_t>(value);
        return value;
    }

    int run() {
        return solve(sa, sb);
    }
};

void write_witness(ostream& out, const Witness& w, const vector<Component>& components,
                   const vector<Family>& families, const char* kind) {
    const auto& ca = components[w.i];
    const auto& cb = components[w.j];
    const auto& fa = families[ca.family];
    const auto& fb = families[cb.family];
    out << "{\"kind\":\"" << kind << "\",\"i\":" << w.i << ",\"j\":" << w.j
        << ",\"v1\":" << fa.v << ",\"safe1\":" << fa.safe << ",\"state1\":" << ca.state
        << ",\"g1\":" << static_cast<int>(fa.g[ca.state])
        << ",\"h1\":" << static_cast<int>(fa.h[ca.state])
        << ",\"v2\":" << fb.v << ",\"safe2\":" << fb.safe << ",\"state2\":" << cb.state
        << ",\"g2\":" << static_cast<int>(fb.g[cb.state])
        << ",\"h2\":" << static_cast<int>(fb.h[cb.state])
        << ",\"X\":" << w.x << ",\"big\":" << w.big << ",\"hasA\":" << w.has_a
        << ",\"F\":" << w.f << ",\"h_sum\":" << w.h_sum
        << ",\"predicted_p\":" << w.predicted_p << ",\"actual_p\":" << w.actual_p << "}";
}

void write_witnesses(ostream& out, const vector<Witness>& witnesses,
                     const vector<Component>& components, const vector<Family>& families,
                     const char* kind) {
    out << "[";
    for (size_t i = 0; i < witnesses.size(); ++i) {
        if (i) out << ",";
        write_witness(out, witnesses[i], components, families, kind);
    }
    out << "]";
}

int main(int argc, char** argv) {
    if (argc != 2) {
        cerr << "usage: pairs_exact OUTPUT_DIR\n";
        return 64;
    }
    const auto started = chrono::steady_clock::now();
    filesystem::path outdir = argv[1];
    filesystem::create_directories(outdir);
    ofstream component_out(outdir / "components.bin", ios::binary | ios::trunc);
    ofstream pair_out(outdir / "pair_values.bin", ios::binary | ios::trunc);
    ofstream summary_out(outdir / "summary.json", ios::trunc);
    if (!component_out || !pair_out || !summary_out) {
        cerr << "cannot open output files\n";
        return 65;
    }
    filesystem::remove(outdir / "run_metadata.json");
    auto write_metadata = [&](double elapsed) {
        ofstream metadata(outdir / "run_metadata.json", ios::trunc);
        metadata << "{\"elapsed_seconds\":" << elapsed
                 << ",\"wall_seconds_cap\":" << MAX_WALL_SECONDS << "}\n";
    };

    vector<Family> families;
    vector<Component> components;
    array<uint64_t, 4> family_counts{};
    const array<uint64_t, 4> expected_counts{1, 2, 9, 114};
    try {
        for (int v = 1; v <= 4; ++v) {
            int state_count = 1 << v;
            uint32_t mask_count = 1u << state_count;
            for (Mask mask = 0; mask < mask_count; ++mask) {
                if (!(mask & 1u)) continue;
                bool ok = true;
                for (int p = 0; p < v; ++p) {
                    if (!(mask & (1u << (1 << p)))) ok = false;
                }
                for (int s = 0; s < state_count && ok; ++s) {
                    if (!(mask & (1u << s))) continue;
                    for (int p = 0; p < v; ++p) {
                        if (!(s & (1 << p))) continue;
                        if (!(mask & (1u << (s ^ (1 << p))))) {
                            ok = false;
                            break;
                        }
                    }
                }
                if (!ok) continue;
                Family family{v, mask, vector<uint8_t>(state_count, 255),
                              vector<uint8_t>(state_count, 255)};
                function<void(int)> solve = [&](int s) {
                    if (family.g[s] != 255) return;
                    int normal_seen = 0, misere_seen = 0;
                    bool move = false;
                    for (int p = 0; p < v; ++p) {
                        if (s & (1 << p)) continue;
                        int child = s | (1 << p);
                        if (!(mask & (1u << child))) continue;
                        move = true;
                        solve(child);
                        normal_seen |= 1 << family.g[child];
                        misere_seen |= 1 << family.h[child];
                    }
                    if (!move) {
                        family.g[s] = 0;
                        family.h[s] = 1;
                    } else {
                        family.g[s] = static_cast<uint8_t>(mex_mask(normal_seen));
                        family.h[s] = static_cast<uint8_t>(mex_mask(misere_seen));
                    }
                };
                int family_index = static_cast<int>(families.size());
                for (int s = 0; s < state_count; ++s) {
                    if (!(mask & (1u << s))) continue;
                    solve(s);
                    int g = family.g[s], h = family.h[s];
                    if (h != tau(g)) throw runtime_error("swap assertion failed");
                    int big = g >= 2;
                    int has_a = (g == 0 && h == 0);
                    if (has_a) throw runtime_error("unexpected A signature in v<=4");
                    int f = (big || has_a) ? g : tau(g);
                    if (h != f) throw runtime_error("single-component oracle failed");
                    components.push_back({family_index, s});
                }
                families.push_back(std::move(family));
                ++family_counts[v - 1];
            }
            if (family_counts[v - 1] != expected_counts[v - 1]) {
                throw runtime_error("family count mismatch");
            }
        }
        if (components.size() > MAX_COMPONENTS) throw CapExceeded{"components"};
        if (tau(0) != 1) throw runtime_error("empty-sum oracle failed");

        for (const auto& component : components) {
            const auto& family = families[component.family];
            write_u8(component_out, static_cast<uint8_t>(family.v));
            write_u16(component_out, static_cast<uint16_t>(family.safe));
            write_u8(component_out, static_cast<uint8_t>(component.state));
            write_u8(component_out, family.g[component.state]);
            write_u8(component_out, family.h[component.state]);
        }

        uint64_t expected_pairs = static_cast<uint64_t>(components.size()) * (components.size() + 1) / 2;
        if (expected_pairs > MAX_PAIRS) throw CapExceeded{"pairs"};
        uint64_t pair_count = 0, total_states = 0;
        uint64_t value_mismatches = 0, pn_mismatches = 0;
        vector<Witness> value_witnesses, pn_witnesses;
        bool pn_stop = false;
        for (size_t i = 0; i < components.size() && !pn_stop; ++i) {
            for (size_t j = i; j < components.size(); ++j) {
                if (chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now() - started).count()
                    > MAX_WALL_SECONDS) {
                    throw CapExceeded{"wall_time"};
                }
                const auto& ca = components[i];
                const auto& cb = components[j];
                const auto& fa = families[ca.family];
                const auto& fb = families[cb.family];
                int g1 = fa.g[ca.state], h1 = fa.h[ca.state];
                int g2 = fb.g[cb.state], h2 = fb.h[cb.state];
                int x = g1 ^ g2;
                int big = (g1 >= 2 || g2 >= 2);
                int has_a = ((g1 == 0 && h1 == 0) || (g2 == 0 && h2 == 0));
                int f = (big || has_a) ? x : tau(x);
                PairSolver solver(fa, fb, ca.state, cb.state, total_states);
                int h_sum = solver.run();
                int predicted_p = big ? (x == 0) : (x == 1);
                int actual_p = (h_sum == 0);
                write_u16(pair_out, static_cast<uint16_t>(i));
                write_u16(pair_out, static_cast<uint16_t>(j));
                write_u8(pair_out, static_cast<uint8_t>(h_sum));
                write_u8(pair_out, static_cast<uint8_t>(f));
                ++pair_count;
                Witness witness{static_cast<int>(i), static_cast<int>(j), x, big, has_a,
                                f, h_sum, predicted_p, actual_p};
                if (h_sum != f) {
                    ++value_mismatches;
                    if (value_witnesses.size() < MAX_WITNESSES) value_witnesses.push_back(witness);
                }
                if (predicted_p != actual_p) {
                    ++pn_mismatches;
                    if (pn_witnesses.size() < MAX_WITNESSES) pn_witnesses.push_back(witness);
                    pn_stop = true;
                    break;
                }
            }
        }
        double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
        summary_out << "{\"complete\":" << (pn_stop ? "false" : "true")
                    << ",\"status\":" << (pn_stop ? "\"pn_mismatch_model_audit_required\""
                                                   : (value_mismatches ? "\"value_mismatch\"" : "\"no_mismatch\""))
                    << ",\"family_counts\":{\"1\":" << family_counts[0]
                    << ",\"2\":" << family_counts[1] << ",\"3\":" << family_counts[2]
                    << ",\"4\":" << family_counts[3] << "}"
                    << ",\"component_count\":" << components.size()
                    << ",\"expected_pair_count\":" << expected_pairs
                    << ",\"pair_count\":" << pair_count
                    << ",\"sum_states\":" << total_states
                    << ",\"value_mismatch_count\":" << value_mismatches
                    << ",\"pn_mismatch_count\":" << pn_mismatches
                    << ",\"caps\":{\"components\":" << MAX_COMPONENTS
                    << ",\"pairs\":" << MAX_PAIRS << ",\"sum_states\":" << MAX_SUM_STATES
                    << ",\"wall_seconds\":" << MAX_WALL_SECONDS << "}"
                    << ",\"value_witnesses\":";
        write_witnesses(summary_out, value_witnesses, components, families, "value");
        summary_out << ",\"pn_witnesses\":";
        write_witnesses(summary_out, pn_witnesses, components, families, "pn");
        summary_out << "}\n";
        summary_out.close();
        pair_out.close();
        component_out.close();
        write_metadata(elapsed);
        if (pn_stop) return 3;
        return value_mismatches ? 1 : 0;
    } catch (const CapExceeded& cap) {
        double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
        summary_out << "{\"complete\":false,\"status\":\"inconclusive\",\"reason\":\"" << cap.reason
                    << "\",\"component_count\":" << components.size() << "}\n";
        write_metadata(elapsed);
        cerr << "INCONCLUSIVE: " << cap.reason << "\n";
        return 2;
    } catch (const exception& error) {
        summary_out << "{\"complete\":false,\"status\":\"model_error\",\"reason\":\""
                    << error.what() << "\"}\n";
        write_metadata(chrono::duration<double>(chrono::steady_clock::now() - started).count());
        cerr << "model error: " << error.what() << "\n";
        return 3;
    }
}
