/* Exhaustive existence test for complete k-caps in AG(2,q) containing fixed
   triangle F = {(0,0),(1,0),(0,1)}, q prime. Point index i = y*q + x.
   Any cap of size>=3 contains a triangle; AGL(2,q) maps that triangle to F,
   so if no complete k-cap contains F, no complete k-cap exists at all.
   usage: ./ecc q k [maxwitness] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int q,k,n,W;
static int px[1024],py[1024];
static uint64_t covered[16],capbits[16];
static int cand[1024],ncand;
static int S[64];
static long long leaves=0,completefound=0;
static int maxwit=5;
static inline void setbit(uint64_t*b,int i){ b[i>>6] |= 1ULL<<(i&63); }
static void report(void){
  printf("WITNESS"); for(int i=0;i<k;i++) printf(" %d",S[i]);
  printf("\n"); fflush(stdout);
}
static void leaf_check(void){
  leaves++;
  static uint64_t full[16]; static int init=0;
  if(!init){ memset(full,0,sizeof full); for(int i=0;i<n;i++) setbit(full,i); init=1; }
  for(int w=0;w<W;w++){
    uint64_t un = ~(covered[w]|capbits[w]) & full[w];
    if(un){ return; }
  }
  completefound++;
  report();
  if(completefound>=maxwit){ printf("DONE maxwitness reached\n"); exit(0); }
}
static void add_line(int p,int b,int sign){
  int dx=(px[p]-px[b]+q)%q, dy=(py[p]-py[b]+q)%q;
  if(dx==0){ for(int y=0;y<q;y++){ int t=y*q+px[p]; if(t!=p&&t!=b){ if(sign>0) setbit(covered,t); else covered[t>>6]&=~(1ULL<<(t&63)); } } }
  else {
    long long ex=q-2,r=1,b2=dx;
    while(ex){ if(ex&1) r=r*b2%q; b2=b2*b2%q; ex>>=1; }
    int m=(int)(dy%q*r%q);
    int bb=(py[p]-(int)((long long)m*px[p]%q)+q)%q;
    for(int x=0;x<q;x++){ int t=((m*x+bb)%q)*q+x; if(t!=p&&t!=b){ if(sign>0) setbit(covered,t); else covered[t>>6]&=~(1ULL<<(t&63)); } } }
}
static void dfs(int depth,int lo){
  if(depth==k){ leaf_check(); return; }
  for(int a=lo;a<ncand;a++){
    int p=cand[a];
    int ok=1;
    for(int i=0;i<depth&&ok;i++)
      for(int j=i+1;j<depth;j++){
        int bi=S[i],bj=S[j];
        int d1x=(px[p]-px[bi]+q)%q,d1y=(py[p]-py[bi]+q)%q;
        int d2x=(px[p]-px[bj]+q)%q,d2y=(py[p]-py[bj]+q)%q;
        int64_t cr=(int64_t)d1x*d2y-(int64_t)d2x*d1y;
        if(((cr%q)+q)%q==0){ ok=0; break; }
      }
    if(!ok) continue;
    S[depth]=p; setbit(capbits,p);
    uint64_t saved[16]; memcpy(saved,covered,sizeof(uint64_t)*W);
    for(int i=0;i<depth;i++) add_line(p,S[i],1);
    dfs(depth+1,a+1);
    memcpy(covered,saved,sizeof(uint64_t)*W);
    capbits[p>>6]&=~(1ULL<<(p&63));
    S[depth]=-1;
  }
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: ecc q k [maxwitness]\n"); return 2; }
  q=atoi(argv[1]); k=atoi(argv[2]);
  if(argc>3) maxwit=atoi(argv[3]);
  n=q*q; W=(n+63)/64;
  memset(covered,0,sizeof covered); memset(capbits,0,sizeof capbits);
  for(int y=0;y<q;y++)for(int x=0;x<q;x++){ int i=y*q+x; px[i]=x; py[i]=y; }
  int F[3]={0,1,q};
  for(int i=0;i<3;i++){ S[i]=F[i]; setbit(capbits,F[i]); }
  for(int p=0;p<n;p++){
    int on=0;
    for(int s=0;s<3;s++){
      int a=F[s],b=F[(s+1)%3];
      int dx=(px[b]-px[a]+q)%q,dy=(py[b]-py[a]+q)%q;
      int ex=(px[p]-px[a]+q)%q,ey=(py[p]-py[a]+q)%q;
      int64_t cr=(int64_t)dx*ey-(int64_t)ex*dy;
      if(((cr%q)+q)%q==0){ on=1; break; }
    }
    if(!on) cand[ncand++]=p;
  }
  fprintf(stderr,"q=%d k=%d ncand=%d\n",q,k,ncand);
  for(int s=0;s<3;s++) add_line(F[s],F[(s+1)%3],1);
  dfs(3,0);
  printf("EXHAUSTED leaves=%lld complete=%lld\n",leaves,completefound);
  return 0;
}
