// Round41 deterministic PSp-transport census of anchored-C4 completions
// for the six known PSp(4,7) orbits O1..O6.
//
// Mathematical basis:
//   A = {0,7,329,16} (anchor induced C4).  Let C be one fixed known 2-cover
//   seed in a PSp orbit O, and let g range over PSp(4,7).  The anchored
//   completions in O are {gC : A subset gC}.  For each such g, T := g^{-1}(A)
//   is a 4-subset of C lying in the PSp orbit of A.  Conversely, if
//   T subset C lies in the PSp orbit of A and w_T maps A -> T, then every
//   anchored completion gC with g^{-1}(A)=T is h(w_T^{-1}(C)) for a unique
//   h in H = Stab_PSp(A).  Hence enumerating all 4-subsets of C that occur
//   in the BFS orbit of A (size 960400), then applying H to w_T^{-1}(C),
//   yields exactly all anchored completions in O (with duplicates from
//   stabilizers removed).
#include <bits/stdc++.h>
using namespace std;

static uint16_t G[5][400];
static uint16_t HL[144][400];
static uint16_t LINES[400][8];
static const int ANCH[4] = {0, 7, 16, 329}; // sorted anchor lines

struct Mask {
  uint64_t w[7];
  bool operator==(const Mask& o) const {
    for (int i = 0; i < 7; i++) if (w[i] != o.w[i]) return false;
    return true;
  }
};
struct MaskHash {
  size_t operator()(const Mask& m) const {
    uint64_t h = 0x9e3779b97f4a7c15ULL;
    for (int i = 0; i < 7; i++) {
      uint64_t x = m.w[i] + 0x9e3779b97f4a7c15ULL;
      x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
      x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
      x ^= x >> 31;
      h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
    }
    return (size_t)h;
  }
};
struct MaskLess {
  bool operator()(const Mask& a, const Mask& b) const {
    for (int i = 6; i >= 0; i--) if (a.w[i] != b.w[i]) return a.w[i] < b.w[i];
    return false;
  }
};
static inline void setbit(Mask& m, int l) { m.w[l >> 6] |= 1ULL << (l & 63); }
static inline bool getbit(const Mask& m, int l) { return (m.w[l >> 6] >> (l & 63)) & 1ULL; }
static inline int popcnt(const Mask& m) {
  int c = 0; for (int i = 0; i < 7; i++) c += __builtin_popcountll(m.w[i]); return c;
}
static string toHex(const Mask& m) {
  char buf[101];
  for (int i = 0; i < 100; i++) {
    int bit = 4 * (99 - i), nib = 0;
    for (int b = 0; b < 4; b++) {
      int idx = bit + b;
      if (idx < 400 && getbit(m, idx)) nib |= 1 << b;
    }
    buf[i] = char(nib < 10 ? '0' + nib : 'a' + (nib - 10));
  }
  buf[100] = 0;
  return string(buf);
}
static Mask parseHex(const string& s) {
  Mask m{}; for (int i = 0; i < 7; i++) m.w[i] = 0;
  if ((int)s.size() != 100) { fprintf(stderr, "bad hex len %zu\n", s.size()); exit(2); }
  for (int i = 0; i < 100; i++) {
    int c = s[i]; int v = c >= '0' && c <= '9' ? c - '0' : (c >= 'a' && c <= 'f' ? c - 'a' + 10 : -1);
    if (v < 0) { fprintf(stderr, "bad hex char\n"); exit(2); }
    int bit = 4 * (99 - i);
    for (int b = 0; b < 4; b++) if ((v >> b) & 1) { if (bit + b >= 400) { fprintf(stderr, "bit>=400\n"); exit(2); } setbit(m, bit + b); }
  }
  return m;
}
static inline uint64_t enc4(const array<int,4>& t) {
  return (uint64_t)t[0] | ((uint64_t)t[1] << 10) | ((uint64_t)t[2] << 20) | ((uint64_t)t[3] << 30);
}
static inline array<int,4> sort4(array<int,4> t) { sort(t.begin(), t.end()); return t; }

