#include "common.hpp"
#include <ctime>
static PG& P=pg();
static int chosen[12];
static Mask73 blocked[12];
static long long nodeCount[12];
static long long totalHyperovals=0;
static FILE* out;
static void dfs(int depth){
  if(depth==10){
    totalHyperovals++;
    unsigned char buf[10];
    for(int i=0;i<10;i++) buf[i]=(unsigned char)chosen[i];
    fwrite(buf,1,10,out);
    return;
  }
  nodeCount[depth]++;
  int start = depth? chosen[depth-1]+1 : 0;
  Mask73& cur = blocked[depth];
  for(int p=start;p<73;p++){
    if(cur.test(p)) continue;
    Mask73& nxt = blocked[depth+1];
    nxt = cur;
    nxt.set(p);
    for(int i=0;i<depth;i++){
      int L=P.pairLine[p][chosen[i]];
      for(int k=0;k<9;k++) nxt.set(P.linePts[L][k]);
    }
    chosen[depth]=p;
    dfs(depth+1);
  }
}
int main(int argc,char**argv){
  out = fopen(argv[1],"wb");
  clock_t t0=clock();
  dfs(0);
  double secs = (double)(clock()-t0)/CLOCKS_PER_SEC;
  fclose(out);
  fprintf(stdout,"hyperovals=%lld\nwall_s=%.1f\n", totalHyperovals, secs);
  for(int d=0;d<10;d++) fprintf(stdout,"nodes[%d]=%lld\n", d, nodeCount[d]);
  return 0;
}
