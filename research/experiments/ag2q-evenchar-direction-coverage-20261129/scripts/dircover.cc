/* dircover.cc - direction coverage of complete caps in AG(2,2^e)
 * point id: id = y*q + x.  direction id: 0 = vertical, 1+slope = 1 + dy/dx; q+1 classes.
 * modes:
 *   enum e                 : exhaustive enumeration of ALL caps (q<=8), per-k totals,
 *                           complete-cap D spectra (exact), calibration vs K1408/K1300.
 *   greedy e R seed        : R randomized greedy terminals; per-k D spectra; min terminal all-dirs k.
 *   greedyw e R seed kmax  : first all-directions terminal of size<=kmax (witness, verified).
 *   greedy2 e R seed kmax  : direction-preferring greedy (maximize newly covered directions,
 *                           then random); spectra + witness<=kmax.
 *   parabola e             : P={(t,t^2)}: verify arc+complete+D=q-1+missing={0,inf}, print witness.
 *   verify e k pts...      : from-scratch verification of a witness point list.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

static int q_, e_, N_, poly_;
static uint8_t mul_[256*256];
static uint8_t inv_[256];

static void build_field(int e){
  e_=e; q_=1<<e; N_=q_*q_;
  switch(e){
    case 2: poly_=0x7;  break; /* x^2+x+1 */
    case 3: poly_=0xB;  break; /* x^3+x+1 */
    case 4: poly_=0x13; break; /* x^4+x+1 */
    case 5: poly_=0x25; break; /* x^5+x^2+1 */
    case 6: poly_=0x43; break; /* x^6+x^4+x^3+x+1 */
    case 7: poly_=0x89; break; /* x^7+x^3+1 */
    default: fprintf(stderr,"bad e\n"); exit(1);
  }
  for(int a=0;a<q_;a++)for(int b=0;b<q_;b++){
    uint16_t r=0,aa=a,bb=b;
    while(bb){ if(bb&1) r^=aa; bb>>=1; aa<<=1; if((aa>>e)&1) aa^=poly_; }
    mul_[a*q_+b]=(uint8_t)r;
  }
  memset(inv_,0,sizeof inv_);
  for(int a=1;a<q_;a++)for(int b=1;b<q_;b++) if(mul_[a*q_+b]==1){ inv_[a]=b; break; }
  for(int a=1;a<q_;a++) if(inv_[a]==0){ fprintf(stderr,"field build fail a=%d\n",a); exit(1); }
}

static int verifyWitness(int n,int *pts,int requireAllDirs,int verbose);
static uint32_t *att_; static long long zeroCnt_;
static uint16_t *dirCnt_; static int numDirs_;
static int S_[160], k_; static uint8_t inS_[256*256];

static inline int dirOf(int p,int s){
  int px=p%q_, py=p/q_, sx=s%q_, sy=s/q_;
  int dx=px^sx, dy=py^sy;
  if(dx==0) return 0;
  return 1+mul_[dy*q_+inv_[dx]];
}
static inline int hit(int p,int s,int t){
  int px=p%q_, py=p/q_, sx=s%q_, sy=s/q_;
  int dx=px^sx, dy=py^sy;
  int x=px^mul_[t*q_+dx], y=py^mul_[t*q_+dy];
  return y*q_+x;
}
static void addPoint(int p){
  for(int i=0;i<k_;i++){
    int s=S_[i]; int d=dirOf(p,s);
    if(dirCnt_[d]++==0) numDirs_++;
    for(int t=0;t<q_;t++){ int pt=hit(p,s,t); if(att_[pt]++==0) zeroCnt_--; }
  }
  S_[k_++]=p; inS_[p]=1;
}
static void removeAt(int i){
  int p=S_[i]; S_[i]=S_[k_-1]; k_--; inS_[p]=0;
  for(int j=0;j<k_;j++){
    int s=S_[j]; int d=dirOf(p,s);
    if(dirCnt_[d]--==1) numDirs_--;
    for(int t=0;t<q_;t++){ int pt=hit(p,s,t); if(att_[pt]--==1) zeroCnt_++; }
  }
}
static void resetState(void){
  memset(att_,0,sizeof(uint32_t)*N_);
  memset(dirCnt_,0,sizeof(uint16_t)*(q_+1));
  memset(inS_,0,N_);
  zeroCnt_=N_; numDirs_=0; k_=0;
}

