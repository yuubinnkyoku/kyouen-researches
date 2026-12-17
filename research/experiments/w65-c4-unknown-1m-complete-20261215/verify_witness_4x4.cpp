// Second, structurally different check of a p=2207 witness.
// Four points (x, y) are concyclic or collinear iff the 4x4 determinant with
// rows (x, y, x^2+y^2, 1) vanishes.  Evaluated exactly with 128-bit integers
// by fraction-free elimination (no division), unlike verify_witness_det.cpp
// which uses the translated 3x3 determinant.
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using I = __int128_t;
static int P;
static std::vector<long long> Y;
static bool zero4(const int* q){
  I m[4][4];
  for(int r=0;r<4;++r){
    long long x=q[r], y=Y[q[r]];
    m[r][0]=x; m[r][1]=y; m[r][2]=x*x+y*y; m[r][3]=1;
  }
  I sign=1;
  for(int c=0;c<4;++c){
    int piv=-1;
    for(int r=c;r<4;++r) if(m[r][c]!=0){ piv=r; break; }
    if(piv<0) return true;
    if(piv!=c){ for(int k=0;k<4;++k){ I t=m[c][k]; m[c][k]=m[piv][k]; m[piv][k]=t; } sign=-sign; }
    for(int r=c+1;r<4;++r){
      if(m[r][c]==0) continue;
      for(int k=c+1;k<4;++k) m[r][k]=m[r][k]*m[c][c]-m[c][k]*m[r][c];
      m[r][c]=0;
      // keep magnitudes bounded
      I g=0;
      for(int k=c+1;k<4;++k){ I v=m[r][k]<0?-m[r][k]:m[r][k]; if(v) { if(!g) g=v; else { while(v){ I t=g%v; g=v; v=t; } } } }
      if(g>1) for(int k=c+1;k<4;++k) m[r][k]/=g;
    }
  }
  return m[3][3]==0;
}
int main(int argc,char**argv){
  if(argc!=3){ std::fprintf(stderr,"usage: %s p points.txt\n",argv[0]); return 2; }
  P=std::atoi(argv[1]);
  FILE* f=std::fopen(argv[2],"r");
  std::vector<int> S; int t;
  while(std::fscanf(f,"%d",&t)==1) S.push_back(t);
  std::fclose(f);
  Y.assign(P,0); for(int i=0;i<P;++i) Y[i]=1LL*i*i%P;
  std::set<int> in(S.begin(),S.end());
  long long cand=0, bad=0;
  for(size_t a=0;a<S.size();++a)for(size_t b=a+1;b<S.size();++b)for(size_t c=b+1;c<S.size();++c){
    long long s=(long long)S[a]+S[b]+S[c];
    int l=(int)((P-(s%P))%P);
    if(!in.count(l) || l<=S[c]) continue;
    ++cand;
    int q[4]={S[a],S[b],S[c],l};
    if(zero4(q)){ ++bad; if(bad<=5) std::printf("forbidden %d %d %d %d\n",q[0],q[1],q[2],q[3]); }
  }
  std::printf("p=%d size=%zu candidates=%lld forbidden_4x4=%lld\n",P,S.size(),cand,bad);
  return bad==0?0:1;
}
