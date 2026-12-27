// Round38 task-182: independent exact anchored induced-C5 residual completion enumerator.
// State = selected residual candidate lines (bitset over N<=365 candidates). No dead bits:
// a solution must satisfy for every point p: sum_{candidate j through p} sel_j == d[p].
// Sound propagation in rounds: (i) saturated points r_p=0 forbid every candidate through p;
// (ii) if available count at an unsatisfied point equals r_p, those candidates are forced.
// Only one forcing action per round, then full recomputation (avoids stale-demand bug).
// Branching: pick unsatisfied point with fewest r_p-subsets of available candidates; enumerate
// all r_p-subsets. This is complete: any completion selects some such subset at that point.
// Parallelism: recursively split top-level search into independent tasks, then OpenMP dynamic.
#include <bits/stdc++.h>
#include <omp.h>
#include <atomic>
using namespace std;
static const int NP=400, MAXN=384, W=6;
static int N, nAnchor;
static int candLine[MAXN], pts[MAXN][8];
static int d[NP];
static uint64_t pmask[NP][W];
static uint64_t FULLW[W];
static uint64_t HINT[W];
static uint64_t gAnchorMask[7]={0};
static int activePts[NP], nActive;
static bool verboseFlag=true;

static inline int pc(uint64_t x){return __builtin_popcountll(x);}
static inline int popc(const uint64_t a[W]){int s=0; for(int w=0;w<W;w++) s+=pc(a[w]); return s;}

// Computes closure under propagation. Returns false iff contradiction. sel updated in place.
static inline bool propagate(uint64_t sel[W]){
  int rem[NP]; uint64_t ban[W];
  while(true){
    for(int w=0;w<W;w++) ban[w]=0;
    for(int ii=0;ii<nActive;ii++){
      int p=activePts[ii];
      int in=0; for(int w=0;w<W;w++) in+=pc(sel[w]&pmask[p][w]);
      int rp=d[p]-in;
      if(rp<0) return false;
      rem[p]=rp;
      if(rp==0){ for(int w=0;w<W;w++) ban[w]|=pmask[p][w]; }
    }
    bool forced=false;
    for(int ii=0;ii<nActive;ii++){
      int p=activePts[ii]; int rp=rem[p];
      if(rp==0) continue;
      int cnt=0; uint64_t av[W];
      for(int w=0;w<W;w++){ av[w]=pmask[p][w]&~sel[w]&~ban[w]; cnt+=pc(av[w]); }
      if(cnt<rp) return false;
      if(cnt==rp){
        for(int w=0;w<W;w++) sel[w]|=av[w];
        forced=true; break; // restart round with fresh rem/ban
      }
    }
    if(!forced) return true;
  }
}

static inline bool findPivot(const uint64_t sel[W], int &bp, int &br, int &ba, uint64_t aval[W],
                             int remOut[NP], uint64_t banOut[W]){
  uint64_t ban[W]={0}; int rem[NP];
  for(int ii=0;ii<nActive;ii++){
    int p=activePts[ii];
    int in=0; for(int w=0;w<W;w++) in+=pc(sel[w]&pmask[p][w]);
    int rp=d[p]-in;
    if(rp<0) return false; // caller checks propagate first
    rem[p]=rp;
    if(rp==0){ for(int w=0;w<W;w++) ban[w]|=pmask[p][w]; }
  }
  long long best=LLONG_MAX; bp=-1; br=0; ba=0;
  for(int ii=0;ii<nActive;ii++){
    int p=activePts[ii]; int rp=rem[p];
    if(rp==0) continue;
    int cnt=0; uint64_t av[W];
    for(int w=0;w<W;w++){ av[w]=pmask[p][w]&~sel[w]&~ban[w]; cnt+=pc(av[w]); }
    if(cnt<rp) return false;
    long long combos;
    if(rp==1) combos=cnt;
    else if(rp==2) combos=(long long)cnt*(cnt-1)/2;
    else combos=LLONG_MAX/4;
    if(combos<best){ best=combos; bp=p; br=rp; ba=cnt; memcpy(aval,av,W*sizeof(uint64_t)); }
  }
  if(remOut){ memcpy(remOut,rem,sizeof(rem)); memcpy(banOut,ban,W*sizeof(uint64_t)); }
  return bp>=0;
}

static FILE *outf=NULL;
static atomic<unsigned long long> gNodes{0}, gSols{0};
static atomic<bool> stopRequested{false};
static double gT0=0, gSecondsLimit=0;

