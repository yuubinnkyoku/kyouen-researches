// Capacity-2 exact cover backtracking for fixed-Y0 residual (300 free lines, 400 points).
// Each point needs exactly 2 of its 6 free lines.  Generalized Algorithm-X:
//   state: free/selected/forbidden per line; need[p], avail[p] per point.
//   propagation at fixpoint: need>avail fail; need==0 forbid all free lines;
//   0<need==avail select all free lines.
//   branching: pick a positive-need point p, choose an unordered need[p]-subset of
//   its free lines (k options for need=1, C(k,2) for need=2); each child propagates.
// Heuristics choose p / order children; randomized restarts with growing node limits.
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

static constexpr int NP = 400, NL = 300, DEG = 6, LSZ = 8;

struct State {
    uint8_t st[NL];      // 0 free, 1 selected, 2 forbidden
    uint8_t need[NP];
    uint8_t avail[NP];
    uint16_t selCount;
};

static uint16_t LINES[NL][LSZ];
static uint16_t PTL[NP][DEG];

// ---------------- globals for one process ----------------
static uint64_t nodes = 0;         // propagation-consistent DFS states visited
static uint64_t failProp = 0;      // child propagation failures (immediate contradictions)
static uint64_t deadends = 0;      // full subtrees refuted at a branching node
static uint64_t branches = 0;      // child feasibility attempts
static uint64_t deadHist[101];
static int bestSel = 0;
static bool found = false;
static State solution;
static int mode_g = 0;
static uint64_t rng_g;
static chrono::steady_clock::time_point t_start, t_deadline;
static uint64_t nodesThisRestart = 0, nodeLimit = 0;
static int restarts = 0;
static bool abortRun = false;
static FILE* outFile = nullptr;

static inline uint64_t rngNext() {
    uint64_t x = rng_g;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_g = x;
    return x * 2685821657736338717ULL;
}
static inline double rngUnit() { return (double)(rngNext() >> 11) * (1.0 / 9007199254740992.0); }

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

// Choose branching point. Returns -1 if none (should mean selCount==100).
static inline int choosePoint(const State& s) {
    double bestScore = 1e100;
    int cands[NP];
    int nc = 0;
    // For randomized mode 5, first pass finds minimum branch factor.
    int minBf = 1 << 20;
    if (mode_g == 5) {
        for (int p = 0; p < NP; p++) {
            int r = s.need[p];
            if (!r) continue;
            int k = s.avail[p];
            int bf = (r == 1) ? k : k * (k - 1) / 2;
            if (bf < minBf) minBf = bf;
        }
    }
    for (int p = 0; p < NP; p++) {
        int r = s.need[p];
        if (!r) continue;
        int k = s.avail[p];
        int bf = (r == 1) ? k : k * (k - 1) / 2;
        int slack = k - r;
        double score;
        switch (mode_g) {
            case 0: score = bf * 100.0 + (r == 2 ? 0.0 : 10.0); break;          // min branchfactor, prefer need2
            case 1: score = slack * 10000.0 + bf; break;                       // min remaining slack
            case 2: score = (r == 2 ? 0.0 : 100000.0) + bf; break;             // need2 first
            case 3: score = -k * 1000.0 + bf; break;                           // widest point (max lines eliminated)
            case 4: score = bf * 100.0 - r * 50.0; break;                      // min bf, prefer need2 stronger
            case 5: score = bf; break;                                         // restricted randomized below
            case 6: score = slack * 1000.0 - k * 10.0 + bf; break;             // slack then widest
            default: score = bf; break;
        }
        if (mode_g == 5) {
            // keep candidates with branch factor up to minBf (ties) or within 1.5x
            if (bf > minBf && !(bf <= (int)(minBf * 1.5) && (rngUnit() < 0.35))) continue;
        }
        if (score < bestScore - 1e-9) { bestScore = score; nc = 0; cands[nc++] = p; }
        else if (score < bestScore + 1e-9) { cands[nc++] = p; }
    }
    if (!nc) return -1;
    // random tie-break, or for mode5 random among candidate pool
    if (mode_g == 5) return cands[rngNext() % nc];
    if (nc == 1) return cands[0];
    return cands[rngNext() % nc];
}

struct Child { State s; double score; };

