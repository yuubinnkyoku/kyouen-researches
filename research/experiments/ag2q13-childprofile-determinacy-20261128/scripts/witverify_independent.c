// witverify.c — independent witness-level verification of the K1407 / addendum
// degenerate all-children-identical-profile witnesses (AG(2,13) s=2 cap cone,
// F={0,1,13}). From-scratch implementation; only the game rules and the
// published witness hex are taken as input.
//
// Witness hex decode: 6 words x 8 hex chars; word value = bswap32(parse);
// bit p of word w = point index w*32 + bit position (LSB = 0); point index
// i = x*13 + y.
//
// Checks per witness W (label = profileId|nc|k, published G, published child
// profile vector):
//   1. F={0,1,13} subset of W, |W| = k, W is a cap;
//   2. G(W) by full cap-game recursion (move = add addable point);
//   3. nc(W) = number of addable points = published nc;
//   4. profile of each child (count of maximal cap extensions by size),
//      computed by the division recurrence
//        sum_{p addable} profile(S+p)[t] = (t-|S|) * profile(S)[t)
//      with exact-division fail-closed checks and a per-state memo;
//      every child must equal the published vector (degeneracy) and all
//      children must be identical;
//      for light children (subtree <= BRUTE_MAX states) the same value is
//      cross-checked by an independent increasing-order maximal enumeration
//      (each maximal counted exactly once);
//   5. M = union of children maximal sizes; single-size M => parity
//      G = (t-k) mod 2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint32_t u32;
static const int Q=13, N=169, NW=6, NSLOT=7, TMIN=8;
static u32 PL[169*169*6];
static u32 FULLm[6];

static int gadd(int a,int b){return (a+b)%Q;}
static int gsub(int a,int b){return (a-b+Q)%Q;}
static int gmul(int a,int b){return (a*b)%Q;}
static inline void setb(u32*m,int p){m[p>>5]|=1u<<(p&31);}
static inline int getb(const u32*m,int p){return (m[p>>5]>>(p&31))&1;}

static void build_lines(void){
  for(int i=0;i<N;i++){int x1=i/Q,y1=i%Q;
    for(int j=i+1;j<N;j++){int x2=j/Q,y2=j%Q;
      int dx=gsub(x2,x1),dy=gsub(y2,y1);
      size_t b1=((size_t)i*N+j)*NW,b2=((size_t)j*N+i)*NW;
      for(int t=0;t<Q;t++){int X=gadd(gmul(t,dx),x1),Y=gadd(gmul(t,dy),y1);
        int idx=X*Q+Y; PL[b1+(idx>>5)]|=1u<<(idx&31); PL[b2+(idx>>5)]|=1u<<(idx&31);}
      PL[b1+(i>>5)]&=~(1u<<(i&31)); PL[b1+(j>>5)]&=~(1u<<(j&31));
      PL[b2+(i>>5)]&=~(1u<<(i&31)); PL[b2+(j>>5)]&=~(1u<<(j&31));}}
  for(int i=0;i<N;i++) FULLm[i>>5]|=1u<<(i&31);
}

static void addable(const u32*m,u32*out){
  int pts[32],np=0;
  for(int w=0;w<NW;w++){u32 x=m[w];while(x){u32 lb=x&-x;x^=lb;
    pts[np++]=(w<<5)+__builtin_ctz(lb);}}
  for(int w=0;w<NW;w++) out[w]=FULLm[w]&~m[w];
  for(int a=0;a<np;a++) for(int b=a+1;b<np;b++){
    const u32*row=&PL[((size_t)pts[a]*N+pts[b])*NW];
    for(int w=0;w<NW;w++) out[w]&=~row[w];}
}
static int popc(const u32*m){int k=0;for(int w=0;w<NW;w++)k+=__builtin_popcount(m[w]);return k;}

