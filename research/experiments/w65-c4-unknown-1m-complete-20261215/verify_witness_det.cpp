// Independent verification of a p=2207 safe-set witness, no edge list.
// Points are (t, t^2 mod p) as integer lattice points. Four points are
// concyclic or collinear iff the exact integer 3x3 determinant (translated
// by the 4th point, using x and x^2 mod p) vanishes. A necessary condition is
// sum(t) == 0 (mod p), proven from the Vandermonde identity, so it is used
// only as a filter; the determinant is then evaluated exactly in 128-bit.
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using I = __int128_t;
static int P;
static std::vector<long long> Y;
static I det(int i,int j,int k,int l){
  int q[4]={i,j,k,l}; I x[3],z[3],n[3];
  for(int m=0;m<3;++m){ x[m]=q[m]-q[3]; z[m]=Y[q[m]]-Y[q[3]]; n[m]=x[m]*x[m]+z[m]*z[m]; }
  return x[0]*(z[1]*n[2]-n[1]*z[2]) - z[0]*(x[1]*n[2]-n[1]*x[2]) + n[0]*(x[1]*z[2]-z[1]*x[2]);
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
  long long checked=0, forbidden=0;
  for(size_t a=0;a<S.size();++a)for(size_t b=a+1;b<S.size();++b)for(size_t c=b+1;c<S.size();++c){
    long long s=(long long)S[a]+S[b]+S[c];
    int l=(int)((P-(s%P))%P);
    if(!in.count(l) || l<=S[c]) continue;
    ++checked;
    if(det(S[a],S[b],S[c],l)==0){ ++forbidden; if(forbidden<=5) std::printf("forbidden: %d %d %d %d\n",S[a],S[b],S[c],l); }
  }
  std::printf("p=%d size=%zu contains_0=%d quadruples_with_sum0_in_set=%lld forbidden=%lld\n",
              P,S.size(),in.count(0)?1:0,checked,forbidden);
  return forbidden==0?0:1;
}
