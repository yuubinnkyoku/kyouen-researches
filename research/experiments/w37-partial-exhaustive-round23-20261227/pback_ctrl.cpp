// Round23 partial-spread trade a=20 exact backtracker (normalized crossers).
// W(3,7) geometry loaded from geom.txt (400 lines x 8 points).
#include <bits/stdc++.h>
#ifdef _OPENMP
#include <omp.h>
#endif
using namespace std;
typedef unsigned long long u64;

static const int NL = 400;
static int TARGET = 20;
static int NN = 12;
struct BS {
    u64 w[7];
    inline void zero() { for (int i=0;i<7;i++) w[i]=0; }
    inline void set(int x) { w[x>>6] |= 1ULL<<(x&63); }
    inline bool test(int x) const { return (w[x>>6]>>(x&63))&1ULL; }
    inline BS& operator|=(const BS&o){ for(int i=0;i<7;i++) w[i]|=o.w[i]; return *this; }
    inline BS& operator&=(const BS&o){ for(int i=0;i<7;i++) w[i]&=o.w[i]; return *this; }
    inline BS operator&(const BS&o) const { BS r; for(int i=0;i<7;i++) r.w[i]=w[i]&o.w[i]; return r; }
    inline BS operator~() const { BS r; for(int i=0;i<7;i++) r.w[i]=~w[i]; r.w[6]&=((1ULL<<(400-384))-1); return r; }
    inline bool intersects(const BS&o) const { for(int i=0;i<7;i++) if(w[i]&o.w[i]) return true; return false; }
    inline bool subsetOf(const BS&o) const { for(int i=0;i<7;i++) if(w[i]&~o.w[i]) return false; return true; }
    inline int popcount() const { int c=0; for(int i=0;i<7;i++) c+=__builtin_popcountll(w[i]); return c; }
};

static int linePts[NL][8];
static int throughPt[NL][8];
static BS Lmask[NL];      // point mask of line
static BS adj[NL];        // lines meeting line
static BS skew[NL];       // lines skew to line
static BS fullLines;      // bits 0..399
static BS line0Pts;       // points 0..7
static int crossList[16807][8];
static int nTuples=0;

inline bool isAdj(int a,int b){ return (adj[a].w[b>>6]>>(b&63))&1ULL; }
inline bool isSkew(int a,int b){ return (skew[a].w[b>>6]>>(b&63))&1ULL; }

// result per tuple
struct TResult {
    long long nodes=0;
    long long leavesByK[24]={0};
    long long completionsTried=0;
    long long completionsDleaves=0;
    long long nExactCalls=0;
    long long nExactNodes=0;
    bool found=false;
    int foundP[24], foundN[24];
    bool capped=false;
    long long leafCapHit=0;
};

struct Solver {
    int crossers[8];
    BS cMask;
    BS Z0;      // actual points (off line0) on crossers
    BS C12;     // lines skew line0 & all crossers
    int zpts[56]; // actual point ids
    int ptToIdx[400];
    u64 cov[400];   // local 56-bit coverage for P candidates
    int rv[400];
    int cols[56][8]; int ncol[56];
    int c12list[400], nc12;
    int r0list[400], nr0; // P candidates r==0, should equal c12list
    int posList[400], npos;
    long long nodeCount=0, nodeCap=0;
    long long leavesByK[24];
    int sel[24];
    bool useComplete=true;
    bool capped=false;
    long long leafCap=0, leafCount=0;
    long long completionsTried=0, completionsDleaves=0;
    long long nExactCalls=0, nExactNodes=0;
    bool found=false;
    int foundP[24], foundN[24];

    // exact cover state for N lines
    u64 exactNodes=0, exactNodeCap=0;
    bool exactCapped=false;

