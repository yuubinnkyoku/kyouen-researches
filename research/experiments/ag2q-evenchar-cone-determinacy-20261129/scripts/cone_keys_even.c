// cone_keys13.c — AG(2,q) s=2 cone DP with position profiles and the
// published K1404/K1405 shallow-invariant determinacy key family,
// for q in {4,5,7,8,9,11,13}: even characteristic added (q=4 GF(4),
// q=8 GF(8); add/sub = XOR, mul = clmul mod x^2+x+1 resp. x^3+x+1).
// All other logic byte-identical to the published K1407 cone_keys13.c.
//
// profile(S)[t] = # cone-internal maximal positions of size t containing S.
// Computed by the downward division recurrence
//   sum_{p addable(S)} profile(S+p)[t] = (t-k) * profile(S)[t]
// (exact: for maximal M >= S every point of M\S is addable at S), then
// verified in place by full submask brute-force subtraction (the published
// K1404/K1405 profile method), fail-closed on any nonzero residue.
//
// Key partitions are isomorphic to the published string keys: profile
// vectors and M-bitmasks are canonically mapped to integer ids, child
// multisets are sorted id lists (bijection preserves the partition).
//   kM  E_kM_sechist  F_k_sechist  G_kM_sechist_childM  H_kM_sechist_profile
//   I_kM_childProfile  J_kM_childM_childProfile  K1_k_childProfile
//   K2_M_childProfile  K3_childProfile  K4_kM_childProfileSet  K5_kM_childMP
// sechist: exact line scan at q<=11 asserted equal to the closed formula
// hist[2]=C(k,2), hist[1]=k(q+1)-2*C(k,2) on every position (cap => every
// affine line meets S in <=2 points); at q=13 the formula is used.
// Usage: ./cone_keys_even <q> <F0,F1,F2> <out.json>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;

static int Q, N, NW, HBITS, HSIZE, MAXK = 14;
static int TMIN = 64, TMAX = -1, NSLOT, NPOS = 0;
static u32 *PL, FULL[8], Fmask[8];
static u32 *KM; static int32_t *HV; static u8 *Gd, *Kd; static u16 *Md;
static u32 *Prof, *Pid; static u8 *Mid;
static int Fp[3];
static long long submaskWork = 0, divViol = 0, bruteViol = 0, bruteMissing = 0;
static long long sechistMismatch = 0, parityViol = 0;
static int (*gadd)(int,int), (*gsub)(int,int), (*gmul)(int,int);

static int EVEN_DEG=0, EVEN_POLY=0;
static int x_add(int a,int b){return a^b;}
static int x_sub(int a,int b){return a^b;}
static int x_mul(int a,int b){ int r=0,p=EVEN_POLY,d=EVEN_DEG,aa=a;
  while(b){ if(b&1) r^=aa; b>>=1; aa<<=1; }
  for(int i=2*d-1;i>=d;i--) if((r>>i)&1) r ^= p<<(i-d);
  return r; }
static int p_add(int a,int b){return (a+b)%Q;}
static int p_sub(int a,int b){return (a-b+Q)%Q;}
static int p_mul(int a,int b){return (a*b)%Q;}
static int n9(int b){ return ((3-(b/3))%3)*3 + (3-b%3)%3; }
static int g9_add(int a,int b){ return ((a/3+b/3)%3)*3 + (a%3+b%3)%3; }
static int g9_sub(int a,int b){ return g9_add(a, n9(b)); }
static int g9_mul(int a,int b){ int a1=a/3,b1=a%3,a2=b/3,b2=b%3;
  return ((a1*a2+2*b1*b2)%3)*3 + (a1*b2+a2*b1)%3; }

static void die(const char*m){ fprintf(stderr,"FATAL: %s\n",m); exit(3); }
static inline void setbit(u32*m,int p){ m[p>>5] |= 1u<<(p&31); }
static inline int getbit(const u32*m,int p){ return (m[p>>5]>>(p&31))&1; }

static inline u32 hashSrc(const u32*m){
  u32 h = 0x9e3779b9u;
  for(int i=0;i<NW;i++){ u32 x = m[i] ^ (0x85ebca6bu + (u32)i*0xc2b2ae35u);
    x *= 0x27d4eb2fu; x ^= x>>15; h = (h*0x2545f491u) ^ x; }
  h ^= h>>16; h *= 0x45d9f3bu; h ^= h>>16;
  return h & (u32)(HSIZE-1); }
static int findpos(const u32*m){
  u32 h = hashSrc(m);
  for(;;){ int32_t v = HV[h];
    if(v < 0) return -1;
    if(!memcmp(&KM[(size_t)v*NW], m, 4*(size_t)NW)) return v;
    h = (h+1)&(HSIZE-1); } }
static int findorinsert(const u32*m){
  u32 h = hashSrc(m);
  for(;;){ int32_t v = HV[h];
    if(v < 0){ if(NPOS>=HSIZE) die("hash full");
      int s = NPOS++; memcpy(&KM[(size_t)s*NW], m, 4*(size_t)NW); HV[h]=s; return s; }
    if(!memcmp(&KM[(size_t)v*NW], m, 4*(size_t)NW)) return v;
    h = (h+1)&(HSIZE-1); } }