int main(int argc, char** argv) {
  (void)argc; (void)argv;
  const string dir = "scratch/known-anchor-gen-round41/";
  // Inputs are copied from tracked experiments into ./inputs; this program is run from repo root or dir.
  string base = getenv("CENSUS_DIR") ? string(getenv("CENSUS_DIR")) : dir;
  string inp = base + "inputs/";
  FILE* f = fopen((inp + "generators_5x400.u16").c_str(), "rb");
  if (!f) { perror("gen"); return 1; }
  if (fread(G, 2, 5 * 400, f) != 5 * 400) { perror("read gen"); return 1; } fclose(f);
  f = fopen((inp + "H_144x400.u16").c_str(), "rb");
  if (!f) { perror("H"); return 1; }
  if (fread(HL, 2, 144 * 400, f) != 144 * 400) { perror("read H"); return 1; } fclose(f);
  f = fopen((base + "lines_400x8.u16").c_str(), "rb");
  if (!f) { perror("lines"); return 1; }
  if (fread(LINES, sizeof(uint16_t), 400 * 8, f) != 400 * 8) { perror("read lines"); return 1; } fclose(f);
  for (int l = 0; l < 400; l++) for (int k = 0; k < 8; k++) if (LINES[l][k] >= 400) { fprintf(stderr, "bad line point table\n"); return 2; }

  // Validate generators and H rows are permutations; H stabilizes anchor setwise.
  for (int g = 0; g < 5; g++) { vector<int> seen(400); for (int l = 0; l < 400; l++) { if (G[g][l] >= 400) { fprintf(stderr, "bad gen perm\n"); return 2; } seen[G[g][l]]++; } for (int l = 0; l < 400; l++) if (seen[l] != 1) { fprintf(stderr, "gen not perm\n"); return 2; } }
  for (int h = 0; h < 144; h++) {
    vector<int> seen(400); for (int l = 0; l < 400; l++) { if (HL[h][l] >= 400) { fprintf(stderr, "bad H perm\n"); return 2; } seen[HL[h][l]]++; }
    for (int l = 0; l < 400; l++) if (seen[l] != 1) { fprintf(stderr, "H row not perm\n"); return 2; }
    array<int,4> R; for (int i = 0; i < 4; i++) R[i] = HL[h][ANCH[i]]; R = sort4(R);
    for (int i = 0; i < 4; i++) if (R[i] != ANCH[i]) { fprintf(stderr, "H row %d does not stabilize anchor\n", h); return 2; }
  }
  // Identity present?
  bool hasId = false;
  for (int h = 0; h < 144; h++) { bool id = true; for (int l = 0; l < 400; l++) if (HL[h][l] != l) { id = false; break; } if (id) hasId = true; }
  if (!hasId) { fprintf(stderr, "H lacks identity\n"); return 2; }

  // BFS on sorted anchor 4-tuples under five PSp line permutations.
  array<int,4> root; for (int i = 0; i < 4; i++) root[i] = ANCH[i];
  vector<array<int,4>> states; states.reserve(1000000);
  vector<int> parent; parent.reserve(1000000);
  vector<uint8_t> pgen; pgen.reserve(1000000);
  unordered_map<uint64_t,int> idx; idx.reserve(2000000); idx.max_load_factor(0.5f);
  states.push_back(root); parent.push_back(-1); pgen.push_back(255); idx.emplace(enc4(root), 0);
  for (size_t qi = 0; qi < states.size(); qi++) {
    auto T = states[qi];
    for (int s = 0; s < 5; s++) {
      array<int,4> U; for (int i = 0; i < 4; i++) U[i] = G[s][T[i]]; U = sort4(U);
      uint64_t k = enc4(U);
      auto it = idx.find(k);
      if (it == idx.end()) {
        int ni = (int)states.size(); idx.emplace(k, ni);
        states.push_back(U); parent.push_back((int)qi); pgen.push_back((uint8_t)s);
      }
    }
  }
  fprintf(stderr, "anchor orbit size %zu\n", states.size());
  if (states.size() != 960400 || idx.size() != 960400) { fprintf(stderr, "orbit size mismatch\n"); return 3; }

  auto reconstruct = [&](int id) -> vector<uint16_t> {
    vector<uint8_t> path;
    for (int x = id; parent[x] >= 0; x = parent[x]) path.push_back(pgen[x]);
    vector<uint16_t> w(400), nw(400);
    for (int l = 0; l < 400; l++) w[l] = (uint16_t)l;
    for (int i = (int)path.size() - 1; i >= 0; i--) {
      int s = path[i];
      for (int l = 0; l < 400; l++) nw[l] = G[s][w[l]];
      w.swap(nw);
    }
    return w;
  };

  // Read seeds.tsv: skip header, fields label, row, hex.
  vector<pair<string,Mask>> seeds;
  {
    FILE* sf = fopen((base + "seeds.tsv").c_str(), "r");
    if (!sf) { perror("seeds.tsv"); return 1; }
    char line[4096];
    while (fgets(line, sizeof(line), sf)) {
      if (line[0] == '#') continue;
      char lab[32], hx[256];
      if (sscanf(line, "%31s %*d %255s", lab, hx) == 2) seeds.push_back({string(lab), parseHex(string(hx))});
    }
    fclose(sf);
  }
  if (seeds.size() != 6) { fprintf(stderr, "expected 6 seeds got %zu\n", seeds.size()); return 4; }
  // Validate seeds are valid 2-covers on all 400 points.
  for (auto& sp : seeds) {
    const Mask& C = sp.second;
    if (popcnt(C) != 100) { fprintf(stderr, "seed %s popcount %d\n", sp.first.c_str(), popcnt(C)); return 4; }
    int loads[400] = {0};
    for (int l = 0; l < 400; l++) if (getbit(C, l)) for (int k = 0; k < 8; k++) loads[LINES[l][k]]++;
    for (int p = 0; p < 400; p++) if (loads[p] != 2) { fprintf(stderr, "seed %s point %d load %d\n", sp.first.c_str(), p, loads[p]); return 4; }
  }

  map<Mask, int, MaskLess> orbitIndex; // canonical rep -> orbit id
  struct Orbit { Mask rep; int weight; int stab; string label; long long tHits; };
  vector<Orbit> orbits;
  unordered_map<Mask, uint8_t, MaskHash> rawLabel;
  rawLabel.reserve(100000);
  vector<long long> tHitsBySeed(seeds.size(), 0);

  for (size_t si = 0; si < seeds.size(); si++) {
    const string& label = seeds[si].first;
    const Mask& C = seeds[si].second;
    vector<int> lines;
    for (int l = 0; l < 400; l++) if (getbit(C, l)) lines.push_back(l);
    if (lines.size() != 100) return 5;
    long long tHits = 0;
    for (int a = 0; a < 100; a++) for (int b = a + 1; b < 100; b++) for (int c = b + 1; c < 100; c++) for (int d = c + 1; d < 100; d++) {
      array<int,4> T = {lines[a], lines[b], lines[c], lines[d]};
      T = sort4(T);
      auto it = idx.find(enc4(T));
      if (it == idx.end()) continue;
      int id = it->second;
      // Check T is really the BFS state and reconstruct w_T: A -> T.
      for (int i = 0; i < 4; i++) if (states[id][i] != T[i]) { fprintf(stderr, "state mismatch\n"); return 6; }
      vector<uint16_t> w = reconstruct(id);
      array<int,4> img; for (int i = 0; i < 4; i++) img[i] = w[ANCH[i]]; img = sort4(img);
      for (int i = 0; i < 4; i++) if (img[i] != T[i]) { fprintf(stderr, "reconstruct check failed\n"); return 6; }
      vector<uint16_t> invw(400);
      for (int l = 0; l < 400; l++) invw[w[l]] = (uint16_t)l;
      Mask D{}; for (int i = 0; i < 7; i++) D.w[i] = 0;
      for (int l : lines) setbit(D, invw[l]);
      if (popcnt(D) != 100) { fprintf(stderr, "D popcount !=100\n"); return 7; }
      for (int i = 0; i < 4; i++) if (!getbit(D, ANCH[i])) { fprintf(stderr, "D lacks anchor\n"); return 7; }
      // D should be a valid 2-cover (PSp image of C); check cheaply via loads.
      // Orbit under H, canonical rep = numeric minimum.
      vector<Mask> orb; orb.reserve(144);
      for (int h = 0; h < 144; h++) {
        Mask M{}; for (int i = 0; i < 7; i++) M.w[i] = 0;
        for (int l = 0; l < 100; l++) { int l2 = lines[l]; setbit(M, HL[h][invw[l2]]); }
        if (popcnt(M) != 100) { fprintf(stderr, "orbit member popcount !=100\n"); return 7; }
        orb.push_back(M);
      }
      sort(orb.begin(), orb.end(), MaskLess());
      orb.erase(unique(orb.begin(), orb.end(), [](const Mask& x, const Mask& y) { return x == y; }), orb.end());
      Mask rep = orb[0];
      int weight = (int)orb.size();
      if (144 % weight != 0) { fprintf(stderr, "bad orbit weight %d\n", weight); return 7; }
      auto oi = orbitIndex.find(rep);
      if (oi == orbitIndex.end()) {
        int oid = (int)orbits.size(); orbitIndex[rep] = oid;
        orbits.push_back({rep, weight, 144 / weight, label, 1});
      } else {
        int oid = oi->second;
        if (orbits[oid].label != label) { fprintf(stderr, "same H-orbit seen from different PSp label %s vs %s\n", orbits[oid].label.c_str(), label.c_str()); return 8; }
        if (orbits[oid].weight != weight) { fprintf(stderr, "orbit weight inconsistency\n"); return 8; }
        orbits[oid].tHits++;
      }
      for (const Mask& M : orb) {
        auto ins = rawLabel.emplace(M, (uint8_t)si);
        if (!ins.second && ins.first->second != (uint8_t)si) { fprintf(stderr, "raw mask in two labels\n"); return 8; }
      }
      tHits++;
    }
    tHitsBySeed[si] = tHits;
    fprintf(stderr, "seed %s: T hits in anchor orbit = %lld\n", label.c_str(), tHits);
  }

  // Sort orbits by label then rep for deterministic output.
  vector<int> order(orbits.size()); iota(order.begin(), order.end(), 0);
  sort(order.begin(), order.end(), [&](int a, int b) {
    if (orbits[a].label != orbits[b].label) return orbits[a].label < orbits[b].label;
    MaskLess less; return less(orbits[a].rep, orbits[b].rep);
  });
  FILE* of = fopen((base + "generated_orbits.tsv").c_str(), "w");
  if (!of) { perror("orbits out"); return 1; }
  fprintf(of, "#idx\tlabel\tweight\tstab\tT_hits\tcanonical_rep_hex\n");
  map<string, pair<long long,long long>> byLabel; // label -> (num orbits, weight sum)
  long long totalWeight = 0;
  for (size_t k = 0; k < order.size(); k++) {
    const Orbit& o = orbits[order[k]];
    fprintf(of, "%zu\t%s\t%d\t%d\t%lld\t%s\n", k, o.label.c_str(), o.weight, o.stab, o.tHits, toHex(o.rep).c_str());
    byLabel[o.label].first++; byLabel[o.label].second += o.weight;
    totalWeight += o.weight;
  }
  fclose(of);

  // Sort raw masks by label then numeric for output.
  vector<pair<string,Mask>> rawSorted;
  rawSorted.reserve(rawLabel.size());
  for (auto& kv : rawLabel) rawSorted.push_back({seeds[kv.second].first, kv.first});
  sort(rawSorted.begin(), rawSorted.end(), [&](const auto& a, const auto& b) {
    if (a.first != b.first) return a.first < b.first;
    MaskLess less; return less(a.second, b.second);
  });
  FILE* rf = fopen((base + "generated_raw_masks.tsv").c_str(), "w");
  if (!rf) { perror("raw out"); return 1; }
  fprintf(rf, "#label\tmask_hex\n");
  for (auto& p : rawSorted) fprintf(rf, "%s\t%s\n", p.first.c_str(), toHex(p.second).c_str());
  fclose(rf);

  FILE* sf = fopen((base + "generated_summary.txt").c_str(), "w");
  fprintf(sf, "anchor_orbit_size %zu\n", states.size());
  fprintf(sf, "seeds %zu\n", seeds.size());
  fprintf(sf, "distinct_H_orbits %zu\n", orbits.size());
  fprintf(sf, "sum_orbit_weights %lld\n", totalWeight);
  fprintf(sf, "distinct_raw_masks %zu\n", rawLabel.size());
  for (size_t si = 0; si < seeds.size(); si++) fprintf(sf, "T_hits %s %lld\n", seeds[si].first.c_str(), tHitsBySeed[si]);
  map<int,int> wHist, sHist;
  for (auto& o : orbits) { wHist[o.weight]++; sHist[o.stab]++; }
  for (auto& kv : wHist) fprintf(sf, "orbit_weight_hist %d %d\n", kv.first, kv.second);
  for (auto& kv : sHist) fprintf(sf, "orbit_stab_hist %d %d\n", kv.first, kv.second);
  for (auto& kv : byLabel) fprintf(sf, "label_orbits %s %lld %lld\n", kv.first.c_str(), kv.second.first, kv.second.second);
  fclose(sf);
  fprintf(stderr, "DONE orbits=%zu sumWeights=%lld rawDistinct=%zu\n", orbits.size(), totalWeight, rawLabel.size());
  if (totalWeight != (long long)rawLabel.size()) { fprintf(stderr, "WARNING: sum weights != distinct raw count\n"); return 9; }
  return 0;
}
