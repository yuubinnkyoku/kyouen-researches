// Task-119 round26: sound orbital-branching exact-cover search for the fixed-Y0 residual.
//
// Problem: 300 free lines (local ids 0..299), 400 points, each point on 6 free lines;
// select 100 lines so every point is covered exactly twice (Y0 already gives load 2).
// H = Aut_geom(Y0) = D16 of order 16 acts on the 300 free lines (PERM[g][l]).
//
// Orbital branching (Ostrowski/Linderoth/Rossi/Smiglio style; see REPORT for proof):
//   node state: partial assignment (S selected, F forbidden) already propagated to a
//   fixpoint, and a subgroup G <= H that setwise stabilises S and F.  G acts on the
//   remaining free lines.  Pick a G-orbit O of free lines and a representative r in O.
//     branch A: forbid every line of O               (G unchanged)
//     branch B: select r, then propagate; new G = Stab_G(r) = G & FIXMASK[r]
//   Every solution Z consistent with the node has a G-translate in one of the two
//   branches: either Z is disjoint from O, or if x in Z cap O then some g in G maps x
//   to r (G transitive on O), and g(Z) contains r.  Both branches are G-invariant
//   families (A trivially, B under Stab_G(r)); induction on depth proves complete
//   coverage of all H-orbits of feasible completions.  No feasible Z is lost.
//   Once G is trivial (or |G| < --minG), we fall back to ordinary capacity-2
//   point branching (which needs no symmetry and is complete by itself).
//
// Propagation (exact, from round24 solve_cover.cpp):
//   need[p]=2-sel[p], avail[p]=#free lines through p;
//   need>avail -> contradiction; need==0 -> forbid all free lines through p;
//   0<need==avail -> select all free lines through p.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
using namespace std;

#ifndef ORB_NP
#define ORB_NP 400
#endif
#ifndef ORB_NL
#define ORB_NL 300
#endif
#ifndef ORB_DEG
#define ORB_DEG 6
#endif
#ifndef ORB_LSZ
#define ORB_LSZ 8
#endif
#ifndef ORB_TARGET_CAP
#define ORB_TARGET_CAP 2
#endif
#ifndef ORB_TARGET_SEL
#define ORB_TARGET_SEL 100
#endif
static constexpr int NP = ORB_NP, NL = ORB_NL, DEG = ORB_DEG, LSZ = ORB_LSZ, NGH = 16;

struct State {
    uint8_t st[NL];       // 0 free, 1 selected, 2 forbidden
    uint8_t need[NP];
    uint8_t avail[NP];
    uint16_t selCount;
    uint16_t decided;
};

static uint16_t LINES[NL][LSZ];
static uint16_t PTL[NP][DEG];
static uint16_t PERM[NGH][NL];
static uint16_t FIXMASK[NL];     // bits g with PERM[g][l] == l
static bool CHECK_INV = false;

// ---------------- globals for one process ----------------
static uint64_t nodes = 0, orbitalNodes = 0, pointNodes = 0, orbEvals = 0;
static uint64_t failProp = 0, deadends = 0, branches = 0;
static uint64_t deadHist[101];
static uint64_t nodesByG[5];     // popcount(G)=1,2,4,8,16 bucket (bit index log2)
static int bestSel = 0;
static bool found = false, abortRun = false;
static bool enumAll = false;
static uint64_t solCount = 0;
static State solVec[64];
static State solution;
static int evalMode = 0, orderMode = 0, capOrbits = 32, minG = 2, pMode = 0;
static uint64_t rng_g = 0x123456789abcdefULL;
static uint64_t nodeLimit = 0;
static chrono::steady_clock::time_point t_start, t_deadline, t_lastPrint;

static inline uint64_t rngNext() {
    uint64_t x = rng_g;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_g = x;
    return x * 2685821657736338717ULL;
}
static inline double rngUnit() { return (double)(rngNext() >> 11) * (1.0 / 9007199254740992.0); }

static inline int popcnt16(uint16_t x) { return __builtin_popcount((unsigned)x); }

