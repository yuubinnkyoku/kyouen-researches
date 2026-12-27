// Independent small single-thread enumerator for normalized partial-spread trades.
// Written from the incidence geometry / decomposition only; does not include or
// call pback_general.cpp.  std::bitset is used for both point sets and line sets.
// Search-order details are chosen to reproduce the documented DFS counters:
//   nodes        = number of C-DFS calls (including leaves and pruned calls)
//   leaves[k]    = complete covers of Z0 by k positive-r lines
//   tried        = completionsTried = sum leaves[k] (no leaf cap)
//   Dleaves      = leaves of the increasing D-subset enumeration
//   exactCalls   = exactCoverN invocations passing the two early necessary tests
//   exactNodes   = exact-cover recursion calls that expand a nonempty remainder
//                  at depth < NN (same counter convention as the tracked code)
// Optional --noearly additionally runs the exact-cover recursion on invocations
// rejected by an early test, solely to test that those tests never hide a cover.
#include <bits/stdc++.h>
using namespace std;
using U64 = uint64_t;
static constexpr int NL = 400;
static constexpr U64 FULL56 = (1ULL << 56) - 1;

static int linePts[NL][8];
static bitset<NL> lineMask[NL];
static bitset<NL> adjMask[NL];   // lines meeting l (l excluded)
static bitset<NL> skewMask[NL];  // lines skew to l (l excluded)
static int throughPtr[NL][8];
static int targetA = 21, NN = 13;
static vector<array<int, 8>> tupleList;

struct Result {
    U64 nodes = 0;
    U64 leaves[32] = {0};
    U64 tried = 0;
    U64 dleaves = 0;
    U64 invocations = 0;
    U64 exactCalls = 0;
    U64 exactNodes = 0;
    U64 recCallsAll = 0;   // only populated with --noearly (all invocations)
    U64 recNodesAll = 0;
    U64 recSolutionsAll = 0;
    bool found = false;
    bool capped = false;
    vector<int> P, N;
    int tupleIdx = -1;
};

static void loadGeometry(const char* path) {
    ifstream in(path);
    if (!in) { cerr << "cannot open geometry " << path << "\n"; exit(3); }
    for (int l = 0; l < NL; ++l) {
        for (int j = 0; j < 8; ++j) {
            if (!(in >> linePts[l][j])) { cerr << "bad geometry\n"; exit(3); }
            lineMask[l].set(linePts[l][j]);
        }
        if (lineMask[l].count() != 8) { cerr << "line mask count\n"; exit(3); }
    }
}

static void buildIncidence() {
    for (int l = 0; l < NL; ++l) {
        bitset<NL> a;
        for (int j = 0; j < 8; ++j) {
            int p = linePts[l][j];
            for (int m = 0; m < NL; ++m)
                if (m != l && lineMask[m].test(p)) a.set(m);
        }
        adjMask[l] = a;
        skewMask[l] = ~a;
        skewMask[l].reset(l);
        if (a.count() != 56 || skewMask[l].count() != 343) { cerr << "adjacency count\n"; exit(3); }
    }
    // throughPtr[p] in increasing line-id order
    for (int p = 0; p < NL; ++p) {
        int c = 0;
        for (int l = 0; l < NL; ++l) if (lineMask[l].test(p)) {
            if (c >= 8) { cerr << "pencil overflow\n"; exit(3); }
            throughPtr[p][c++] = l;
        }
        if (c != 8) { cerr << "pencil count\n"; exit(3); }
    }
    // Derive the tuple set from the pencils of line0's points, not from a
    // hard-coded line list.  lines 1,13,19 are the normalized first three.
    vector<int> pencil[8];
    for (int p = 0; p < 8; ++p)
        for (int l = 0; l < NL; ++l)
            if (lineMask[l].test(p) && l != 0) pencil[p].push_back(l);
    for (int p = 0; p < 8; ++p) if (pencil[p].size() != 7) { cerr << "pencil size\n"; exit(3); }
    if (!(pencil[0] == vector<int>{1,2,3,4,5,6,7} &&
          pencil[1] == vector<int>{8,9,10,11,12,13,14} &&
          pencil[2] == vector<int>{15,16,17,18,19,20,21} &&
          pencil[3] == vector<int>{22,23,24,25,26,27,28} &&
          pencil[4] == vector<int>{29,30,31,32,33,34,35} &&
          pencil[5] == vector<int>{36,37,38,39,40,41,42} &&
          pencil[6] == vector<int>{43,44,45,46,47,48,49} &&
          pencil[7] == vector<int>{50,51,52,53,54,55,56})) {
        cerr << "unexpected pencils in geometry ordering\n"; exit(3);
    }
    for (int a : pencil[3]) for (int b : pencil[4]) for (int c : pencil[5])
        for (int d : pencil[6]) for (int e : pencil[7])
            tupleList.push_back({1, 13, 19, a, b, c, d, e});
    if (tupleList.size() != 16807) { cerr << "tuple count\n"; exit(3); }
}

