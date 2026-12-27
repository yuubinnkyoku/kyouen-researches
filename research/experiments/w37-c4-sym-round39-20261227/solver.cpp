// Accelerated anchored-C4 completion enumerator.
// Incremental exact-load propagation + point-subset branching (or binary line branching)
// + optional H-orbit-stabilizer branch weighting (exact).
#include <bits/stdc++.h>
#include <atomic>
#include <chrono>
using namespace std;
static const int NMAX=372, W=6, NP=400;
static int N, nC4, C4[8], candLine[NMAX], pts[NMAX][8];
static int d[NP];
static uint64_t pmask[NP][W];
static uint16_t Hcand[144][NMAX], Hpoint[144][NP];
static uint16_t PRE[144][NMAX];
static int nH=0;
static inline int pc(uint64_t x){return __builtin_popcountll(x);}
static inline int bitget(const uint64_t*m,int j){return (m[j>>6]>>(j&63))&1;}
static inline void bitset(uint64_t*m,int j){m[j>>6]|=1ULL<<(j&63);}
static inline int pc_mask(const uint64_t*m,int words=W){int s=0;for(int w=0;w<words;w++)s+=pc(m[w]);return s;}
struct State { uint64_t sel[W], forb[W]; uint8_t load[NP], avail[NP]; };
static uint64_t gNodes=0, gSols=0, gWeight=0; static int MODE=1, HEUR=0; static bool ORBIT=false;
static uint64_t gPruned=0;
static FILE*outf=NULL; static atomic<uint64_t> aNodes(0),aSols(0),aWeight(0);
static chrono::steady_clock::time_point T0;
static double now_s(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
static bool propagate(State&s, uint64_t ds[W], uint64_t df[W], int*q, int qt){
  while(qt){
    int p=q[--qt];
    int r=d[p]-(int)s.load[p];
    if(r<0) return false;
    int a=(int)s.avail[p];
    if(a<r) return false;
    if(r==0){
      uint64_t tof[W]; for(int w=0;w<W;w++) tof[w]=pmask[p][w]&~s.sel[w]&~s.forb[w];
      for(int w=0;w<W;w++){ uint64_t x=tof[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; s.forb[w]|=1ULL<<b; df[w]|=1ULL<<b;
        for(int k=0;k<8;k++){ int p2=pts[j][k]; s.avail[p2]--; q[qt++]=p2; } } }
    } else if(a==r){
      uint64_t tos[W]; for(int w=0;w<W;w++) tos[w]=pmask[p][w]&~s.sel[w]&~s.forb[w];
      for(int w=0;w<W;w++){ uint64_t x=tos[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; s.sel[w]|=1ULL<<b; ds[w]|=1ULL<<b;
        for(int k=0;k<8;k++){ int p2=pts[j][k]; s.load[p2]++; s.avail[p2]--; q[qt++]=p2; } } }
    }
  }
  return true;
}
static void emit(const State&s, uint64_t weight){
  uint64_t m[7]={0};
  for(int w=0;w<W;w++){ uint64_t x=s.sel[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; int l=candLine[j]; m[l>>6]|=1ULL<<(l&63); } }
  for(int k=0;k<nC4;k++){ int l=C4[k]; m[l>>6]|=1ULL<<(l&63); }
  int pop=0; for(int w=0;w<7;w++) pop+=pc(m[w]); if(pop!=100){fprintf(stderr,"BAD pop %d\n",pop);exit(2);}
  char buf[128]; for(int i=0;i<100;i++){ int bit=4*(99-i); int nib=0; for(int b=0;b<4;b++){ int idx=bit+b; if(idx<400&&((m[idx>>6]>>(idx&63))&1)) nib|=1<<b; } buf[i]=nib<10?'0'+nib:'a'+nib-10; } buf[100]=0;
  uint64_t wi=0; __sync_fetch_and_add(&gWeight,weight); __sync_fetch_and_add(&gSols,1);
  fprintf(outf,"%llu\t%s\t%llu\t%llu\n",(unsigned long long)wi,buf,(unsigned long long)gWeight,(unsigned long long)weight);
  fflush(outf);
}
static inline bool lexOK(const State&s){
  uint64_t as[W]; for(int w=0;w<W;w++) as[w]=s.sel[w]|s.forb[w];
  for(int h=0;h<144;h++){
    const uint16_t*pr=PRE[h];
    bool sat=false;
    for(int j=0;j<N;j++){
      if(!((as[j>>6]>>(j&63))&1)) break;
      int q=pr[j];
      if(!((as[q>>6]>>(q&63))&1)) break;
      bool a=(s.sel[j>>6]>>(j&63))&1;
      bool b=(s.sel[q>>6]>>(q&63))&1;
      if(a!=b){ if(!a && b) return false; sat=true; break; }
    }
    (void)sat;
  }
  return true;
}
static uint64_t orbitWeight(const State&s){
  int stab=0;
  for(int h=0;h<144;h++){
    bool ok=true;
    for(int w=0;w<W&&ok;w++){ uint64_t x=s.sel[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; if(!bitget(s.sel,Hcand[h][j])){ok=false;break;} } }
    if(ok) stab++;
  }
  return 144/stab;
}
static inline int findPivot(const State&s,int &r,int*list,int &a);
static void dfs_lex(State&s,int depth){
  aNodes.fetch_add(1,memory_order_relaxed);
  if(!lexOK(s)){ gPruned++; return; }
  int r,a; int list[16]; int p=findPivot(s,r,list,a);
  if(p<0){ emit(s,orbitWeight(s)); return; }
  State base=s;
  if(r==1){
    for(int i=0;i<a;i++){
      State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0; int j=list[i];
      c.sel[j>>6]|=1ULL<<(j&63); ds[j>>6]|=1ULL<<(j&63);
      for(int k=0;k<8;k++){ int p2=pts[j][k]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)) dfs_lex(c,depth+1);
    }
  } else {
    for(int i=0;i<a;i++) for(int k=i+1;k<a;k++){
      State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0; int j1=list[i],j2=list[k];
      c.sel[j1>>6]|=1ULL<<(j1&63); ds[j1>>6]|=1ULL<<(j1&63); for(int t=0;t<8;t++){ int p2=pts[j1][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      c.sel[j2>>6]|=1ULL<<(j2&63); ds[j2>>6]|=1ULL<<(j2&63); for(int t=0;t<8;t++){ int p2=pts[j2][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)) dfs_lex(c,depth+1);
    }
  }
}
static bool needLex=false;
static void dfs_fixed(State&s,int depth){
  aNodes.fetch_add(1,memory_order_relaxed);
  if(needLex && !lexOK(s)){ gPruned++; return; }
  int j=-1; uint64_t as;
  for(int w=0;w<W;w++){ as=s.sel[w]|s.forb[w]; uint64_t un=~as & (w==W-1?((1ULL<<(N-64*w))-1):~0ULL); if(un){ j=w*64+__builtin_ctzll(un); break; } }
  if(j<0){ emit(s,needLex?orbitWeight(s):1); return; }
  // include j
  {
    State c=s; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
    c.sel[j>>6]|=1ULL<<(j&63); ds[j>>6]|=1ULL<<(j&63);
    for(int k=0;k<8;k++){ int p2=pts[j][k]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
    if(propagate(c,ds,df,q,qt)) dfs_fixed(c,depth+1);
  }
  // exclude j
  {
    State c=s; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
    c.forb[j>>6]|=1ULL<<(j&63); df[j>>6]|=1ULL<<(j&63);
    for(int k=0;k<8;k++){ int p2=pts[j][k]; c.avail[p2]--; q[qt++]=p2; }
    if(propagate(c,ds,df,q,qt)) dfs_fixed(c,depth+1);
  }
}
// returns pivot point, rem r, avail lines list out
static inline int findPivot(const State&s,int &r,int*list,int &a){
  int best=-1,br=0,ba=0; int bestscore=INT_MAX;
  for(int p=0;p<NP;p++){
    int dp=d[p]; if(dp==0) continue; int rp=dp-(int)s.load[p]; if(rp<=0) continue; int ap=(int)s.avail[p];
    int combos = rp==1?ap: ap*(ap-1)/2;
    if(HEUR==1) combos = combos*100 + ap; // tie break avail
    if(combos<bestscore){ bestscore=combos; best=p; br=rp; ba=ap; if(combos==1) break; }
  }
  if(best<0) return -1;
  r=br; a=0;
  for(int w=0;w<W;w++){ uint64_t x=pmask[best][w]&~s.sel[w]&~s.forb[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; list[a++]=w*64+b; } }
  if(a!=ba){fprintf(stderr,"avail mismatch %d %d\n",a,ba);exit(3);}
  return best;
}
// mode 1 raw subset DFS
static void dfs_raw(State&s,int depth){
  aNodes.fetch_add(1,memory_order_relaxed);
  int r,a; int list[16]; int p=findPivot(s,r,list,a);
  if(p<0){ emit(s,1); return; }
  State base=s;
  if(r==1){
    for(int i=0;i<a;i++){
      State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0; int j=list[i];
      c.sel[j>>6]|=1ULL<<(j&63); ds[j>>6]|=1ULL<<(j&63);
      for(int k=0;k<8;k++){ int p2=pts[j][k]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)) dfs_raw(c,depth+1);
    }
  } else {
    for(int i=0;i<a;i++) for(int k=i+1;k<a;k++){
      State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
      int j1=list[i],j2=list[k];
      c.sel[j1>>6]|=1ULL<<(j1&63); ds[j1>>6]|=1ULL<<(j1&63);
      for(int t=0;t<8;t++){ int p2=pts[j1][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      c.sel[j2>>6]|=1ULL<<(j2&63); ds[j2>>6]|=1ULL<<(j2&63);
      for(int t=0;t<8;t++){ int p2=pts[j2][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)) dfs_raw(c,depth+1);
    }
  }
}
// mode 2 binary include/exclude line branching
static void dfs_binary(State&s,int depth){
  aNodes.fetch_add(1,memory_order_relaxed);
  int r,a; int list[16]; int p=findPivot(s,r,list,a);
  if(p<0){ emit(s,1); return; }
  int j;
  if(HEUR==2){
    // choose available line through p with largest sum over its points of tightness (r low)
    long best=-1; j=list[0];
    for(int i=0;i<a;i++){ int jj=list[i]; long sc=0; for(int k=0;k<8;k++){ int q=pts[jj][k]; int rq=d[q]-s.load[q]; if(rq>0) sc += 100/rq + (s.avail[q]-rq==0?1000:0); } if(sc>best){best=sc;j=jj;} }
  } else j=list[0];
  // include
  {
    State c=s; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
    c.sel[j>>6]|=1ULL<<(j&63); ds[j>>6]|=1ULL<<(j&63);
    for(int k=0;k<8;k++){ int p2=pts[j][k]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
    if(propagate(c,ds,df,q,qt)) dfs_binary(c,depth+1);
  }
  // exclude
  {
    State c=s; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
    c.forb[j>>6]|=1ULL<<(j&63); df[j>>6]|=1ULL<<(j&63);
    for(int k=0;k<8;k++){ int p2=pts[j][k]; c.avail[p2]--; q[qt++]=p2; }
    if(propagate(c,ds,df,q,qt)) dfs_binary(c,depth+1);
  }
}
// mode 3 orbit-stabilizer weighted subset DFS (K passed explicitly)
static bool filterK(const State&parent, const State&child, uint64_t ds[W], uint64_t df[W], const int*Kin,int nK,int*Kout){
  int n=0;
  for(int ii=0;ii<nK;ii++){ int h=Kin[ii]; bool ok=true;
    for(int w=0;w<W&&ok;w++){ uint64_t x=ds[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; if(!bitget(child.sel,Hcand[h][j])){ok=false;break;} } }
    for(int w=0;w<W&&ok;w++){ uint64_t x=df[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int j=w*64+b; if(!bitget(child.forb,Hcand[h][j])){ok=false;break;} } }
    if(ok) Kout[n++]=h;
  }
  return n>0;
}
static void dfs_orbit(State&s,const int*K,int nK,int depth,uint64_t weight){
  aNodes.fetch_add(1,memory_order_relaxed);
  int r,a; int list[16]; int p=findPivot(s,r,list,a);
  if(p<0){ emit(s,weight); return; }
  int Kb[144],nKb=0; for(int i=0;i<nK;i++){ if(Hpoint[K[i]][p]==p) Kb[nKb++]=K[i]; }
  if(nKb==0){ Kb[0]=-1; nKb=0; } // no symmetry -> raw branches
  State base=s;
  if(r==1){
    bool vis[16]={0};
    for(int i=0;i<a;i++){ if(vis[i])continue; int osize=0; bool marked[16]={0};
      if(nKb==0){ marked[i]=true; osize=1; }
      else { for(int ii=0;ii<nKb;ii++){ int jj=Hcand[Kb[ii]][list[i]]; for(int t=0;t<a;t++) if(list[t]==jj&&!marked[t]){marked[t]=true;osize++;} } }
      for(int t=0;t<a;t++) if(marked[t]) vis[t]=true;
      int j=list[i]; State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
      c.sel[j>>6]|=1ULL<<(j&63); ds[j>>6]|=1ULL<<(j&63);
      for(int k=0;k<8;k++){ int p2=pts[j][k]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)){ int Kc[144],nKc; if(nKb==0) nKc=0; else nKc=filterK(s,c,ds,df,Kb,nKb,Kc); dfs_orbit(c,Kc,nKc,depth+1,weight*(uint64_t)osize); }
    }
  } else {
    bool vis[16][16]={{{0}}}; 
    for(int i=0;i<a;i++) for(int k=i+1;k<a;k++){ if(vis[i][k])continue; int marked[16][16]={{{0}}}; int osize=0;
      if(nKb==0){ marked[i][k]=true; osize=1; }
      else { for(int ii=0;ii<nKb;ii++){ int x=Hcand[Kb[ii]][list[i]], y=Hcand[Kb[ii]][list[k]]; if(x>y)swap(x,y); for(int u=0;u<a;u++)for(int v=u+1;v<a;v++) if(list[u]==x&&list[v]==y&&!marked[u][v]){marked[u][v]=true;osize++;} } }
      for(int u=0;u<a;u++)for(int v=u+1;v<a;v++) if(marked[u][v]) vis[u][v]=true;
      int j1=list[i],j2=list[k]; State c=base; uint64_t ds[W]={0},df[W]={0}; int q[4096]; int qt=0;
      c.sel[j1>>6]|=1ULL<<(j1&63); ds[j1>>6]|=1ULL<<(j1&63); for(int t=0;t<8;t++){ int p2=pts[j1][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      c.sel[j2>>6]|=1ULL<<(j2&63); ds[j2>>6]|=1ULL<<(j2&63); for(int t=0;t<8;t++){ int p2=pts[j2][t]; c.load[p2]++; c.avail[p2]--; q[qt++]=p2; }
      if(propagate(c,ds,df,q,qt)){ int Kc[144],nKc; if(nKb==0) nKc=0; else nKc=filterK(s,c,ds,df,Kb,nKb,Kc); dfs_orbit(c,Kc,nKc,depth+1,weight*(uint64_t)osize); }
    }
  }
}
int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage: %s enum_input.txt out.tsv mode [heur] [orbit] [maxnodes] [Hcand Hpoint]\n",argv[0]);return 2;}
  FILE*f=fopen(argv[1],"r"); if(!f){perror(argv[1]);return 2;}
  if(fscanf(f,"%d %d",&N,&nC4)!=2||N>NMAX)return 2;
  for(int k=0;k<nC4;k++) if(fscanf(f,"%d",&C4[k])!=1)return 2;
  for(int j=0;j<N;j++) if(fscanf(f,"%d",&candLine[j])!=1)return 2;
  memset(pmask,0,sizeof(pmask));
  for(int j=0;j<N;j++) for(int k=0;k<8;k++){ if(fscanf(f,"%d",&pts[j][k])!=1)return 2; int p=pts[j][k]; pmask[p][j>>6]|=1ULL<<(j&63); }
  for(int p=0;p<NP;p++) if(fscanf(f,"%d",&d[p])!=1)return 2;
  fclose(f);
  MODE=atoi(argv[3]); if(argc>4)HEUR=atoi(argv[4]);
  if(argc>7){ FILE*h=fopen(argv[7],"rb"); FILE*g=fopen(argv[8],"rb"); if(!h||!g){perror("H");return 2;} if(fread(Hcand,2,144*N,h)!=144*N)return 2; if(fread(Hpoint,2,144*NP,g)!=144*NP)return 2; fclose(h);fclose(g); nH=144; ORBIT=true;
    for(int hi=0;hi<144;hi++) for(int j=0;j<N;j++) PRE[hi][Hcand[hi][j]]=j; }
  outf=fopen(argv[2],"w"); if(!outf){perror("out");return 2;}
  State root; memset(&root,0,sizeof(root)); for(int p=0;p<NP;p++) root.avail[p]=pc_mask(pmask[p]);
  T0=chrono::steady_clock::now();
  uint64_t maxnodes = argc>6?strtoull(argv[6],0,10):0;
  // maxnodes handled by external timeout mostly; use thread for progress
  atomic<bool> stop(false);
  thread rep([&](){ while(!stop.load()){ this_thread::sleep_for(chrono::seconds(5)); fprintf(stderr,"PROGRESS t=%.1f nodes=%llu sols=%llu weight=%llu pruned=%llu\n",now_s(),(unsigned long long)aNodes.load(),(unsigned long long)aSols.load(),(unsigned long long)aWeight.load(),(unsigned long long)gPruned); fflush(stderr); } });
  int K[144]; for(int i=0;i<144;i++)K[i]=i;
  if(MODE==1) dfs_raw(root,0);
  else if(MODE==2) dfs_binary(root,0);
  else if(MODE==3) dfs_orbit(root,K,144,0,1);
  else if(MODE==4) dfs_lex(root,0);
  else if(MODE==5){ needLex=false; dfs_fixed(root,0); }
  else if(MODE==6){ needLex=true; dfs_fixed(root,0); }
  stop.store(true); rep.join();
  fclose(outf);
  fprintf(stderr,"DONE t=%.2f nodes=%llu sols=%llu weight=%llu\n",now_s(),(unsigned long long)aNodes.load(),(unsigned long long)aSols.load(),(unsigned long long)aWeight.load());
  return 0;
}
