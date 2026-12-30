#define P44_PERM_LIBRARY_ONLY
#include "permuted.cpp"
template<int R>U transfer(const Case&c,int m){
 if constexpr(!R)return pq<0>(c,m);
 if(c.n<16)return pq<0>(c,m);
 if constexpr(R==1)return pq<3>(c,m);else return pq<2>(c,m);
}
int main(int argc,char**){
 int n;std::cin>>n;assert(n==36);std::vector<Case> cs;unsigned use=0;
 for(int i=0;i<n;++i){int s,k,m;std::cin>>s>>k>>m;assert(std::cin&&s>=0&&s<3&&k>=1&&k<=20&&m>=0);Case c{s,k,{}};while(m--){W e;std::cin>>e;assert(std::cin&&e<(1u<<k)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}
 aud44(c);for(int m=0;m<3;++m){auto z=bench<0>(c,m);assert(z==transfer<0>(c,m)&&z==transfer<1>(c,m)&&z==transfer<2>(c,m));}use+=c.n>=16;cs.push_back(c);}
 std::cout<<"cases "<<n<<" threshold_hits "<<use<<" safe "<<states<<" arcs "<<arcs<<" OK\n";if(argc>1)return 0;
 std::cout<<std::fixed<<std::setprecision(3)<<"suite mode us[base policyNoLift policyLift] paired[base/policyNoLift base/policyLift policyNoLift/policyLift]\n";
 for(int s=0;s<4;++s)for(int m=0;m<3;++m){std::array<int,3> order={0,1,2};std::vector<double> t[6];
 for(int j=0;j<48;++j){double d[3];for(int r:order){auto start=Clock::now();for(int it=0;it<4;++it)for(auto &c:cs)if(s==3||c.suite==s)sink^=r==0?transfer<0>(c,m):r==1?transfer<1>(c,m):transfer<2>(c,m);d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/4.;t[r].push_back(d[r]);}
 t[3].push_back(d[0]/d[1]);t[4].push_back(d[0]/d[2]);t[5].push_back(d[1]/d[2]);std::next_permutation(order.begin(),order.end());}
 std::cout<<s<<" "<<m;for(auto &v:t)std::cout<<" "<<med(v);std::cout<<"\n";}
 return 0;
}