static u32 MS[20][8];
static int dfs(int d){
  int s = findorinsert(MS[d]);
  if(Gd[s]&0x40) return s;
  int pts[20], np=0;
  for(int wi=0; wi<NW; wi++){ u32 m = MS[d][wi]; while(m){ u32 lb=m&-m; m^=lb;
    pts[np++]=(wi<<5)+31-__builtin_clz(lb);} }
  u32 cand[8]; for(int i=0;i<NW;i++) cand[i]=FULL[i]&~MS[d][i];
  for(int a=0;a<np;a++) for(int b=a+1;b<np;b++){
    const u32*row=&PL[((size_t)pts[a]*N+pts[b])*NW];
    for(int i=0;i<NW;i++) cand[i]&=~row[i]; }
  int any=0; for(int i=0;i<NW;i++) any |= cand[i]!=0;
  if(!any){ Gd[s]=0xC0; Md[s]=(u16)(1u<<np); return s; }
  u32 seen=0; u16 mm=0;
  for(int p=0;p<N;p++){
    if(!getbit(cand,p)) continue;
    for(int i=0;i<NW;i++) MS[d+1][i]=MS[d][i];
    setbit(MS[d+1],p);
    int ch=dfs(d+1);
    seen |= 1u<<(Gd[ch]&7); mm |= Md[ch]; }
  u8 g=0; while(seen>>g & 1) g++;
  Gd[s]=g|0x40; Md[s]=mm; return s;
}

static void cands_of(const u32*m, u32*cand){
  int pts[20], np=0;
  for(int wi=0; wi<NW; wi++){ u32 x=m[wi]; while(x){ u32 lb=x&-x; x^=lb;
    pts[np++]=(wi<<5)+31-__builtin_clz(lb);} }
  for(int i=0;i<NW;i++) cand[i]=FULL[i]&~m[i];
  for(int a=0;a<np;a++) for(int b=a+1;b<np;b++){
    const u32*row=&PL[((size_t)pts[a]*N+pts[b])*NW];
    for(int i=0;i<NW;i++) cand[i]&=~row[i]; } }

/* ---------- canonical profile-id table (key = NSLOT x u32 vector) ---------- */
static u32 *PT_key; static u32 *PT_id; static u8 *PT_occ;
static int PT_n=0, PT_slots;
static void pt_init(int slots){ PT_slots=slots;
  PT_key=calloc((size_t)slots*NSLOT,4); PT_id=malloc((size_t)slots*4);
  PT_occ=calloc((size_t)slots,1); }
static u32 prof_id(const u32*pr){
  u32 h=0x9e3779b9u;
  for(int i=0;i<NSLOT;i++){ u32 x=pr[i]; x*=0x27d4eb2fu; x^=x>>15;
    h=(h*0x2545f491u)^x; }
  h^=h>>16; h*=0x45d9f3bu; h^=h>>16; h&=(u32)(PT_slots-1);
  for(;;){ if(!PT_occ[h]){ if(PT_n>=PT_slots) die("PT full");
      memcpy(&PT_key[(size_t)h*NSLOT],pr,4*(size_t)NSLOT);
      PT_id[h]=(u32)PT_n; PT_occ[h]=1; return (u32)PT_n++; }
    if(!memcmp(&PT_key[(size_t)h*NSLOT],pr,4*(size_t)NSLOT)) return PT_id[h];
    h=(h+1)&(u32)(PT_slots-1); } }

/* ---------- M-id table (key = u16 bitmask) ---------- */
static int32_t *MT; static u16 *MT_mask; static int MT_n=0, MT_slots;
static void mt_init(int slots){ MT_slots=slots; MT=malloc((size_t)slots*4);
  MT_mask=malloc((size_t)slots*2);
  for(int i=0;i<slots;i++) MT[i]=-1; }
static u32 mid_of(u16 M){ u32 h=(u32)(M*0x9E37u)&(u32)(MT_slots-1);
  for(;;){ int32_t v=MT[h];
    if(v<0){ if(MT_n>=MT_slots) die("MT full");
      MT[h]=MT_n; MT_mask[MT_n]=M; return (u32)MT_n++; }
    if(MT_mask[v]==M) return (u32)v;
    h=(h+1)&(u32)(MT_slots-1); } }

/* ---------- key class tables ---------- */
typedef struct { u32 off, len; u32 cnt[8]; u32 wit[8][6]; u8 nwit[8]; } Cls;
typedef struct { Cls *a; size_t n, cap; int32_t *tab; size_t tsize;
  char *arena; size_t acap, alen; } KeyTab;
static u32 strhash(const char*s,size_t n){ u32 h=2166136261u;
  for(size_t i=0;i<n;i++){ h^=(u8)s[i]; h*=16777619u; } return h; }
static void keytab_init(KeyTab*t,size_t ts){ t->n=0; t->cap=256;
  t->a=malloc(t->cap*sizeof(Cls)); t->tsize=ts;
  t->tab=malloc(ts*4); for(size_t i=0;i<ts;i++) t->tab[i]=-1;
  t->acap=1<<20; t->arena=malloc(t->acap); t->alen=0; }
static void keytab_rehash(KeyTab*t){
  size_t ns=t->tsize*2; int32_t*nt=malloc(ns*4);
  for(size_t i=0;i<ns;i++) nt[i]=-1;
  for(size_t i=0;i<t->n;i++){ u32 h=strhash(t->arena+t->a[i].off,t->a[i].len)&(u32)(ns-1);
    while(nt[h]>=0) h=(h+1)&(u32)(ns-1); nt[h]=(int32_t)i; }
  free(t->tab); t->tab=nt; t->tsize=ns; }
