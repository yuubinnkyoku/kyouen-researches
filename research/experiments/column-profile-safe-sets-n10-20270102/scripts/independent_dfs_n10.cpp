// Independent determinant and iterative-DFS cross-check for uniform-2 profiles.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using u128 = unsigned __int128;

struct Quad { array<int, 4> cells; u128 mask; int level; };
struct Frame { int x; size_t next; u128 mask; };

int n;
vector<pair<int, int>> pairs;
vector<Quad> forbidden;

u128 bit(int cell) { return u128(1) << cell; }
int col(int cell) { return cell % n; }

long long det3(const array<array<long long, 3>, 3>& m) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
         - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
         + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
}

long long det4_cofactor(const array<int, 4>& cells) {
    long long m[4][4];
    for (int i = 0; i < 4; ++i) {
        long long x = cells[i] % n, y = cells[i] / n;
        m[i][0] = 1; m[i][1] = x; m[i][2] = y; m[i][3] = x * x + y * y;
    }
    long long answer = 0;
    for (int skipped = 0; skipped < 4; ++skipped) {
        array<array<long long, 3>, 3> minor;
        for (int r = 1; r < 4; ++r) {
            int mc = 0;
            for (int c = 0; c < 4; ++c) {
                if (c == skipped) continue;
                minor[r - 1][mc++] = m[r][c];
            }
        }
        long long term = m[0][skipped] * det3(minor);
        answer += skipped % 2 ? -term : term;
    }
    return answer;
}

int level_of(const array<int, 4>& cells) {
    vector<int> counts;
    for (int x = 0; x < n; ++x) {
        int count = 0;
        for (int cell : cells) count += col(cell) == x;
        if (count) counts.push_back(count);
    }
    sort(counts.begin(), counts.end());
    if (counts == vector<int>({2, 2})) return 22;
    if (counts == vector<int>({1, 1, 2})) return 211;
    if (counts == vector<int>({1, 1, 1, 1})) return 1111;
    return 0;
}

void generate_forbidden() {
    const int total = n * n;
    for (int a = 0; a < total; ++a)
        for (int b = a + 1; b < total; ++b)
            for (int c = b + 1; c < total; ++c)
                for (int d = c + 1; d < total; ++d) {
                    array<int, 4> cells = {a, b, c, d};
                    if (det4_cofactor(cells) == 0) {
                        u128 mask = 0;
                        for (int cell : cells) mask |= bit(cell);
                        forbidden.push_back({cells, mask, level_of(cells)});
                    }
                }
}

u128 pair_mask(int x, int p) {
    return bit(x + n * pairs[p].first) | bit(x + n * pairs[p].second);
}

string witness(const vector<int>& assignment) {
    string out;
    for (int x = 0; x < n; ++x) {
        if (x) out += ";";
        out += to_string(x) + ":" + to_string(pairs[assignment[x]].first)
             + "-" + to_string(pairs[assignment[x]].second);
    }
    return out;
}

int main(int argc, char** argv) {
    if (argc != 5) {
        cerr << "usage: independent_dfs_n10 N NODE_CAP SECONDS_CAP STOP_FIRST\n";
        return 2;
    }
    n = atoi(argv[1]);
    if (n < 4 || n > 10) return 2;
    const uint64_t node_cap = strtoull(argv[2], nullptr, 10);
    const double seconds_cap = atof(argv[3]);
    const bool stop_first = atoi(argv[4]) != 0;
    for (int f = 0; f < n; ++f)
        for (int g = f + 1; g < n; ++g) pairs.push_back({f, g});
    generate_forbidden();

    vector<vector<vector<u128>>> triggers(n, vector<vector<u128>>(pairs.size()));
    for (const auto& q : forbidden) {
        if (q.level == 0) continue;
        int x = 0;
        for (int cell : q.cells) x = max(x, col(cell));
        vector<int> fresh;
        u128 previous = q.mask;
        for (int cell : q.cells) {
            if (col(cell) == x) {
                fresh.push_back(cell);
                previous &= ~bit(cell);
            }
        }
        for (int p = 0; p < static_cast<int>(pairs.size()); ++p) {
            bool contains = true;
            for (int cell : fresh) {
                if (cell != x + n * pairs[p].first && cell != x + n * pairs[p].second) {
                    contains = false;
                    break;
                }
            }
            if (contains) triggers[x][p].push_back(previous);
        }
    }
    uint64_t trigger_count = 0;
    for (auto& by_pair : triggers) {
        for (auto& values : by_pair) {
            sort(values.begin(), values.end());
            values.erase(unique(values.begin(), values.end()), values.end());
            trigger_count += values.size();
        }
    }

    uint64_t nodes = 0, safe = 0;
    bool completed = true;
    string stop_reason = "complete";
    vector<int> assignment(n, 0);
    vector<string> witnesses;
    vector<Frame> stack = {{0, 0, 0}};
    const auto started = chrono::steady_clock::now();
    while (!stack.empty()) {
        Frame& frame = stack.back();
        if (frame.x == n) {
            ++safe;
            if (witnesses.size() < 20) witnesses.push_back(witness(assignment));
            stack.pop_back();
            if (stop_first) { completed = false; stop_reason = "first_safe"; break; }
            continue;
        }
        if (frame.next == pairs.size()) { stack.pop_back(); continue; }
        const int x = frame.x;
        const int p = static_cast<int>(frame.next++);
        ++nodes;
        if (node_cap && nodes > node_cap) { completed = false; stop_reason = "node_cap"; break; }
        if ((nodes & 4095) == 0 && seconds_cap > 0) {
            double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
            if (elapsed > seconds_cap) { completed = false; stop_reason = "time_cap"; break; }
        }
        bool bad = false;
        for (u128 previous : triggers[x][p]) {
            if ((frame.mask & previous) == previous) { bad = true; break; }
        }
        if (bad) continue;
        assignment[x] = p;
        const u128 next_mask = frame.mask | pair_mask(x, p);
        stack.push_back({x + 1, 0, next_mask});
    }
    const double elapsed = chrono::duration<double>(chrono::steady_clock::now() - started).count();
    cout << fixed << setprecision(6)
         << "{\"n\":" << n << ",\"determinant\":\"4x4 cofactor expansion of [1,x,y,x^2+y^2]\""
         << ",\"dfs\":\"iterative explicit-stack\""
         << ",\"forbidden_quadruples\":" << forbidden.size() << ",\"trigger_count\":" << trigger_count
         << ",\"node_cap\":" << node_cap << ",\"seconds_cap\":" << seconds_cap
         << ",\"stop_after_first\":" << (stop_first ? "true" : "false")
         << ",\"nodes\":" << nodes << ",\"completed\":" << (completed ? "true" : "false")
         << ",\"stop_reason\":\"" << stop_reason << "\""
         << ",\"conclusive_negative\":" << (completed && safe == 0 ? "true" : "false")
         << ",\"conclusive_positive\":" << (safe > 0 ? "true" : "false")
         << ",\"safe_configs\":" << safe << ",\"witnesses\":[";
    for (size_t i = 0; i < witnesses.size(); ++i) {
        if (i) cout << ",";
        cout << "\"" << witnesses[i] << "\"";
    }
    cout << "],\"elapsed_seconds\":" << elapsed << "}\n";
    return 0;
}
