/* GF(p^e) extension of the AG(2,q) complete-cap toolkit (K1410/K1412 tools
   generalized off prime fields). Field GF(p)[t]/(mod(t)), elements encoded as
   base-p digit strings of polynomial coefficients (poly basis 1,t,...,t^(e-1)).
   Point index i = y*Q + x with x,y GF elements (same convention as the
   published verify_witness.py). Deterministic given seed.
   usage:
     gfcap p e mod greedy  restarts seed [samples]
     gfcap p e mod sa      k restarts iters seed [maxwit]
     gfcap p e mod census  k id0 ... id{k-1}
     gfcap p e mod selftest
   mod = comma separated modulus coefficients, low degree first
   (q=16: "1,1,0,0,1" t^4+t+1; q=25: "2,0,1" t^2+2; q=27: "1,2,0,1" t^3+2t+1;
    q=32: "1,0,1,0,0,1" t^5+t^2+1).
   Field addition/subtraction are digit-wise mod P (NOT integer mod Q).
   Lines: vertical x=c (Q) and y=mm*x+bb (Q*Q); total Q*Q+Q.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

static int P,E,Q,N;
static int MOD[8];
static uint16_t *MUL,*ADD_,*SUB;
static int INV[1024];

static int gf_mul(int a,int b){ return MUL[(size_t)a*Q+b]; }
static int gf_sub(int a,int b){ return SUB[(size_t)a*Q+b]; }
static int gf_add(int a,int b){ return ADD_[(size_t)a*Q+b]; }

static void die(const char*m){ fprintf(stderr,"FATAL: %s\n",m); exit(2); }

static void field_init(int p,int e,const char*spec){
  P=p;E=e;Q=1;for(int i=0;i<e;i++)Q*=P; N=Q*Q;
  if(Q>1024) die("q too large");
  memset(MOD,0,sizeof MOD);
  char tmp[512]; strncpy(tmp,spec,511); tmp[511]=0;
  int m=0; char*tok=strtok(tmp,",");
  while(tok&&m<8){ MOD[m++]=atoi(tok); tok=strtok(NULL,","); }
  if(m!=e+1) die("modulus needs e+1 coefficients");
  MUL=(uint16_t*)malloc(sizeof(uint16_t)*(size_t)Q*Q);
  for(int a=0;a<Q;a++)for(int b=0;b<Q;b++){
    int ad[8],bd[8]; int aa=a,bb=b;
    for(int i=0;i<e;i++){ ad[i]=aa%P; aa/=P; bd[i]=bb%P; bb/=P; }
    int c[16]; memset(c,0,sizeof c);
    for(int i=0;i<e;i++)for(int j=0;j<e;j++) c[i+j]=(c[i+j]+ad[i]*bd[j])%P;
    /* t^d = t^{d-e} * t^e, and t^e = -(MOD[e-1] t^{e-1} + ... + MOD[0]) */
    for(int d=2*e-2; d>=e; d--){
      int v=c[d]; c[d]=0;
      if(v) for(int i=0;i<e;i++){ int j=d-e; int sub2=(v*MOD[i])%P; c[j+i]=(c[j+i]+P-sub2)%P; }
    }
    int r=0,pw=1;
    for(int i=0;i<e;i++){ r+=(c[i]%P)*pw; pw*=P; }
    MUL[(size_t)a*Q+b]=(uint16_t)r;
  }
  ADD_=(uint16_t*)malloc(sizeof(uint16_t)*(size_t)Q*Q);
  SUB=(uint16_t*)malloc(sizeof(uint16_t)*(size_t)Q*Q);
  for(int a=0;a<Q;a++)for(int b=0;b<Q;b++){
    int r=0,pw=1,aa=a,bb=b;
    for(int i=0;i<e;i++){ r+=((aa%P-bb%P+P)%P)*pw; pw*=P; aa/=P; bb/=P; }
    SUB[(size_t)a*Q+b]=(uint16_t)r;
    r=0;pw=1;aa=a;bb=b;
    for(int i=0;i<e;i++){ r+=((aa%P+bb%P)%P)*pw; pw*=P; aa/=P; bb/=P; }
    ADD_[(size_t)a*Q+b]=(uint16_t)r;
  }
  INV[0]=-1;
  for(int a=1;a<Q;a++){
    int found=0;
    for(int b=1;b<Q;b++) if(MUL[(size_t)a*Q+b]==1){ INV[a]=b; found=1; break; }
    if(!found) die("element without inverse: modulus not irreducible");
  }
  if(INV[1]!=1) die("field sanity: inverse of 1");
  for(int a=0;a<Q;a++){
    if(MUL[(size_t)a*Q+0]!=0) die("a*0 != 0");
    if(MUL[(size_t)a*Q+1]!=(uint16_t)a) die("a*1 != a");
    if(MUL[(size_t)1*Q+a]!=(uint16_t)a) die("1*a != a");
  }
}

