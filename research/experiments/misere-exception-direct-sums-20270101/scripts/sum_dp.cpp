// Independent full-state DP for direct sums of six-vertex placement games.
// Input: case count, then `id k safe_mask...` lines.  Each component uses
// six key bits, so a key directly records the occupied points in every copy.
// Output: `id h visited_states expected_states`.  No cap or truncation is used.
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

static constexpr uint64_t EMPTY = ~0ULL;
static uint64_t mix(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

struct Table {
    vector<uint64_t> keys;
    vector<uint8_t> values;
    size_t mask;
    size_t used = 0;

    explicit Table(size_t expected) {
        size_t capacity = 1024;
        while (capacity < expected * 2) capacity <<= 1;
        keys.assign(capacity, EMPTY);
        values.resize(capacity);
        mask = capacity - 1;
    }

    int get(uint64_t key) const {
        size_t i = mix(key) & mask;
        while (keys[i] != EMPTY && keys[i] != key) i = (i + 1) & mask;
        return keys[i] == key ? values[i] : -1;
    }

    void put(uint64_t key, int value) {
        size_t i = mix(key) & mask;
        while (keys[i] != EMPTY && keys[i] != key) i = (i + 1) & mask;
        if (keys[i] == EMPTY) {
            keys[i] = key;
            ++used;
        }
        values[i] = static_cast<uint8_t>(value);
    }
};

int K;
vector<uint64_t> safe;
Table* table;

int solve(uint64_t key) {
    int found = table->get(key);
    if (found >= 0) return found;
    uint64_t seen = 0;
    bool move = false;
    for (int i = 0; i < K; ++i) {
        int state = (key >> (6 * i)) & 63;
        for (int p = 0; p < 6; ++p) {
            if (state & (1 << p)) continue;
            int child = state | (1 << p);
            if ((safe[i] >> child) & 1ULL) {
                move = true;
                seen |= 1ULL << solve(key | (1ULL << (6 * i + p)));
            }
        }
    }
    int value;
    if (!move) {
        value = 1;
    } else {
        value = 0;
        while ((seen >> value) & 1ULL) ++value;
    }
    table->put(key, value);
    return value;
}

int main() {
    int cases;
    if (!(cin >> cases)) return 2;
    for (int ci = 0; ci < cases; ++ci) {
        string id;
        if (!(cin >> id >> K)) return 2;
        if (K < 1 || K > 10) {
            cerr << "component count outside the six-bit sentinel range: " << K << '\n';
            return 2;
        }
        safe.resize(K);
        size_t expected = 1;
        for (int i = 0; i < K; ++i) {
            cin >> safe[i];
            expected *= __builtin_popcountll(safe[i]);
        }
        Table local(expected);
        table = &local;
        int value = solve(0);
        cout << id << ' ' << value << ' ' << local.used << ' ' << expected << '\n';
    }
    return 0;
}