    void setup(const int cr[8], bool complete){
        memcpy(crossers,cr,8*sizeof(int));
        cMask.zero();
        for(int i=0;i<8;i++) cMask.set(cr[i]);
        Z0.zero();
        for(int i=0;i<8;i++) Z0 |= Lmask[cr[i]];
        Z0 &= ~line0Pts;
        C12 = skew[0];
        for(int i=0;i<8;i++) C12 &= skew[cr[i]];
        memset(ptToIdx,-1,sizeof(ptToIdx));
        int zi=0;
        for(int p=0;p<400;p++) if(Z0.test(p)) { zpts[zi]=p; ptToIdx[p]=zi; zi++; }
        assert(zi==56);
        BS Pcand = skew[0];
        memset(cov,0,sizeof(cov)); memset(rv,0,sizeof(rv));
        npos=0; nc12=0; nr0=0;
        memset(ncol,0,sizeof(ncol));
        for(int l=0;l<400;l++) if(Pcand.test(l)){
            u64 cv=0; int rr=0;
            for(int j=0;j<8;j++){ int q=linePts[l][j]; int idx=ptToIdx[q]; if(idx>=0){ cv|=1ULL<<idx; rr++; } }
            cov[l]=cv; rv[l]=rr;
            if(rr==0){ r0list[nr0++]=l; }
            else {
                assert(npos<400); posList[npos++]=l;
                for(int j=0;j<8;j++){ int q=linePts[l][j]; int idx=ptToIdx[q]; if(idx>=0){ assert(ncol[idx]<8); cols[idx][ncol[idx]++]=l; } }
            }
        }
        for(int l=0;l<400;l++) if(C12.test(l)) c12list[nc12++]=l;
        assert(nr0==nc12);
        // verify every Z0 point has 7 positive candidates
        for(int i=0;i<56;i++) assert(ncol[i]>=1 && ncol[i]<=8);
        useComplete=complete;
        nodeCount=0; memset(leavesByK,0,sizeof(leavesByK)); capped=false; leafCount=0;
        completionsTried=0; completionsDleaves=0; nExactCalls=0; nExactNodes=0; found=false;
        exactCapped=false; exactNodeCap=0; // set by caller if needed
    }

    inline bool allowed(const BS& forbid,int l) const {
        return !forbid.test(l);
    }

    // exact cover of Z1 (96 points) by 12 candidate C12 lines excluding lines in Dmask.
    bool exactCoverN(const BS& Z1, const BS& Dlines, BS& outN){
        // build candidate list
        int cand[400], nc=0;
        for(int ii=0;ii<nc12;ii++){
            int l=c12list[ii];
            if(Dlines.test(l)) continue;
            if(!Lmask[l].subsetOf(Z1)) continue;
            cand[nc++]=l;
        }
        if(nc<NN) return false;
        // quick counts per point (actual point ids)
        int cnt[400]; memset(cnt,0,sizeof(cnt));
        for(int i=0;i<nc;i++){ int l=cand[i]; for(int j=0;j<8;j++) cnt[linePts[l][j]]++; }
        for(int p=0;p<400;p++) if(Z1.test(p) && cnt[p]==0) return false;
        nExactCalls++;
        cerr<<"DBG exactCoverN reached nc="<<nc<<" Z1pop="<<Z1.popcount()<<"\n";
        // candidate lists per point restricted to cand; just scan cand through point pencils
        // We need lines in cand containing p. use throughPt but filter via a bool array.
        static thread_local bool inCand[400];
        memset(inCand,0,sizeof(inCand));
        for(int i=0;i<nc;i++) inCand[cand[i]]=1;
        BS remaining=Z1;
        int chosen[24];
        struct Rec {
            Solver* s; int* cand; int nc; bool* inCand; BS* rem; int* chosen;
            bool dfs(int depth,const BS* rem){
                if(rem->popcount()==0){ cerr<<"DBG exact success depth="<<depth<<" nodes="<<s->exactNodes<<"\n"; return depth==NN; }
                if(depth>=NN) return false;
                s->exactNodes++;
                if(s->exactNodeCap && s->exactNodes>s->exactNodeCap){ s->exactCapped=true; return false; }
                // choose uncovered point with fewest candidate lines contained in rem
                int bestp=-1, bestcnt=1000;
                for(int p=0;p<400;p++) if(rem->test(p)){
                    int c=0;
                    for(int jj=0;jj<8;jj++){ int l=throughPt[p][jj]; if(inCand[l] && Lmask[l].subsetOf(*rem)) c++; }
                    if(c==0) return false;
                    if(c<bestcnt){ bestcnt=c; bestp=p; if(c==1) break; }
                }
                if(bestp<0) return false;
                cerr<<"DBG   rec depth="<<depth<<" pop="<<rem->popcount()<<" bestp="<<bestp<<" cnt="<<bestcnt<<" firstcands";
                for(int jj=0;jj<8;jj++){ int l=throughPt[bestp][jj]; if(inCand[l] && Lmask[l].subsetOf(*rem)) cerr<<" "<<l; } cerr<<"\n";
                for(int jj=0;jj<8;jj++){
                    int l=throughPt[bestp][jj];
                    if(!inCand[l]) continue;
                    if(!Lmask[l].subsetOf(*rem)) continue;
                    BS rem2=*rem; rem2 &= ~Lmask[l];
                    cerr<<"DBG    pick l="<<l<<" Lmaskpop="<<Lmask[l].popcount()<<" rem2pop="<<rem2.popcount()<<" rem="<<rem->popcount()<<" inCand73="<<inCand[73]<<"\n";
                    chosen[depth]=l;
                    if(dfs(depth+1,&rem2)) return true;
                    if(s->exactCapped) return false;
                }
                return false;
            }
        };
        Rec rec{this,cand,nc,inCand,&remaining,chosen};
        bool ok=rec.dfs(0,&remaining);
        cerr<<"DBG exactCoverN result ok="<<ok<<" calls="<<nExactCalls<<" nodes="<<exactNodes<<"\n";
        if(ok){ for(int i=0;i<NN;i++){ int l=chosen[i]; outN.set(l); } }
        return ok;
    }

