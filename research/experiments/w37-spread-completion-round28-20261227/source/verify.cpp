// Round28 independent C++ cross-check.
// Reads the integer geometry dump and job list generated from tracked inputs;
// independently derives candidates, runs Knuth DLX and a bitmask exact-cover
// enumerator, and brute-forces pairwise-skew candidate subsets (<=20 candidates).
// Scratch-only. Compile: g++ -O2 -std=c++17 verify.cpp -o verify.exe
#include <bits/stdc++.h>
using namespace std;

static const int NP = 400, NL = 400, PL = 8;

struct Job {
    string label;
    vector<int> base;
};

struct DLX {
    int ncols, nrows, nNodes, nxt;
    vector<int> L, R, U, D, C, S, rowid;
    long long nodes = 0, rowsTried = 0, deadColumns = 0, solCount = 0;
    long long solCap = 100000, nodeCap = 100000000;
    bool capHit = false;
    vector<int> cur;

    DLX(int nc, const vector<array<uint64_t, 4>>& rows) : ncols(nc), nrows((int)rows.size()) {
        int total = 0;
        for (auto& r : rows) for (uint64_t w : r) total += __builtin_popcountll(w);
        nNodes = 1 + ncols + total;
        L.assign(nNodes, 0); R.assign(nNodes, 0); U.assign(nNodes, 0); D.assign(nNodes, 0);
        C.assign(nNodes, 0); S.assign(nNodes, 0); rowid.assign(nNodes, -1);
        for (int c = 0; c < ncols; ++c) {
            int h = c + 1;
            L[h] = (c == 0 ? 0 : h - 1);
            R[h] = (c == ncols - 1 ? 0 : h + 1);
            U[h] = h; D[h] = h; C[h] = h;
        }
        R[0] = 1; L[0] = ncols; D[0] = 0; U[0] = 0;
        nxt = 1 + ncols;
        for (int ri = 0; ri < nrows; ++ri) {
            int first = -1, prev = -1;
            for (int c = 0; c < ncols; ++c) {
                if (!((rows[ri][c >> 6] >> (c & 63)) & 1ULL)) continue;
                int h = c + 1, node = nxt++;
                C[node] = h; rowid[node] = ri;
                if (prev == -1) { L[node] = node; R[node] = node; first = node; }
                else {
                    L[node] = prev; R[node] = R[prev];
                    R[prev] = node; L[R[node]] = node;
                }
                prev = node;
                U[node] = U[h]; D[node] = h;
                D[U[h]] = node; U[h] = node; S[h]++;
            }
            (void)first;
        }
        assert(nxt == nNodes);
    }
    void cover(int c) {
        R[L[c]] = R[c]; L[R[c]] = L[c];
        for (int i = D[c]; i != c; i = D[i])
            for (int j = R[i]; j != i; j = R[j]) {
                U[D[j]] = U[j]; D[U[j]] = D[j]; S[C[j]]--;
            }
    }
    void uncover(int c) {
        for (int i = U[c]; i != c; i = U[i])
            for (int j = L[i]; j != i; j = L[j]) {
                S[C[j]]++; U[D[j]] = j; D[U[j]] = j;
            }
        R[L[c]] = c; L[R[c]] = c;
    }
    void search() {
        nodes++;
        if (nodes > nodeCap) { capHit = true; return; }
        if (R[0] == 0) {
            solCount++;
            if (solCount >= solCap) { capHit = true; }
            return;
        }
        int best = R[0], bests = S[best];
        for (int c = R[0]; c != 0; c = R[c]) {
            if (S[c] < bests) { best = c; bests = S[c]; if (bests == 0) break; }
        }
        if (bests == 0) { deadColumns++; return; }
        int c = best;
        for (int r = D[c]; r != c; r = D[r]) {
            if (capHit) return;
            rowsTried++;
            cur.push_back(rowid[r]);
            cover(c);
            for (int j = R[r]; j != r; j = R[j]) cover(C[j]);
            search();
            for (int j = L[r]; j != r; j = L[j]) uncover(C[j]);
            uncover(c);
            cur.pop_back();
            if (capHit) return;
        }
    }
};