struct Solver {
    int crossers[8];
    bitset<NL> Z0;
    int zpts[56];
    int zid[NL];
    U64 cov[NL];             // 56-bit local mask of Z0 points hit by line
    vector<int> cols[56];    // positive-r lines through Z0 point i, increasing
    int c12list[NL], nc12 = 0;
    int sel[32];
    long long nsolves = 1;  // worker stops after first solution; keep same behavior
    Result* out;

    void setCoveredPoint(int i, int l) { cols[i].push_back(l); }

    void setup(const int cr[8], Result* res) {
        memcpy(crossers, cr, sizeof(crossers));
        out = res;
        Z0.reset();
        for (int i = 0; i < 8; ++i) Z0 |= lineMask[cr[i]];
        for (int p = 0; p < 8; ++p) Z0.reset(p);
        if (Z0.count() != 56) { cerr << "Z0 count\n"; exit(3); }
        for (int p = 0; p < NL; ++p) zid[p] = -1;
        int zi = 0;
        for (int p = 0; p < NL; ++p) if (Z0.test(p)) { zpts[zi] = p; zid[p] = zi; ++zi; }
        if (zi != 56) { cerr << "zpts\n"; exit(3); }
        for (int i = 0; i < 56; ++i) { cols[i].clear(); if (cols[i].capacity() < 8) cols[i].reserve(8); }
        fill(cov, cov + NL, 0ULL);
        for (int l = 0; l < NL; ++l) {
            if (!skewMask[0].test(l)) continue;
            U64 cv = 0;
            for (int j = 0; j < 8; ++j) {
                int q = linePts[l][j];
                if (zid[q] >= 0) cv |= (1ULL << zid[q]);
            }
            cov[l] = cv;
            for (int i = 0; i < 56; ++i) if ((cv >> i) & 1ULL) cols[i].push_back(l);
        }
        nc12 = 0;
        bitset<NL> c12 = skewMask[0];
        for (int i = 0; i < 8; ++i) c12 &= skewMask[cr[i]];
        for (int l = 0; l < NL; ++l) if (c12.test(l)) c12list[nc12++] = l;
        // r=0 candidates among lines skew to line0 must be exactly C12
        int nr0 = 0;
        for (int l = 0; l < NL; ++l) if (skewMask[0].test(l) && cov[l] == 0) ++nr0;
        if (nr0 != nc12) { cerr << "C12 mismatch " << nr0 << " " << nc12 << "\n"; exit(3); }
        for (int i = 0; i < 56; ++i) if (cols[i].empty() || cols[i].size() > 8) { cerr << "cols\n"; exit(3); }
    }