static int *PX,*PY,*CNT,*INSC;
static long UNATT;
static void pts_init(void){
  PX=(int*)malloc(sizeof(int)*N); PY=(int*)malloc(sizeof(int)*N);
  CNT=(int*)malloc(sizeof(int)*N); INSC=(int*)malloc(sizeof(int)*N);
  for(int y=0;y<Q;y++)for(int x=0;x<Q;x++){ int i=y*Q+x; PX[i]=x; PY[i]=y; }
  memset(CNT,0,sizeof(int)*N); memset(INSC,0,sizeof(int)*N);
  UNATT=0;
}
static void cnt_add(int p,int d){
  int was=(CNT[p]==0);
  CNT[p]+=d;
  int now=(CNT[p]==0);
  if(!INSC[p]){ if(was&&!now) UNATT--; else if(!was&&now) UNATT++; }
}
static void upd(int p,const int*sl,int m,int add){
  int px=PX[p],py=PY[p];
  for(int t=0;t<m;t++){
    int b=sl[t]; if(b==p) continue;
    int bx=PX[b],by=PY[b];
    if(px==bx){
      for(int y=0;y<Q;y++){ int pp=y*Q+px; if(pp!=p&&pp!=b) cnt_add(pp,add); }
    }else{
      int mm=gf_mul(gf_sub(py,by),INV[gf_sub(px,bx)]);
      int bb=gf_sub(py,gf_mul(mm,px));
      for(int x=0;x<Q;x++){
        int yv=gf_add(gf_mul(mm,x),bb);
        int pp=yv*Q+x;
        if(pp!=p&&pp!=b) cnt_add(pp,add);
      }
    }
  }
}

static uint64_t rngstate;
static uint64_t rnd(void){ rngstate^=rngstate<<13; rngstate^=rngstate>>7; rngstate^=rngstate<<17; return rngstate; }
static void rng_seed(uint64_t s){ rngstate=s?s:88172645463325252ULL; for(int i=0;i<20;i++) rnd(); }

static int cap_ok(int p,const int*S,int m){
  for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
    int A=S[i],B=S[j];
    int d1x=gf_sub(PX[p],PX[A]),d1y=gf_sub(PY[p],PY[A]);
    int d2x=gf_sub(PX[p],PX[B]),d2y=gf_sub(PY[p],PY[B]);
    if(gf_sub(gf_mul(d1x,d2y),gf_mul(d2x,d1y))==0) return 0;
  }
  return 1;
}

static void sortprint(const char*tag,int r,const int*S,int m){
  int tmp[96]; memcpy(tmp,S,sizeof(int)*m);
  for(int i=0;i<m;i++)for(int j=i+1;j<m;j++) if(tmp[j]<tmp[i]){int t=tmp[i];tmp[i]=tmp[j];tmp[j]=t;}
  printf("%s r=%d size=%d ids:",tag,r,m);
  for(int i=0;i<m;i++) printf(" %d",tmp[i]);
  printf("\n"); fflush(stdout);
}