/* ---- grundy memo ---- */
#define HB 22
#define HS (1u<<HB)
static u32 *gkm; static uint8_t *ggv; static int32_t *ghv; static int gn=0;
static u32 hsh(const u32*m){u32 h=0x9e3779b9u;
  for(int i=0;i<NW;i++){u32 x=m[i]^(0x85ebca6bu+(u32)i*0xc2b2ae35u);
    x*=0x27d4eb2fu;x^=x>>15;h=(h*0x2545f491u)^x;}
  h^=h>>16;h*=0x45d9f3bu;h^=h>>16;return h&(HS-1);}
static int gfind(const u32*m){u32 h=hsh(m);
  for(;;){int32_t v=ghv[h];
    if(v<0){if(gn>=HS){fprintf(stderr,"grundy memo full\n");exit(3);}
      int s=gn++;memcpy(&gkm[(size_t)s*NW],m,4*NW);ghv[h]=s;return s;}
    if(!memcmp(&gkm[(size_t)v*NW],m,4*NW))return v;
    h=(h+1)&(HS-1);}}
static int grundy(const u32*m){
  int s=gfind(m);
  if(ggv[s]&0x40)return ggv[s]&7;
  u32 cand[6];addable(m,cand);
  int any=0;for(int w=0;w<NW;w++)any|=cand[w]!=0;
  if(!any){ggv[s]=0x40;return 0;}
  u32 seen=0;u32 cm[6];
  for(int p=0;p<N;p++){if(!getb(cand,p))continue;
    memcpy(cm,m,4*NW);setb(cm,p);
    seen|=1u<<grundy(cm);}
  int g=0;while(seen>>g&1)g++;
  ggv[s]=g|0x40;return g;
}

/* ---- profile memo: state -> NSLOT u32 vector ---- */
#define PB 23
#define PS (1u<<PB)
static u32 *pkm; static u32 *pv_; static int32_t *phv; static int pn_=0;
static int pfind(const u32*m){u32 h=hsh(m);
  for(;;){int32_t v=phv[h];
    if(v<0){if(pn_>=PS){fprintf(stderr,"profile memo full\n");exit(3);}
      int s=pn_++;memcpy(&pkm[(size_t)s*NW],m,4*NW);phv[h]=s;return s;}
    if(!memcmp(&pkm[(size_t)v*NW],m,4*NW))return v;
    h=(h+1)&(PS-1);}}
static long long divViol=0, profileCalls=0;
/* profile(S): writes NSLOT vector; returns pointer into pv_ */
static u32* profile(const u32*m){
  profileCalls++;
  int s=pfind(m);
  u32*my=&pv_[(size_t)s*NSLOT];
  /* sentinel: computed flag via high bit of slot0 (counts < 2^31) */
  if(my[0]&0x80000000u) return my;
  u32 cand[6];addable(m,cand);
  int any=0;for(int w=0;w<NW;w++)any|=cand[w]!=0;
  int k=popc(m);
  if(!any){ if(k-TMIN<0||k-TMIN>=NSLOT){fprintf(stderr,"maximal size out of range\n");exit(3);}
    my[k-TMIN]=1; my[0]|=0x80000000u; return my; }
  u32 acc[NSLOT]; memset(acc,0,sizeof acc);
  u32 cm[6];
  for(int p=0;p<N;p++){if(!getb(cand,p))continue;
    memcpy(cm,m,4*NW);setb(cm,p);
    u32*cp=profile(cm);
    for(int j=0;j<NSLOT;j++)acc[j]+=cp[j]&0x7fffffffu;}
  for(int j=0;j<NSLOT;j++){int t=TMIN+j;
    if(t<=k){ if(acc[j]) divViol++; continue; }
    if(acc[j]%(u32)(t-k)){ divViol++; continue; }
    my[j]=acc[j]/(u32)(t-k);}
  my[0]|=0x80000000u;
  return my;
}