static void emit(const uint64_t sel[W], int depth, const uint64_t taskSel[W]){
  uint64_t m[7]={0};
  for(int w=0;w<7;w++) m[w]=gAnchorMask[w];
  for(int j=0;j<N;j++) if((sel[j>>6]>>(j&63))&1) { int l=candLine[j]; m[l>>6]|=1ULL<<(l&63); }
  int pop=0; for(int w=0;w<7;w++) pop+=pc(m[w]);
  if(pop!=100){ fprintf(stderr,"BAD SOLUTION pop=%d\n",pop); exit(2); }
  char buf[128];
  for(int i=0;i<100;i++){
    int bit=4*(99-i); int nib=0;
    for(int b=0;b<4;b++){ int idx=bit+b; if(idx<400 && ((m[idx>>6]>>(idx&63))&1)) nib|=1<<b; }
    buf[i]=nib<10?('0'+nib):('a'+nib-10);
  }
  buf[100]=0;
  unsigned long long id=gSols.fetch_add(1,memory_order_relaxed);
  #pragma omp critical
  {
    fprintf(outf,"%llu\t%s\t%d\n",id,buf,depth);
    fflush(outf);
  }
}

static inline void dfs(uint64_t sel[W], int depth, const uint64_t taskSel[W]){
  if(stopRequested.load(memory_order_relaxed)) return;
  unsigned long long nn=gNodes.fetch_add(1,memory_order_relaxed);
  if((nn&1023ULL)==0){
    double el=omp_get_wtime()-gT0;
    if(gSecondsLimit>0 && el>gSecondsLimit) stopRequested.store(true,memory_order_relaxed);
    if((nn&((1ULL<<20)-1))==0) fprintf(stderr,"PROGRESS nodes=%llu sols=%llu elapsed=%.3f depth=%d\n",nn,(unsigned long long)gSols.load(),el,depth);
  }
  if(stopRequested.load(memory_order_relaxed)) return;
  if(!propagate(sel)) return;
  int bp,br,ba; uint64_t av[W];
  if(!findPivot(sel,bp,br,ba,av,NULL,NULL)){ emit(sel,depth,taskSel); return; }
  int widx[32], bpos[32], nb=0;
  // Y0 hint bits first (branch ordering only; no pruning)
  for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){
    uint64_t x=av[w];
    while(x){ int b=__builtin_ctzll(x); int isHint=(int)((HINT[w]>>b)&1ULL); if((pass==0)==(isHint==1)){ widx[nb]=w; bpos[nb]=b; nb++; } x&=x-1; }
  }
  if(nb<2 || nb>31){ fprintf(stderr,"unexpected nb=%d br=%d ba=%d\n",nb,br,ba); exit(2); }
  if(br==1){
    for(int i=0;i<nb;i++){ uint64_t ns[W]; memcpy(ns,sel,sizeof(uint64_t)*W); ns[widx[i]]|=1ULL<<bpos[i]; dfs(ns,depth+1,taskSel); if(stopRequested.load(memory_order_relaxed)) return; }
  } else if(br==2){
    for(int i=0;i<nb;i++) for(int k=i+1;k<nb;k++){
      uint64_t ns[W]; memcpy(ns,sel,sizeof(uint64_t)*W); ns[widx[i]]|=1ULL<<bpos[i]; ns[widx[k]]|=1ULL<<bpos[k];
      dfs(ns,depth+1,taskSel); if(stopRequested.load(memory_order_relaxed)) return;
    }
  } else { fprintf(stderr,"demand rp=%d not supported\n",br); exit(2); }
}

struct Task { uint64_t sel[W]; int depth; };

