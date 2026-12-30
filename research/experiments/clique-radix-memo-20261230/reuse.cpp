// Same geometry objects reused across repeated independent solves; timed full reset + query, construction excluded.
#define P46_LIBRARY_ONLY
#include "clique.cpp"
#include <memory>
template<int R>using Data=std::vector<std::unique_ptr<Flat<R>>>;
template<int R>U run(Data<R>&data,int mode){U z=0;for(auto& p:data){if constexpr(R==1)std::fill(p->slots.begin(),p->slots.end(),0u);else std::fill(p->v.begin(),p->v.end(),255);z=z*131u+p->result(mode);}return z;}
int main(){int n;std::cin>>n;assert(n>0);Data<0>d;Data<1>b;Data<2>c;
 for(int x=0;x<n;++x){int g,k,h;std::cin>>g>>k>>h;assert(std::cin&&k>=1&&k<=20&&h>=0);Case z{g,k,{}};while(h--){W e;std::cin>>e;assert(std::cin&&e<(1u<<k)&&__builtin_popcount(e)>=2);z.edges.push_back(e);}d.emplace_back(new Flat<0>(z));b.emplace_back(new Flat<1>(z));c.emplace_back(new Flat<2>(z));}
 for(int m:{0,2}){auto z=run(d,m);assert(z==run(b,m)&&z==run(c,m));std::array<int,3>o={0,1,2};std::vector<double> t[5];
 for(int j=0;j<96;j++){double v[3];for(int r:o){auto s=Clock::now();for(int it=0;it<4;it++)sink^=r==0?run(d,m):r==1?run(b,m):run(c,m);v[r]=std::chrono::duration<double,std::micro>(Clock::now()-s).count()/4;t[r].push_back(v[r]);}t[3].push_back(v[0]/v[2]);t[4].push_back(v[1]/v[2]);std::next_permutation(o.begin(),o.end());}
 std::cout<<std::fixed<<std::setprecision(3)<<"reuse all "<<m<<" us[subset,bounded,clique] paired[subset/clique,bounded/clique]";for(auto&v:t)std::cout<<" "<<med(v);std::cout<<"\n";}
}
