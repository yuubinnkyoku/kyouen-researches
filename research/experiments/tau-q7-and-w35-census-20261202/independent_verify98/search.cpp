// Fresh pair-major complete DFS for transversals of a fixed spread in W(3,5).
// Reads board.txt and cases.txt; writes search_results.json (stdout JSON).
#include <bits/stdc++.h>
using namespace std;

static const int NP = 156, NL = 156, NC = 26;

int main(int argc, char** argv) {
    string dir = argc > 1 ? argv[1] : ".";
    ifstream fb(dir + "/../../w35-close-k1-tau-20261201/independent_tau/board.txt");
    if (!fb) { // fallback: board path given as second arg
        cerr << "cannot open board\n"; return 1;
    }
    int n, m; fb >> n >> m;
    vector<array<int,6>> blines(m);
    vector<vector<int>> line_of_point(n);
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < 6; j++) { fb >> blines[i][j]; line_of_point[blines[i][j]].push_back(i); }
        sort(blines[i].begin(), blines[i].end());
    }
    ifstream fc(dir + "/cases.txt");
    int spread_ids[NC];
    for (int i = 0; i < NC; i++) fc >> spread_ids[i];
    vector<char> is_spread(m, 0);
    for (int i = 0; i < NC; i++) is_spread[spread_ids[i]] = 1;

    // classes
    int cls_of[NP], idx_of[NP];
    int cls_pt[NC][6];
    for (int c = 0; c < NC; c++) {
        int li = spread_ids[c];
        for (int j = 0; j < 6; j++) { int p = blines[li][j]; cls_pt[c][j] = p; cls_of[p] = c; idx_of[p] = j; }
    }
    // non-spread lines and their literals
    vector<int> nonspread;
    int lof[156];
    fill(lof, lof + m, -1);
    for (int li = 0; li < m; li++) if (!is_spread[li]) { lof[li] = nonspread.size(); nonspread.push_back(li); }
    const int MAXL = 130;
    int nsl = nonspread.size();
    assert(nsl == MAXL);
    int litc[MAXL][6], litj[MAXL][6];
    int cover[NC][6][5];
    int cover_n[NC][6];
    memset(cover_n, 0, sizeof(cover_n));
    for (int k = 0; k < nsl; k++) {
        int li = nonspread[k];
        for (int t = 0; t < 6; t++) {
            int p = blines[li][t];
            litc[k][t] = cls_of[p]; litj[k][t] = idx_of[p];
            int c = cls_of[p], j = idx_of[p];
            cover[c][j][cover_n[c][j]++] = k;
        }
    }
    for (int c = 0; c < NC; c++) for (int j = 0; j < 6; j++) assert(cover_n[c][j] == 5);

    // cases
    struct Case { string name; int k; vector<int> extras; };
    vector<Case> cases;
    string name;
    while (fc >> name) {
        int k; fc >> k;
        Case cs; cs.name = name; cs.k = k; cs.extras.resize(k);
        for (int i = 0; i < k; i++) fc >> cs.extras[i];
        cases.push_back(cs);
    }

    auto run_case = [&](const Case& cs, string& verdict, long long& nodes, vector<int>& sol) {
        // per-case state
        static bool avail[NC][6];
        static bool sat[MAXL];
        static signed char live[MAXL];
        static int asg[NC];
        for (int c = 0; c < NC; c++) { asg[c] = -1; for (int j = 0; j < 6; j++) avail[c][j] = true; }
        for (int p : cs.extras) avail[cls_of[p]][idx_of[p]] = false;
        for (int k = 0; k < nsl; k++) {
            sat[k] = false;
            int cnt = 0;
            for (int t = 0; t < 6; t++) {
                int c = litc[k][t], j = litj[k][t];
                if (!avail[c][j]) sat[k] = true; else cnt++;
            }
            live[k] = sat[k] ? 0 : cnt;
        }
        struct Ch { int L; bool sat; signed char live; };
        vector<Ch> trail; trail.reserve(4096);
        vector<int> atr; atr.reserve(256);
        vector<int> q; q.reserve(512);
        nodes = 0;
        bool found = false;

        function<void(int,int)> assign = [&](int c, int j) {
            asg[c] = j; atr.push_back(c);
            for (int t = 0; t < cover_n[c][j]; t++) {
                int L = cover[c][j][t];
                if (!sat[L]) { trail.push_back({L, sat[L], live[L]}); sat[L] = true; }
            }
            for (int j2 = 0; j2 < 6; j2++) if (j2 != j && avail[c][j2]) {
                for (int t = 0; t < cover_n[c][j2]; t++) {
                    int L = cover[c][j2][t];
                    if (!sat[L]) {
                        trail.push_back({L, sat[L], live[L]});
                        live[L]--;
                        if (live[L] <= 1) q.push_back(L);
                    }
                }
            }
        };
        auto undo = [&](size_t mark, size_t amark) {
            while (trail.size() > mark) { Ch ch = trail.back(); trail.pop_back(); sat[ch.L] = ch.sat; live[ch.L] = ch.live; }
            while (atr.size() > amark) { int c = atr.back(); atr.pop_back(); asg[c] = -1; }
        };
        function<bool()> propagate = [&]() -> bool {
            size_t qi = 0;
            while (qi < q.size()) {
                int L = q[qi++];
                if (sat[L]) continue;
                if (live[L] == 0) { q.clear(); return false; }
                if (live[L] == 1) {
                    int fc2 = -1, fj = -1;
                    for (int t = 0; t < 6; t++) {
                        int c = litc[L][t], j = litj[L][t];
                        if (asg[c] == -1 && avail[c][j]) { fc2 = c; fj = j; break; }
                    }
                    if (fc2 < 0) { q.clear(); return false; }
                    assign(fc2, fj);
                }
            }
            q.clear();
            return true;
        };
        function<bool()> dfs = [&]() -> bool {
            nodes++;
            size_t mark = trail.size(), amark = atr.size();
            if (!propagate()) { undo(mark, amark); return false; }
            int best = -1, bestlive = 99;
            for (int L = 0; L < nsl; L++) if (!sat[L]) {
                if (live[L] <= 1) { undo(mark, amark); return false; }
                if (live[L] < bestlive) { bestlive = live[L]; best = L; }
            }
            if (best < 0) {
                sol.assign(NC, -1);
                for (int c = 0; c < NC; c++) sol[c] = asg[c] >= 0 ? cls_pt[c][asg[c]] : -1;
                for (int c = 0; c < NC; c++) if (sol[c] < 0) {
                    for (int j = 0; j < 6; j++) if (avail[c][j]) { sol[c] = cls_pt[c][j]; break; }
                }
                found = true;
                return true;
            }
            for (int t = 0; t < 6; t++) {
                int c = litc[best][t], j = litj[best][t];
                if (asg[c] != -1 || !avail[c][j]) continue;
                assign(c, j);
                if (dfs()) return true;
                undo(mark, amark);
            }
            undo(mark, amark);
            return false;
        };
        q.clear();
        found = dfs();
        verdict = found ? "SAT" : "UNSAT";
    };

    cout << "{\n\"cases\": [\n";
    for (size_t i = 0; i < cases.size(); i++) {
        string verdict; long long nodes; vector<int> sol;
        run_case(cases[i], verdict, nodes, sol);
        cout << "  {\"name\": \"" << cases[i].name << "\", \"k\": " << cases[i].k
             << ", \"verdict\": \"" << verdict << "\", \"nodes\": " << nodes;
        if (verdict == "SAT") {
            cout << ", \"solution\": [";
            for (size_t t = 0; t < sol.size(); t++) { if (t) cout << ","; cout << sol[t]; }
            cout << "]";
        }
        cout << "}" << (i + 1 < cases.size() ? "," : "") << "\n";
        cerr << cases[i].name << " " << verdict << " nodes=" << nodes << "\n";
    }
    cout << "]\n}\n";
    return 0;
}