/* ---------------- enum ---------------- */
static long long totCap_[200], compCap_[200], allDir_[200];
static long long dmin_[200], dmax_[200];
static long long dhist_[200][300];
static long long nodes_=0;
static void rec(int p){
  for(int c=p;c<N_;c++){
    if(att_[c]!=0) continue;
    nodes_++;
    addPoint(c);
    int K=k_;
    totCap_[K]++;
    if(zeroCnt_==0){
      int D=numDirs_;
      compCap_[K]++;
      if(dmin_[K]<0||D<dmin_[K]) dmin_[K]=D;
      if(D>dmax_[K]) dmax_[K]=D;
      dhist_[K][D]++;
      if(D==q_+1) allDir_[K]++;
    }
    rec(c+1);
    removeAt(k_-1);
  }
}
static void doEnum(void){
  resetState();
  for(int i=0;i<200;i++){ dmin_[i]=-1; dmax_[i]=-1; }
  rec(0);
  long long tot=0, comp=0, alld=0; int kall=-1;
  for(int i=0;i<200;i++){ tot+=totCap_[i]; comp+=compCap_[i]; alld+=allDir_[i];
    if(allDir_[i]>0 && kall<0) kall=i; }
  printf("{\"mode\":\"enum\",\"q\":%d,\"e\":%d,\"field_poly\":\"0x%x\",\"nodes\":%lld,\n",q_,e_,poly_,nodes_);
  printf(" \"total_caps\":%lld,\"complete_caps\":%lld,\"all_direction_complete_caps\":%lld,\"min_k_all_dirs\":%d,\n",tot,comp,alld,kall);
  printf(" \"per_k\":[");
  int first=1;
  for(int i=0;i<200;i++) if(totCap_[i]>0){
    if(!first) printf(","); first=0;
    printf("{\"k\":%d,\"caps\":%lld,\"complete\":%lld,\"all_dirs\":%lld,\"D_min\":%lld,\"D_max\":%lld",
      i,totCap_[i],compCap_[i],allDir_[i],dmin_[i],dmax_[i]);
    if(compCap_[i]>0){ printf(",\"D_hist\":["); for(int d=0;d<=q_+1;d++) printf("%s%lld",d?",":"",dhist_[i][d]); printf("]"); }
    printf("}");
  }
  printf("]}\n");
}

static uint64_t rngState_;
static inline uint64_t rnd64(void){
  uint64_t x=rngState_; x^=x<<13; x^=x>>7; x^=x<<17; rngState_=x; return x;
}