// Queue-based propagation. Returns false on contradiction.
static inline bool propagate(State& s, int l0, uint8_t a0) {
    int ql[1024];
    uint8_t qa[1024];
    int top = 0;
    ql[top] = l0; qa[top] = a0; top++;
    while (top) {
        --top;
        int l = ql[top];
        uint8_t a = qa[top];
        uint8_t cur = s.st[l];
        if (cur == a) continue;
        if (cur != 0) return false;
        s.st[l] = a;
        s.decided++;
        if (a == 1) {
            s.selCount++;
            for (int k = 0; k < LSZ; k++) {
                int p = LINES[l][k];
                if (s.need[p] == 0) return false;
                s.need[p]--;
                s.avail[p]--;
            }
        } else {
            for (int k = 0; k < LSZ; k++) {
                int p = LINES[l][k];
                s.avail[p]--;
            }
        }
        for (int k = 0; k < LSZ; k++) {
            int p = LINES[l][k];
            uint8_t nd = s.need[p], av = s.avail[p];
            if (nd > av) return false;
            if ((nd == 0) || (nd == av)) {
                uint8_t act = (nd == 0) ? 2 : 1;
                for (int j = 0; j < DEG; j++) {
                    int m = PTL[p][j];
                    if (s.st[m] == 0) {
                        if (top >= 1020) return false; // never expected
                        ql[top] = m; qa[top] = act; top++;
                    }
                }
            }
        }
    }
    return true;
}

static bool checkInvariant(const State& s, uint16_t G) {
    for (int g = 0; g < NGH; g++) if ((G >> g) & 1) {
        if (PERM[g][0] == 0 && g != 0) { /* identity dup impossible; group list has unique perm */ }
        for (int l = 0; l < NL; l++) {
            if (s.st[l] == 1 && s.st[PERM[g][l]] != 1) return false;
            if (s.st[l] == 2 && s.st[PERM[g][l]] != 2) return false;
        }
    }
    return true;
}

static inline int linePressure(const State& s, int l) {
    int pr = 0;
    for (int k = 0; k < LSZ; k++) {
        int p = LINES[l][k];
        int nd = s.need[p], slack = s.avail[p] - nd;
        if (nd <= 0 || slack <= 0) { pr += 10000; continue; }
        pr += (nd * 64) / slack;
    }
    return pr;
}

// ---------------- orbital collection (uses globals; no recursion while valid) ----------------
static int ORB_SZ[NL], ORB_REP[NL], ORB_ORDER[NL];
static int ORB_LINES[NL][16];
static long ORB_PRESS[NL];

static int collectOrbits(const State& s, uint16_t G) {
    bool vis[NL];
    memset(vis, 0, sizeof(vis));
    int n = 0;
    bool first = true;
    for (int l = 0; l < NL; l++) {
        if (s.st[l] != 0 || vis[l]) continue;
        int sz = 0;
        for (int g = 0; g < NGH; g++) if ((G >> g) & 1) {
            int u = PERM[g][l];
            if (!vis[u]) { vis[u] = true; ORB_LINES[n][sz++] = u; }
        }
        // sort orbit lines ascending; rep = smallest (any rep is isomorphic under G)
        sort(ORB_LINES[n], ORB_LINES[n] + sz);
        ORB_SZ[n] = sz;
        ORB_REP[n] = ORB_LINES[n][0];
        long pr = 0;
        for (int i = 0; i < sz; i++) pr += linePressure(s, ORB_LINES[n][i]);
        ORB_PRESS[n] = pr;
        ORB_ORDER[n] = n;
        n++;
    }
    return n;
}

// Pick point for ordinary capacity-2 branching (round24 heuristics, simplified pool).
static inline int choosePoint(const State& s) {
    double bestScore = 1e100;
    int cands[NP];
    int nc = 0;
    for (int p = 0; p < NP; p++) {
        int r = s.need[p];
        if (!r) continue;
        int k = s.avail[p];
        int bf = (r == 1) ? k : k * (k - 1) / 2;
        int slack = k - r;
        double score;
        switch (pMode) {
            case 0: score = bf * 100.0 + (r == 2 ? 0.0 : 10.0); break;
            case 1: score = slack * 10000.0 + bf; break;
            case 2: score = (r == 2 ? 0.0 : 100000.0) + bf; break;
            case 3: score = -k * 1000.0 + bf; break;
            case 4: score = bf * 100.0 - r * 50.0; break;
            case 5: score = bf; break;
            case 6: score = slack * 1000.0 - k * 10.0 + bf; break;
            default: score = bf; break;
        }
        if (score < bestScore - 1e-9) { bestScore = score; nc = 0; cands[nc++] = p; }
        else if (score < bestScore + 1e-9) { cands[nc++] = p; }
    }
    if (!nc) return -1;
    if (nc == 1) return cands[0];
    return cands[rngNext() % nc];
}

