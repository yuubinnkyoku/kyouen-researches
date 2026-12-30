#include "k8122_subset.inc"
#include <numeric>
static const std::vector<int>* oracle=nullptr;
struct Stats{uint64_t miss=0,seed=0,used=0,hit=0,store=0,vis=0;};
template<bool Count,bool Rev> struct Lift: Inc{
 Stats st;
 Lift(const Case& c):Inc(c){}
 int rec(W s,W pa,W b){
  auto &v=memo[s]; if(v!=255){
   if constexpr(Count){++st.hit;if(v==2){++st.used;v=1;}}
   return !!v;
  }
  if constexpr(Count)++st.miss;
  W a=b?next(s,pa,b,__builtin_ctz(b)):full;
  for(W m=a;m;m&=m-1){W d=m&-m;if(!rec(s|d,a,d))return v=1;}
  if constexpr(Rev){for(W m=s^b;m;m&=m-1){
      W p=s^(m&-m);auto &x=memo[p];
      if constexpr(Count){assert((*oracle)[p]>0);++st.store;if(x==255){++st.seed;x=2;}else assert(x!=0);}
      else x=1;
  }}
  return v=0;
 }
 int ask(W s){
  // Non-spine external query: b=s for singleton; no caller will mark its parent. Explicit root lift.
  int z=rec(s,full,s);if constexpr(Rev)if(s&&!z){
      if constexpr(Count){++st.store;if(memo[0]==255){memo[0]=2;++st.seed;}else assert(memo[0]!=0);}
      else memo[0]=1;
  }
  return z;
 }
 U query(int n,int mode){U v=0;if(mode!=1)v=U(ask(0))<<n;if(mode)for(int j=0;j<n;++j)v|=U(ask(1u<<j))<<j;return v;}
};
// Same pair/higher compilation as Inc, but use a fixed bound on memo bytes (all suites, even tiny n).
// Empty=0; valid entry packs exact (occupancy+1)<<1 and Boolean result.
template<bool Rev,bool Count=false> struct Bounded{
 static constexpr unsigned K=1024;
 W full,pair[20]{};std::vector<W> he[20],all,slots;unsigned n;Stats st;
 explicit Bounded(const Case &c):full((1u<<c.n)-1),slots(K),n(c.n){
   for(W e:c.edges){all.push_back(e);for(W m=e;m;m&=m-1){int i=__builtin_ctz(m);if(__builtin_popcount(e)==2)pair[i]|=e^(1u<<i);else he[i].push_back(e);}}
 }
 W next(W s,W a,W b,int i)const{W u=a&~(b|pair[i]);for(W e:he[i]){W r=e&~s;if(r&&!(r&(r-1)))u&=~r;}return u;}
 unsigned bucket(W s)const{return W(s*2654435761u)>>(32-10);}
 void hint(W p){if constexpr(Count)assert((*oracle)[p]>0);auto& slot=slots[bucket(p)];if(!slot){slot=((p+1)<<1)|1;if constexpr(Count)++st.seed;}}
 int rec(W s,W pa,W b){
   unsigned j=bucket(s);W entry=slots[j];
   if((entry>>1)==s+1){if constexpr(Count)assert((entry&1)==bool((*oracle)[s]));return entry&1;}
   if constexpr(Count)++st.miss;
   W a=b?next(s,pa,b,__builtin_ctz(b)):full;
   for(W m=a;m;m&=m-1){W d=m&-m;if(!rec(s|d,a,d)){if constexpr(Count)assert((*oracle)[s]>0);slots[j]=((s+1)<<1)|1;return 1;}}
   if constexpr(Rev)for(W m=s^b;m;m&=m-1)hint(s^(m&-m));
   if constexpr(Count)assert((*oracle)[s]==0);slots[j]=(s+1)<<1;return 0;
 }
 int ask(W s){int z=rec(s,full,s);if constexpr(Rev)if(s&&!z)hint(0);return z;}
 U query(int mode){U z=0;if(mode!=1)z=U(ask(0))<<n;if(mode)for(unsigned j=0;j<n;++j)z|=U(ask(1u<<j))<<j;return z;}
};
template<int R>U bench(const Case &c,int mode){
 if constexpr(R==0){Inc x(c);return query<2>(x,c.n,mode);}
 if constexpr(R==1){Lift<false,false> x(c);return x.query(c.n,mode);}
 if constexpr(R==2){Lift<false,true> x(c);return x.query(c.n,mode);}
 if constexpr(R==3){Bounded<false> x(c);return x.query(mode);}
 if constexpr(R==4){Bounded<true> x(c);return x.query(mode);}
}
double med(std::vector<double> v){std::sort(v.begin(),v.end());size_t n=v.size();return (v[n/2]+v[(n-1)/2])/2;}
Stats tot[3][3][2];uint64_t boundmiss[3][3][2]{};uint64_t states=0,arcs=0,cases=0;
void aud44(Case c){
 const W N=1u<<c.n;std::vector<int> sg(N,-1);std::vector<W> live(N);++cases;
 for(W s=N;s--;){bool ok=true;for(auto e:c.edges)if((s&e)==e){ok=false;break;}if(!ok)continue;++states;
 W z=0;for(W m=N-1-s;m;m&=m-1){W b=m&-m;if(sg[s|b]>=0){++arcs;z|=1u<<sg[s|b];live[s]|=b;}}sg[s]=mex(z);}
 oracle=&sg;for(int mode=0;mode<3;++mode){Lift<true,true> x(c);Lift<false,true> y(c);Lift<true,false> base(c);Inc inc(c);
 U ref=0;if(mode!=1)ref=U(sg[0]!=0)<<c.n;if(mode)for(int j=0;j<c.n;++j)ref|=U(sg[1u<<j]!=0)<<j;
 assert(x.query(c.n,mode)==ref&&y.query(c.n,mode)==ref&&base.query(c.n,mode)==ref&&query<2>(inc,c.n,mode)==ref&&inc.calls==base.st.miss);
 Bounded<false,true> bc(c);Bounded<true,true> bl(c);assert(bc.query(mode)==ref&&bl.query(mode)==ref);boundmiss[c.suite][mode][0]+=bc.st.miss;boundmiss[c.suite][mode][1]+=bl.st.miss;for(auto *slots:{&bc.slots,&bl.slots})for(W v:*slots)if(v){W key=(v>>1)-1;assert(key<N&&sg[key]>=0&&bool(v&1)==bool(sg[key]));}
 assert(x.st.miss<=base.st.miss);for(auto a:{&x.memo,&y.memo,&base.memo})for(W s=0;s<N;++s)assert((*a)[s]==255||(sg[s]>=0&&bool((*a)[s])==bool(sg[s])));
 for(int r=0;r<2;++r){auto a=r?x.st:base.st;auto &b=tot[c.suite][mode][r];b.miss+=a.miss;b.used+=a.used;b.seed+=a.seed;b.store+=a.store;b.hit+=a.hit;}
 }
 // Separate every legal state request in descending layers using independently computed parent live mask.
 Lift<true,true> x(c);Bounded<true> bt(c);
 for(W s=N;s--;)if(sg[s]>=0){W b=s&-s;assert(x.rec(s,b?live[s^b]:N-1,b)==bool(sg[s]));assert(bt.rec(s,b?live[s^b]:N-1,b)==bool(sg[s]));}
}
void small(){for(int n=1;n<=5;++n){std::vector<W> E,C;for(W e=1;e<(1u<<n);++e)if(__builtin_popcount(e)>=2)C.push_back(e);
 std::function<void(int)> go=[&](int i){if(i==int(C.size())){Case c{0,n,{}};for(auto e:E)c.edges.push_back(e);aud44(c);return;}go(i+1);auto f=C[i];for(auto e:E)if((e&f)==e||(e&f)==f)return;E.push_back(f);go(i+1);E.pop_back();};go(0);}
 std::cout<<"small cases="<<cases<<" legal="<<states<<" arcs="<<arcs<<" OK\n";
}
#ifndef P44_LIBRARY_ONLY
int main(int argc,char**argv){if(argc>1&&std::string(argv[1])=="small"){small();return 0;}int n;std::cin>>n;assert(std::cin&&n>0);std::vector<Case> cs;
 for(int i=0;i<n;++i){int s,k,j;std::cin>>s>>k>>j;assert(std::cin&&s>=0&&s<3&&k>=1&&k<=20&&j>=0);Case c{s,k,{}};while(j--){W e;std::cin>>e;assert(std::cin&&e<(1u<<k)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}aud44(c);cs.push_back(c);}
 std::cout<<"cases/legal/arcs "<<cases<<" "<<states<<" "<<arcs<<"\nsuite mode baselineMiss liftMiss writes distinctHints firstReused hits boundedMiss boundedLiftMiss\n";
 for(int g=0;g<3;++g)for(int m=0;m<3;++m){auto a=tot[g][m][0],b=tot[g][m][1];std::cout<<g<<" "<<m<<" "<<a.miss<<" "<<b.miss<<" "<<b.store<<" "<<b.seed<<" "<<b.used<<" "<<b.hit<<" "<<boundmiss[g][m][0]<<" "<<boundmiss[g][m][1]<<"\n";}
 if(argc>1)return 0;
 std::cout<<std::fixed<<std::setprecision(3)<<"suite mode us[K8122 denseNoLift denseLift boundNoLift boundLift] paired[K8122/denseLift K8122/boundNoLift K8122/boundLift denseNoLift/denseLift boundNoLift/boundLift]\n";
 for(int g=0;g<3;++g)for(int m=0;m<3;++m){
 std::vector<double> ts[10];std::array<int,5> order={0,1,2,3,4};
 do{double d[5];for(int r:order){auto start=Clock::now();for(int it=0;it<4;++it)for(auto &c:cs)if(c.suite==g){switch(r){
 case 0:sink^=bench<0>(c,m);break;case 1:sink^=bench<1>(c,m);break;case 2:sink^=bench<2>(c,m);break;case 3:sink^=bench<3>(c,m);break;case 4:sink^=bench<4>(c,m);break;}}
 d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/4.;ts[r].push_back(d[r]);}
 ts[5].push_back(d[0]/d[2]);ts[6].push_back(d[0]/d[3]);ts[7].push_back(d[0]/d[4]);ts[8].push_back(d[1]/d[2]);ts[9].push_back(d[3]/d[4]);
 }while(std::next_permutation(order.begin(),order.end()));
 std::cout<<g<<" "<<m;for(auto &a:ts)std::cout<<" "<<med(a);std::cout<<"\n";}
 return 0;
}
#endif
