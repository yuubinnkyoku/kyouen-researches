// Reuse exactly the audited implementations. Only this file instantiates the reordered benchmark.
#define P44_LIBRARY_ONLY
#include "compare.cpp"
#include "perm.inc"
template<int R> U pq(const Case &c,int mode){
 Perm p(c);
 auto go=[&](auto &x){
   auto ask=[&](W b){if constexpr(R==0)return x.lazy(b,x.full,b);else return x.ask(b);};
   U v=0;if(mode!=1)v=U(ask(0))<<c.n;
   if(mode)for(int old=0;old<c.n;++old)v|=U(ask(1u<<p.q[old]))<<old;
   return v;
 };
 if constexpr(R==0){Inc x(p.c);return go(x);}
 if constexpr(R==1){Lift<false,true> x(p.c);return go(x);}
 if constexpr(R==2){Bounded<true> x(p.c);return go(x);}
 if constexpr(R==3){Bounded<false> x(p.c);return go(x);}
}
#ifndef P44_PERM_LIBRARY_ONLY
int main(int argc,char**){
 int n;std::cin>>n;std::vector<Case> cs;
 for(int i=0;i<n;++i){int s,k,m;std::cin>>s>>k>>m;assert(std::cin&&s>=0&&s<3&&k>=1&&k<=20&&m>=0);Case c{s,k,{}};
 while(m--){W e;std::cin>>e;assert(std::cin&&e<(1u<<k)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}cs.push_back(c);
 for(int mode=0;mode<3;++mode){auto z=bench<0>(c,mode);assert(z==pq<0>(c,mode)&&z==pq<1>(c,mode)&&z==pq<2>(c,mode)&&z==pq<3>(c,mode));}}
 if(argc>1)return 0;
 std::cout<<std::fixed<<std::setprecision(3)<<"suite mode us[K8125 permDenseLift permBoundLift permBoundNoLift] paired[K8125/permDenseLift K8125/permBoundLift K8125/permBoundNoLift permBoundNoLift/permBoundLift]\n";
 for(int s=0;s<3;++s)for(int m=0;m<3;++m){std::array<int,4> order={0,1,2,3};std::vector<double> t[8];
 for(int j=0;j<48;++j){double d[4];
 for(int r:order){auto start=Clock::now();for(int it=0;it<4;++it)for(auto &c:cs)if(c.suite==s)
   sink^=r==0?pq<0>(c,m):r==1?pq<1>(c,m):r==2?pq<2>(c,m):pq<3>(c,m);
 d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/4.;t[r].push_back(d[r]);}
 t[4].push_back(d[0]/d[1]);t[5].push_back(d[0]/d[2]);t[6].push_back(d[0]/d[3]);t[7].push_back(d[3]/d[2]);std::next_permutation(order.begin(),order.end());}
 std::cout<<s<<" "<<m;for(auto &v:t)std::cout<<" "<<med(v);std::cout<<"\n";}
 return 0;
}
#endif