static void GREEDY(int restarts,uint64_t seed,int samples){
  static int addbuf[1<<20];
  if(N>(1<<20)) die("N too big for greedy buffer");
  int hist[128]; memset(hist,0,sizeof hist); int minsz=9999;
  int S[96];
  for(int r=0;r<restarts;r++){
    rng_seed(seed*2654435761ULL+(uint64_t)r*104729ULL+12345ULL);
    memset(CNT,0,sizeof(int)*N); memset(INSC,0,sizeof(int)*N); UNATT=0;
    int m=0;
    for(int tries=0;tries<400000&&m<3;tries++){
      int a=(int)(rnd()%N); if(INSC[a]) continue;
      if(!cap_ok(a,S,m)) continue;
      S[m]=a; INSC[a]=1; upd(a,S,m,1); m++;
    }
    if(m<3) die("greedy: could not build triangle");
    while(1){
      int na=0;
      for(int p=0;p<N;p++) if(!INSC[p]&&CNT[p]==0) addbuf[na++]=p;
      if(na==0) break;
      int best=-1,bestg=-1;
      int consider=(samples>0&&samples<na)?samples:na;
      for(int t=0;t<consider;t++){
        int p=(consider<na)?addbuf[rnd()%na]:addbuf[t];
        int px=PX[p],py=PY[p]; int gain=0;
        for(int i=0;i<m;i++){
          int b=S[i]; int bx=PX[b],by=PY[b];
          if(px==bx){ for(int y=0;y<Q;y++){ int pp=y*Q+px; if(pp!=p&&pp!=b&&CNT[pp]==0) gain++; } }
          else{
            int mm=gf_mul(gf_sub(py,by),INV[gf_sub(px,bx)]);
            int bb=gf_sub(py,gf_mul(mm,px));
            for(int x=0;x<Q;x++){ int yv=gf_add(gf_mul(mm,x),bb); int pp=yv*Q+x; if(pp!=p&&pp!=b&&CNT[pp]==0) gain++; }
          }
        }
        if(gain>bestg){ bestg=gain; best=p; }
      }
      if(best<0) break;
      S[m]=best; INSC[best]=1; upd(best,S,m,1); m++;
      if(m>95) die("cap too big");
    }
    hist[m]++;
    if(m<minsz){ minsz=m; sortprint("TERMINAL",r,S,m); }
  }
  printf("HIST");
  for(int s=0;s<128;s++) if(hist[s]) printf(" %d:%d",s,hist[s]);
  printf(" min=%d\n",minsz); fflush(stdout);
}

static int TERM[96]; static int TERM_LEN=0;
static int AUDIT=0;
static void build_terminal(uint64_t seed){
  /* one greedy growth, exact scan (samples=0), stores terminal in TERM */
  static int addbuf[1<<20];
  rng_seed(seed);
  memset(CNT,0,sizeof(int)*N); memset(INSC,0,sizeof(int)*N); UNATT=0;
  int m=0; int S[96];
  for(int tries=0;tries<400000&&m<3;tries++){
    int a=(int)(rnd()%N); if(INSC[a]) continue;
    if(!cap_ok(a,S,m)) continue;
    S[m]=a; INSC[a]=1; upd(a,S,m,1); m++;
  }
  if(m<3) die("build_terminal: no triangle");
  while(1){
    int na=0;
    for(int p=0;p<N;p++) if(!INSC[p]&&CNT[p]==0) addbuf[na++]=p;
    if(na==0) break;
    int best=-1,bestg=-1;
    for(int t=0;t<na;t++){
      int p=addbuf[t]; int px=PX[p],py=PY[p]; int gain=0;
      for(int i=0;i<m;i++){
        int b=S[i]; int bx=PX[b],by=PY[b];
        if(px==bx){ for(int y=0;y<Q;y++){ int pp=y*Q+px; if(pp!=p&&pp!=b&&CNT[pp]==0) gain++; } }
        else{
          int mm=gf_mul(gf_sub(py,by),INV[gf_sub(px,bx)]);
          int bb=gf_sub(py,gf_mul(mm,px));
          for(int x=0;x<Q;x++){ int yv=gf_add(gf_mul(mm,x),bb); int pp=yv*Q+x; if(pp!=p&&pp!=b&&CNT[pp]==0) gain++; }
        }
      }
      if(gain>bestg){ bestg=gain; best=p; }
    }
    if(best<0) break;
    S[m]=best; INSC[best]=1; upd(best,S,m,1); m++;
  }
  memcpy(TERM,S,sizeof(int)*m); TERM_LEN=m;
  /* leave a clean counting state for the caller */
  memset(CNT,0,sizeof(int)*N); memset(INSC,0,sizeof(int)*N); UNATT=0;
}