static Cls* keytab_get(KeyTab*t,const char*key,size_t kl){
  if(t->n*10 >= t->tsize*7) keytab_rehash(t);
  if(t->alen+kl+1>t->acap){ while(t->alen+kl+1>t->acap) t->acap*=2;
    t->arena=realloc(t->arena,t->acap); }
  u32 h=strhash(key,kl)&(u32)(t->tsize-1);
  for(;;){ int32_t v=t->tab[h];
    if(v<0) break;
    if(t->a[v].len==kl && !memcmp(t->arena+t->a[v].off,key,kl)) return &t->a[v];
    h=(h+1)&(u32)(t->tsize-1); }
  if(t->n==t->cap){ t->cap*=2; t->a=realloc(t->a,t->cap*sizeof(Cls)); }
  Cls*c=&t->a[t->n];
  c->off=(u32)t->alen; c->len=(u32)kl; memcpy(t->arena+t->alen,key,kl);
  t->arena[t->alen+kl]=0; t->alen+=kl+1;
  memset(c->cnt,0,sizeof c->cnt); memset(c->nwit,0,sizeof c->nwit);
  t->tab[h]=(int32_t)t->n; t->n++;
  return &t->a[t->n-1]; }

static char KB[200000]; static size_t kbp;
static void kb_begin(void){ kbp=0; }
static void kb_ch(char c){ KB[kbp++]=c; }
static void kb_str(const char*s){ while(*s) KB[kbp++]=*s++; }
static void kb_u(u32 v){ char t[12]; int n=0;
  while(v){ t[n++]=(char)('0'+v%10); v/=10; }
  if(!n) t[n++]='0';
  while(n) KB[kbp++]=t[--n]; }

static void isort_u32(u32*a,int n){ for(int i=1;i<n;i++){ u32 v=a[i]; int j=i-1;
  while(j>=0&&a[j]>v){a[j+1]=a[j];j--;} a[j+1]=v; } }
static void isort_u64(u64*a,int n){ for(int i=1;i<n;i++){ u64 v=a[i]; int j=i-1;
  while(j>=0&&a[j]>v){a[j+1]=a[j];j--;} a[j+1]=v; } }

static void mstr_of(char*out,u16 M){ int n=0,f1=1; out[0]=0;
  for(int t=0;t<16;t++) if(M>>t&1){ n+=sprintf(out+n,"%s%d",f1?"":".",t); f1=0; } }
typedef struct { int k; u16 M; u32 cnt[8]; } Ent;
static int cmpent(const void*a,const void*b){ const Ent*x=a,*y=b;
  char sx[80],sy[80];
  sprintf(sx,"%d|",x->k); mstr_of(sx+strlen(sx),x->M);
  sprintf(sy,"%d|",y->k); mstr_of(sy+strlen(sy),y->M);
  return strcmp(sx,sy); }