struct BitEnum {
    int ncols, nrows;
    vector<array<uint64_t, 4>> rows;
    vector<vector<int>> byCol;
    long long nodes = 0, branches = 0, deadPoints = 0, solCount = 0;
    long long solCap = 100000, nodeCap = 100000000;
    bool capHit = false;
    BitEnum(int nc, const vector<array<uint64_t, 4>>& rr) : ncols(nc), nrows((int)rr.size()), rows(rr), byCol(nc) {
        for (int ri = 0; ri < nrows; ++ri)
            for (int c = 0; c < ncols; ++c)
                if ((rows[ri][c >> 6] >> (c & 63)) & 1ULL) byCol[c].push_back(ri);
    }
    bool subsetOf(int ri, const array<uint64_t, 4>& rem) const {
        for (int w = 0; w < 4; ++w)
            if (rows[ri][w] & ~rem[w]) return false;
        return true;
    }
    void search(array<uint64_t, 4> rem) {
        nodes++;
        if (nodes > nodeCap) { capHit = true; return; }
        bool empty = true;
        for (int w = 0; w < 4; ++w) if (rem[w]) { empty = false; break; }
        if (empty) {
            solCount++;
            if (solCount >= solCap) capHit = true;
            return;
        }
        int bestC = -1;
        vector<int> bestOpts;
        for (int w = 0; w < 4; ++w) {
            uint64_t bits = rem[w];
            while (bits) {
                int b = __builtin_ctzll(bits);
                bits &= bits - 1;
                int c = w * 64 + b;
                vector<int> opts;
                for (int ri : byCol[c]) if (subsetOf(ri, rem)) opts.push_back(ri);
                if (opts.empty()) { deadPoints++; return; }
                if (bestC == -1 || opts.size() < bestOpts.size()) {
                    bestC = c; bestOpts = opts;
                }
            }
        }
        for (int ri : bestOpts) {
            branches++;
            array<uint64_t, 4> nr;
            for (int w = 0; w < 4; ++w) nr[w] = rem[w] & ~rows[ri][w];
            search(nr);
            if (capHit) return;
        }
    }
};