/* brute: order-free DFS collecting truly-maximal cap supersets, deduped by mask */
#define BB 22
#define BS (1u<<BB)
static u32 *bkm; static int32_t *bhv; static int bn=0;
static void breset(void){bn=0;for(size_t i=0;i<BS;i++)bhv[i]=-1;}
static long long bdedup=0;
static void binsert(const u32*m){u32 h=hsh(m);
  for(;;){int32_t v=bhv[h];
    if(v<0){if(bn>=BS){fprintf(stderr,"bset full\n");exit(3);}
      int s=bn++;memcpy(&bkm[(size_t)s*NW],m,4*NW);bhv[h]=s;return;}
    if(!memcmp(&bkm[(size_t)v*NW],m,4*NW)){bdedup++;return;}
    h=(h+1)&(BS-1);}}
static long long bnodes=0,bcap=20000000,babort=0;
static void bdfs(const u32*m){
  if(babort)return;
  if(++bnodes>bcap){babort=1;return;}
  u32 cand[6];addable(m,cand);
  int any=0;for(int w=0;w<NW;w++)any|=cand[w]!=0;
  if(!any){binsert(m);return;}
  u32 cm[6];
  for(int p=0;p<N;p++){if(!getb(cand,p))continue;
    memcpy(cm,m,4*NW);setb(cm,p);bdfs(cm);}}
static long long brute(const u32*m,int*out){
  bnodes=0;babort=0;bdedup=0;breset();
  bdfs(m);
  memset(out,0,24*4);
  if(babort)return -1;
  for(int s=0;s<bn;s++){int k=0;
    for(int w=0;w<NW;w++)k+=__builtin_popcount(bkm[(size_t)s*NW+w]);
    out[k]++;}
  return bnodes;}

static void parsew(const char*s,u32*out){
  for(int w=0;w<NW;w++){char buf[9];memcpy(buf,s+w*8,8);buf[8]=0;
    u32 v=(u32)strtoul(buf,NULL,16);
    out[w]=((v&0xffu)<<24)|((v&0xff00u)<<8)|((v&0xff0000u)>>8)|((v&0xff000000u)>>24);}
}