int main(int argc,char**argv){
  int degenMode = 0;
  if(argc<4){fprintf(stderr,"usage: %s q F0,F1,F2 out.json [degen]\n",argv[0]);return 2;}
  if(argc==5 && !strcmp(argv[4],"degen")) degenMode = 1;
  else if(argc>4){fprintf(stderr,"bad mode\n");return 2;}
  Q=atoi(argv[1]);
  if(Q==9){gadd=g9_add;gsub=g9_sub;gmul=g9_mul;}
  else if(Q==4){EVEN_DEG=2;EVEN_POLY=0x7;gadd=x_add;gsub=x_sub;gmul=x_mul;}
  else if(Q==8){EVEN_DEG=3;EVEN_POLY=0xB;gadd=x_add;gsub=x_sub;gmul=x_mul;}
  else {gadd=p_add;gsub=p_sub;gmul=p_mul;}
  N=Q*Q; NW=(N+31)/32; if(NW<3)NW=3; if(NW>6)die("NW");
  Fp[0]=atoi(strtok(argv[2],",")); Fp[1]=atoi(strtok(NULL,","));
  Fp[2]=atoi(strtok(NULL,","));
  const char*outpath=argv[3];

  PL=calloc((size_t)N*N*NW,4);
  for(int i=0;i<N;i++){ int x1=i/Q,y1=i%Q;
    for(int j=i+1;j<N;j++){ int x2=j/Q,y2=j%Q;
      int dx=gsub(x2,x1),dy=gsub(y2,y1);
      size_t b1=((size_t)i*N+j)*NW, b2=((size_t)j*N+i)*NW;
      for(int t=0;t<Q;t++){ int X=gadd(gmul(t,dx),x1), Y=gadd(gmul(t,dy),y1);
        int idx=X*Q+Y; PL[b1+(idx>>5)]|=1u<<(idx&31); PL[b2+(idx>>5)]|=1u<<(idx&31); }
      PL[b1+(i>>5)]&=~(1u<<(i&31)); PL[b1+(j>>5)]&=~(1u<<(j&31));
      PL[b2+(i>>5)]&=~(1u<<(i&31)); PL[b2+(j>>5)]&=~(1u<<(j&31)); } }
  for(int i=0;i<N;i++) FULL[i>>5]|=1u<<(i&31);
  for(int i=0;i<3;i++) setbit(Fmask,Fp[i]);

  HBITS = Q>=13?24:Q>=11?20:Q>=8?18:Q>=7?13:10;
  HSIZE=1<<HBITS;
  KM=malloc((size_t)HSIZE*NW*4); HV=malloc((size_t)HSIZE*4);
  Gd=calloc(HSIZE,1); Md=calloc(HSIZE,2); Kd=calloc(HSIZE,1);
  for(size_t i=0;i<HSIZE;i++) HV[i]=-1;
  for(int i=0;i<NW;i++) MS[0][i]=Fmask[i];
  fprintf(stderr,"q=%d DFS start\n",Q);
  dfs(0);
  fprintf(stderr,"DFS done NPOS=%d\n",NPOS);
  for(int s=0;s<NPOS;s++){ const u32*m=&KM[(size_t)s*NW]; int c=0;
    for(int i=0;i<NW;i++) c+=__builtin_popcount(m[i]); Kd[s]=(u8)c; }
  u16 unionM=0; for(int s=0;s<NPOS;s++) unionM|=Md[s];
  for(int t=0;t<16;t++) if(unionM>>t&1){ if(t<TMIN)TMIN=t; if(t>TMAX)TMAX=t; }
  if(TMIN>TMAX) die("no maximal");
  NSLOT=TMAX-TMIN+1;
  if(NSLOT>16) die("NSLOT");
  Prof=calloc((size_t)NPOS*NSLOT,4);
  for(int s=0;s<NPOS;s++){ u16 M=Md[s];
    if(M && (M&(M-1))==0){ int t=31-__builtin_clz(M); int k=Kd[s];
      if(((t-k)%2+2)%2 != (Gd[s]&7)) parityViol++; } }
  fprintf(stderr,"NSLOT=%d TMIN=%d TMAX=%d\n",NSLOT,TMIN,TMAX);

  /* ---- downward profile pass ---- */
  { int cnt[20]={0}; for(int s=0;s<NPOS;s++) cnt[Kd[s]]++;
    u32 *ord=malloc((size_t)NPOS*4); int start[20]; int acc=0;
    for(int k=MAXK;k>=0;k--){ start[k]=acc; acc+=cnt[k]; }
    for(int s=0;s<NPOS;s++) ord[start[Kd[s]]++]=s;
    u32 accv[16];
    for(int i=0;i<NPOS;i++){ int s=ord[i]; int k=Kd[s];
      if(Gd[s]&0x80){ Prof[(size_t)s*NSLOT+(k-TMIN)]=1; continue; }
      u32 cand[8]; cands_of(&KM[(size_t)s*NW],cand);
      for(int j=0;j<NSLOT;j++) accv[j]=0;
      for(int p=0;p<N;p++){ if(!getbit(cand,p)) continue;
        u32 cm[8]; memset(cm,0,sizeof cm);
        for(int w=0;w<NW;w++) cm[w]=KM[(size_t)s*NW+w];
        setbit(cm,p);
        int ch=findpos(cm); if(ch<0){ bruteMissing++; continue; }
        const u32*cp=&Prof[(size_t)ch*NSLOT];
        for(int j=0;j<NSLOT;j++) accv[j]+=cp[j]; }
      for(int j=0;j<NSLOT;j++){ int t=TMIN+j;
        if(t<=k){ if(accv[j]) divViol++; continue; }
        if(accv[j]%(u32)(t-k)) { divViol++; continue; }
        Prof[(size_t)s*NSLOT+j]=accv[j]/(u32)(t-k); } }
    free(ord); }
  fprintf(stderr,"profile pass done\n");

  /* ---- canonical ids ---- */
  pt_init(Q>=13?1<<19:1<<14); mt_init(1<<12);
  Mid=malloc((size_t)NPOS); Pid=malloc((size_t)NPOS*4);
  for(int s=0;s<NPOS;s++){ u32 id=mid_of(Md[s]); if(id>255) die("Mid u8");
    Mid[s]=(u8)id; }
  for(int s=0;s<NPOS;s++) Pid[s]=prof_id(&Prof[(size_t)s*NSLOT]);
  fprintf(stderr,"ids done: profiles=%d Ms=%d\n",PT_n,MT_n);

  /* ---- degen mode: positions whose children all share one profile ---- */
  if(degenMode){
    KeyTab dg; keytab_init(&dg,1<<12);
    { u32 chP[160]; u32 cand[8];
      for(int s=0;s<NPOS;s++){
        const u32*m=&KM[(size_t)s*NW]; int k=Kd[s]; int g=Gd[s]&7;
        cands_of(m,cand);
        int nc=0;
        for(int p=0;p<N;p++){ if(!getbit(cand,p)) continue;
          u32 cm[8]; memset(cm,0,sizeof cm);
          for(int w=0;w<NW;w++) cm[w]=m[w];
          setbit(cm,p);
          int ch=findpos(cm); if(ch<0) die("child missing in degen pass");
          chP[nc++]=Pid[ch]; }
        if(nc<2) continue;
        isort_u32(chP,nc);
        if(chP[0]!=chP[nc-1]) continue;
        kb_begin(); kb_u(chP[0]); kb_ch('|'); kb_u((u32)nc); kb_ch('|'); kb_u((u32)k);
        { Cls*c=keytab_get(&dg,KB,kbp); c->cnt[g]++;
          if(!c->nwit[g]){ memcpy(c->wit[g],m,24); c->nwit[g]=(u8)NW; } } } }
    /* brute submask verification still applies (in-place) */
    { int bits[32];
      for(int s=0;s<NPOS;s++){ if(!(Gd[s]&0x80)) continue;
        const u32*m=&KM[(size_t)s*NW]; int t=Kd[s]; int nb=0;
        for(int p=0;p<N;p++) if(getbit(m,p)&&!getbit(Fmask,p)) bits[nb++]=p;
        for(long sub=0; sub<(1L<<nb); sub++){
          u32 sm[8]; memset(sm,0,sizeof sm);
          for(int w=0;w<NW;w++) sm[w]=Fmask[w];
          for(int b=0;b<nb;b++) if(sub>>b&1) setbit(sm,bits[b]);
          int id=findpos(sm); if(id<0){ bruteMissing++; continue; }
          Prof[(size_t)id*NSLOT+(t-TMIN)]--; submaskWork++; } }
      for(size_t i=0;i<(size_t)NPOS*NSLOT;i++) if(Prof[i]) bruteViol++; }
    FILE*o=fopen(outpath,"w");
    if(!o) die("open out");
    fprintf(o,"{\n \"impl\": \"c-keys-even-degen\",\n \"q\": %d,\n \"F\": [%d,%d,%d],\n",Q,Fp[0],Fp[1],Fp[2]);
    fprintf(o," \"cone_size\": %d,\n \"distinct_profiles\": %d,\n",NPOS,PT_n);
    fprintf(o," \"profile_vectors\": [");
    { u32 (*pv)[16]=calloc((size_t)PT_n,4*16);
      for(int h=0;h<PT_slots;h++) if(PT_occ[h])
        memcpy(pv[PT_id[h]],&PT_key[(size_t)h*NSLOT],4*(size_t)NSLOT);
      int first=1;
      for(int i=0;i<PT_n;i++){ fprintf(o,"%s[",first?"":", "); first=0;
        for(int j=0;j<NSLOT;j++) fprintf(o,"%s%u",j?",":"",pv[i][j]);
        fprintf(o,"]"); }
      fprintf(o,"],\n"); }
    fprintf(o," \"submask_work\": %lld,\n",submaskWork);
    fprintf(o," \"profile_bruteforce_violations\": %lld,\n",bruteViol);
    fprintf(o," \"profile_divisibility_violations\": %lld,\n",divViol);
    fprintf(o," \"degenerate_children_profile\": {");
    { int first=1;
      for(size_t c=0;c<dg.n;c++){
        fprintf(o,"%s\"",first?"":", "); first=0;
        for(size_t b=0;b<dg.a[c].len;b++) fputc(dg.arena[dg.a[c].off+b],o);
        fprintf(o,"\": {");
        int fg=1; for(int g=0;g<8;g++) if(dg.a[c].cnt[g]){
          fprintf(o,"%s\"%d\": %u",fg?"":", ",g,dg.a[c].cnt[g]); fg=0; }
        int anywit=0; for(int g=0;g<8;g++) if(dg.a[c].nwit[g]) anywit=1;
        if(anywit){ fprintf(o,", \"witness\": {");
          int fw=1;
          for(int g=0;g<8;g++) if(dg.a[c].nwit[g]){
            fprintf(o,"%s\"%d\": \"",fw?"":", ",g); fw=0;
            for(int w=0;w<dg.a[c].nwit[g];w++)
              fprintf(o,"%08x",__builtin_bswap32(dg.a[c].wit[g][w]));
            fprintf(o,"\""); }
          fprintf(o,"}"); }
        fprintf(o,"}"); }
      fprintf(o,"}\n}\n"); }
    fclose(o);
    fprintf(stderr,"degen: q=%d cone=%d work=%lld divViol=%lld bruteViol=%lld classes=%zu\n",
      Q,NPOS,submaskWork,divViol,bruteViol,dg.n);
    if(divViol||bruteViol||bruteMissing) return 4;
    return 0;
  }

  /* ---- sechist (lines at q<=11, formula check) ---- */
  int nlines=0; u32 *lm=NULL;
  if(Q<=11){ lm=malloc((size_t)Q*(Q+1)*NW*4);
    for(int s=0;s<Q;s++) for(int a=0;a<Q;a++){ u32 m[8]; memset(m,0,sizeof m);
      for(int x=0;x<Q;x++){ int y=gadd(gmul(x,s),a); setbit(m,x*Q+y); }
      memcpy(&lm[(size_t)nlines*NW],m,4*(size_t)NW); nlines++; }
    for(int x=0;x<Q;x++){ u32 m[8]; memset(m,0,sizeof m);
      for(int y=0;y<Q;y++) setbit(m,x*Q+y);
      memcpy(&lm[(size_t)nlines*NW],m,4*(size_t)NW); nlines++; }
    if(nlines!=Q*(Q+1)) die("line count"); }
  char hsK[20][64];
  for(int k=0;k<=MAXK;k++){ int h2=k*(k-1)/2, h1=k*(Q+1)-2*h2; int n=0;
    hsK[k][0]=0;
    if(h1) n+=sprintf(hsK[k]+n,"1:%d",h1);
    if(h2) n+=sprintf(hsK[k]+n,"%s2:%d",n?".":"",h2); }
  if(Q<=11){ for(int s=0;s<NPOS;s++){ const u32*m=&KM[(size_t)s*NW]; int k=Kd[s];
      int h[20]; memset(h,0,sizeof h);
      for(int li=0;li<nlines;li++){ int j=0;
        for(int w=0;w<NW;w++) j+=__builtin_popcount(m[w]&lm[(size_t)li*NW+w]);
        if(j) h[j]++; }
      char hs[64]; int n=0; hs[0]=0;
      for(int j=1;j<20;j++) if(h[j]) n+=sprintf(hs+n,"%s%d:%d",n?".":"",j,h[j]);
      if(strcmp(hs,hsK[k])) sechistMismatch++; } }
  fprintf(stderr,"sechist done\n");

  /* ---- key pass ---- */
  enum { NK=12 };
  KeyTab kt[NK]; KeyTab kbr; /* K3-mixed breakdown by (k,M) */
  int have_kbr = 1; (void)have_kbr;
  keytab_init(&kbr,1<<12);
  const char*names[NK]={"kM","E_kM_sechist","F_k_sechist","G_kM_sechist_childM",
    "H_kM_sechist_profile","I_kM_childProfile","J_kM_childM_childProfile",
    "K1_k_childProfile","K2_M_childProfile","K3_childProfile",
    "K4_kM_childProfileSet","K5_kM_childMP"};
  for(int i=0;i<NK;i++) keytab_init(&kt[i],1<<12);
  { u32 chP[160]; u32 chM[160]; u64 chMP[160]; u32 cand[8];
    for(int s=0;s<NPOS;s++){
      const u32*m=&KM[(size_t)s*NW]; int k=Kd[s]; int g=Gd[s]&7;
      u32 mid=Mid[s], pid=Pid[s];
      cands_of(m,cand);
      int nc=0;
      for(int p=0;p<N;p++){ if(!getbit(cand,p)) continue;
        u32 cm[8]; memset(cm,0,sizeof cm);
        for(int w=0;w<NW;w++) cm[w]=m[w];
        setbit(cm,p);
        int ch=findpos(cm); if(ch<0) die("child missing in key pass");
        chP[nc]=Pid[ch]; chM[nc]=Mid[ch];
        chMP[nc]=((u64)Mid[ch]<<32)|Pid[ch]; nc++; }
      if(nc>160) die("nc");
      isort_u32(chP,nc); isort_u32(chM,nc); isort_u64(chMP,nc);
      /* kM */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid);
      { Cls*c=keytab_get(&kt[0],KB,kbp); c->cnt[g]++;
        if(!c->nwit[g]){ memcpy(c->wit[g],m,24); c->nwit[g]=(u8)NW; } }
      /* E */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|'); kb_str(hsK[k]);
      { Cls*c=keytab_get(&kt[1],KB,kbp); c->cnt[g]++; }
      /* F */
      kb_begin(); kb_u(k); kb_ch('|'); kb_str(hsK[k]);
      { Cls*c=keytab_get(&kt[2],KB,kbp); c->cnt[g]++; }
      /* G */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|'); kb_str(hsK[k]); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u(chM[a]); }
      { Cls*c=keytab_get(&kt[3],KB,kbp); c->cnt[g]++; }
      /* H */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|'); kb_str(hsK[k]); kb_ch('|'); kb_u(pid);
      { Cls*c=keytab_get(&kt[4],KB,kbp); c->cnt[g]++;
        if(!c->nwit[g]){ memcpy(c->wit[g],m,24); c->nwit[g]=(u8)NW; } }
      /* I */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u(chP[a]); }
      { Cls*c=keytab_get(&kt[5],KB,kbp); c->cnt[g]++;
        if(!c->nwit[g]){ memcpy(c->wit[g],m,24); c->nwit[g]=(u8)NW; } }
      /* J / K5 */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u((u32)(chMP[a]>>32)); kb_ch(';'); kb_u((u32)chMP[a]); }
      { Cls*c=keytab_get(&kt[6],KB,kbp); c->cnt[g]++; }
      { Cls*c=keytab_get(&kt[11],KB,kbp); c->cnt[g]++; }
      /* K1 */
      kb_begin(); kb_u(k); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u(chP[a]); }
      { Cls*c=keytab_get(&kt[7],KB,kbp); c->cnt[g]++; }
      /* K2 */
      kb_begin(); kb_u(mid); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u(chP[a]); }
      { Cls*c=keytab_get(&kt[8],KB,kbp); c->cnt[g]++; }
      /* K3 */
      kb_begin();
      for(int a=0;a<nc;a++){ if(a) kb_ch(','); kb_u(chP[a]); }
      { Cls*c=keytab_get(&kt[9],KB,kbp); c->cnt[g]++;
        if(!c->nwit[g]){ memcpy(c->wit[g],m,24); c->nwit[g]=(u8)NW; }
        size_t k3idx=(size_t)(c-&kt[9].a[0]);
        kb_begin(); kb_u((u32)k3idx); kb_ch('|'); kb_u(k); kb_ch('|'); kb_u(mid);
        { Cls*b=keytab_get(&kbr,KB,kbp); b->cnt[g]++; } }
      /* K4 */
      kb_begin(); kb_u(k); kb_ch('|'); kb_u(mid); kb_ch('|');
      for(int a=0;a<nc;a++){ if(a&&(chP[a]!=chP[a-1])) kb_ch(','); if(!a||chP[a]!=chP[a-1]) kb_u(chP[a]); }
      { Cls*c=keytab_get(&kt[10],KB,kbp); c->cnt[g]++; } } }
  fprintf(stderr,"key pass done\n");

  /* ---- brute submask verification (in-place subtraction) ---- */
  { int bits[32];
    for(int s=0;s<NPOS;s++){ if(!(Gd[s]&0x80)) continue;
      const u32*m=&KM[(size_t)s*NW]; int t=Kd[s]; int nb=0;
      for(int p=0;p<N;p++) if(getbit(m,p)&&!getbit(Fmask,p)) bits[nb++]=p;
      if(nb>31) die("nb");
      for(long sub=0; sub<(1L<<nb); sub++){
        u32 sm[8]; memset(sm,0,sizeof sm);
        for(int w=0;w<NW;w++) sm[w]=Fmask[w];
        for(int b=0;b<nb;b++) if(sub>>b&1) setbit(sm,bits[b]);
        int id=findpos(sm); if(id<0){ bruteMissing++; continue; }
        Prof[(size_t)id*NSLOT+(t-TMIN)]--; submaskWork++; } }
    for(size_t i=0;i<(size_t)NPOS*NSLOT;i++) if(Prof[i]) bruteViol++; }
  fprintf(stderr,"brute done work=%lld viol=%lld\n",submaskWork,bruteViol);

  /* ---- output ---- */
  FILE*o=fopen(outpath,"w");
  if(!o) die("open out");
  fprintf(o,"{\n \"impl\": \"c-keys-even\",\n \"q\": %d,\n \"F\": [%d,%d,%d],\n",Q,Fp[0],Fp[1],Fp[2]);
  fprintf(o," \"cone_size\": %d,\n",NPOS);
  int maxg=0; for(int s=0;s<NPOS;s++){ int g=Gd[s]&7; if(g>maxg)maxg=g; }
  fprintf(o," \"max_g\": %d,\n",maxg);
  fprintf(o," \"cone_maximal_counts\": {");
  { long long mc[20]={0}; int first=1;
    for(int s=0;s<NPOS;s++) if(Gd[s]&0x80) mc[Kd[s]]++;
    for(int t=0;t<20;t++) if(mc[t]){ fprintf(o,"%s\"%d\": %lld",first?"":", ",t,mc[t]); first=0; }
    fprintf(o,"},\n"); }
  fprintf(o," \"positions_by_k_g\": {");
  { long long kg[20][8]; memset(kg,0,sizeof kg); int first=1;
    for(int s=0;s<NPOS;s++){ int g=Gd[s]&7; kg[Kd[s]][g]++; }
    for(int k=0;k<20;k++){ int any=0; for(int g=0;g<8;g++) if(kg[k][g]) any=1;
      if(!any) continue;
      fprintf(o,"%s\"%d\": {",first?"":", ",k); first=0;
      int fg=1; for(int g=0;g<8;g++) if(kg[k][g]){
        fprintf(o,"%s\"%d\": %lld",fg?"":", ",g,kg[k][g]); fg=0; }
      fprintf(o,"}"); }
    fprintf(o,"},\n"); }
  fprintf(o," \"submask_work\": %lld,\n",submaskWork);
  fprintf(o," \"profile_divisibility_violations\": %lld,\n",divViol);
  fprintf(o," \"profile_bruteforce_violations\": %lld,\n",bruteViol);
  fprintf(o," \"profile_bruteforce_missing\": %lld,\n",bruteMissing);
  fprintf(o," \"sechist_formula_mismatches\": %lld,\n",sechistMismatch);
  fprintf(o," \"uniform_parity_violations\": %lld,\n",parityViol);
  fprintf(o," \"distinct_profiles\": %d,\n \"distinct_M\": %d,\n",PT_n,MT_n);
  fprintf(o," \"M_bitmasks\": [");
  { int first=1; for(int i=0;i<MT_n;i++){ fprintf(o,"%s%d",first?"":", ",MT_mask[i]); first=0; }
    fprintf(o,"],\n"); }
  fprintf(o," \"profile_vectors\": [");
  { u32 (*pv)[16]=calloc((size_t)PT_n,4*16);
    for(int h=0;h<PT_slots;h++) if(PT_occ[h])
      memcpy(pv[PT_id[h]],&PT_key[(size_t)h*NSLOT],4*(size_t)NSLOT);
    int first=1;
    for(int i=0;i<PT_n;i++){ fprintf(o,"%s[",first?"":", "); first=0;
      for(int j=0;j<NSLOT;j++) fprintf(o,"%s%u",j?",":"",pv[i][j]);
      fprintf(o,"]"); }
    fprintf(o,"],\n"); }
  fprintf(o," \"K3_mixed_kM_breakdown\": {");
  { int first=1;
    for(size_t c=0;c<kt[9].n;c++){ int ng=0;
      for(int g=0;g<8;g++) if(kt[9].a[c].cnt[g]) ng++;
      if(ng<=1) continue;
      /* find breakdown entries with this k3 index: encoded as "<idx>|" prefix */
      for(size_t b=0;b<kbr.n;b++){
        char buf[32]; size_t bl=0; u32 v=(u32)c;
        { char t[12]; int n2=0; while(v){t[n2++]=(char)('0'+v%10); v/=10;}
          if(!n2)t[n2++]='0'; while(n2)buf[bl++]=t[--n2]; }
        buf[bl++]='|';
        if(kbr.a[b].len>bl && !memcmp(kbr.arena+kbr.a[b].off,buf,bl)){
          fprintf(o,"%s\"",first?"":", "); first=0;
          for(size_t z=0;z<kbr.a[b].len;z++) fputc(kbr.arena[kbr.a[b].off+z],o);
          fprintf(o,"\": {");
          int fg=1; for(int g=0;g<8;g++) if(kbr.a[b].cnt[g]){
            fprintf(o,"%s\"%d\": %u",fg?"":", ",g,kbr.a[b].cnt[g]); fg=0; }
          fprintf(o,"}"); } } }
    fprintf(o,"},\n"); }
  fprintf(o," \"results\": {\n");
  for(int i=0;i<NK;i++){
    long long mixedPos=0; int mixedCls=0;
    for(size_t c=0;c<kt[i].n;c++){ int ng=0; long long tot=0;
      for(int g=0;g<8;g++) if(kt[i].a[c].cnt[g]){ng++;tot+=kt[i].a[c].cnt[g];}
      if(ng>1){mixedCls++;mixedPos+=tot;} }
    fprintf(o,"  \"%s\": {\"classes\": %zu, \"mixed_classes\": %d, \"mixed_positions\": %lld",
      names[i],kt[i].n,mixedCls,mixedPos);
    if(mixedCls && mixedCls<=64){
      fprintf(o,", \"mixed_detail\": {");
      int first=1;
      for(size_t c=0;c<kt[i].n;c++){ int ng=0;
        for(int g=0;g<8;g++) if(kt[i].a[c].cnt[g]) ng++;
        if(ng<=1) continue;
        fprintf(o,"%s\"",first?"":", ");
        if(i==0){ const char*s=kt[i].arena+kt[i].a[c].off;
          int k=atoi(s); const char*bar=strchr(s,'|'); u16 M=MT_mask[atoi(bar+1)];
          char ms[64]; mstr_of(ms,M); fprintf(o,"%d|%s",k,ms); }
        else for(size_t b=0;b<kt[i].a[c].len;b++){ char ch=kt[i].arena[kt[i].a[c].off+b];
          fputc(ch,o); }
        fprintf(o,"\": {");
        int fg=1; for(int g=0;g<8;g++) if(kt[i].a[c].cnt[g]){
          fprintf(o,"%s\"%d\": %u",fg?"":", ",g,kt[i].a[c].cnt[g]); fg=0; }
        int anywit=0; for(int g=0;g<8;g++) if(kt[i].a[c].nwit[g]) anywit=1;
        if(anywit){ fprintf(o,", \"witness\": {");
          int fw=1;
          for(int g=0;g<8;g++) if(kt[i].a[c].nwit[g]){
            fprintf(o,"%s\"%d\": \"",fw?"":", ",g); fw=0;
            for(int w=0;w<kt[i].a[c].nwit[g];w++)
              fprintf(o,"%08x",__builtin_bswap32(kt[i].a[c].wit[g][w]));
            fprintf(o,"\""); }
          fprintf(o,"}"); }
        fprintf(o,"}"); first=0; }
      fprintf(o,"}");
    }
    fprintf(o,"}%s\n",i+1<NK?",":"");
  }
  fprintf(o," },\n");
  /* signature_g with published M-string keys, sorted */
  fprintf(o," \"signature_g\": {\n");
  { /* collect (k, mid, gcounts) then print sorted by "k|Mstr" */
    Ent *e=malloc(kt[0].n*sizeof(Ent));
    for(size_t c=0;c<kt[0].n;c++){ const char*s=kt[0].arena+kt[0].a[c].off;
      int k=atoi(s); const char*bar=strchr(s,'|'); int mid=atoi(bar+1);
      e[c].k=k; e[c].M=MT_mask[mid]; memcpy(e[c].cnt,kt[0].a[c].cnt,sizeof e[c].cnt); }
    qsort(e,kt[0].n,sizeof(Ent),cmpent);
    int first=1;
    for(size_t c=0;c<kt[0].n;c++){ int any=0;
      for(int g=0;g<8;g++) if(e[c].cnt[g]) any=1;
      if(!any) continue;
      fprintf(o,"%s  \"%d|",first?"":",\n  ",e[c].k); first=0;
      { u16 M=e[c].M; int f1=1;
        for(int t=0;t<16;t++) if(M>>t&1){ fprintf(o,"%s%d",f1?"":".",t); f1=0; } }
      fprintf(o,"\": {");
      int fg=1; for(int g=0;g<8;g++) if(e[c].cnt[g]){
        fprintf(o,"%s\"%d\": %u",fg?"":", ",g,e[c].cnt[g]); fg=0; }
      fprintf(o,"}"); }
    fprintf(o,"\n },\n");
    /* mixed signatures from sorted ents */
    fprintf(o," \"mixed_signatures\": [");
    { int fw=1;
      for(size_t c=0;c<kt[0].n;c++){ int ng=0;
        for(int g=0;g<8;g++) if(e[c].cnt[g]) ng++;
        if(ng>1){ fprintf(o,"%s\"%d|",fw?"":", ",e[c].k); fw=0;
          u16 M=e[c].M; int f1=1;
          for(int t=0;t<16;t++) if(M>>t&1){ fprintf(o,"%s%d",f1?"":".",t); f1=0; }
          fprintf(o,"\""); } }
      fprintf(o,"]\n"); }
    free(e); }
  fprintf(o,"}\n");
  fclose(o);
  fprintf(stderr,"q=%d cone=%d maxg=%d work=%lld divViol=%lld bruteViol=%lld miss=%lld sechistMismatch=%lld\n",
    Q,NPOS,maxg,submaskWork,divViol,bruteViol,bruteMissing,sechistMismatch);
  if(divViol||bruteViol||bruteMissing||(Q<=11&&sechistMismatch)) return 4;
  return 0;
}
