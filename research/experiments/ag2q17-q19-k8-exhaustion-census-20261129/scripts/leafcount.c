/* Independent fixed-triangle k-cap leaf counter: order-free combination
   enumeration over the candidates (points on no F-line), collinearity checked
   incrementally on insertion. Counts exactly the same set as ecc leaves
   (k-caps containing F) by a different traversal. usage: leafcount q k */
#include <stdio.h>
#include <stdlib.h>
static int q,n,k;
static int px[1024],py[1024];
static int cand[1024],ncand;
static int S[64];
static long long leaves=0;
static void rec(int depth,int lo){
  if(depth==k){ leaves++; return; }
  for(int a=lo;a<ncand;a++){
    int p=cand[a]; int ok=1;
    for(int i=0;i<depth&&ok;i++)
      for(int j=i+1;j<depth;j++){
        int bi=S[i],bj=S[j];
        int d1x=(px[p]-px[bi]+q)%q,d1y=(py[p]-py[bi]+q)%q;
        int d2x=(px[p]-px[bj]+q)%q,d2y=(py[p]-py[bj]+q)%q;
        long long cr=(long long)d1x*d2y-(long long)d2x*d1y;
        if(((cr%q)+q)%q==0){ ok=0; break; }
      }
    if(!ok) continue;
    S[depth]=p; rec(depth+1,a+1); S[depth]=-1;
  }
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: leafcount q k\n"); return 2; }
  q=atoi(argv[1]); k=atoi(argv[2]); n=q*q;
  for(int y=0;y<q;y++)for(int x=0;x<q;x++){ int i=y*q+x; px[i]=x; py[i]=y; }
  int F[3]={0,1,q};
  for(int p=0;p<n;p++){
    int on=0;
    for(int s=0;s<3;s++){
      int a=F[s],b=F[(s+1)%3];
      int dx=(px[b]-px[a]+q)%q,dy=(py[b]-py[a]+q)%q;
      int ex=(px[p]-px[a]+q)%q,ey=(py[p]-py[a]+q)%q;
      long long cr=(long long)dx*ey-(long long)ex*dy;
      if(((cr%q)+q)%q==0){ on=1; break; }
    }
    if(!on) cand[ncand++]=p;
  }
  fprintf(stderr,"q=%d k=%d ncand=%d\n",q,k,ncand);
  for(int i=0;i<3;i++) S[i]=F[i];
  rec(3,0);
  printf("LEAVES %lld\n",leaves);
  return 0;
}