// returns 1 found, 0 exhausted, -1 aborted (budget/time)
static int dfs(const State& s, int depth) {
    nodes++;
    nodesThisRestart++;
    if (found) return 1;
    if ((nodes & 2047) == 0) {
        auto now = chrono::steady_clock::now();
        if (now >= t_deadline || abortRun) { abortRun = true; return -1; }
    }
    if (nodesThisRestart > nodeLimit) { abortRun = true; return -1; }
    if (s.selCount > bestSel) bestSel = s.selCount;
    if (s.selCount == 100) {
        // verify all points have need 0 (follows from total need = 8*(100-selCount))
        for (int p = 0; p < NP; p++) if (s.need[p] != 0) return 0;
        found = true;
        solution = s;
        return 1;
    }
    int p = choosePoint(s);
    if (p < 0) return 0;
    int fl[6], k = 0;
    for (int j = 0; j < DEG; j++) {
        int m = PTL[p][j];
        if (s.st[m] == 0) fl[k++] = m;
    }
    int r = s.need[p];
    if (k != s.avail[p] || k < r) return 0; // inconsistent state safeguard
    Child ch[15];
    int nch = 0;
    if (r == 1) {
        for (int i = 0; i < k; i++) {
            branches++;
            State c = s;
            if (propagate(c, fl[i], 1)) {
                // progress score: selected count primary; extra tightness secondary
                double sc = c.selCount * 1000.0 + rngUnit();
                ch[nch].s = c; ch[nch].score = sc; nch++;
            } else failProp++;
        }
    } else if (r == 2) {
        for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) {
            branches++;
            State c = s;
            if (propagate(c, fl[i], 1) && propagate(c, fl[j], 1)) {
                double sc = c.selCount * 1000.0 + rngUnit();
                ch[nch].s = c; ch[nch].score = sc; nch++;
            } else failProp++;
        }
    } else return 0;
    if (nch == 0) {
        deadends++;
        int dsel = (int)s.selCount;
        if (dsel < 0) dsel = 0;
        if (dsel > 100) dsel = 100;
        deadHist[dsel]++;
        return 0;
    }
    sort(ch, ch + nch, [](const Child& a, const Child& b) { return a.score > b.score; });
    for (int i = 0; i < nch; i++) {
        int res = dfs(ch[i].s, depth + 1);
        if (res == 1) return 1;
        if (res == -1) return -1;
    }
    return 0;
}

static void printProgress(bool finalFlag) {
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t_start).count();
    double rate = sec > 0 ? nodes / sec : 0;
    printf("%s t=%.1f nodes=%llu rate=%.0f/s restarts=%d bestSel=%d deadends=%llu failProp=%llu branches=%llu found=%d mode=%d\n",
           finalFlag ? "FINAL" : "PROG", sec, (unsigned long long)nodes, rate, restarts, bestSel,
           (unsigned long long)deadends, (unsigned long long)failProp, (unsigned long long)branches, (int)found, mode_g);
    fflush(stdout);
}

