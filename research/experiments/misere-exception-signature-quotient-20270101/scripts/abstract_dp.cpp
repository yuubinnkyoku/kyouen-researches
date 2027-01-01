#include "abstract_behaviors.hpp"

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>

using namespace std;
using State = uint64_t;

int K;
vector<pair<int, State>> states;

void generate(int start, int left, int depth_sum, State code) {
    if (left == 0) {
        states.push_back({depth_sum, code});
        return;
    }
    int position = K - left;
    for (int id = start; id < static_cast<int>(kBehaviors.size()); ++id) {
        generate(id, left - 1, depth_sum + kBehaviors[id].depth,
                 code | (State(id) << (4 * position)));
    }
}

array<int, 10> decode(State code) {
    array<int, 10> ids{};
    for (int i = 0; i < K; ++i) ids[i] = (code >> (4 * i)) & 15;
    return ids;
}

State encode(array<int, 10> ids) {
    sort(ids.begin(), ids.begin() + K);
    State code = 0;
    for (int i = 0; i < K; ++i) code |= State(ids[i]) << (4 * i);
    return code;
}

int predicted(const array<int, 10>& ids) {
    int x = 0;
    bool big = false;
    bool has_a = false;
    for (int i = 0; i < K; ++i) {
        const auto& behavior = kBehaviors[ids[i]];
        x ^= behavior.g;
        big = big || behavior.g >= 2;
        has_a = has_a || behavior.is_a;
    }
    if (big || has_a) return x;
    return x == 0 ? 1 : (x == 1 ? 0 : x);
}

int main() {
    size_t total_mismatches = 0;
    for (K = 1; K <= 10; ++K) {
        states.clear();
        generate(0, K, 0, 0);
        sort(states.begin(), states.end(), [](const auto& a, const auto& b) {
            return a.first < b.first;
        });
        unordered_map<State, uint8_t> values;
        values.max_load_factor(0.7);
        values.reserve(static_cast<size_t>(states.size() * 1.5));
        size_t mismatches = 0;
        for (const auto& entry : states) {
            State code = entry.second;
            auto ids = decode(code);
            array<bool, 256> seen{};
            bool move = false;
            for (int i = 0; i < K; ++i) {
                for (int child : kBehaviors[ids[i]].children) {
                    move = true;
                    auto child_ids = ids;
                    child_ids[i] = child;
                    State child_code = encode(child_ids);
                    auto found = values.find(child_code);
                    if (found == values.end()) {
                        cerr << "uncomputed child k=" << K << " code=" << code
                             << " child=" << child_code << '\n';
                        return 3;
                    }
                    seen[found->second] = true;
                }
            }
            int value = 0;
            if (!move) {
                value = 1;
            } else {
                while (seen[value]) ++value;
            }
            values.emplace(code, static_cast<uint8_t>(value));
            int expected = predicted(ids);
            if (value != expected) {
                ++mismatches;
                ++total_mismatches;
                if (mismatches <= 5) {
                    cout << "MISMATCH k=" << K << " code=" << code
                         << " actual=" << value << " expected=" << expected << " ids=";
                    for (int i = 0; i < K; ++i) {
                        const auto& behavior = kBehaviors[ids[i]];
                        cout << ids[i] << "(class" << behavior.witness_class
                             << ",state" << behavior.witness_state << ") ";
                    }
                    cout << '\n';
                }
            }
        }
        if (values.size() != states.size()) {
            cerr << "state/value size mismatch k=" << K << " states=" << states.size()
                 << " values=" << values.size() << '\n';
            return 4;
        }
        cout << "k=" << K << " states=" << states.size()
             << " mismatches=" << mismatches << '\n';
    }
    return total_mismatches == 0 ? 0 : 2;
}