// Split a state into tasks. If leaf emit directly. Returns true if state fully handled as leaf.
static bool splitState(uint64_t sel[W], int depth, int target, int maxDepth, vector<Task>& tasks){
  gNodes.fetch_add(1,memory_order_relaxed);
  if(!propagate(sel)) return true;
  int bp,br,ba; uint64_t av[W];
  if(!findPivot(sel,bp,br,ba,av,NULL,NULL)){ emit(sel,depth,sel); return true; }
  if((int)tasks.size()>=target || depth>=maxDepth){
    Task t; memcpy(t.sel,sel,sizeof(uint64_t)*W); t.depth=depth; tasks.push_back(t); return false;
  }
  int widx[32], bpos[32], nb=0;
  for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){
    uint64_t x=av[w];
    while(x){ int b=__builtin_ctzll(x); int isHint=(int)((HINT[w]>>b)&1ULL); if((pass==0)==(isHint==1)){ widx[nb]=w; bpos[nb]=b; nb++; } x&=x-1; }
  }
  bool allLeaves=true;
  if(br==1){
    for(int i=0;i<nb;i++){ uint64_t ns[W]; memcpy(ns,sel,sizeof(uint64_t)*W); ns[widx[i]]|=1ULL<<bpos[i]; if(!splitState(ns,depth+1,target,maxDepth,tasks)) allLeaves=false; }
  } else if(br==2){
    for(int i=0;i<nb;i++) for(int k=i+1;k<nb;k++){
      uint64_t ns[W]; memcpy(ns,sel,sizeof(uint64_t)*W); ns[widx[i]]|=1ULL<<bpos[i]; ns[widx[k]]|=1ULL<<bpos[k];
      if(!splitState(ns,depth+1,target,maxDepth,tasks)) allLeaves=false;
    }
  } else { fprintf(stderr,"unsupported rp\n"); exit(2); }
  return allLeaves;
}

