// Round29 scratch: exact-cover enumeration of all 48-cliques via the
// 8-direction affine-line partition (384 columns, 294 rows, each row covers 8).
// Algorithm X / DLX with bitset active rows, minimum-candidate column.
// Usage: exactcover.exe lines_matrix.txt out.bin [cap] [seconds]
// lines_matrix.txt: C N ; then for each row 8 column ids.
#include <bits/stdc++.h>
using namespace std;
static const int MAXC=400, MAXN=300, RW=(MAXN+63)/64, CW=(MAXC+63)/64;
static int C,N;
static vector<array<int,8>> rowCols;
static uint64_t colRows[MAXC][RW];
static int colDeg[MAXC];
static bool covered[MAXC];
static int uncoveredCnt;
static uint64_t active[RW];
static vector<int> chosen;
static uint64_t nodes=0, solsCount=0, deadEnds=0;
static uint64_t node_cap=0;
static double time_cap=0;
static chrono::steady_clock::time_point tstart;
static bool capped=false,timedout=false;
static const uint64_t MAX_STORE=20000000ULL;
static vector<array<uint16_t,48>> sols;

static inline bool hitLimit(){
    if(__builtin_expect((++nodes & 0x3FFFF)==0,0)){
        if(node_cap && nodes>node_cap){ capped=true; return true; }
        if(time_cap>0 && chrono::duration<double>(chrono::steady_clock::now()-tstart).count()>time_cap){ timedout=true; return true; }
    }
    return false;
}
static inline int popc(uint64_t *a,int w){ int s=0; for(int i=0;i<w;i++) s+=__builtin_popcountll(a[i]); return s; }
static inline bool getbit(uint64_t *a,int i){ return (a[i>>6]>>(i&63))&1ULL; }
static inline void clearbit(uint64_t *a,int i){ a[i>>6]&=~(1ULL<<(i&63)); }
static inline void setbit(uint64_t *a,int i){ a[i>>6]|=1ULL<<(i&63); }

static void dfs(int depth){
    if(hitLimit()) return;
    if(depth==48){
        if(uncoveredCnt!=0){ deadEnds++; return; }
        solsCount++;
        if(sols.size()<MAX_STORE){
            array<uint16_t,48> a; vector<int> s=chosen; sort(s.begin(),s.end());
            for(int i=0;i<48;i++) a[i]=(uint16_t)s[i];
            sols.push_back(a);
        }
        return;
    }
    // choose uncovered column with fewest active candidate rows; detect zero
    int bestc=-1,bestcnt=INT_MAX;
    for(int c=0;c<C;c++){
        if(covered[c]) continue;
        int cnt=0;
        for(int w=0;w<RW;w++) cnt+=__builtin_popcountll(colRows[c][w]&active[w]);
        if(cnt==0){ deadEnds++; return; }
        if(cnt<bestcnt){bestcnt=cnt;bestc=c;}
        if(cnt==1) break; // can't do better
    }
    int c=bestc;
    uint64_t cand[RW];
    for(int w=0;w<RW;w++) cand[w]=colRows[c][w]&active[w];
    for(int wi=0;wi<RW;wi++){
        uint64_t m=cand[wi];
        while(m){
            int b=__builtin_ctzll(m); m&=m-1; int r=(wi<<6)+b;
            if(!getbit(active,r)) continue;
            // select row r
            uint64_t oldactive[RW]; for(int w=0;w<RW;w++) oldactive[w]=active[w];
            int cols[8]; for(int k=0;k<8;k++){ cols[k]=rowCols[r][k]; covered[cols[k]]=true; uncoveredCnt--; }
            for(int k=0;k<8;k++){
                int cc=cols[k];
                for(int w=0;w<RW;w++) active[w]&=~colRows[cc][w];
            }
            chosen.push_back(r);
            dfs(depth+1);
            chosen.pop_back();
            for(int k=0;k<8;k++){ int cc=cols[k]; covered[cc]=false; uncoveredCnt++; }
            for(int w=0;w<RW;w++) active[w]=oldactive[w];
            if(capped||timedout) return;
        }
    }
}
int main(int argc,char**argv){
    if(argc<3){ fprintf(stderr,"usage: %s matrix.txt out.bin [cap] [seconds]\n",argv[0]); return 2; }
    ifstream in(argv[1]);
    if(!(in>>C>>N)){ fprintf(stderr,"bad matrix\n"); return 2; }
    rowCols.resize(N);
    for(int i=0;i<N;i++) for(int k=0;k<8;k++){ in>>rowCols[i][k]; }
    for(int c=0;c<C;c++){ for(int w=0;w<RW;w++) colRows[c][w]=0; colDeg[c]=0; covered[c]=false; }
    for(int r=0;r<N;r++) for(int k=0;k<8;k++){ int c=rowCols[r][k]; setbit(colRows[c],r); colDeg[c]++; }
    for(int w=0;w<RW;w++) active[w]=~0ULL; // clear beyond N
    for(int r=N;r<RW*64;r++) clearbit(active,r);
    for(int c=0;c<C;c++) covered[c]=false;
    uncoveredCnt=C;
    node_cap=argc>3?strtoull(argv[3],nullptr,10):0;
    time_cap=argc>4?atof(argv[4]):0;
    tstart=chrono::steady_clock::now();
    dfs(0);
    double el=chrono::duration<double>(chrono::steady_clock::now()-tstart).count();
    printf("C=%d N=%d nodes=%llu sols=%llu stored=%zu deadEnds=%llu capped=%d timedout=%d seconds=%.3f\n",
           C,N,(unsigned long long)nodes,(unsigned long long)solsCount,sols.size(),(unsigned long long)deadEnds,(int)capped,(int)timedout,el);
    FILE* f=fopen(argv[2],capped||timedout?"ab":"wb");
    if(!f){ fprintf(stderr,"cannot open out\n"); return 1; }
    for(auto &a:sols) fwrite(a.data(),2,48,f); // 48 uint16 little-endian vertex ids = 96 bytes per solution
    fclose(f);
    return 0;
}