struct Child { State s; double score; };

static void printProgress(const char* tag) {
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t_start).count();
    double rate = sec > 0 ? nodes / sec : 0;
    printf("%s t=%.1f nodes=%llu rate=%.0f/s orbital=%llu point=%llu orbEvals=%llu bestSel=%d deadends=%llu failProp=%llu branches=%llu found=%d\n",
           tag, sec, (unsigned long long)nodes, rate, (unsigned long long)orbitalNodes,
           (unsigned long long)pointNodes, (unsigned long long)orbEvals, bestSel,
           (unsigned long long)deadends, (unsigned long long)failProp,
           (unsigned long long)branches, (int)found);
    fflush(stdout);
}

// returns 1 found, 0 exhausted (complete proof for this subtree), -1 aborted
static int dfs(const State& s, uint16_t G, int depth) {
    nodes++;
    if (nodeLimit && nodes > nodeLimit) { abortRun = true; return -1; }
    if ((nodes & 1023) == 0) {
        auto now = chrono::steady_clock::now();
        if (now >= t_deadline) { abortRun = true; return -1; }
        double since = chrono::duration<double>(now - t_lastPrint).count();
        if (since >= 5.0) { t_lastPrint = now; printProgress("PROG"); }
    }
    if (s.selCount > bestSel) bestSel = s.selCount;
    if (s.selCount == ORB_TARGET_SEL) {
        for (int p = 0; p < NP; p++) if (s.need[p] != 0) return 0;
        found = true;
        if (enumAll) {
            if (solCount < 64) solVec[solCount] = s;
            solCount++;
            return 0;
        }
        solution = s;
        return 1;
    }
    if (CHECK_INV && !checkInvariant(s, G)) {
        fprintf(stderr, "INVARIANT VIOLATION at depth %d G=%04x\n", depth, (unsigned)G);
        abortRun = true; return -1;
    }
    int pc = popcnt16(G);
    int bucket = pc == 1 ? 0 : pc == 2 ? 1 : pc == 4 ? 2 : pc == 8 ? 3 : 4;
    nodesByG[bucket]++;

    // ---- ordinary capacity-2 point branching when symmetry is trivial/written off ----
    if (pc < minG) {
        pointNodes++;
        int p = choosePoint(s);
        if (p < 0) return 0;
        int fl[6], k = 0;
        for (int j = 0; j < DEG; j++) {
            int m = PTL[p][j];
            if (s.st[m] == 0) fl[k++] = m;
        }
        int r = s.need[p];
        if (k != s.avail[p] || k < r) return 0;
        Child ch[15];
        int nch = 0;
        if (r == 1) {
            for (int i = 0; i < k; i++) {
                branches++;
                State c = s;
                if (propagate(c, fl[i], 1)) {
                    double sc = c.selCount * 1000.0 + c.decided * 10.0 + rngUnit();
                    ch[nch].s = c; ch[nch].score = sc; nch++;
                } else failProp++;
            }
        } else if (r == 2) {
            for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) {
                branches++;
                State c = s;
                if (propagate(c, fl[i], 1) && propagate(c, fl[j], 1)) {
                    double sc = c.selCount * 1000.0 + c.decided * 10.0 + rngUnit();
                    ch[nch].s = c; ch[nch].score = sc; nch++;
                } else failProp++;
            }
        } else return 0;
        if (nch == 0) {
            deadends++;
            int dsel = (int)s.selCount;
            if (dsel > ORB_TARGET_SEL) dsel = ORB_TARGET_SEL;
            deadHist[dsel]++;
            return 0;
        }
        if (orderMode == 3) {
            // prefer lower decided first (rarely useful; exploration variant)
            sort(ch, ch + nch, [](const Child& a, const Child& b) { return a.score < b.score; });
        } else {
            sort(ch, ch + nch, [](const Child& a, const Child& b) { return a.score > b.score; });
        }
        for (int i = 0; i < nch; i++) {
            int res = dfs(ch[i].s, 1, depth + 1);
            if (res != 0) return res;
        }
        return 0;
    }

    // ---- orbital branching ----
    orbitalNodes++;
    int norb = collectOrbits(s, G);
    if (norb == 0) return 0;
    // candidate order: by static pressure desc when capped; else natural order
    int cand[NL];
    int nc = norb;
    for (int i = 0; i < norb; i++) cand[i] = i;
    if (capOrbits > 0 && nc > capOrbits) {
        sort(cand, cand + nc, [](int a, int b) {
            if (ORB_PRESS[a] != ORB_PRESS[b]) return ORB_PRESS[a] > ORB_PRESS[b];
            return a < b;
        });
        nc = capOrbits;
    }
    State bestA, bestB;
    bool bestOkA = false, bestOkB = false, haveBest = false;
    double bestScore = -1e100;
    int bestOrb = -1;
    int bestGainA = 0, bestGainB = 0;
    for (int ci = 0; ci < nc; ci++) {
        int oi = cand[ci];
        int sz = ORB_SZ[oi];
        int rep = ORB_REP[oi];
        // branch A: forbid whole orbit
        State ca = s;
        bool okA = true;
        for (int i = 0; i < sz; i++) {
            branches++;
            if (!propagate(ca, ORB_LINES[oi][i], 2)) { okA = false; break; }
        }
        // branch B: select representative, stabilizer shrinks to Stab_G(rep)
        State cb = s;
        branches++;
        bool okB = propagate(cb, rep, 1);
        orbEvals++;
        if (!okA) failProp++;
        if (!okB) failProp++;
        if (!okA && !okB) {
            deadends++;
            int dsel = (int)s.selCount;
            if (dsel > ORB_TARGET_SEL) dsel = ORB_TARGET_SEL;
            deadHist[dsel]++;
            return 0;
        }
        int gA = okA ? (int)ca.decided - (int)s.decided : 0;
        int gB = okB ? (int)cb.decided - (int)s.decided : 0;
        double sc;
        if (!okA) sc = 1.0e6 + gB * 100.0 + sz;
        else if (!okB) sc = 1.0e6 + gA * 100.0 + sz;
        else {
            switch (evalMode) {
                case 0: sc = gA + gB; break;
                case 1: sc = 2.0 * gA + gB; break;
                case 2: sc = gA + 2.0 * gB; break;
                case 3: sc = 8.0 * min(gA, gB) + gA + gB; break;
                case 4: sc = 8.0 * max(gA, gB) + gA + gB; break;
                case 5: sc = 4.0 * abs(gA - gB) + gA + gB; break;
                case 6: sc = 3.0 * sz + gA + gB; break;
                default: sc = gA + gB; break;
            }
            sc += sz * 0.01;
        }
        sc += rngUnit() * 1e-3; // random tie-break
        if (!haveBest || sc > bestScore) {
            haveBest = true; bestScore = sc; bestOrb = oi;
            bestOkA = okA; bestOkB = okB;
            if (okA) bestA = ca;
            if (okB) bestB = cb;
            bestGainA = gA; bestGainB = gB;
        }
    }
    if (!haveBest) return 0;
    // G for select branch: Stab_G(rep)
    uint16_t Gb = G & FIXMASK[ORB_REP[bestOrb]];
    int first;
    if (bestOkA && bestOkB) {
        if (orderMode == 0) first = 0;       // A first
        else if (orderMode == 1) first = 1;  // B first
        else if (orderMode == 2) first = (bestGainA >= bestGainB) ? 0 : 1; // larger gain first
        else first = 0;
    } else first = bestOkA ? 0 : 1;
    for (int turn = 0; turn < 2; turn++) {
        int which = (first + turn) & 1;
        if (which == 0) {
            if (!bestOkA) continue;
            int res = dfs(bestA, G, depth + 1);
            if (res != 0) return res;
        } else {
            if (!bestOkB) continue;
            int res = dfs(bestB, Gb, depth + 1);
            if (res != 0) return res;
        }
    }
    return 0;
}