int main(int argc, char** argv) {
    double timeLimit = 120.0;
    uint64_t seed = 1;
    int mode = 0;
    double baseBudget = 20000.0;
    string input = "input_free300.txt";
    string outPath = "";
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a == "--time" && i + 1 < argc) timeLimit = atof(argv[++i]);
        else if (a == "--seed" && i + 1 < argc) seed = strtoull(argv[++i], nullptr, 10);
        else if (a == "--heur" && i + 1 < argc) mode = atoi(argv[++i]);
        else if (a == "--budget" && i + 1 < argc) baseBudget = atof(argv[++i]);
        else if (a == "--input" && i + 1 < argc) input = argv[++i];
        else if (a == "--out" && i + 1 < argc) outPath = argv[++i];
    }
    mode_g = mode;
    FILE* f = fopen(input.c_str(), "r");
    if (!f) { fprintf(stderr, "cannot open input %s\n", input.c_str()); return 2; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NL || m != NP) { fprintf(stderr, "bad header\n"); return 2; }
    memset(PTL, 0, sizeof(PTL));
    int deg[NP] = {0};
    for (int l = 0; l < NL; l++) for (int k = 0; k < LSZ; k++) {
        int p; if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= NP) { fprintf(stderr, "bad input line %d\n", l); return 2; }
        LINES[l][k] = (uint16_t)p;
        if (deg[p] >= DEG) { fprintf(stderr, "degree overflow\n"); return 2; }
        PTL[p][deg[p]++] = (uint16_t)l;
    }
    fclose(f);
    for (int p = 0; p < NP; p++) if (deg[p] != DEG) { fprintf(stderr, "point %d degree %d !=6\n", p, deg[p]); return 2; }

    State root;
    memset(root.st, 0, sizeof(root.st));
    for (int p = 0; p < NP; p++) { root.need[p] = 2; root.avail[p] = DEG; }
    root.selCount = 0;
    found = false; nodes = failProp = deadends = branches = 0; bestSel = 0;
    memset(deadHist, 0, sizeof(deadHist));
    abortRun = false;
    t_start = chrono::steady_clock::now();
    t_deadline = t_start + chrono::duration_cast<chrono::steady_clock::duration>(chrono::duration<double>(timeLimit));

    // Restart loop: each restart uses fresh RNG stream; node budget grows geometrically.
    rng_g = seed * 0x9E3779B97F4A7C15ULL + 0x1234567ULL;
    if (rng_g == 0) rng_g = 1;
    for (int i = 0; i < 10; i++) rngNext();
    nodeLimit = (uint64_t)baseBudget;
    auto nextProgress = chrono::steady_clock::now();
    while (true) {
        auto now = chrono::steady_clock::now();
        if (now >= t_deadline || found) break;
        abortRun = false;
        nodesThisRestart = 0;
        restarts++;
        int res = dfs(root, 0);
        if (res == 1) break;
        if (found) break;
        // If abort was due to deadline, stop. Otherwise next restart.
        if (chrono::steady_clock::now() >= t_deadline) break;
        nodeLimit = (uint64_t)(nodeLimit * 1.35) + 10000;
    }
    auto now = chrono::steady_clock::now();
    printProgress(true);
    // deadend histogram summary to stdout
    printf("DEADHIST");
    for (int d = 0; d <= 100; d++) if (deadHist[d]) printf(" %d:%llu", d, (unsigned long long)deadHist[d]);
    printf("\n");
    if (found) {
        vector<int> sel;
        for (int l = 0; l < NL; l++) if (solution.st[l] == 1) sel.push_back(l);
        printf("SOLUTION count=%zu\n", sel.size());
        printf("SOL");
        for (int l : sel) printf(" %d", l);
        printf("\n");
        for (int l = 0; l < NL; l++) putchar(solution.st[l] == 1 ? '1' : '0');
        putchar('\n');
    } else {
        printf("NO_SOLUTION_IN_BOUND\n");
    }
    fflush(stdout);
    if (!outPath.empty()) {
        outFile = fopen(outPath.c_str(), "w");
        if (outFile) {
            double sec = chrono::duration<double>(now - t_start).count();
            fprintf(outFile, "{\n  \"mode\": %d, \"seed\": %llu, \"time_limit_s\": %.1f, \"elapsed_s\": %.3f,\n",
                    mode, (unsigned long long)seed, timeLimit, sec);
            fprintf(outFile, "  \"nodes\": %llu, \"rate_per_s\": %.1f, \"restarts\": %d, \"best_selected_depth\": %d,\n",
                    (unsigned long long)nodes, sec > 0 ? nodes / sec : 0.0, restarts, bestSel);
            fprintf(outFile, "  \"deadends\": %llu, \"prop_failures\": %llu, \"branch_attempts\": %llu, \"found\": %s,\n",
                    (unsigned long long)deadends, (unsigned long long)failProp, (unsigned long long)branches, found ? "true" : "false");
            fprintf(outFile, "  \"deadend_depth_hist\": {");
            bool first = true;
            for (int d = 0; d <= 100; d++) if (deadHist[d]) {
                fprintf(outFile, "%s\"%d\": %llu", first ? "" : ", ", d, (unsigned long long)deadHist[d]); first = false;
            }
            fprintf(outFile, "},\n");
            if (found) {
                fprintf(outFile, "  \"solution_free_lines\": [");
                bool fst = true;
                for (int l = 0; l < NL; l++) if (solution.st[l] == 1) { fprintf(outFile, "%s%d", fst ? "" : ", ", l); fst = false; }
                fprintf(outFile, "]\n");
            } else fprintf(outFile, "  \"solution_free_lines\": null\n");
            fprintf(outFile, "}\n");
            fclose(outFile);
        }
    }
    return found ? 0 : 3;
}