    bool exactCoverN(const bitset<NL>& Z1, const bitset<NL>& Dlines, bitset<NL>& outN, bool noEarly) {
        if (Z1.count() != (size_t)(8 * NN)) { cerr << "Z1 count\n"; exit(3); }
        vector<int> cand;
        cand.reserve(nc12);
        for (int ii = 0; ii < nc12; ++ii) {
            int l = c12list[ii];
            if (Dlines.test(l)) continue;
            if ((lineMask[l] & ~Z1).any()) continue;
            cand.push_back(l);
        }
        bool earlyOK = true;
        if ((int)cand.size() < NN) earlyOK = false;
        if (earlyOK) {
            int cnt[NL] = {0};
            for (int l : cand) for (int j = 0; j < 8; ++j) cnt[linePts[l][j]]++;
            for (int p = 0; p < NL; ++p) if (Z1.test(p) && cnt[p] == 0) { earlyOK = false; break; }
        }
        if (earlyOK) out->exactCalls++;
        bool run = earlyOK || noEarly;
        if (!run) return false;
        out->recCallsAll++;
        bitset<NL> inCand;
        for (int l : cand) inCand.set(l);
        bitset<NL> remaining = Z1;
        int chosen[32] = {0};
        U64 localNodes = 0;
        struct Rec {
            Solver* s;
            Result* out;
            vector<int> cand;
            bitset<NL> inCand;
            int* chosen;
            bool noEarly;
            U64* localNodes;
            bool dfs(int depth, const bitset<NL>& rem) {
                if (rem.none()) return depth == NN;
                if (depth >= NN) return false;
                // Count only expanding calls; rejected early invocations use separate counter.
                out->exactNodes++;
                (*localNodes)++;
                int bestp = -1, bestc = 1000;
                for (int p = 0; p < NL; ++p) if (rem.test(p)) {
                    int c = 0;
                    for (int j = 0; j < 8; ++j) {
                        int l = throughPtr[p][j];
                        if (inCand.test(l) && (lineMask[l] & ~rem).none()) c++;
                    }
                    if (c == 0) return false;
                    if (c < bestc) { bestc = c; bestp = p; if (c == 1) break; }
                }
                if (bestp < 0) return false;
                for (int j = 0; j < 8; ++j) {
                    int l = throughPtr[bestp][j];
                    if (!inCand.test(l)) continue;
                    if ((lineMask[l] & ~rem).any()) continue;
                    bitset<NL> rem2 = rem & ~lineMask[l];
                    chosen[depth] = l;
                    if (dfs(depth + 1, rem2)) return true;
                }
                return false;
            }
        };
        Rec rec;
        rec.s = this; rec.out = out; rec.cand = cand; rec.inCand = inCand;
        rec.chosen = chosen; rec.noEarly = noEarly; rec.localNodes = &localNodes;
        bool ok = rec.dfs(0, remaining);
        if (!earlyOK && ok) out->recSolutionsAll++;
        if (!earlyOK) out->recNodesAll += localNodes;
        if (ok) for (int i = 0; i < NN; ++i) outN.set(chosen[i]);
        return ok;
    }

    void recordSolution(int k, int d, const int dsel[32], const bitset<NL>& outN) {
        out->found = true;
        out->P.clear(); out->N.clear();
        for (int i = 0; i < k; ++i) out->P.push_back(sel[i]);
        for (int i = 0; i < d; ++i) out->P.push_back(dsel[i]);
        out->P.push_back(0);
        for (int i = 0; i < 8; ++i) out->N.push_back(crossers[i]);
        for (int l = 0; l < NL; ++l) if (outN.test(l)) out->N.push_back(l);
        if ((int)out->P.size() != targetA || (int)out->N.size() != targetA) {
            cerr << "found solution size wrong\n"; exit(3);
        }
    }

    void leaf(int k, bool noEarly) {
        if (out->found) return;
        out->leaves[k]++;
        out->tried++;
        if (k > targetA - 1) return;
        int d = targetA - 1 - k;
        bitset<NL> nc;
        for (int i = 0; i < k; ++i) nc |= lineMask[sel[i]];
        nc &= ~Z0;
        for (int p = 0; p < 8; ++p) nc.reset(p);
        if (nc.count() != (size_t)(8 * k - 56)) { cerr << "NC count\n"; exit(3); }
        if (d == 0) {
            bitset<NL> dl, outN;
            out->invocations++;
            if (exactCoverN(nc, dl, outN, noEarly)) {
                int dummy[32] = {0};
                recordSolution(k, 0, dummy, outN);
            }
            return;
        }
        vector<int> allowed;
        allowed.reserve(nc12);
        for (int ii = 0; ii < nc12; ++ii) {
            int l = c12list[ii];
            if ((lineMask[l] & nc).any()) continue;
            allowed.push_back(l);
        }
        if ((int)allowed.size() < d) return;
        int dsel[32] = {0};
        nc_current = nc;
        curK = k;
        curD = d;
        struct Runner {
            Solver* s; int d; vector<int>* allowed; int* dsel; bool noEarly;
            void run(int start, int depth, const bitset<NL>& forbid,
                     const bitset<NL>& R, bitset<NL>& dl) {
                if (s->out->found) return;
                if (depth == d) {
                    s->out->dleaves++;
                    bitset<NL> Z1 = s->nc_current | R;
                    bitset<NL> outN;
                    s->out->invocations++;
                    if (s->exactCoverN(Z1, dl, outN, noEarly)) {
                        s->recordSolution(s->curK, s->curD, dsel, outN);
                    }
                    return;
                }
                if ((int)allowed->size() - start < d - depth) return;
                for (int ii = start; ii < (int)allowed->size(); ++ii) {
                    int l = (*allowed)[ii];
                    if (forbid.test(l)) continue;
                    dsel[depth] = l;
                    dl.set(l);
                    bitset<NL> nf = forbid | adjMask[l];
                    bitset<NL> nr = R | lineMask[l];
                    run(ii + 1, depth + 1, nf, nr, dl);
                    dl.reset(l);
                    if (s->out->found) return;
                }
            }
        };
        Runner r;
        r.s = this; r.d = d; r.allowed = &allowed; r.dsel = dsel; r.noEarly = noEarly;
        bitset<NL> forbidZero, Rzero, dlZero;
        r.run(0, 0, forbidZero, Rzero, dlZero);
    }