/* ---------------- greedy (plain) ---------------- */
static int list_[256*256];
static void greedyOne(void){
  resetState();
  for(;;){
    int A=0;
    for(int c=0;c<N_;c++) if(att_[c]==0 && !inS_[c]) list_[A++]=c;
    if(A==0) break;
    addPoint(list_[rnd64()%A]);
  }
}
/* direction-preferring greedy: among addable, pick one that covers most uncovered directions */
static void greedy2One(void){
  resetState();
  static int dnew[256*256];
  for(;;){
    int A=0;
    for(int c=0;c<N_;c++) if(att_[c]==0 && !inS_[c]) list_[A++]=c;
    if(A==0) break;
    if(numDirs_==q_+1){ addPoint(list_[rnd64()%A]); continue; }
    int best=-1, bestv=-1;
    /* sample up to 64 addable candidates, compute new-direction gain exactly */
    int nsamp = A<64?A:64;
    int bestlist[64]; int nb=0;
    for(int t=0;t<nsamp;t++){
      int c=list_[rnd64()%A];
      int gain=0;
      for(int i=0;i<k_;i++){ int d=dirOf(c,S_[i]); if(dirCnt_[d]==0) gain++; }
      if(gain>bestv){ bestv=gain; nb=0; bestlist[nb++]=c; }
      else if(gain==bestv){ bestlist[nb++]=c; }
      (void)best;
    }
    addPoint(bestlist[rnd64()%nb]);
  }
}
static void spectraHeader(const char*mode,int R,uint64_t seed,int kall){
  printf("{\"mode\":\"%s\",\"q\":%d,\"e\":%d,\"field_poly\":\"0x%x\",\"restarts\":%d,\"seed\":%llu,\"min_terminal_k_all_dirs\":%d,\n",
    mode,q_,e_,poly_,R,(unsigned long long)seed,kall);
}
static void doGreedy(int dirPref,int R,uint64_t seed,int kmax,int emitWitness){
  rngState_=seed;
  long long termK[200]; memset(termK,0,sizeof termK);
  long long termAll[200]; memset(termAll,0,sizeof termAll);
  long long sumD[200]; memset(sumD,0,sizeof sumD);
  long long mnD[200],mxD[200]; for(int i=0;i<200;i++){mnD[i]=-1;mxD[i]=-1;}
  long long dhist[200][300]; memset(dhist,0,sizeof dhist);
  int kall=-1; int wpts[160]; int wn=0; int wrestarts=-1;
  for(int r=0;r<R;r++){
    if(dirPref) greedy2One(); else greedyOne();
    int K=k_, D=numDirs_;
    termK[K]++; sumD[K]+=D;
    if(mnD[K]<0||D<mnD[K]) mnD[K]=D;
    if(D>mxD[K]) mxD[K]=D;
    if(D==q_+1){ termAll[K]++; }
    dhist[K][D]++;
    if(zeroCnt_==0 && D==q_+1 && K<=kmax && wn==0){
      memcpy(wpts,S_,sizeof(int)*K); wn=K; wrestarts=r+1;
    }
  }
  for(int i=0;i<200;i++) if(termAll[i]>0){ kall=i; break; }
  spectraHeader(dirPref?"greedy2":"greedy",R,seed,kall);
  printf(" \"per_k\":[");
  int first=1;
  for(int i=0;i<200;i++) if(termK[i]>0){
    if(!first) printf(","); first=0;
    printf("{\"k\":%d,\"terminals\":%lld,\"all_dirs\":%lld,\"D_min\":%lld,\"D_max\":%lld,\"D_mean\":%.4f",
      i,termK[i],termAll[i],mnD[i],mxD[i],(double)sumD[i]/termK[i]);
    printf(",\"D_hist\":["); for(int d=0;d<=q_+1;d++) printf("%s%lld",d?",":"",dhist[i][d]); printf("]");
    printf("}");
  }
  printf("]");
  if(wn>0){
    if(verifyWitness(wn,wpts,1,0)!=0){ fprintf(stderr,"INTERNAL VERIFY FAIL\n"); exit(2); }
    printf(",\"witness\":{\"k\":%d,\"restarts_used\":%d,\"points\":[",wn,wrestarts);
    for(int j=0;j<wn;j++) printf("%s%d",j?",":"",wpts[j]);
    printf("],\"points_xy\":[");
    for(int j=0;j<wn;j++) printf("%s[%d,%d]",j?",":"",wpts[j]%q_,wpts[j]/q_);
    printf("]}");
  } else printf(",\"witness\":null");
  printf("}\n");
}

