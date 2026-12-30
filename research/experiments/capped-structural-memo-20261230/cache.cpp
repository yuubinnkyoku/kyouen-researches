#define P46_LIBRARY_ONLY
#include "clique.cpp"
#include <array>
#include <cstdint>
using u64=uint64_t;
struct Counts{u64 probes=0,miss=0,shift=0,hints=0,hprobe=0,stored=0,hits=0;Counts& operator+=(const Counts &o){probes+=o.probes;miss+=o.miss;shift+=o.shift;hints+=o.hints;hprobe+=o.hprobe;stored+=o.stored;hits+=o.hits;return *this;}};
static Counts stats;
template<int A,bool H,bool Q,int K,class V,bool C=false>struct Set: Flat<-1>{
 static_assert((A==1||A==2||A==4)&&K>=3&&K<=11);
 static constexpr int B=K-(A==1?0:A==2?1:2),N=1<<K;
 std::vector<V> tbl;unsigned shiftby,lo;
 Set(const Case& c):Flat<-1>(c),tbl(N){
   assert(c.n>=1&&c.n<=20);
   shiftby=c.n>B?c.n-B:0;lo=(1u<<shiftby)-1;
   if constexpr(Q)if((uint64_t(lo+1)*2+1)>std::numeric_limits<V>::max())throw std::overflow_error("quotient tag");
 }
 inline void key(W s,unsigned &j,W &tag)const{
  W y=s*2654435761u;
  if constexpr(Q){y&=full;j=(y>>shiftby)*A;tag=(y&lo)+1;}
  else {j=(y>>(32-B))*A;tag=s+1;}
 }
 void hint(W s){unsigned j;W tag;key(s,j,tag);if constexpr(C)stats.hints++;
  for(int k=0;k<A;k++){auto e=tbl[j+k];if constexpr(C)stats.hprobe++;
    if(!e){tbl[j+k]=V((tag<<1)|1);if constexpr(C)stats.stored++;return;}
    if((W(e)>>1)==tag){assert(e&1);return;}
  }
 }
 int g(W s,W pa,W b){
  unsigned j;W tag;key(s,j,tag);
  for(int k=0;k<A;k++){V e=tbl[j+k];if constexpr(C)stats.probes++;
   if((W(e)>>1)==tag){if constexpr(C){stats.hits++;stats.shift+=k;}for(int t=k;t>0;t--)tbl[j+t]=tbl[j+t-1];tbl[j]=e;return e&1;}
   if(!e)break;
  }
  if constexpr(C)stats.miss++;
  W a=full;if(b){int i=__builtin_ctz(b);a=pa&~(b|adj[i]);for(W k=off[i];k<off[i+1];k++){W r=he[k]&~s;if(r&&!(r&(r-1)))a&=~r;}}
  int z=0;for(W m=a;m;m&=m-1){W d=m&-m;if(!g(s|d,a,d)){z=1;break;}}
  if constexpr(H)if(!z)for(W m=s^b;m;m&=m-1)hint(s^(m&-m));
  // No same-key can be inserted during its own recursion: only immediate parent could insert a hint to this key and is skipped.
  // At multiple occupied entries, MTF insertion discards at most the last.
  for(int k=A-1;k>0;k--)tbl[j+k]=tbl[j+k-1];tbl[j]=V((tag<<1)|W(z));return z;
 }
 int ask(W b){int z=g(b,full,b);if constexpr(H)if(b&&!z)hint(0);return z;}
 U result(int mode){U v=0;if(mode!=1)v=U(ask(0))<<n;if(mode)for(int i=0;i<n;i++)v|=U(ask(1u<<q[i]))<<i;return v;}
};
template<int R,bool C=false>U run(const Case& c,int mode){
 if constexpr(R==0)return Set<1,true,false,10,W,C>(c).result(mode);
 if constexpr(R==1)return Set<2,true,false,10,W,C>(c).result(mode);
 if constexpr(R==2)return Set<4,true,false,10,W,C>(c).result(mode);
 if constexpr(R==3)return Set<1,false,false,10,W,C>(c).result(mode);
 if constexpr(R==4)return Set<2,false,false,10,W,C>(c).result(mode);
 if constexpr(R==5)return Set<1,true,true,10,W,C>(c).result(mode);
 if constexpr(R==6)return Set<1,true,true,10,uint16_t,C>(c).result(mode);
 if constexpr(R==7)return Set<1,true,true,11,uint16_t,C>(c).result(mode);
 if constexpr(R==8)return Set<2,true,true,11,uint16_t,C>(c).result(mode);
 if constexpr(R==9)return flat<1>(c,mode);
 if constexpr(R==10)return flat<2>(c,mode);
 if constexpr(R==11)return bench46<1>(c,mode);
 if constexpr(R==12)return Set<2,true,true,11,W,C>(c).result(mode);
}
template<bool C>U call(int r,const Case& c,int m){
#define RR(k) case k:return run<k,C>(c,m);
 switch(r){RR(0)RR(1)RR(2)RR(3)RR(4)RR(5)RR(6)RR(7)RR(8)RR(9)RR(10)RR(11)RR(12)}std::abort();
}
template<int A,int K>void auditkey(int n){
 Case c{0,n,{}};Set<A,true,true,K,uint16_t> x(c);
 W mask=(1u<<n)-1;
 // Newton inverse for odd multiplier modulo a power of two.
 W inv=1;for(int j=0;j<5;j++)inv*=2-2654435761u*inv;assert(inv*2654435761u==1u);
 for(W s=0;s<=mask;s++){
  W tag;unsigned j;x.key(s,j,tag);W y=((j/A)<<x.shiftby)|(tag-1);
  assert(j+A<=x.tbl.size()&&tag>0&&tag*2+1<=UINT16_MAX&&((y*inv)&mask)==s);
 }
}
#ifndef P47_LIBRARY_ONLY
int main(int argc,char **argv){std::string arg=argc>1?argv[1]:"timing";
 if(arg=="key"){for(int n=1;n<=20;n++){auditkey<1,10>(n);auditkey<1,11>(n);auditkey<2,11>(n);}std::cout<<"bijective decode OK n=1..20 x3\n";return 0;}
 int count;std::cin>>count;assert(std::cin&&count>0);
 std::vector<Case> cs;std::vector<W> sizes;int all=0,live=0;u64 legal=0,arcs=0;
 for(int k=0;k<count;k++){
  int group,n,m;std::cin>>group>>n>>m;assert(std::cin&&n>=1&&n<=20&&m>=0);Case c{group,n,{}};
  for(int i=0;i<m;i++){W e;std::cin>>e;assert(std::cin&&e<(1u<<n)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}
  Count cc{};check(c,cc);legal+=cc.legal;arcs+=cc.arcs;all++;
  for(int m=0;m<3;m++){U ref=bench46<1>(c,m);for(int r=0;r<13;r++)assert(call<false>(r,c,m)==ref);}
  if(n>=16){live++;cs.push_back(c);sizes.push_back(Flat<2>(c).M);}
 }
 std::cout<<"all "<<all<<" active "<<live<<" legal "<<legal<<" arcs "<<arcs<<" largePerfect "<<std::count_if(sizes.begin(),sizes.end(),[](W n){return n>4096;})<<"\n";
 if(arg=="check")return 0;
 for(int m:{0,2}){for(int r=0;r<=8;r++){stats={};for(auto&c:cs)call<true>(r,c,m);auto a=stats;std::cout<<"counts "<<m<<" "<<r<<" "<<a.miss<<" "<<a.probes<<" "<<a.hints<<" "<<a.hprobe<<" "<<a.shift<<"\n";}}
 if(arg=="count")return 0;
 constexpr int R=13;std::cout<<std::fixed<<std::setprecision(3);
 for(int subset:{0,1})for(int m:{0,2}){
  std::vector<Case> sample;for(unsigned i=0;i<cs.size();i++)if(!subset||sizes[i]>4096)sample.push_back(cs[i]);
  if(sample.empty())continue;std::vector<double> t[R],v[R],u[R];std::vector<double> dt,wt;
  // 26 balanced forward/backward cyclic orders twice, 8-batch arithmetic mean and paired medians.
  for(int round=0;round<52;round++){double d[R];for(int k=0;k<R;k++){int r=(round+(round/R%2?R-1-k:k))%R;
    auto at=Clock::now();for(int it=0;it<8;it++)for(auto&c:sample)sink^=call<false>(r,c,m);
    d[r]=std::chrono::duration<double,std::micro>(Clock::now()-at).count()/8.;t[r].push_back(d[r]);}
   for(int r=0;r<R;r++){v[r].push_back(d[0]/d[r]);u[r].push_back(d[10]/d[r]);}
   dt.push_back(d[7]/d[8]);wt.push_back(d[12]/d[8]);}
  std::cout<<"tim "<<subset<<" "<<m<<" "<<sample.size();for(auto &a:t)std::cout<<" "<<med(a);std::cout<<" paired";for(auto &a:v)std::cout<<" "<<med(a);std::cout<<" vsClique";for(auto &a:u)std::cout<<" "<<med(a);std::cout<<" way16 "<<med(dt)<<" width "<<med(wt)<<"\n";
 }
}
#endif