    bitset<NL> nc_current;
    int curK = 0, curD = 0;

    void dfs(U64 covered, const bitset<NL>& forbid, int k, bool noEarly) {
        out->nodes++;
        if (covered == FULL56) { leaf(k, noEarly); return; }
        if (k >= targetA - 1) return;
        int best = -1, bestn = 1000;
        for (int i = 0; i < 56; ++i) if (!((covered >> i) & 1ULL)) {
            int c = 0;
            for (int l : cols[i]) if (!forbid.test(l)) c++;
            if (c == 0) return;
            if (c < bestn) { bestn = c; best = i; if (c == 1) break; }
        }
        if (best < 0) return;
        for (int l : cols[best]) {
            if (forbid.test(l)) continue;
            sel[k] = l;
            bitset<NL> nf = forbid | adjMask[l];
            dfs(covered | cov[l], nf, k + 1, noEarly);
            if (out->found) return;
        }
    }

    void run(const int cr[8], Result* res, bool noEarly) {
        setup(cr, res);
        bitset<NL> forbid;
        dfs(0, forbid, 0, noEarly);
    }
};

int main(int argc, char** argv) {
    // usage: indep_enumerator <geom.txt> <mode a20|a21|a22|a23|a24> [--noearly] idx...
    if (argc < 3) { cerr << "usage\n"; return 2; }
    loadGeometry(argv[1]);
    buildIncidence();
    string mode = argv[2];
    if (mode == "a20") { targetA = 20; NN = 12; }
    else if (mode == "a21") { targetA = 21; NN = 13; }
    else if (mode == "a22") { targetA = 22; NN = 14; }
    else if (mode == "a23") { targetA = 23; NN = 15; }
    else if (mode == "a24") { targetA = 24; NN = 16; }
    else { cerr << "bad mode\n"; return 2; }
    if (NN != targetA - 8) return 2;
    bool noEarly = false;
    vector<int> idxs;
    for (int a = 3; a < argc; ++a) {
        string s = argv[a];
        if (s == "--noearly") { noEarly = true; continue; }
        idxs.push_back(atoi(s.c_str()));
    }
    cout << "mode " << mode << " TARGET " << targetA << " NN " << NN
         << " tuples " << tupleList.size() << " noEarly " << (noEarly ? 1 : 0) << "\n";
    for (int idx : idxs) {
        if (idx < 0 || idx >= (int)tupleList.size()) { cerr << "bad idx " << idx << "\n"; return 2; }
        Result res;
        Solver solver;
        auto cr = tupleList[idx];
        solver.run(cr.data(), &res, noEarly);
        cout << "ROW\t" << idx << "\t" << mode << "\t";
        for (int j = 0; j < 8; ++j) cout << cr[j] << (j == 7 ? "\t" : ",");
        cout << res.nodes << "\t";
        bool first = true;
        for (int k = 0; k < 32; ++k) if (res.leaves[k]) {
            if (!first) cout << ",";
            cout << "k" << k << ":" << res.leaves[k];
            first = false;
        }
        cout << "\t" << res.tried << "\t" << res.dleaves << "\t" << res.invocations
             << "\t" << res.exactCalls << "\t" << res.exactNodes << "\t"
             << (res.found ? 1 : 0) << "\t" << res.recCallsAll << "\t"
             << res.recNodesAll << "\t" << res.recSolutionsAll << "\n";
        if (res.found) {
            cout << "FOUND\t" << idx << "\tP";
            for (int l : res.P) cout << " " << l;
            cout << "\tN";
            for (int l : res.N) cout << " " << l;
            cout << "\n";
        }
    }
    return 0;
}