int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    if (argc < 5) {
        cerr << "usage: verify.exe geometry_lines.txt jobs_input.txt cpp_results.json log.txt\n";
        return 2;
    }
    string geomPath = argv[1], jobsPath = argv[2], outPath = argv[3], logPath = argv[4];
    ifstream gf(geomPath), jf(jobsPath);
    if (!gf || !jf) { cerr << "cannot open inputs\n"; return 3; }
    int np, nl;
    gf >> np >> nl;
    assert(np == NP && nl == NL);
    vector<array<int, PL>> lines(nl);
    for (int i = 0; i < nl; ++i)
        for (int j = 0; j < PL; ++j) { gf >> lines[i][j]; assert(0 <= lines[i][j] && lines[i][j] < NP); }
    vector<bitset<400>> lm(nl);
    for (int i = 0; i < nl; ++i)
        for (int p : lines[i]) lm[i].set(p);
    int nJobs;
    jf >> np >> nl >> nJobs;
    vector<Job> jobs;
    for (int t = 0; t < nJobs; ++t) {
        Job j;
        int n;
        jf >> j.label >> n;
        j.base.resize(n);
        for (int i = 0; i < n; ++i) jf >> j.base[i];
        jobs.push_back(j);
    }
    ofstream out(outPath), log(logPath);
    out << "{\n";
    for (size_t ji = 0; ji < jobs.size(); ++ji) {
        const Job& j = jobs[ji];
        int n = (int)j.base.size();
        assert(n == 24);
        vector<int> inBase(NL, 0);
        bitset<400> support;
        for (int li : j.base) { assert(0 <= li && li < NL); assert(!inBase[li]); inBase[li] = 1; support |= lm[li]; }
        // validate partial spread: side lines pairwise skew; support size must be 192
        long long badPairs = 0;
        for (int a = 0; a < n; ++a) for (int b = a + 1; b < n; ++b)
            if ((lm[j.base[a]] & lm[j.base[b]]).any()) badPairs++;
        vector<int> inc(NP, 0);
        for (int li : j.base) for (int p : lines[li]) inc[p]++;
        bitset<400> suppCheck;
        for (int p = 0; p < NP; ++p) if (inc[p]) suppCheck.set(p);
        assert(suppCheck == support && support.count() == 192 && badPairs == 0);
        // candidates: outside base, disjoint from union of pairwise-skew base lines
        vector<int> cand;
        for (int li = 0; li < NL; ++li) {
            if (inBase[li]) continue;
            if ((lm[li] & support).none()) cand.push_back(li);
        }
        // remaining points and candidate degree histogram
        vector<int> remPts;
        for (int p = 0; p < NP; ++p) if (!support.test(p)) remPts.push_back(p);
        assert((int)remPts.size() == 208);
        map<int, int> degHist;
        int coveredDistinct = 0;
        bitset<400> candUnion;
        for (int li : cand) candUnion |= lm[li];
        for (int p : remPts) {
            int d = 0;
            for (int li : cand) if (lm[li].test(p)) d++;
            degHist[d]++;
        }
        coveredDistinct = (int)(candUnion & ~support).count();
        // candidate conflict graph
        int m = (int)cand.size();
        vector<int> meetDeg(m, 0);
        vector<uint32_t> conflict(m, 0);
        long long edges = 0;
        for (int a = 0; a < m; ++a) for (int b = 0; b < m; ++b) {
            if (a == b) continue;
            if ((lm[cand[a]] & lm[cand[b]]).any()) { conflict[a] |= (1u << b); meetDeg[a]++; }
        }
        for (int a = 0; a < m; ++a) edges += meetDeg[a];
        edges /= 2;
        map<int, int> meetHist;
        for (int d : meetDeg) meetHist[d]++;
        // exact cover rows over 208 columns
        vector<int> pidx(NP, -1);
        for (int c = 0; c < 208; ++c) pidx[remPts[c]] = c;
        vector<array<uint64_t, 4>> rows;
        for (int li : cand) {
            array<uint64_t, 4> r{0, 0, 0, 0};
            for (int p : lines[li]) {
                int c = pidx[p];
                assert(c >= 0);
                r[c >> 6] |= 1ULL << (c & 63);
            }
            int bc = 0;
            for (uint64_t w : r) bc += __builtin_popcountll(w);
            assert(bc == PL);
            rows.push_back(r);
        }
        DLX dlx(208, rows);
        dlx.search();
        BitEnum be(208, rows);
        array<uint64_t, 4> full{0, 0, 0, 0};
        for (int c = 0; c < 208; ++c) full[c >> 6] |= 1ULL << (c & 63);
        be.search(full);
        // brute force all pairwise-skew candidate subsets for small candidate sets
        map<int, int> skewSizeHist;
        int maxSize = 0, maxCov = 0;
        vector<int> maxCovSubset;
        bool skewApplicable = (m <= 20);
        if (!skewApplicable) { maxSize = -1; maxCov = -1; }
        if (m <= 20) {
            size_t total = (size_t)1 << m;
            vector<bitset<400>> uni(total);
            for (size_t sub = 1; sub < total; ++sub) {
                size_t lsb = sub & (~sub + 1);
                int i = __builtin_ctzll((unsigned long long)lsb);
                uni[sub] = uni[sub ^ lsb] | lm[cand[i]];
            }
            for (size_t sub = 0; sub < total; ++sub) {
                bool ok = true;
                uint32_t tmp = (uint32_t)sub;
                while (tmp) {
                    int i = __builtin_ctz(tmp);
                    if (conflict[i] & (uint32_t)sub) { ok = false; break; }
                    tmp &= tmp - 1;
                }
                if (!ok) continue;
                int sz = __builtin_popcountll((unsigned long long)sub);
                skewSizeHist[sz]++;
                maxSize = max(maxSize, sz);
                int cov = (int)(uni[sub] & ~support).count();
                if (cov > maxCov) {
                    maxCov = cov;
                    maxCovSubset.clear();
                    for (int i = 0; i < m; ++i) if ((sub >> i) & 1) maxCovSubset.push_back(cand[i]);
                }
            }
        }
        // emit JSON object entry
        out << " \"" << j.label << "\": {";
        out << "\"base_size\": " << n << ", \"support_points\": " << support.count()
            << ", \"internal_bad_pairs\": " << badPairs << ", \"remaining_points\": " << remPts.size();
        out << ", \"candidate_count\": " << m << ", \"candidate_lines\": [";
        for (int i = 0; i < m; ++i) out << (i ? "," : "") << cand[i];
        out << "], \"degree_hist\": {";
        bool first = true;
        for (auto& kv : degHist) { out << (first ? "" : ", ") << "\"" << kv.first << "\": " << kv.second; first = false; }
        out << "}, \"covered_by_candidates\": " << coveredDistinct;
        out << ", \"candidate_graph\": {\"vertices\": " << m << ", \"edges\": " << edges << ", \"degree_hist\": {";
        first = true;
        for (auto& kv : meetHist) { out << (first ? "" : ", ") << "\"" << kv.first << "\": " << kv.second; first = false; }
        out << "}}";
        out << ", \"dlx\": {\"solution_count\": " << dlx.solCount << ", \"nodes\": " << dlx.nodes
            << ", \"rows_tried\": " << dlx.rowsTried << ", \"dead_columns\": " << dlx.deadColumns
            << ", \"complete\": " << (dlx.capHit ? "false" : "true") << "}";
        out << ", \"bitmask\": {\"solution_count\": " << be.solCount << ", \"nodes\": " << be.nodes
            << ", \"branches\": " << be.branches << ", \"dead_points\": " << be.deadPoints
            << ", \"complete\": " << (be.capHit ? "false" : "true") << "}";
        out << ", \"skew_subset_bruteforce_applicable\": " << (skewApplicable ? "true" : "false");
        out << ", \"max_skew_subset\": " << maxSize << ", \"max_skew_subset_coverage\": " << maxCov
            << ", \"max_skew_subset_example\": [";
        for (size_t i = 0; i < maxCovSubset.size(); ++i) out << (i ? "," : "") << maxCovSubset[i];
        out << "], \"skew_subset_size_hist\": {";
        first = true;
        for (auto& kv : skewSizeHist) { out << (first ? "" : ", ") << "\"" << kv.first << "\": " << kv.second; first = false; }
        out << "}}";
        out << (ji + 1 < jobs.size() ? ",\n" : "\n");
        log << j.label << " base=" << n << " cand=" << m << " covered=" << coveredDistinct
            << " DLX(sols=" << dlx.solCount << ",nodes=" << dlx.nodes << ",rows=" << dlx.rowsTried << ",dead=" << dlx.deadColumns << ")"
            << " bitmask(sols=" << be.solCount << ",nodes=" << be.nodes << ",branches=" << be.branches << ",dead=" << be.deadPoints << ")"
            << " max_skew_subset=" << maxSize << " max_cov=" << maxCov << "\n";
    }
    out << "}\n";
    out.close();
    log.close();
    return 0;
}