static void SA(int k,int restarts,int iters,uint64_t seed,int maxwit,double t0,int initmode){
  if(k>95) die("k too big");
  int found=0;
  int S[96],rest[96];
  for(int r=0;r<restarts&&found<maxwit;r++){
    rng_seed(seed*1000003ULL+(uint64_t)r*7919ULL+1);
    memset(CNT,0,sizeof(int)*N); memset(INSC,0,sizeof(int)*N); UNATT=0;
    int m=0;
    if(initmode==1){ build_terminal(seed*7919ULL+(uint64_t)r*104729ULL+13ULL); }
    if(initmode==1&&TERM_LEN>=k){
      /* random k-subset of the precomputed greedy terminal (a cap) */
      int idx[96]; for(int i=0;i<TERM_LEN;i++) idx[i]=i;
      for(int i=TERM_LEN-1;i>0;i--){ int j=(int)(rnd()%(i+1)); int t=idx[i]; idx[i]=idx[j]; idx[j]=t; }
      for(int i=0;i<k;i++){ S[m]=TERM[idx[i]]; INSC[S[m]]=1; m++; }
      /* add each pair's secant exactly once: pairs (i,j) with j>i */
      for(int i=0;i<k;i++) upd(S[i],S+i+1,k-i-1,1);
    }else{
      for(int tries=0;tries<400000&&m<k;tries++){
        int a=(int)(rnd()%N); if(INSC[a]) continue;
        if(!cap_ok(a,S,m)) continue;
        S[m]=a; INSC[a]=1; upd(a,S,m,1); m++;
      }
    }
    if(m<k) continue;
    /* fresh initial count of unattacked off-cap points (delta tracking base) */
    UNATT=0;
    for(int p=0;p<N;p++) if(!INSC[p]&&CNT[p]==0) UNATT++;
    long drift_events=0;
    for(int it=0;it<iters;it++){
      if(AUDIT>0 && it%AUDIT==0){
        int *SAVE=(int*)malloc(sizeof(int)*N); memcpy(SAVE,CNT,sizeof(int)*N);
        memset(CNT,0,sizeof(int)*N);
        for(int i=0;i<k;i++) upd(S[i],S+i+1,k-i-1,1);
        for(int p2=0;p2<N;p2++) if(SAVE[p2]!=CNT[p2]){ printf("DRIFT r=%d it=%d p=%d save=%d fresh=%d\n",r,it,p2,SAVE[p2],CNT[p2]); drift_events++; break; }
        free(SAVE);
        if(drift_events>0){ printf("AUDIT-FAIL r=%d\n",r); break; }
      }
      if(UNATT<=0){
        long chk=0; for(int p=0;p<N;p++) if(!INSC[p]&&CNT[p]==0) chk++;
        if(chk==0){ sortprint("WITNESS",r,S,k); found++; break; }
        UNATT=chk; /* resync */
      }
      int p=S[rnd()%k];
      int nw=(int)(rnd()%N);
      if(INSC[nw]||nw==p) continue;
      int m2=0;
      for(int i=0;i<k;i++) if(S[i]!=p) rest[m2++]=S[i];
      if(!cap_ok(nw,rest,m2)) continue;
      long curE=UNATT;
      INSC[p]=0; INSC[nw]=1;
      int adj_p=(CNT[p]==0);
      int adj_n=(CNT[nw]==0);
      if(adj_p) UNATT++;
      if(adj_n) UNATT--;
      upd(p,rest,m2,-1); upd(nw,rest,m2,1);
      long e2=UNATT;
      double T=t0*(1.0-(double)it/iters)+0.05;
      int acc=(e2<=curE);
      if(!acc){
        double pr=exp(-(double)(e2-curE)/T);
        acc=(pr>(double)(rnd()%1000000)/1000000.0);
      }
      if(acc){ for(int i=0;i<k;i++) if(S[i]==p) S[i]=nw; }
      else{
        upd(nw,rest,m2,-1); upd(p,rest,m2,1);
        INSC[p]=1; INSC[nw]=0;
        if(adj_p) UNATT--;
        if(adj_n) UNATT++;
      }
    }
    if(AUDIT>0) printf("AUDIT-OK r=%d drift=%ld\n",r,drift_events);
  }
  if(found==0) printf("NOTFOUND k=%d\n",k);
  fflush(stdout);
}

