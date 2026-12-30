#define main bench_main
#include "bench.cpp"
#undef main
int main(int argc,char**argv){for(int file=1;file<argc;file++){ifstream f(argv[file]);int nb;f>>nb;for(int k=0;k<nb;k++){int group,n,m;f>>group>>n>>m;Board b{n,V(m)};for(U&e:b.E)f>>e;Raw r(b);r.g(0);vector<pair<U,int>> v(r.mm.begin(),r.mm.end());sort(v.begin(),v.end());for(auto [s,g]:v)cout<<file<<" "<<k<<" "<<s<<" "<<g<<"\n";}}}