    BS nc, z1, dmask, rmask; // scratch for completion

    void completeLeaf(int k){
        if(found) return;
        leavesByK[k]++;
        if(!useComplete) return;
        if(leafCap && leafCount>=leafCap){ return; }
        leafCount++;
        completionsTried++;
        if(k>TARGET-1) return;
        int d=TARGET-1-k;
        // compute NC
        nc.zero();
        BS cm=line0Pts; // not needed
        for(int i=0;i<k;i++){ int l=sel[i]; for(int w=0;w<7;w++) nc.w[w] |= Lmask[l].w[w]; }
        // remove Z0 and line0 points (C lines skew line0 already, but mask anyway)
        nc &= ~Z0; nc &= ~line0Pts;
        if(nc.popcount()!=8*k-56){ cerr<<"DBG mismatch leaf k="<<k<<" nc="<<nc.popcount()<<" sel"; for(int ii=0;ii<k;ii++) cerr<<" "<<sel[ii]; cerr<<"\n"; return; }
        if(d==0){
            BS dl; dl.zero(); BS outN; outN.zero();
            if(exactCoverN(nc,dl,outN)){
                found=true;
                for(int i=0;i<k;i++) foundP[i]=sel[i];
                foundP[k]=0; // P0 = line0
                // extract N lines: crossers + outN
                int idx=0;
                for(int i=0;i<8;i++) foundN[idx++]=crossers[i];
                for(int l=0;l<400;l++) if(outN.test(l)) foundN[idx++]=l;
                assert(idx==TARGET);
            }
            return;
        }
        // enumerate D subsets of size d from C12 lines disjoint from NC, pairwise skew
        // allowed list
        int allowed[400], na=0;
        for(int ii=0;ii<nc12;ii++){ int l=c12list[ii]; if(!Lmask[l].intersects(nc)) allowed[na++]=l; }
        if(na<d) return;
        int dsel[20]; BS dlines; dlines.zero(); BS rd; rd.zero();
        dmask.zero(); // FIX: initial forbid set must be empty (was uninitialized)
        function<void(int,int,BS&,BS&)> dfsD = [&](int start,int depth,BS& forbid,BS& rmask){
            if(found||exactCapped) return;
            if(depth==d){
                completionsDleaves++;
                BS outN; outN.zero();
                BS Z1=nc; Z1 |= rmask;
                if(exactCoverN(Z1,dlines,outN)){
                    found=true;
                    for(int i=0;i<k;i++) foundP[i]=sel[i];
                    for(int i=0;i<d;i++) foundP[k+i]=dsel[i];
                    foundP[k+d]=0; // P0 = line0
                    int idx=0; for(int i=0;i<8;i++) foundN[idx++]=crossers[i];
                    for(int l=0;l<400;l++) if(outN.test(l)) foundN[idx++]=l;
                    assert(idx==TARGET && d+k==TARGET-1);
                }
                return;
            }
            if(na-start < d-depth) return;
            for(int ii=start; ii<na; ii++){
                int l=allowed[ii];
                if(!allowedBS(forbid,l)) continue;
                dsel[depth]=l; dlines.set(l);
                BS nf=forbid; for(int w=0;w<7;w++) nf.w[w]|=adj[l].w[w];
                BS nr=rmask; nr |= Lmask[l];
                dfsD(ii+1,depth+1,nf,nr);
                dlines.w[l>>6] &= ~(1ULL<<(l&63));
                if(found||exactCapped) return;
            }
        };
        dfsD(0,0,dmask,rd);
    }
    inline bool allowedBS(const BS& forbid,int l) const {
        return !forbid.test(l);
    }

