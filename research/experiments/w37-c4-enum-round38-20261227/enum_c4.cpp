// Independent exact anchored-C4 residual completion enumerator (C++).
// State: sel bitset over 372 candidates. r_p = d_p - |sel ∩ mask_p|.
// Propagation: saturated p forbids all candidates through p; if available==r_p force all.
// Branch on unsatisfied point with fewest combinations C(avail, r_p).
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#ifdef _OPENMP
#include <omp.h>
#endif
using namespace std;
static const int NMAX=372, W=6, NP=400;
int N, nC4, C4[8], candLine[NMAX], pts[NMAX][8];
int d[NP], candsOf[NP][16], nCands[NP];
uint64_t pmask[NP][W], FULL[W];
uint64_t nSols=0, nNodes=0; bool verbose=true; static bool DBG=false;
static uint64_t HINT[W]={0};
static std::atomic<unsigned long long> gNodes{0};
static inline int pc(uint64_t x){return __builtin_popcountll(x);}
struct State { uint64_t sel[W]; int depth; };
static bool propagate(uint64_t sel[W]){
  int rem[NP];
  while(true){
    uint64_t forbidden[W]={0}; bool changed=false;
    for(int p=0;p<NP;p++){ if(d[p]==0) continue; int in=0; for(int w=0;w<W;w++) in+=pc(sel[w]&pmask[p][w]); int rp=d[p]-in; if(rp<0) return false; rem[p]=rp; if(rp==0) for(int w=0;w<W;w++) forbidden[w]|=pmask[p][w]; }
    for(int w=0;w<W;w++) forbidden[w]=~forbidden[w];
    for(int p=0;p<NP;p++){ if(d[p]==0||rem[p]==0) continue; int cnt=0; uint64_t av[W];
      for(int w=0;w<W;w++){ av[w]=pmask[p][w]&~sel[w]&forbidden[w]; cnt+=pc(av[w]); }
      if(cnt<rem[p]){ if(DBG){ fprintf(stderr,"PROPFAIL p=%d rp=%d cnt=%d selbits=",p,rem[p],cnt); for(int jj=0;jj<N;jj++) if((sel[jj>>6]>>(jj&63))&1) fprintf(stderr,"%d,",jj); fprintf(stderr," pmwords="); for(int ww=0;ww<W;ww++) fprintf(stderr,"[%d:%llx/%llx] ",ww,(unsigned long long)pmask[p][ww],(unsigned long long)(sel[ww]&pmask[p][ww])); fprintf(stderr,"\n"); } return false; }
      if(cnt==rem[p]){ for(int w=0;w<W;w++) if(av[w]){sel[w]|=av[w]; changed=true;} break; }
    }
    if(!changed) break;
  }
  return true;
}
static bool findPivot(uint64_t sel[W], int &bp, int &br, int &ba, uint64_t aval[W]){
  uint64_t forbidden[W]={0}; int rem[NP];
  for(int p=0;p<NP;p++){ if(d[p]==0) continue; int in=0; for(int w=0;w<W;w++) in+=pc(sel[w]&pmask[p][w]); int rp=d[p]-in; if(rp<0) return false; rem[p]=rp; if(rp==0) for(int w=0;w<W;w++) forbidden[w]|=pmask[p][w]; }
  for(int w=0;w<W;w++) forbidden[w]=~forbidden[w];
  long long best=LLONG_MAX; bp=-1; br=0; ba=0;
  for(int p=0;p<NP;p++){ if(d[p]==0||rem[p]==0) continue; int cnt=0; uint64_t av[W];
    for(int w=0;w<W;w++){ av[w]=pmask[p][w]&~sel[w]&forbidden[w]; cnt+=pc(av[w]); }
    int rp=rem[p]; long long combos = rp==1?cnt : (rp==2? (long long)cnt*(cnt-1)/2 : LLONG_MAX/2);
    if(combos<best){ best=combos; bp=p; br=rp; ba=cnt; memcpy(aval,av,W*sizeof(uint64_t)); }
  }
  return bp>=0;
}
static FILE *outf=NULL; static uint64_t solCount=0; static unordered_map<uint64_t,int> hist1;
static void emit(uint64_t sel[W], int depth){
  #pragma omp critical
  {
  uint64_t m[7]={0};
  for(int j=0;j<N;j++) if((sel[j>>6]>>(j&63))&1){ int l=candLine[j]; m[l>>6]|=1ULL<<(l&63); }
  for(int k=0;k<nC4;k++){ int l=C4[k]; m[l>>6]|=1ULL<<(l&63); }
  int pop=0; for(int w=0;w<7;w++) pop+=pc(m[w]); if(pop!=100){ fprintf(stderr,"BAD pop %d\n",pop); exit(2); }
  // build hex string 100 chars from high nibble to low
  char buf[128]; for(int i=0;i<100;i++){ int bit=4*(99-i); int nib=0; for(int b=0;b<4;b++){ int idx=bit+b; if(idx<400 && ((m[idx>>6]>>(idx&63))&1)) nib|=1<<b; } buf[i]=nib<10?'0'+nib:'a'+nib-10; } buf[100]=0;
  fprintf(outf,"%llu\t%s\t%d\n",(unsigned long long)solCount,buf,depth); solCount++; nSols++;
  fflush(outf);
  hist1[depth]++;
  if(verbose && (solCount<=5 || solCount%5000==0)){ fprintf(stderr,"sol %llu depth %d nodes %llu\n",(unsigned long long)solCount,depth,(unsigned long long)nNodes); }
  }
}
static void dfs(uint64_t sel[W], int depth){
  nNodes++;
  gNodes.fetch_add(1,std::memory_order_relaxed);
  bool okp=propagate(sel);
  if(DBG && depth<=12 && !okp){ fprintf(stderr,"FAILPROP d=%d nodes=%llu selcount=%d\n",depth,(unsigned long long)nNodes,({int zz=0; for(int ww=0;ww<W;ww++) zz+=pc(sel[ww]); zz;})); }
  if(!okp) return;
  int bp,br,ba; uint64_t av[W];
  if(!findPivot(sel,bp,br,ba,av)){ emit(sel,depth); return; }
  int widx[16], bpos[16], nb=0;
  // Y0-hint candidates first (value ordering only; prunes no branch)
  for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){ uint64_t x=av[w]; while(x){ int b=__builtin_ctzll(x); if((((HINT[w]>>b)&1ULL)?0:1)==pass){ widx[nb]=w; bpos[nb]=b; nb++; } x&=x-1; } }
  if(DBG && depth<=12){ fprintf(stderr,"DBG d=%d nodes=%llu p=%d rem=%d nb=%d first=(%d,%d) hint=%d\n",depth,(unsigned long long)nNodes,bp,br,nb,widx[0],bpos[0],(int)((HINT[widx[0]]>>bpos[0])&1ULL)); }
  if(br==1){ for(int i=0;i<nb;i++){ uint64_t ns[W]; memcpy(ns,sel,sizeof(ns)); ns[widx[i]]|=1ULL<<bpos[i]; dfs(ns,depth+1); } }
  else if(br==2){ for(int i=0;i<nb;i++) for(int k=i+1;k<nb;k++){ uint64_t ns[W]; memcpy(ns,sel,sizeof(ns)); ns[widx[i]]|=1ULL<<bpos[i]; ns[widx[k]]|=1ULL<<bpos[k]; dfs(ns,depth+1); } }
  else { fprintf(stderr,"unexpected rem %d\n",br); exit(2); }
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: %s enum_input.txt out.tsv [threads] [maxnodes]\n",argv[0]); return 2; }
  FILE *f=fopen(argv[1],"r"); if(!f){perror(argv[1]);return 2;}
  if(fscanf(f,"%d %d",&N,&nC4)!=2||N>NMAX){fprintf(stderr,"bad header\n");return 2;}
  for(int k=0;k<nC4;k++) if(fscanf(f,"%d",&C4[k])!=1) return 2;
  for(int j=0;j<N;j++) if(fscanf(f,"%d",&candLine[j])!=1) return 2;
  memset(pmask,0,sizeof(pmask)); memset(nCands,0,sizeof(nCands));
  for(int j=0;j<N;j++){ for(int k=0;k<8;k++){ if(fscanf(f,"%d",&pts[j][k])!=1) return 2; int p=pts[j][k]; pmask[p][j>>6]|=1ULL<<(j&63); candsOf[p][nCands[p]++]=j; } }
  for(int p=0;p<NP;p++) if(fscanf(f,"%d",&d[p])!=1) return 2;
  fclose(f);
  for(int w=0;w<W;w++){ int bits=min(64,N-64*w); FULL[w]= bits==64?~0ULL:((1ULL<<bits)-1); }
  outf=fopen(argv[2],"w"); if(!outf){perror(argv[2]);return 2;}
  // optional argv[4]: candidate indices of Y0 residual, used only to order branches first
  if(argc>4){
    FILE *hf=fopen(argv[4],"r"); if(hf){ int j; while(fscanf(hf,"%d",&j)==1){ if(j>=0&&j<N) HINT[j>>6]|=1ULL<<(j&63); } fclose(hf); }
  }
  { int hp=0; for(int w=0;w<W;w++) hp+=pc(HINT[w]); if(argc>4) fprintf(stderr,"HINT pop=%d\n",hp); DBG=(getenv("DBG")!=NULL); }
  int threads=argc>3?atoi(argv[3]):1;
  double t0=omp_get_wtime();
  uint64_t sel0[W]={0};
  if(!propagate(sel0)){ fprintf(stderr,"root infeasible\n"); return 3; }
  int bp,br,ba; uint64_t av[W]; if(!findPivot(sel0,bp,br,ba,av)){ fprintf(stderr,"root solved?!\n"); return 3; }
  vector<pair<int,int>> bits; for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){ uint64_t x=av[w]; while(x){ int b=__builtin_ctzll(x); if((((HINT[w]>>b)&1ULL)?0:1)==pass) bits.push_back({w,b}); x&=x-1; } }
  vector<vector<pair<int,int>>> branches;
  if(br==1){ for(auto &b:bits) branches.push_back({b}); }
  else if(br==2){ for(size_t i=0;i<bits.size();i++) for(size_t k=i+1;k<bits.size();k++) branches.push_back({bits[i],bits[k]}); }
  fprintf(stderr,"root pivot point %d rem %d avail %d branches %zu threads %d\n",bp,br,ba,branches.size(),threads);
  // Parallelize over top-level branches with OpenMP; each thread has local output buffer? Use critical emit simpler.
  int nbranch=branches.size();
  std::thread reporter([&](){ while(gNodes.load()!=~0ULL){ std::this_thread::sleep_for(std::chrono::seconds(3)); fprintf(stderr,"PROGRESS nodes %llu sol %llu\n",(unsigned long long)gNodes.load(),(unsigned long long)nSols); fflush(stderr); } });
  #pragma omp parallel for schedule(dynamic,1) num_threads(threads)
  for(int bi=0;bi<nbranch;bi++){
    uint64_t ns[W]; memcpy(ns,sel0,sizeof(ns)); for(auto &q:branches[bi]) ns[q.first]|=1ULL<<q.second;
    dfs(ns,1);
  }
  fclose(outf);
  gNodes.store(~0ULL); reporter.join();
  double el=omp_get_wtime()-t0;
  fprintf(stderr,"DONE solutions %llu nodes %llu wall %.3f\n",(unsigned long long)nSols,(unsigned long long)nNodes,el);
  return 0;
}