int main(int argc, char** argv) {
    double timeLimit = 120.0;
    uint64_t seed = 1;
    string input = "input_free300.txt", permsPath = "group_perms.txt", outPath = "", solPath = "";
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a == "--time" && i + 1 < argc) timeLimit = atof(argv[++i]);
        else if (a == "--seed" && i + 1 < argc) seed = strtoull(argv[++i], nullptr, 10);
        else if (a == "--mode" && i + 1 < argc) evalMode = atoi(argv[++i]);
        else if (a == "--order" && i + 1 < argc) orderMode = atoi(argv[++i]);
        else if (a == "--cap" && i + 1 < argc) capOrbits = atoi(argv[++i]);
        else if (a == "--ming" && i + 1 < argc) minG = atoi(argv[++i]);
        else if (a == "--pmode" && i + 1 < argc) pMode = atoi(argv[++i]);
        else if (a == "--nodes" && i + 1 < argc) nodeLimit = strtoull(argv[++i], nullptr, 10);
        else if (a == "--check") CHECK_INV = true;
        else if (a == "--enum") enumAll = true;
        else if (a == "--input" && i + 1 < argc) input = argv[++i];
        else if (a == "--perms" && i + 1 < argc) permsPath = argv[++i];
        else if (a == "--out" && i + 1 < argc) outPath = argv[++i];
        else if (a == "--sol" && i + 1 < argc) solPath = argv[++i];
    }
    FILE* f = fopen(input.c_str(), "r");
    if (!f) { fprintf(stderr, "cannot open input %s\n", input.c_str()); return 2; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NL || m != NP) { fprintf(stderr, "bad header\n"); return 2; }
    int deg[NP] = {0};
    for (int l = 0; l < NL; l++) for (int k = 0; k < LSZ; k++) {
        int p; if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= NP) { fprintf(stderr, "bad input line %d\n", l); return 2; }
        LINES[l][k] = (uint16_t)p;
        if (deg[p] >= DEG) { fprintf(stderr, "degree overflow\n"); return 2; }
        PTL[p][deg[p]++] = (uint16_t)l;
    }
    fclose(f);
    for (int p = 0; p < NP; p++) if (deg[p] != DEG) { fprintf(stderr, "point %d degree %d !=6\n", p, deg[p]); return 2; }
    f = fopen(permsPath.c_str(), "r");
    if (!f) { fprintf(stderr, "cannot open perms %s\n", permsPath.c_str()); return 2; }
    for (int g = 0; g < NGH; g++) for (int l = 0; l < NL; l++) {
        int v; if (fscanf(f, "%d", &v) != 1 || v < 0 || v >= NL) { fprintf(stderr, "bad perm g=%d l=%d\n", g, l); return 2; }
        PERM[g][l] = (uint16_t)v;
    }
    fclose(f);
    // sanity: identity is g=0; group is closed and acts as automorphisms is checked in Python.
    for (int l = 0; l < NL; l++) {
        uint16_t fm = 0;
        for (int g = 0; g < NGH; g++) if (PERM[g][l] == l) fm |= (uint16_t)(1u << g);
        FIXMASK[l] = fm;
        if (!(fm & 1u)) { fprintf(stderr, "identity not fixing line %d\n", l); return 2; }
    }

    State root;
    memset(root.st, 0, sizeof(root.st));
    for (int p = 0; p < NP; p++) { root.need[p] = ORB_TARGET_CAP; root.avail[p] = DEG; }
    root.selCount = 0; root.decided = 0;
    found = false; nodes = orbitalNodes = pointNodes = orbEvals = 0;
    failProp = deadends = branches = 0; bestSel = 0;
    memset(deadHist, 0, sizeof(deadHist));
    memset(nodesByG, 0, sizeof(nodesByG));
    abortRun = false;
    rng_g = seed * 0x9E3779B97F4A7C15ULL + 0x1234567ULL;
    if (rng_g == 0) rng_g = 1;
    for (int i = 0; i < 10; i++) rngNext();
    t_start = chrono::steady_clock::now();
    t_deadline = t_start + chrono::duration_cast<chrono::steady_clock::duration>(chrono::duration<double>(timeLimit));
    t_lastPrint = t_start;
    int res = dfs(root, 0xFFFFu, 0);
    auto now = chrono::steady_clock::now();
    double sec = chrono::duration<double>(now - t_start).count();
    printProgress("FINAL");
    printf("DEADHIST");
    for (int d = 0; d <= 100; d++) if (deadHist[d]) printf(" %d:%llu", d, (unsigned long long)deadHist[d]);
    printf("\n");
    const char* status;
    if (res == 1) status = "FOUND";
    else if (res == 0 && enumAll && solCount > 0) status = "ENUMERATED";
    else if (res == 0) status = abortRun ? "ABORTED" : "EXHAUSTED_UNSAT";
    else status = "TIMEOUT";
    printf("STATUS %s nodes=%llu elapsed=%.3f\n", status, (unsigned long long)nodes, sec);
    vector<int> sel;
    if (found) {
        for (int l = 0; l < NL; l++) if (solution.st[l] == 1) sel.push_back(l);
        printf("SOLUTION count=%zu\nSOL", sel.size());
        for (int l : sel) printf(" %d", l);
        printf("\n");
    } else {
        printf("NO_SOLUTION_IN_BOUND\n");
    }
    fflush(stdout);
    string json;
    {
        char buf[4096];
        snprintf(buf, sizeof(buf),
                 "{\n  \"task\": \"task-119\", \"round\": 26, \"solver\": \"orbital_cover.cpp\",\n"
                 "  \"seed\": %llu, \"time_limit_s\": %.1f, \"elapsed_s\": %.3f,\n"
                 "  \"eval_mode\": %d, \"order_mode\": %d, \"cap_orbits\": %d, \"min_g\": %d, \"point_mode\": %d, \"check_inv\": %s,\n"
                 "  \"status\": \"%s\", \"found\": %s, \"complete_exhausted\": %s,\n"
                 "  \"nodes\": %llu, \"rate_per_s\": %.1f, \"orbital_nodes\": %llu, \"point_nodes\": %llu, \"orb_evals\": %llu,\n"
                 "  \"best_selected_depth\": %d, \"deadends\": %llu, \"prop_failures\": %llu, \"branch_attempts\": %llu,\n"
                 "  \"nodes_by_G_order\": {\"1\": %llu, \"2\": %llu, \"4\": %llu, \"8\": %llu, \"16\": %llu},\n",
                 (unsigned long long)seed, timeLimit, sec,
                 evalMode, orderMode, capOrbits, minG, pMode, CHECK_INV ? "true" : "false",
                 status, found ? "true" : "false", (res == 0 && !abortRun) ? "true" : "false",
                 (unsigned long long)nodes, sec > 0 ? nodes / sec : 0.0,
                 (unsigned long long)orbitalNodes, (unsigned long long)pointNodes, (unsigned long long)orbEvals,
                 bestSel, (unsigned long long)deadends, (unsigned long long)failProp, (unsigned long long)branches,
                 (unsigned long long)nodesByG[0], (unsigned long long)nodesByG[1], (unsigned long long)nodesByG[2],
                 (unsigned long long)nodesByG[3], (unsigned long long)nodesByG[4]);
        json = buf;
        json += "  \"deadend_depth_hist\": {";
        bool first = true;
        for (int d = 0; d <= 100; d++) if (deadHist[d]) {
            char b2[64]; snprintf(b2, sizeof(b2), "%s\"%d\": %llu", first ? "" : ", ", d, (unsigned long long)deadHist[d]);
            json += b2; first = false;
        }
        json += "},\n";
        if (enumAll) {
            char b3[128]; snprintf(b3, sizeof(b3), "  \"solution_count\": %zu,\n  \"enum_leaves\": [", (size_t)solCount); json += b3;
            for (uint64_t si = 0; si < solCount && si < 64; si++) {
                json += (si ? ", [" : "[");
                bool fst = true;
                for (int l = 0; l < NL; l++) if (solVec[si].st[l] == 1) { if (!fst) json += ", "; json += to_string(l); fst = false; }
                json += "]";
            }
            json += "]\n}\n";
        } else if (found) {
            char b3[64]; snprintf(b3, sizeof(b3), "  \"solution_count\": %zu,\n", sel.size()); json += b3;
            string s = "  \"solution_free_lines\": [";
            for (size_t i = 0; i < sel.size(); i++) { if (i) s += ", "; s += to_string(sel[i]); }
            s += "],\n  \"solution_bitstring\": \"";
            for (int l = 0; l < NL; l++) s += (solution.st[l] == 1 ? '1' : '0');
            s += "\"\n}\n";
            json += s;
        } else {
            json += "  \"solution_free_lines\": null\n}\n";
        }
    }
    if (!outPath.empty()) {
        FILE* o = fopen(outPath.c_str(), "w");
        if (o) { fputs(json.c_str(), o); fclose(o); }
    }
    if (found && !solPath.empty()) {
        FILE* o = fopen(solPath.c_str(), "w");
        if (o) { for (int l : sel) fprintf(o, "%d\n", l); fclose(o); }
    }
    return found ? 0 : (res == 0 && !abortRun ? 4 : 3);
}