    void dfs(u64 covered, BS& forbid, int k){
        nodeCount++;
        if(nodeCap && nodeCount>nodeCap){ capped=true; return; }
        if(covered==((1ULL<<56)-1)){ completeLeaf(k); return; }
        if(k>=TARGET-1) return;
        // choose uncovered point with fewest allowed candidates
        int best=-1, bestn=1000;
        for(int i=0;i<56;i++) if(!((covered>>i)&1ULL)){
            int c=0;
            for(int j=0;j<ncol[i];j++){ int l=cols[i][j]; if(allowed(forbid,l)) c++; }
            if(c==0) return;
            if(c<bestn){ bestn=c; best=i; if(c==1) break; }
        }
        if(best<0) return;
        for(int j=0;j<ncol[best];j++){
            int l=cols[best][j];
            if(!allowed(forbid,l)) continue;
            sel[k]=l;
            BS nf=forbid; for(int w=0;w<7;w++) nf.w[w]|=adj[l].w[w];
            dfs(covered|cov[l], nf, k+1);
            if(capped||found||exactCapped) return;
            if(nodeCap && nodeCount>nodeCap){ capped=true; return; }
        }
    }

    void run(long long ncap, long long lcap, long long ecap){
        nodeCap=ncap; leafCap=lcap; exactNodeCap=ecap;
        BS forbid; forbid.zero();
        // forbid initially should include adj of? no selected lines, zero.
        dfs(0,forbid,0);
    }
};

static void loadGeom(const char* path){
    ifstream in(path);
    for(int l=0;l<400;l++) for(int j=0;j<8;j++) in>>linePts[l][j];
    fullLines.zero(); for(int l=0;l<400;l++) fullLines.set(l);
    line0Pts.zero(); for(int p=0;p<8;p++) line0Pts.set(p);
    for(int l=0;l<400;l++){ Lmask[l].zero(); for(int j=0;j<8;j++) Lmask[l].set(linePts[l][j]); }
    BS fullPts; fullPts.zero(); for(int p=0;p<400;p++) fullPts.set(p);
    memset(throughPt,0,sizeof(throughPt));
    static int cntP[400]; memset(cntP,0,sizeof(cntP));
    for(int l=0;l<400;l++) for(int j=0;j<8;j++){ int p=linePts[l][j]; assert(cntP[p]<8); throughPt[p][cntP[p]++]=l; }
    for(int p=0;p<400;p++) assert(cntP[p]==8);
    for(int a=0;a<400;a++){
        BS m; m.zero();
        for(int j=0;j<8;j++){ int p=linePts[a][j]; for(int t=0;t<8;t++){ int b=throughPt[p][t]; if(b!=a) m.set(b); } }
        adj[a]=m;
        skew[a]= ~(m) & fullLines; // includes self, remove
        skew[a].w[a>>6] &= ~(1ULL<<(a&63));
        assert(m.popcount()==56 && skew[a].popcount()==343);
    }
    // enumerate tuples
    int cs[8]={1,13,19,0,0,0,0,0};
    for(int a=22;a<=28;a++) for(int b=29;b<=35;b++) for(int c=36;c<=42;c++) for(int d=43;d<=49;d++) for(int e=50;e<=56;e++){
        cs[3]=a;cs[4]=b;cs[5]=c;cs[6]=d;cs[7]=e;
        memcpy(crossList[nTuples++],cs,8*sizeof(int));
    }
    assert(nTuples==16807);
}

