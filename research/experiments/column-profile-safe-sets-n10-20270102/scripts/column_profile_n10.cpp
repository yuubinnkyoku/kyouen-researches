// Bounded uniform-two-per-column safe-set census and existence DFS.
// Safety: no four concyclic or collinear points; three collinear are allowed.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using u128 = unsigned __int128;

struct Point { int x, y; };
struct Quad {
    array<int, 4> cells;
    u128 mask;
    int level; // 22, 211, 1111, or 0 for patterns impossible in a uniform-2 set
};

int n;
vector<pair<int, int>> pairs;
vector<Quad> forbidden;

u128 bit(int cell) { return u128(1) << cell; }
int column(int cell) { return cell % n; }

long long det4(const array<int, 4>& cells) {
    array<Point, 4> p;
    for (int i = 0; i < 4; ++i) p[i] = {cells[i] % n, cells[i] / n};
    const int x = p[0].x, y = p[0].y;
    array<array<long long, 3>, 3> r;
    for (int i = 0; i < 3; ++i) {
        long long dx = p[i + 1].x - x;
        long long dy = p[i + 1].y - y;
        r[i] = {dx, dy, dx * dx + dy * dy};
    }
    const auto& a = r[0]; const auto& b = r[1]; const auto& c = r[2];
    return a[0] * (b[1] * c[2] - b[2] * c[1])
         - a[1] * (b[0] * c[2] - b[2] * c[0])
         + a[2] * (b[0] * c[1] - b[1] * c[0]);
}

int quad_level(const array<int, 4>& cells) {
    map<int, int> counts;
    for (int cell : cells) ++counts[column(cell)];
    vector<int> multiplicities;
    for (const auto& [_, count] : counts) multiplicities.push_back(count);
    sort(multiplicities.begin(), multiplicities.end());
    if (multiplicities == vector<int>({2, 2})) return 22;
    if (multiplicities == vector<int>({1, 1, 2})) return 211;
    if (multiplicities == vector<int>({1, 1, 1, 1})) return 1111;
    return 0;
}

void generate_forbidden() {
    const int cells = n * n;
    for (int a = 0; a < cells; ++a)
        for (int b = a + 1; b < cells; ++b)
            for (int c = b + 1; c < cells; ++c)
                for (int d = c + 1; d < cells; ++d) {
                    array<int, 4> q = {a, b, c, d};
                    if (det4(q) != 0) continue;
                    u128 mask = 0;
                    for (int cell : q) mask |= bit(cell);
                    forbidden.push_back({q, mask, quad_level(q)});
                }
}

u128 pair_mask(int x, int pair_index) {
    const auto [f, g] = pairs[pair_index];
    return bit(x + n * f) | bit(x + n * g);
}

string assignment_string(const vector<int>& assignment) {
    string out;
    for (int x = 0; x < n; ++x) {
        if (x) out += ";";
        const auto [f, g] = pairs[assignment[x]];
        out += to_string(x) + ":" + to_string(f) + "-" + to_string(g);
    }
    return out;
}

template <typename T>
void print_map(const map<T, uint64_t>& values) {
    cout << "{";
    bool first = true;
    for (const auto& [key, value] : values) {
        if (!first) cout << ",";
        first = false;
        cout << "\"" << key << "\":" << value;
    }
    cout << "}";
}

void print_witnesses(const vector<string>& witnesses) {
    cout << "[";
    for (size_t i = 0; i < witnesses.size(); ++i) {
        if (i) cout << ",";
        cout << "\"" << witnesses[i] << "\"";
    }
    cout << "]";
}

