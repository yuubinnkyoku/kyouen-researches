// Five-route matched layout ablation.
#define P46_LIBRARY_ONLY
#include "clique.cpp"

template<int R>U route(const Case&c,int m){
 if constexpr(R==0)return bench46<1>(c,m);
 if constexpr(R==1)return bench46<3>(c,m);
 if constexpr(R==2)return flat<0>(c,m);
 if constexpr(R==3)return flat<1>(c,m);
 if constexpr(R==4)return flat<2>(c,m);
}
int main(int argc,char**argv){int n;std::cin>>n;assert(n>0);std::vector<Case>cs;Count cnt[3];
 for(int i=0;i<n;i++){int s,k,m;std::cin>>s>>k>>m;assert(std::cin&&s>=0&&s<3&&k>=1&&k<=20&&m>=0);Case c{s,k,{}};while(m--){W e;std::cin>>e;assert(std::cin&&e<(1u<<k)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}check(c,cnt[s]);cs.push_back(c);}for(auto& a:cnt)st(a);
 if(argc>1)return 0;
 std::cout<<std::fixed<<std::setprecision(3)<<"# group mode us[policy44 nestedClique flatSubset flatBound flatClique] paired[policy44/flatClique nestedClique/flatClique flatSubset/flatClique flatBound/flatClique policy44/flatBound]\n";
 for(int g=0;g<4;g++)for(int m:{0,2}){std::array<int,5> order{0,1,2,3,4};std::vector<double> t[10];
 do{double d[5];for(int r:order){auto start=Clock::now();for(int it=0;it<4;it++)for(auto&c:cs)if(g==3||c.suite==g){switch(r){case 0:sink^=route<0>(c,m);break;case 1:sink^=route<1>(c,m);break;case 2:sink^=route<2>(c,m);break;case 3:sink^=route<3>(c,m);break;case 4:sink^=route<4>(c,m);break;}}d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/4.;t[r].push_back(d[r]);}
 for(int r=0;r<4;r++)t[5+r].push_back(d[r]/d[4]);t[9].push_back(d[0]/d[3]);
 }while(std::next_permutation(order.begin(),order.end()));std::cout<<g<<" "<<m;for(auto&v:t)std::cout<<" "<<med(v);std::cout<<"\n";}
}