int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: %s residual_input.txt out.tsv threads [target_tasks] [max_split_depth] [time_limit_sec] [hint_indices.txt]\n",argv[0]); return 2; }
  FILE *f=fopen(argv[1],"r"); if(!f){perror(argv[1]);return 2;}
  if(fscanf(f,"%d %d",&N,&nAnchor)!=2 || nAnchor!=5 || N<=0 || N>MAXN){ fprintf(stderr,"bad header\n"); return 2; }
  for(int k=0;k<nAnchor;k++){ int l; if(fscanf(f,"%d",&l)!=1) return 2; gAnchorMask[l>>6]|=1ULL<<(l&63); }
  for(int j=0;j<N;j++) if(fscanf(f,"%d",&candLine[j])!=1) return 2;
  memset(pmask,0,sizeof(pmask));
  for(int j=0;j<N;j++) for(int k=0;k<8;k++){
    int p; if(fscanf(f,"%d",&p)!=1) return 2; pts[j][k]=p; pmask[p][j>>6]|=1ULL<<(j&63);
  }
  for(int p=0;p<NP;p++) if(fscanf(f,"%d",&d[p])!=1) return 2;
  fclose(f);
  int threads=argc>3?atoi(argv[3]):1;
  int targetTasks=argc>4?atoi(argv[4]):512;
  int maxDepth=argc>5?atoi(argv[5]):30;
  gSecondsLimit=argc>6?atof(argv[6]):0;
  if(argc>7){
    FILE *hf=fopen(argv[7],"r"); if(hf){ int j; while(fscanf(hf,"%d",&j)==1){ if(j>=0&&j<N) HINT[j>>6]|=1ULL<<(j&63); } fclose(hf); }
  }
  for(int w=0;w<W;w++){ int bits=min(64,N-64*w); FULLW[w]=(bits==64)?~0ULL:((1ULL<<bits)-1); }
  nActive=0; for(int p=0;p<NP;p++) if(d[p]>0) activePts[nActive++]=p;
  outf=fopen(argv[2],"w"); if(!outf){perror(argv[2]);return 2;}
  gT0=omp_get_wtime();
  fprintf(stderr,"N=%d activePts=%d threads=%d targetTasks=%d maxDepth=%d hintpop=%d\n",N,nActive,threads,targetTasks,maxDepth,popc(HINT));
  uint64_t sel0[W]={0};
  vector<Task> tasks;
  bool allDone=false;
  if(targetTasks<=1){
    Task t; memcpy(t.sel,sel0,sizeof(uint64_t)*W); t.depth=0; tasks.push_back(t);
  } else {
    uint64_t rootSel[W]; memcpy(rootSel,sel0,sizeof(uint64_t)*W);
    bool ok=propagate(rootSel);
    int bp,br,ba; uint64_t av[W];
    if(!ok){ fprintf(stderr,"root propagation infeasible\n"); allDone=true; }
    else if(!findPivot(rootSel,bp,br,ba,av,NULL,NULL)){ emit(rootSel,0,rootSel); allDone=true; }
    else {
      int widx[32],bpos[32],nb=0;
      for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){
        uint64_t x=av[w];
        while(x){ int b=__builtin_ctzll(x); int isHint=(int)((HINT[w]>>b)&1ULL); if((pass==0)==(isHint==1)){ widx[nb]=w; bpos[nb]=b; nb++; } x&=x-1; }
      }
      if(br==1){
        for(int i=0;i<nb;i++){ Task t; memcpy(t.sel,rootSel,sizeof(uint64_t)*W); t.sel[widx[i]]|=1ULL<<bpos[i]; t.depth=1; tasks.push_back(t); }
      } else if(br==2){
        for(int i=0;i<nb;i++) for(int k=i+1;k<nb;k++){ Task t; memcpy(t.sel,rootSel,sizeof(uint64_t)*W); t.sel[widx[i]]|=1ULL<<bpos[i]; t.sel[widx[k]]|=1ULL<<bpos[k]; t.depth=1; tasks.push_back(t); }
      } else { fprintf(stderr,"root unsupported rp\n"); return 2; }
      // optionally expand each root task one more level (bounded count) for balance
      if(targetTasks>=(int)tasks.size()*2 && maxDepth>=2){
        vector<Task> t2;
        for(auto &tt: tasks){
          uint64_t s[W]; memcpy(s,tt.sel,sizeof(uint64_t)*W);
          if(!propagate(s)) continue;
          int p2,r2,a2; uint64_t av2[W];
          if(!findPivot(s,p2,r2,a2,av2,NULL,NULL)){
            if((int)t2.size()<targetTasks){ Task z; memcpy(z.sel,s,sizeof(uint64_t)*W); z.depth=tt.depth; t2.push_back(z); }
            continue;
          }
          int wi[32],bi[32],n2=0;
          for(int pass=0;pass<2;pass++) for(int w=0;w<W;w++){
            uint64_t x=av2[w];
            while(x){ int b=__builtin_ctzll(x); int isHint=(int)((HINT[w]>>b)&1ULL); if((pass==0)==(isHint==1)){ wi[n2]=w; bi[n2]=b; n2++; } x&=x-1; }
          }
          if((int)t2.size()+((r2==1)?n2:(r2==2?n2*(n2-1)/2:100000)) > targetTasks*3){ t2.push_back(tt); continue; }
          if(r2==1){ for(int i=0;i<n2;i++){ Task z; memcpy(z.sel,s,sizeof(uint64_t)*W); z.sel[wi[i]]|=1ULL<<bi[i]; z.depth=tt.depth+1; t2.push_back(z); } }
          else if(r2==2){ for(int i=0;i<n2;i++) for(int k=i+1;k<n2;k++){ Task z; memcpy(z.sel,s,sizeof(uint64_t)*W); z.sel[wi[i]]|=1ULL<<bi[i]; z.sel[wi[k]]|=1ULL<<bi[k]; z.depth=tt.depth+1; t2.push_back(z); } }
        }
        tasks.swap(t2);
      }
      fprintf(stderr,"root pivot point=%d rem=%d avail=%d\n",bp,br,ba);
    }
  }
  fprintf(stderr,"tasks=%zu elapsed=%.3f nodes=%llu sols=%llu\n",tasks.size(),omp_get_wtime()-gT0,(unsigned long long)gNodes.load(),(unsigned long long)gSols.load());
  if(!allDone){
    atomic<size_t> nextTask{0};
    #pragma omp parallel num_threads(threads)
    {
      while(true){
        size_t ti=nextTask.fetch_add(1);
        if(ti>=tasks.size()) break;
        if(stopRequested.load(memory_order_relaxed)) break;
        dfs(tasks[ti].sel,tasks[ti].depth,tasks[ti].sel);
      }
    }
  }
  fclose(outf);
  double el=omp_get_wtime()-gT0;
  bool complete=!stopRequested.load();
  fprintf(stderr,"DONE complete=%d solutions=%llu nodes=%llu wall=%.3f\n",(int)complete,(unsigned long long)gSols.load(),(unsigned long long)gNodes.load(),el);
  // Write completion summary sidecar for scripts
  string sp=string(argv[2])+".summary.txt";
  FILE *sf=fopen(sp.c_str(),"w"); if(sf){ fprintf(sf,"complete=%d solutions=%llu nodes=%llu wall=%.3f N=%d\n",(int)complete,(unsigned long long)gSols.load(),(unsigned long long)gNodes.load(),el,N); fclose(sf); }
  return complete?0:124;
}