static void CENSUS(int k,int*ids){
  int S[96]; for(int i=0;i<k;i++) S[i]=ids[i];
  memset(INSC,0,sizeof(int)*N);
  for(int i=0;i<k;i++){ if(ids[i]<0||ids[i]>=N) die("id out of range"); if(INSC[ids[i]]) die("duplicate id"); INSC[ids[i]]=1; }
  long sec=0,tan=0,ext=0,maxcnt=0;
  for(int c=0;c<Q;c++){
    int cnt=0; for(int i=0;i<k;i++) if(PX[S[i]]==c) cnt++;
    if(cnt==2)sec++; else if(cnt==1)tan++; else if(cnt==0)ext++;
    if(cnt>maxcnt)maxcnt=cnt;
  }
  for(int mm=0;mm<Q;mm++)for(int b=0;b<Q;b++){
    int cnt=0;
    for(int i=0;i<k;i++){ int x=PX[S[i]]; if(gf_add(gf_mul(mm,x),b)==PY[S[i]]) cnt++; }
    if(cnt==2)sec++; else if(cnt==1)tan++; else if(cnt==0)ext++;
    if(cnt>maxcnt)maxcnt=cnt;
  }
  memset(CNT,0,sizeof(int)*N);
  for(int i=0;i<k;i++){ int sl[96]; int m=0; for(int j=0;j<k;j++) if(j!=i) sl[m++]=S[j]; upd(S[i],sl,m,1); }
  long unatt=0;
  for(int p=0;p<N;p++) if(!INSC[p]&&CNT[p]==0) unatt++;
  int dirv[1024]; int ndir=0;
  for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){
    int d=(PX[S[i]]==PX[S[j]])?-1:gf_mul(gf_sub(PY[S[j]],PY[S[i]]),INV[gf_sub(PX[S[j]],PX[S[i]])]);
    int seen=0; for(int t=0;t<ndir;t++) if(dirv[t]==d) seen=1;
    if(!seen) dirv[ndir++]=d;
  }
  printf("CENSUS k=%d sec=%ld tan=%ld ext=%ld lines=%ld maxcnt=%ld unatt=%ld dirs=%d\n",
    k,sec,tan,ext,(long)Q*Q+Q,maxcnt,unatt,ndir);
  printf("RESULT cap=%s complete=%s all_dirs=%s\n",
    (maxcnt<=2)?"yes":"NO",(unatt==0)?"yes":"NO",(ndir==Q+1)?"yes":"no");
  fflush(stdout);
}

static void SELFTEST(void){
  for(int a=0;a<Q;a++)for(int b=0;b<Q;b++){
    if(gf_mul(a,b)!=gf_mul(b,a)) die("commutativity");
    if(gf_add(gf_sub(a,b),b)!=(uint16_t)a) die("add/sub roundtrip");
    if(gf_sub(a,gf_add(a,b))!=gf_sub(gf_sub(a,b),b)) { /* not required */ }
  }
  for(int a=0;a<Q;a++)for(int b=0;b<Q;b++)for(int c=0;c<Q;c++){
    if(gf_mul(a,gf_mul(b,c))!=gf_mul(gf_mul(a,b),c)) die("associativity");
    if(gf_mul(a,gf_add(b,c))!=gf_add(gf_mul(a,b),gf_mul(a,c))) die("distributivity");
  }
  printf("SELFTEST q=%d field-ok lines=%d\n",Q,Q*Q+Q);
}

int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: gfcap p e mod mode ...\n"); return 2; }
  int p=atoi(argv[1]), e=atoi(argv[2]);
  field_init(p,e,argv[3]);
  pts_init();
  const char*mode=argv[4];
  if(!strcmp(mode,"selftest")){ SELFTEST(); }
  else if(!strcmp(mode,"greedy")){
    if(argc<7){ fprintf(stderr,"greedy restarts seed [samples]\n"); return 2; }
    int rs=atoi(argv[5]); uint64_t seed=strtoull(argv[6],NULL,10);
    int smp=(argc>7)?atoi(argv[7]):0;
    GREEDY(rs,seed,smp);
  }
  else if(!strcmp(mode,"sa")){
    if(argc<9){ fprintf(stderr,"sa k restarts iters seed [maxwit]\n"); return 2; }
    int k=atoi(argv[5]); int rs=atoi(argv[6]); int it=atoi(argv[7]);
    uint64_t seed=strtoull(argv[8],NULL,10);
    int mw=(argc>9)?atoi(argv[9]):3;
    double t0=(argc>10)?atof(argv[10]):2.0;
    int initmode=(argc>11)?atoi(argv[11]):0;
    AUDIT=(argc>12)?atoi(argv[12]):0;
    SA(k,rs,it,seed,mw,t0,initmode);
  }
  else if(!strcmp(mode,"census")){
    int k=atoi(argv[5]);
    if(argc<6+k) { fprintf(stderr,"census k id...\n"); return 2; }
    int ids[96]; for(int i=0;i<k;i++) ids[i]=atoi(argv[6+i]);
    CENSUS(k,ids);
  }
  else { fprintf(stderr,"unknown mode %s\n",mode); return 2; }
  return 0;
}
