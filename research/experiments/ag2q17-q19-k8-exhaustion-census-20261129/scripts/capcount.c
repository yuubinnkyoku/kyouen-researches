/* Fixed-triangle cap census in AG(2,q), q prime: counts, for each depth d,
   the number of d-caps containing F = {(0,0),(1,0),(0,1)}. DFS with pure
   collinearity pruning (no completion masks) - independent of ecc.
   usage: capcount q dmax   (counts depths 3..dmax inclusive)
   Rebuild: zig cc 0.13.0 -O2. Note (disclosed in README): the first in-session
   build lacked the dmax stop and enumerated beyond dmax; it was killed, fixed
   (dmax_g stop), rebuilt and rerun before any census number was recorded. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q,n;
static int px[1024],py[1024];
static int cand[1024],ncand;
static int S[64];
static long long cnt[64];
static int dmax_g;
static void dfs(int depth,int lo){
  if(depth>dmax_g) return;
  cnt[depth]++;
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
    S[depth]=p;
    dfs(depth+1,a+1);
    S[depth]=-1;
  }
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: capcount q dmax\n"); return 2; }
  q=atoi(argv[1]); int dmax=atoi(argv[2]);
  n=q*q;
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
  fprintf(stderr,"q=%d ncand=%d\n",q,ncand);
  dmax_g=dmax; memset(cnt,0,sizeof cnt);
  for(int i=0;i<3;i++) S[i]=F[i];
  dfs(3,0);
  for(int d=3;d<=dmax;d++) printf("%d %lld\n",d,cnt[d]);
  return 0;
}