int census() {
    if (n < 2 || n > 5) {
        cerr << "census is bounded to n=2..5\n";
        return 2;
    }
    generate_forbidden();
    const int pcount = static_cast<int>(pairs.size());
    uint64_t config_count = 1;
    for (int x = 0; x < n; ++x) config_count *= pcount;
    map<int, uint64_t> forbidden_by_level;
    for (const auto& q : forbidden) ++forbidden_by_level[q.level];

    map<int, uint64_t> bad_histogram;
    map<string, uint64_t> min_level_histogram;
    map<int, uint64_t> zero_22_211_level1111_histogram;
    vector<array<int, 3>> formula_levels;
    vector<int> direct_totals;
    formula_levels.reserve(config_count);
    direct_totals.reserve(config_count);
    vector<string> safe_witnesses, min_witnesses;
    vector<string> mismatch_examples;
    uint64_t safe_configs = 0, min_bad_configs = 0, zero_22 = 0, zero_22_211 = 0;
    uint64_t mismatches = 0;
    int min_bad = numeric_limits<int>::max();
    vector<int> assignment(n, 0);
    const auto started = chrono::steady_clock::now();

    for (uint64_t config = 0; config < config_count; ++config) {
        u128 mask = 0;
        vector<int> sums(n);
        for (int x = 0; x < n; ++x) {
            mask |= pair_mask(x, assignment[x]);
            sums[x] = pairs[assignment[x]].first + pairs[assignment[x]].second;
        }

        array<int, 3> direct = {0, 0, 0};
        for (const auto& q : forbidden) {
            if ((mask & q.mask) != q.mask) continue;
            if (q.level == 22) ++direct[0];
            else if (q.level == 211) ++direct[1];
            else if (q.level == 1111) ++direct[2];
        }
        const int direct_total = direct[0] + direct[1] + direct[2];

        array<int, 3> formula = {0, 0, 0};
        for (int x = 0; x < n; ++x)
            for (int z = x + 1; z < n; ++z)
                if (sums[x] == sums[z]) ++formula[0];

        for (int x = 0; x < n; ++x) {
            const auto [u, v] = pairs[assignment[x]];
            for (int y = 0; y < n; ++y) {
                if (y == x) continue;
                for (int z = y + 1; z < n; ++z) {
                    if (z == x) continue;
                    for (int wy = 0; wy < 2; ++wy) {
                        const int w = wy == 0 ? pairs[assignment[y]].first : pairs[assignment[y]].second;
                        for (int tz = 0; tz < 2; ++tz) {
                            const int t = tz == 0 ? pairs[assignment[z]].first : pairs[assignment[z]].second;
                            const long long e = 1LL * (t - u) * (t - v) * (y - x)
                                + 1LL * (z - x) * (z - y) * (y - x)
                                - 1LL * (z - x) * (w - u) * (w - v);
                            if (e == 0) ++formula[1];
                        }
                    }
                }
            }
        }

        for (int a = 0; a < n; ++a)
            for (int b = a + 1; b < n; ++b)
                for (int c = b + 1; c < n; ++c)
                    for (int d = c + 1; d < n; ++d) {
                        const array<int, 4> xs = {a, b, c, d};
                        for (int choices = 0; choices < 16; ++choices) {
                            array<int, 4> q;
                            for (int j = 0; j < 4; ++j) {
                                const auto [f, g] = pairs[assignment[xs[j]]];
                                const int y = (choices >> j & 1) ? g : f;
                                q[j] = xs[j] + n * y;
                            }
                            if (det4(q) == 0) ++formula[2];
                        }
                    }

        if (direct != formula) {
            ++mismatches;
            if (mismatch_examples.size() < 5) {
                mismatch_examples.push_back("config " + to_string(config) + " direct "
                    + to_string(direct[0]) + "," + to_string(direct[1]) + "," + to_string(direct[2])
                    + " formula " + to_string(formula[0]) + "," + to_string(formula[1]) + "," + to_string(formula[2]));
            }
        }
        formula_levels.push_back(formula);
        direct_totals.push_back(direct_total);
        ++bad_histogram[direct_total];
        if (direct[0] == 0) {
            ++zero_22;
            if (direct[1] == 0) {
                ++zero_22_211;
                ++zero_22_211_level1111_histogram[direct[2]];
            }
        }
        if (direct_total == 0) {
            ++safe_configs;
            if (safe_witnesses.size() < 20) safe_witnesses.push_back(assignment_string(assignment));
        }
        if (direct_total < min_bad) {
            min_bad = direct_total;
            min_bad_configs = 1;
            min_witnesses.clear();
            if (min_witnesses.size() < 20) min_witnesses.push_back(assignment_string(assignment));
        } else if (direct_total == min_bad) {
            ++min_bad_configs;
            if (min_witnesses.size() < 20) min_witnesses.push_back(assignment_string(assignment));
        }

        for (int x = n - 1; x >= 0; --x) {
            if (++assignment[x] < pcount) break;
            assignment[x] = 0;
        }
    }

    for (size_t i = 0; i < formula_levels.size(); ++i) {
        if (direct_totals[i] != min_bad) continue;
        const auto& l = formula_levels[i];
        const string key = to_string(l[0]) + "," + to_string(l[1]) + "," + to_string(l[2]);
        ++min_level_histogram[key];
    }
    const double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
    cout << fixed << setprecision(6);
    cout << "{\"n\":" << n << ",\"pair_count\":" << pairs.size()
         << ",\"config_count\":" << config_count << ",\"forbidden_quadruples\":" << forbidden.size()
         << ",\"forbidden_by_level\":"; print_map(forbidden_by_level);
    cout << ",\"direct_formula_mismatches\":" << mismatches << ",\"mismatch_examples\":";
    print_witnesses(mismatch_examples);
    cout << ",\"safe_configs\":" << safe_configs << ",\"min_bad\":" << min_bad
         << ",\"min_bad_configs\":" << min_bad_configs << ",\"bad_histogram\":"; print_map(bad_histogram);
    cout << ",\"min_level_histogram\":"; print_map(min_level_histogram);
    cout << ",\"zero_22_configs\":" << zero_22 << ",\"zero_22_211_configs\":" << zero_22_211
         << ",\"zero_22_211_level1111_histogram\":"; print_map(zero_22_211_level1111_histogram);
    cout << ",\"safe_witnesses\":"; print_witnesses(safe_witnesses);
    cout << ",\"min_witnesses\":"; print_witnesses(min_witnesses);
    cout << ",\"elapsed_seconds\":" << elapsed << "}\n";
    return mismatches ? 1 : 0;
}