/* ---------------- parabola ---------------- */
static void doParabola(void){
  resetState();
  int pts[160]; int n=0;
  for(int t=0;t<q_;t++){ int x=t, y=mul_[t*q_+t]; pts[n++]=y*q_+x; }
  int arc=1, complete=0, D=0, miss0=0, missInf=0;
  /* arc check: cross products */
  for(int i=0;i<n&&arc;i++)for(int j=i+1;j<n&&arc;j++){
    int a=pts[i],b=pts[j];
    int ax=a%q_,ay=a/q_,bx=b%q_,by=b/q_;
    int dx1=ax^bx,dy1=ay^by;
    for(int l=j+1;l<n;l++){
      int c=pts[l]; int cx=c%q_,cy=c/q_;
      int dx2=ax^cx,dy2=ay^cy;
      if(mul_[dy1*q_+dx2]==mul_[dy2*q_+dx1]){ arc=0; break; }
    }
  }
  complete = (verifyWitness(n,pts,0,0)==0); /* arc+complete, dirs not required */
  memset(dirCnt_,0,sizeof(uint16_t)*(q_+1));
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) dirCnt_[dirOf(pts[i],pts[j])]=1;
  for(int d=0;d<=q_;d++) D+=dirCnt_[d];
  miss0 = dirCnt_[1+0]==0;      /* slope 0 */
  missInf = dirCnt_[0]==0;      /* vertical */
  printf("{\"mode\":\"parabola\",\"q\":%d,\"e\":%d,\"field_poly\":\"0x%x\",\"k\":%d,\"arc\":%s,\"complete\":%s,\"D\":%d,\"missing_slope0\":%s,\"missing_vertical\":%s,\"exactly_two_missing\":%s,\n",
    q_,e_,poly_,n,arc?"true":"false",complete?"true":"false",D,miss0?"true":"false",missInf?"true":"false",(D==q_-1)?"true":"false");
  printf(" \"points\":[");
  for(int j=0;j<n;j++) printf("%s%d",j?",":"",pts[j]);
  printf("],\"points_xy\":[");
  for(int j=0;j<n;j++) printf("%s[%d,%d]",j?",":"",pts[j]%q_,pts[j]/q_);
  printf("]}\n");
}

/* ---------------- verify ---------------- */
static int verifyWitness(int n,int *pts,int requireAllDirs,int verbose){
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(pts[i]==pts[j]) return 1;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
    int a=pts[i],b=pts[j];
    int ax=a%q_,ay=a/q_,bx=b%q_,by=b/q_;
    int dx1=ax^bx,dy1=ay^by;
    for(int l=j+1;l<n;l++){
      int c=pts[l]; int cx=c%q_,cy=c/q_;
      int dx2=ax^cx,dy2=ay^cy;
      uint8_t lhs=mul_[dy1*q_+dx2], rhs=mul_[dy2*q_+dx1];
      if(lhs==rhs) return 2;
    }
  }
  static uint8_t cov[256*256];
  memset(cov,0,N_);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)
    for(int t=0;t<q_;t++) cov[hit(pts[i],pts[j],t)]=1;
  for(int c=0;c<N_;c++){
    int isin=0; for(int i=0;i<n;i++) if(pts[i]==c){isin=1;break;}
    if(!isin && !cov[c]) return 3;
  }
  if(requireAllDirs){
    memset(dirCnt_,0,sizeof(uint16_t)*(q_+1));
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) dirCnt_[dirOf(pts[i],pts[j])]=1;
    int D=0; for(int d=0;d<=q_;d++) D+=dirCnt_[d];
    if(D!=q_+1) return 4;
  }
  if(verbose) printf("VERIFY-OK k=%d\n",n);
  return 0;
}

int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: dircover enum e | greedy e R seed kmax | greedy2 e R seed kmax | parabola e | verify e k pts...\n"); return 1; }
  const char*mode=argv[1];
  int e=atoi(argv[2]); build_field(e);
  att_=(uint32_t*)malloc(sizeof(uint32_t)*N_); dirCnt_=(uint16_t*)malloc(sizeof(uint16_t)*(q_+1));
  if(!strcmp(mode,"enum")) doEnum();
  else if(!strcmp(mode,"greedy")) doGreedy(0,atoi(argv[3]),strtoull(argv[4],0,10),atoi(argv[5]),1);
  else if(!strcmp(mode,"greedy2")) doGreedy(1,atoi(argv[3]),strtoull(argv[4],0,10),atoi(argv[5]),1);
  else if(!strcmp(mode,"parabola")) doParabola();
  else if(!strcmp(mode,"verify")){
    int n=atoi(argv[3]); int pts[160];
    for(int i=0;i<n;i++) pts[i]=atoi(argv[4+i]);
    int rc=verifyWitness(n,pts,1,1);
    printf("%s rc=%d\n", rc==0?"VERIFY-OK":"VERIFY-FAIL",rc);
    return rc==0?0:3;
  }
  else { fprintf(stderr,"unknown mode\n"); return 1; }
  return 0;
}
