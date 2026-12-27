// Full pairwise 7-word popcount scan: orbit-orbit and orbit literal known10080.
// scratch/orbit-exit-round34 only. Inputs raw little-endian uint64 arrays.
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <array>
#include <string>
#include <omp.h>
#include <fstream>
using namespace std;
struct Hit { int ov; int i; int j; };
static inline int ov7(const uint64_t* a, const uint64_t* b) {
    return __builtin_popcountll(a[0]&b[0]) + __builtin_popcountll(a[1]&b[1]) +
           __builtin_popcountll(a[2]&b[2]) + __builtin_popcountll(a[3]&b[3]) +
           __builtin_popcountll(a[4]&b[4]) + __builtin_popcountll(a[5]&b[5]) +
           __builtin_popcountll(a[6]&b[6]);
}
int main(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "usage: scan_top orbit.u64 known.u64 topK outprefix\n"); return 1; }
    int topK = atoi(argv[3]);
    string pre = argv[4];
    auto read = [](const char* fn, int n) {
        vector<uint64_t> v((size_t)n*7);
        ifstream f(fn, ios::binary); f.read((char*)v.data(), v.size()*8);
        if ((size_t)f.gcount() != v.size()*8) { fprintf(stderr,"bad read %s\n",fn); exit(2); }
        return v;
    };
    const int N = 38996, M = 10080;
    vector<uint64_t> O = read(argv[1], N), K = read(argv[2], M);
    vector<int> oid(N, -1);
    { ifstream mf(argv[5]); string line; getline(mf,line);
      for (int i=0;i<N;i++){ int idx, o; mf >> idx >> o; oid[idx]=o; string h; mf >> h; } }
    double t0 = omp_get_wtime();
    // Histograms for overlaps >= 30. Also identical counts.
    long long histOO[101] = {0}, histOK[101] = {0};
    int maxOO = 0, maxOK = 0;
    vector<vector<Hit>> thrOO(omp_get_max_threads()), thrOK(omp_get_max_threads());
    const int THR = 48; // collect all pairs with overlap >= THR
    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        auto &lo = thrOO[tid]; auto &lk = thrOK[tid];
        lo.reserve(20000); lk.reserve(20000);
        long long hoo[101] = {0}, hok[101] = {0};
        int mo = 0, mk = 0;
        #pragma omp for schedule(dynamic, 32)
        for (int i = 0; i < N; ++i) {
            const uint64_t* a = &O[(size_t)i*7];
            for (int j = i+1; j < N; ++j) {
                int c = ov7(a, &O[(size_t)j*7]);
                if (c >= 30) hoo[c]++;
                if (c > mo) mo = c;
                if (c >= THR) lo.push_back({c,i,j});
            }
            for (int j = 0; j < M; ++j) {
                int c = ov7(a, &K[(size_t)j*7]);
                if (c >= 30) hok[c]++;
                if (c > mk) mk = c;
                if (c >= THR) lk.push_back({c,i,j});
            }
        }
        #pragma omp critical
        {
            for (int c = 30; c <= 100; ++c) { histOO[c] += hoo[c]; histOK[c] += hok[c]; }
            if (mo > maxOO) maxOO = mo;
            if (mk > maxOK) maxOK = mk;
        }
    }
    vector<Hit> allOO, allOK;
    for (auto &v : thrOO) allOO.insert(allOO.end(), v.begin(), v.end());
    for (auto &v : thrOK) allOK.insert(allOK.end(), v.begin(), v.end());
    auto cmp = [](const Hit& a, const Hit& b){ if (a.ov != b.ov) return a.ov > b.ov; if (a.i != b.i) return a.i < b.i; return a.j < b.j; };
    sort(allOO.begin(), allOO.end(), cmp);
    sort(allOK.begin(), allOK.end(), cmp);
    double t1 = omp_get_wtime();
    fprintf(stderr, "scan wall %.3fs threads %d maxOO=%d maxOK=%d pairsOO>=THR=%zu pairsOK>=THR=%zu\n", t1-t0, omp_get_max_threads(), maxOO, maxOK, allOO.size(), allOK.size());
    FILE* fo = fopen((pre + "_OO_top.tsv").c_str(), "w");
    fprintf(fo, "rank\toverlap\torbit_i\torbit_j\torbit_id_i\torbit_id_j\n");
    for (int r = 0; r < (int)allOO.size() && r < topK; ++r) fprintf(fo, "%d\t%d\t%d\t%d\t%d\t%d\n", r+1, allOO[r].ov, allOO[r].i, allOO[r].j, oid[allOO[r].i], oid[allOO[r].j]);
    fclose(fo);
    FILE* fk = fopen((pre + "_OK_top.tsv").c_str(), "w");
    fprintf(fk, "rank\toverlap\torbit_i\tknown_j\torbit_id_i\n");
    for (int r = 0; r < (int)allOK.size() && r < topK; ++r) fprintf(fk, "%d\t%d\t%d\t%d\t%d\n", r+1, allOK[r].ov, allOK[r].i, allOK[r].j, oid[allOK[r].i]);
    fclose(fk);
    FILE* fh = fopen((pre + "_hist.tsv").c_str(), "w");
    fprintf(fh, "overlap\torbit_orbit_pairs\torbit_known_pairs\n");
    for (int c = 30; c <= 100; ++c) fprintf(fh, "%d\t%lld\t%lld\n", c, histOO[c], histOK[c]);
    fclose(fh);
    // counts of all pairs below 30 by total: C(N,2) etc
    long long totalOO = (long long)N*(N-1)/2, totalOK = (long long)N*M;
    long long geOO = 0, geOK = 0;
    for (int c = 30; c <= 100; ++c) { geOO += histOO[c]; geOK += histOK[c]; }
    printf("totalOO=%lld ge30OO=%lld lt30OO=%lld totalOK=%lld ge30OK=%lld lt30OK=%lld maxOO=%d maxOK=%d\n", totalOO, geOO, totalOO-geOO, totalOK, geOK, totalOK-geOK, maxOO, maxOK);
    // output topK raw lines from collected vectors too? top files only topK; also full dumps for >=48 gz-ready
    FILE* ff = fopen((pre + "_OO_ge48.tsv").c_str(), "w");
    fprintf(ff, "overlap\torbit_i\torbit_j\torbit_id_i\torbit_id_j\n");
    for (auto &h : allOO) fprintf(ff, "%d\t%d\t%d\t%d\t%d\n", h.ov, h.i, h.j, oid[h.i], oid[h.j]);
    fclose(ff);
    FILE* fg = fopen((pre + "_OK_ge48.tsv").c_str(), "w");
    fprintf(fg, "overlap\torbit_i\tknown_j\torbit_id_i\n");
    for (auto &h : allOK) fprintf(fg, "%d\t%d\t%d\t%d\n", h.ov, h.i, h.j, oid[h.i]);
    fclose(fg);
    return 0;
}
