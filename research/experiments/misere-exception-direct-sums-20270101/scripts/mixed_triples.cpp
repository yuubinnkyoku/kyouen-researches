// Exhaustive dense DP for all mixed-multiplicity triples (i,i,j), i != j.
// Input: class count, one safe_mask per class, case count, then `id i j k`.
// Output: `id root_h visited_states expected_states`.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Component {
    array<vector<int>, 7> by;
    array<vector<int>, 64> moves;
    int count = 0;
};

Component make_component(uint64_t safe) {
    Component c;
    for (int state = 0; state < 64; ++state) {
        if ((safe >> state) & 1ULL) {
            ++c.count;
            c.by[__builtin_popcount(static_cast<unsigned>(state))].push_back(state);
            for (int point = 0; point < 6; ++point) {
                if (state & (1 << point)) continue;
                int child = state | (1 << point);
                if ((safe >> child) & 1ULL) c.moves[state].push_back(child);
            }
        }
    }
    return c;
}

int mex(uint64_t seen) {
    int value = 0;
    while ((seen >> value) & 1ULL) ++value;
    return value;
}

int main() {
    int class_count;
    if (!(cin >> class_count) || class_count <= 0) return 2;
    vector<Component> classes;
    for (int i = 0; i < class_count; ++i) {
        uint64_t mask;
        if (!(cin >> mask)) return 2;
        classes.push_back(make_component(mask));
    }
    int case_count;
    if (!(cin >> case_count) || case_count < 0) return 2;
    vector<uint8_t> table(64 * 64 * 64);
    for (int case_index = 0; case_index < case_count; ++case_index) {
        string id;
        array<int, 3> ids;
        if (!(cin >> id >> ids[0] >> ids[1] >> ids[2])) return 2;
        if (ids[0] < 0 || ids[0] >= class_count ||
            ids[1] < 0 || ids[1] >= class_count ||
            ids[2] < 0 || ids[2] >= class_count) return 2;
        fill(table.begin(), table.end(), 255);
        auto read = [&](int index) -> int {
            int value = table[index];
            if (value == 255) {
                cerr << "uncomputed child in " << id << " at " << index << '\n';
                exit(4);
            }
            return value;
        };
        int expected = 1;
        for (int id : ids) expected *= classes[id].count;
        int visited = 0;
        for (int total = 18; total >= 0; --total) {
            for (int ka = max(0, total - 12); ka <= min(6, total); ++ka) {
                for (int kb = max(0, total - ka - 6); kb <= min(6, total - ka); ++kb) {
                    int kc = total - ka - kb;
                    if (kc < 0 || kc > 6) continue;
                    for (int x : classes[ids[0]].by[ka]) {
                        for (int y : classes[ids[1]].by[kb]) {
                            for (int z : classes[ids[2]].by[kc]) {
                                uint64_t seen = 0;
                                bool move = false;
                                for (int t : classes[ids[0]].moves[x]) {
                                    move = true;
                                    seen |= 1ULL << read((t * 64 + y) * 64 + z);
                                }
                                for (int t : classes[ids[1]].moves[y]) {
                                    move = true;
                                    seen |= 1ULL << read((x * 64 + t) * 64 + z);
                                }
                                for (int t : classes[ids[2]].moves[z]) {
                                    move = true;
                                    seen |= 1ULL << read((x * 64 + y) * 64 + t);
                                }
                                table[(x * 64 + y) * 64 + z] =
                                    static_cast<uint8_t>(move ? mex(seen) : 1);
                                ++visited;
                            }
                        }
                    }
                }
            }
        }
        cout << id << ' ' << static_cast<int>(table[0]) << ' '
             << visited << ' ' << expected << '\n';
    }
    return 0;
}