struct DFS {
    uint64_t node_cap;
    double seconds_cap;
    bool stop_after_first;
    uint64_t nodes = 0;
    uint64_t safe_configs = 0;
    bool completed = true;
    string stop_reason = "complete";
    vector<string> witnesses;
    vector<int> assignment;
    vector<vector<vector<u128>>> triggers;
    chrono::steady_clock::time_point started;

    void stop(const string& reason) {
        completed = false;
        stop_reason = reason;
    }

    void run(int x, u128 mask) {
        if (!completed) return;
        if (x == n) {
            ++safe_configs;
            if (witnesses.size() < 20) witnesses.push_back(assignment_string(assignment));
            if (stop_after_first) stop("first_safe");
            return;
        }
        for (int p = 0; p < static_cast<int>(pairs.size()); ++p) {
            ++nodes;
            if (node_cap && nodes > node_cap) { stop("node_cap"); return; }
            if ((nodes & 4095) == 0 && seconds_cap > 0) {
                const double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
                if (elapsed > seconds_cap) { stop("time_cap"); return; }
            }
            bool bad = false;
            for (u128 previous : triggers[x][p]) {
                if ((mask & previous) == previous) { bad = true; break; }
            }
            if (bad) continue;
            assignment[x] = p;
            run(x + 1, mask | pair_mask(x, p));
            if (!completed) return;
        }
    }
};

int dfs(uint64_t node_cap, double seconds_cap, bool stop_after_first) {
    if (n < 2 || n > 10) {
        cerr << "dfs is bounded to n=2..10\n";
        return 2;
    }
    generate_forbidden();
    DFS search;
    search.node_cap = node_cap;
    search.seconds_cap = seconds_cap;
    search.stop_after_first = stop_after_first;
    search.assignment.resize(n);
    search.triggers.resize(n);
    for (int x = 0; x < n; ++x) search.triggers[x].resize(pairs.size());
    for (const auto& q : forbidden) {
        if (q.level == 0) continue;
        int x = 0;
        for (int cell : q.cells) x = max(x, column(cell));
        vector<int> new_cells;
        u128 previous = q.mask;
        for (int cell : q.cells) {
            if (column(cell) == x) {
                new_cells.push_back(cell);
                previous &= ~bit(cell);
            }
        }
        for (int p = 0; p < static_cast<int>(pairs.size()); ++p) {
            const u128 pm = pair_mask(x, p);
            bool contains = true;
            for (int cell : new_cells) if (!(pm & bit(cell))) { contains = false; break; }
            if (contains) search.triggers[x][p].push_back(previous);
        }
    }
    uint64_t trigger_count = 0;
    for (auto& by_pair : search.triggers) {
        for (auto& values : by_pair) {
            sort(values.begin(), values.end());
            values.erase(unique(values.begin(), values.end()), values.end());
            trigger_count += values.size();
        }
    }
    search.started = chrono::steady_clock::now();
    search.run(0, 0);
    const double elapsed = chrono::duration<double>(chrono::steady_clock::now() - search.started).count();
    const bool conclusive_negative = search.completed && search.safe_configs == 0;
    const bool conclusive_positive = search.safe_configs > 0;
    cout << fixed << setprecision(6);
    cout << "{\"n\":" << n << ",\"pair_count\":" << pairs.size()
         << ",\"forbidden_quadruples\":" << forbidden.size() << ",\"trigger_count\":" << trigger_count
         << ",\"node_cap\":" << node_cap << ",\"seconds_cap\":" << seconds_cap
         << ",\"stop_after_first\":" << (stop_after_first ? "true" : "false")
         << ",\"nodes\":" << search.nodes << ",\"completed\":" << (search.completed ? "true" : "false")
         << ",\"stop_reason\":\"" << search.stop_reason << "\""
         << ",\"exhaustive\":" << (search.completed ? "true" : "false")
         << ",\"conclusive_negative\":" << (conclusive_negative ? "true" : "false")
         << ",\"conclusive_positive\":" << (conclusive_positive ? "true" : "false")
         << ",\"safe_configs\":" << search.safe_configs << ",\"witnesses\":";
    print_witnesses(search.witnesses);
    cout << ",\"elapsed_seconds\":" << elapsed << "}\n";
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 3) {
        cerr << "usage: column_profile census N | dfs N NODE_CAP SECONDS_CAP STOP_FIRST\n";
        return 2;
    }
    n = atoi(argv[2]);
    if (n < 2 || n > 10) return 2;
    for (int f = 0; f < n; ++f)
        for (int g = f + 1; g < n; ++g) pairs.push_back({f, g});
    const string mode = argv[1];
    if (mode == "census" && argc == 3) return census();
    if (mode == "dfs" && argc == 6) {
        return dfs(strtoull(argv[3], nullptr, 10), atof(argv[4]), atoi(argv[5]) != 0);
    }
    cerr << "invalid arguments\n";
    return 2;
}