int main(int argc,char**argv){
    loadGeom("scratch/partial-backtrack-round23/geom.txt");
    string mode=argc>1?argv[1]:"profile";
    int start=argc>2?atoi(argv[2]):0;
    int end=argc>3?atoi(argv[3]):nTuples; // exclusive, or if end<0 => count? handle
    long long ncap=argc>4?atoll(argv[4]):0;
    long long lcap=argc>5?atoll(argv[5]):0;
    long long ecap=argc>6?atoll(argv[6]):0;
    bool complete = mode!="profile";
    if(mode=="control24"){ TARGET=24; NN=16; }
    cerr<<"DBG mode="<<mode<<" TARGET="<<TARGET<<" NN="<<NN<<" ncap="<<ncap<<" lcap="<<lcap<<" ecap="<<ecap<<" end="<<end<<"\n";
    if(mode=="debug"){
        Solver s; s.setup(crossList[7890],false);
        cout<<"debug npos "<<s.npos<<" nc12 "<<s.nc12<<" nr0 "<<s.nr0<<"\n";
        cout<<"ncol"; for(int i=0;i<10;i++) cout<<" "<<s.ncol[i]; cout<<"\n";
        for(int i=0;i<3;i++){ cout<<"cols["<<i<<"]"; for(int j=0;j<s.ncol[i];j++){int l=s.cols[i][j]; cout<<" "<<l<<"(r"<<s.rv[l]<<",cov"<<hex<<s.cov[l]<<dec<<")";} cout<<"\n"; }
        BS forbid; forbid.zero(); BS nf=forbid; int l=s.cols[0][0]; for(int w=0;w<7;w++) nf.w[w]|=adj[l].w[w];
        cout<<"selected "<<l<<" adjcount "<<adj[l].popcount()<<" next allowed counts:";
        cout<<" nf-test141="<<((adj[141].w[2]&nf.w[2])?1:0)<<" adj92bit141="<<adj[92].test(141)<<" adj141bit92="<<adj[141].test(92);
        cout<<" line92pts"; for(int q=0;q<8;q++) cout<<" "<<linePts[92][q];
        for(int i=0;i<10;i++){ if((s.cov[l]>>i)&1ULL) continue; int c=0; for(int j=0;j<s.ncol[i];j++) if(s.allowed(nf,s.cols[i][j])) c++; cout<<" i"<<i<<":"<<c; }
        cout<<"\n";
        return 0;
    }
    if(end<0) end=nTuples;
    if(end>nTuples) end=nTuples;
    int nthreads=1;
#ifdef _OPENMP
    nthreads=omp_get_max_threads();
#endif
    vector<TResult> res(end-start);
    FILE* prog=nullptr;
    string progPath=(argc>7)?argv[7]:"";
    if(!progPath.empty()) prog=fopen(progPath.c_str(),"w");
    if(prog){ fprintf(prog,"idx\tcrossers\tnodes\tcapped\tleavesByK\tcompletionsTried\tDleaves\texactCalls\texactNodes\tfound\n"); fflush(prog); }
    double t0=omp_get_wtime();
    long long globalNodes=0, globalLeaves[24]={0}, globalCap=0, globalTried=0, globalDleaves=0, globalExactCalls=0, globalExactNodes=0, globalLeafCapHit=0;
    #pragma omp parallel for schedule(dynamic,1) num_threads(nthreads)
    for(int ti=start; ti<end; ti++){
        Solver s; s.setup(crossList[ti],complete);
        s.run(ncap,lcap,ecap);
        TResult& r=res[ti-start];
        r.nodes=s.nodeCount; for(int k=0;k<24;k++) r.leavesByK[k]=s.leavesByK[k];
        r.completionsTried=s.completionsTried; r.completionsDleaves=s.completionsDleaves;
        r.nExactCalls=s.nExactCalls; r.nExactNodes=s.exactNodes; r.capped=s.capped||s.exactCapped; r.found=s.found;
        if(s.found){ memcpy(r.foundP,s.foundP,sizeof(r.foundP)); memcpy(r.foundN,s.foundN,sizeof(r.foundN)); }
        #pragma omp critical
        {
            if(prog){
                fprintf(prog,"%d\t",ti); for(int j=0;j<8;j++) fprintf(prog,"%d,",crossList[ti][j]);
                fprintf(prog,"\t%lld\t%d\t",r.nodes,(int)r.capped);
                for(int k=0;k<24;k++) if(r.leavesByK[k]) fprintf(prog,"k%d:%lld,",k,r.leavesByK[k]);
                fprintf(prog,"\t%lld\t%lld\t%lld\t%lld\t%d\n",r.completionsTried,r.completionsDleaves,r.nExactCalls,r.nExactNodes,(int)r.found);
                fflush(prog);
            }
            if(r.found){
                string fp=progPath+".FOUND.json";
                FILE* ff=fopen(fp.c_str(),"a");
                if(ff){
                    fprintf(ff,"{\"idx\":%d,\"crossers\":[",ti); for(int j=0;j<8;j++) fprintf(ff,"%d%s",crossList[ti][j],j<7?",":""); fprintf(ff,"],\"P\":[");
                    for(int j=0;j<TARGET;j++) fprintf(ff,"%d%s",r.foundP[j],j<TARGET-1?",":""); fprintf(ff,"],\"N\":[");
                    for(int j=0;j<TARGET;j++) fprintf(ff,"%d%s",r.foundN[j],j<TARGET-1?",":""); fprintf(ff,"]}\n"); fclose(ff);
                }
                fflush(stdout);
            }
        }
    }
    double elapsed=omp_get_wtime()-t0;
    long long leaves[24]={0};
    for(auto&r:res){
        globalNodes+=r.nodes; for(int k=0;k<24;k++) leaves[k]+=r.leavesByK[k];
        if(r.capped) globalCap++;
        globalTried+=r.completionsTried; globalDleaves+=r.completionsDleaves;
        globalExactCalls+=r.nExactCalls; globalExactNodes+=r.nExactNodes;
        if(r.found){
            cout<<"FOUND tuple index "<<(&r-&res[0]+start)<<"\n";
            cout<<"crossers"; for(int i=0;i<8;i++) cout<<" "<<crossList[&r-&res[0]+start][i]; cout<<"\n";
            cout<<"P"; for(int i=0;i<TARGET;i++) cout<<" "<<r.foundP[i]; cout<<"\n";
            cout<<"N"; for(int i=0;i<TARGET;i++) cout<<" "<<r.foundN[i]; cout<<"\n";
        }
    }
    cout<<"mode "<<mode<<" range "<<start<<".."<<end<<" threads "<<nthreads<<" elapsed "<<elapsed<<" s\n";
    cout<<"nodes "<<globalNodes<<" tuplesCapped "<<globalCap<<"\n";
    cout<<"leaves by k:"; for(int k=0;k<24;k++) if(leaves[k]) cout<<" k"<<k<<":"<<leaves[k]; cout<<"\n";
    cout<<"completionsTried "<<globalTried<<" Dleaves "<<globalDleaves<<" exactCalls "<<globalExactCalls<<" exactNodes "<<globalExactNodes<<"\n";
    if(prog) fclose(prog);
    return 0;
}