int main(int argc,char**argv){
  build_lines();
  gkm=malloc((size_t)HS*NW*4);ghv=malloc((size_t)HS*4);ggv=calloc(HS,1);
  for(size_t i=0;i<HS;i++)ghv[i]=-1;
  pkm=malloc((size_t)PS*NW*4);phv=malloc((size_t)PS*4);
  pv_=calloc((size_t)PS*NSLOT,4);
  for(size_t i=0;i<PS;i++)phv[i]=-1;
  bkm=malloc((size_t)BS*NW*4);bhv=malloc((size_t)BS*4);
  int nbad=0,f;
  for(int a=1;a<argc;a++){
    char buf[4096];strncpy(buf,argv[a],4095);buf[4095]=0;
    char*save=NULL;char*name=strtok_r(buf,",",&save);
    int ek=atoi(strtok_r(NULL,",",&save));
    int enc=atoi(strtok_r(NULL,",",&save));
    int eg=atoi(strtok_r(NULL,",",&save));
    char*hex=strtok_r(NULL,",",&save);
    char*exp=strtok_r(NULL,",",&save);
    u32 m[6];parsew(hex,m);
    int pts[32],np=0;
    for(int w=0;w<NW;w++){u32 x=m[w];while(x){u32 lb=x&-x;x^=lb;pts[np++]=(w<<5)+__builtin_ctz(lb);}}
    int ok=1;
    if(!getb(m,0)||!getb(m,1)||!getb(m,13)){printf("%s: F not subset FAIL\n",name);ok=0;nbad++;continue;}
    if(np!=ek){printf("%s: k=%d expected %d FAIL\n",name,np,ek);ok=0;nbad++;continue;}
    for(int i=0;i<np&&ok;i++)for(int j=i+1;j<np&&ok;j++){
      const u32*row=&PL[((size_t)pts[i]*N+pts[j])*NW];
      for(int w=0;w<NW;w++)if(row[w]&m[w]){printf("%s: not a cap FAIL\n",name);ok=0;nbad++;break;}}
    if(!ok)continue;
    int g=grundy(m);
    u32 cand[6];addable(m,cand);
    static int childProf[256][24];
    memset(childProf,0,sizeof childProf);
    int nc=0;
    long long pcall0=profileCalls;
    for(int p=0;p<N;p++){if(!getb(cand,p))continue;
      u32 cm[6];memcpy(cm,m,4*NW);setb(cm,p);
      u32*pr=profile(cm);
      for(int j=0;j<NSLOT;j++)childProf[nc][TMIN+j]=pr[j]&0x7fffffffu;
      nc++;}
    printf("%s: k=%d G=%d nc=%d",name,np,g,nc);
    if(g!=eg){printf(" G-MISMATCH(expected %d)",eg);nbad++;}
    if(nc!=enc){printf(" NC-MISMATCH(expected %d)",enc);nbad++;}
    /* expected vector */
    int eprof[24]; memset(eprof,0,sizeof eprof);
    if(exp&&strcmp(exp,"EMPTY")){
      char ebuf[256];strncpy(ebuf,exp,255);ebuf[255]=0;char*sv2=NULL;
      for(char*seg=strtok_r(ebuf,"+",&sv2);seg;seg=strtok_r(NULL,"+",&sv2)){
        int t=atoi(seg);char*cl=strchr(seg,':');eprof[t]=cl?atoi(cl+1):1;}}
    int degen=1,pmatch=1,pmatchset=(exp!=NULL);
    for(int c=0;c<nc;c++){
      if(c&&memcmp(childProf[c],childProf[0],sizeof childProf[0]))degen=0;
      for(int t=0;t<24;t++)if(childProf[c][t]!=eprof[t])pmatch=0;}
    printf(" degen=%d prof_match=%s",degen,(!pmatchset)?"n/a":(pmatch?"YES":"NO"));
    if(!degen)nbad++;
    if(pmatchset&&!pmatch)nbad++;
    /* brute cross-check on child 0 if light (measure with a counting pass) */
    { u32 cm[6];int got=0;
      for(int p=0;p<N&&!got;p++){if(getb(cand,p)){memcpy(cm,m,4*NW);setb(cm,p);got=1;}}
      if(got){int b1[24];
        long long n1=brute(cm,b1);
        if(n1>=0){
          int bv[24];memset(bv,0,sizeof bv);
          for(int t=0;t<24;t++)bv[t]=b1[t];
          int agree=1;
          for(int j=0;j<NSLOT;j++)if(bv[TMIN+j]!=childProf[0][TMIN+j])agree=0;
          {printf(" brute0(nodes=%lld,agree=%d,brute={",n1,agree);int ff=1;for(int t=0;t<24;t++)if(bv[t]){if(!ff)printf("+");ff=0;printf("%d:%d",t,bv[t]);}printf("},rec={");ff=1;for(int t=0;t<24;t++)if(childProf[0][t]){if(!ff)printf("+");ff=0;printf("%d:%d",t,childProf[0][t]);}printf("})");}
          if(!agree)nbad++; } else printf(" brute0=SKIPPED-HEAVY"); } }
    /* M + parity */
    int Mb[24];memset(Mb,0,sizeof Mb);
    for(int c=0;c<nc;c++)for(int t=0;t<24;t++)if(childProf[c][t])Mb[t]=1;
    printf(" M={");f=0;for(int t=0;t<24;t++)if(Mb[t]){if(f)printf(",");f=1;printf("%d",t);}
    printf("}");
    int nM=0,tM=-1;for(int t=0;t<24;t++)if(Mb[t]){nM++;tM=t;}
    if(nM==1){int par=(tM-np)%2;if(par<0)par+=2;
      printf(" parity(%d-k)mod2=%d %s",tM,par,par==g?"OK":"VIOLATION");
      if(par!=g)nbad++;}
    else printf(" M-multi(no parity rule)");
    printf(" [profstates=%lld]",profileCalls-pcall0);
    printf("\n");
  }
  fprintf(stderr,"profileCalls=%lld divViol=%lld profstates=%d bad=%d\n",
    profileCalls,divViol,pn_,nbad);
  if(divViol)nbad++;
  return nbad?1:0;
}
