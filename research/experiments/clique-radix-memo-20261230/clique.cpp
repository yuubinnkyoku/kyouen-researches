// Exhaustive small/frozen experiments only. All inputs 1<=n<=20. No production dependencies beyond pinned fixtures.
#define P44_PERM_LIBRARY_ONLY
#include "permuted.cpp"
#include <stdexcept>
struct Address{
 W full,adj[20]{},w[20]{},cl[20]{},M=1;int k=0;
 Address(const Case&c):full((1u<<c.n)-1){
  for(W e:c.edges)if(__builtin_popcount(e)==2){W b=e&-e,d=e^b;adj[__builtin_ctz(b)]|=d;adj[__builtin_ctz(d)]|=b;}
  for(W rem=full;rem;){W options=rem,a=0;unsigned d=0;
   while(options){W b=options&-options;int i=__builtin_ctz(b);a|=b;w[i]=M*(++d);options&=adj[i];}
   // M is product of (t+1) over disjoint blocks, t+1<=2^t, partial product never exceeds 2^n.
   if(uint64_t(M)*(d+1)>uint64_t(full)+1)throw std::overflow_error("memo product");
   M*=d+1;cl[k++]=a;rem^=a;
  }
 }
 W code(W s)const{W y=0;for(;s;s&=s-1)y+=w[__builtin_ctz(s)];return y;}
};
template<bool REV>struct CM:Address{
 std::vector<W> he[20];std::vector<unsigned char> v;
 explicit CM(const Case&c):Address(c),v(M,255){for(W e:c.edges)if(__builtin_popcount(e)>2)for(W m=e;m;m&=m-1)he[__builtin_ctz(m)].push_back(e);}
 W next(W s,W pa,W b)const{auto i=__builtin_ctz(b);W a=pa&~(b|adj[i]);for(W e:he[i]){W r=e&~s;if(r&&!(r&(r-1)))a&=~r;}return a;}
 int g(W s,W pa,W b,W key){auto &z=v[key];if(z!=255)return z;
  W a=b?next(s,pa,b):full;
  for(W m=a;m;m&=m-1){W d=m&-m;if(!g(s|d,a,d,key+w[__builtin_ctz(d)]))return z=1;}
  if constexpr(REV)for(W m=s^b;m;m&=m-1)v[key-w[__builtin_ctz(m)]]=1;
  return z=0;
 }
 int ask(W b){int a=g(b,full,b,b?w[__builtin_ctz(b)]:0);if constexpr(REV)if(b&&!a)v[0]=1;return a;}
};
template<bool R>U solveC(const Case&c,int mode){Perm p(c);CM<R> x(p.c);U a=0;if(mode!=1)a=U(x.ask(0))<<c.n;if(mode)for(int i=0;i<c.n;++i)a|=U(x.ask(1u<<p.q[i]))<<i;return a;}
template<int R>U bench46(const Case&c,int m){if constexpr(R==0)return pq<0>(c,m);if constexpr(R==1)return c.n>=16?pq<2>(c,m):pq<0>(c,m);if constexpr(R==2)return solveC<false>(c,m);if constexpr(R==3)return solveC<true>(c,m);}
#include "flat.inc"
struct Count {uint64_t cases=0,N=0,M=0,legal=0,arcs=0,cliqueSafe=0; W maxM=0;};
void check(Case c,Count &sum){
 assert(c.n>=1&&c.n<=20);W N=1u<<c.n;Perm p(c);CM<false> plain(p.c);CM<true> lifted(p.c);std::vector<int> sg(N,-1);std::vector<W> live(N),owner(plain.M,UINT32_MAX);
 for(int j=0;j<plain.k;++j){for(W m=plain.cl[j];m;m&=m-1){W b=m&-m;assert((plain.cl[j]^b)==((plain.cl[j]^b)&plain.adj[__builtin_ctz(b)]));}}
 for(W s=0;s<N;s++){W t=p.to_new(s);bool ok=true;for(int j=0;j<plain.k;j++)if(__builtin_popcount(t&plain.cl[j])>1){ok=false;break;}if(ok){W key=plain.code(t);assert(key<plain.M&&owner[key]==UINT32_MAX);owner[key]=s;++sum.cliqueSafe;}}
 for(auto s:owner)assert(s!=UINT32_MAX);
 for(W s=N;s--;){if(std::any_of(c.edges.begin(),c.edges.end(),[&](W e){return (s&e)==e;}))continue;
  W seen=0;for(W m=(N-1)^s;m;m&=m-1){W b=m&-m;if(sg[s|b]>=0){live[s]|=b;seen|=1u<<sg[s|b];++sum.arcs;}}
  sg[s]=mex(seen);++sum.legal;
 }
 // All board-optimal raw outcomes, every memo write from each independent query mode.
 for(int mode=0;mode<3;++mode){U ref=mode==1?0:U(sg[0]!=0)<<c.n;if(mode)for(int i=0;i<c.n;++i)ref|=U(sg[1u<<i]!=0)<<i;
  assert(ref==flat<0>(c,mode)&&ref==flat<1>(c,mode)&&ref==flat<2>(c,mode));
  assert(ref==bench46<0>(c,mode)&&ref==bench46<1>(c,mode)&&ref==bench46<2>(c,mode)&&ref==bench46<3>(c,mode));
 }
 Flat<0> fd(c);Flat<1> fb(c);Flat<2> fc(c); for(int i=0;i<c.n;i++)assert(fd.q[i]==unsigned(p.q[i])&&fb.q[i]==fd.q[i]&&fc.q[i]==fd.q[i]);for(int i=0;i<c.n;i++)assert(fc.weight[i]==plain.w[i]);assert(fc.M==plain.M);
 for(W s=N;s--;)if(sg[s]>=0){W t=p.to_new(s),d=t&-t,key=plain.code(t),pa=d?p.to_new(live[p.to_old(t^d)]):N-1;
  assert(owner[key]==s);assert(fd.g(t,pa,d,t)==bool(sg[s])&&fb.g(t,pa,d,t)==bool(sg[s])&&fc.g(t,pa,d,key)==bool(sg[s]));assert(plain.g(t,pa,d,key)==bool(sg[s]));assert(lifted.g(t,pa,d,key)==bool(sg[s]));}
 for(W i=0;i<plain.M;i++)for(auto* v:{&plain.v,&lifted.v})assert((*v)[i]==255||(sg[owner[i]]>=0&&bool(sg[owner[i]])==bool((*v)[i])));
 sum.N+=N;sum.M+=plain.M;sum.maxM=std::max(sum.maxM,plain.M);sum.cases++;
}
void st(Count t){std::cout<<"exact cases "<<t.cases<<" rawSlots "<<t.N<<" cliqueSlots "<<t.M<<" maxCliqueSlots "<<t.maxM<<" legal "<<t.legal<<" arcs "<<t.arcs<<" addressBijection "<<t.cliqueSafe<<"\n";}
void little(){Count t;for(int n=1;n<=5;n++){std::vector<W>E,C;for(W e=1;e<(1u<<n);e++)if(__builtin_popcount(e)>=2)C.push_back(e);
 std::function<void(unsigned)>go=[&](unsigned i){if(i==C.size()){Case c{0,n,{}};for(W e:E)c.edges.push_back(e);check(c,t);return;}go(i+1);W e=C[i];for(W f:E)if((e&f)==e||(e&f)==f)return;E.push_back(e);go(i+1);E.pop_back();};go(0);}
 st(t);
}
#ifndef P46_LIBRARY_ONLY
int main(int argc,char**argv){if(argc>1&&std::string(argv[1])=="small"){little();return 0;}
 int n;std::cin>>n;assert(n>0);std::vector<Case> cs; Count stt[4];for(int i=0;i<n;++i){int s,k,m;std::cin>>s>>k>>m;assert(std::cin&&k>=1&&k<=20&&s>=0&&s<3);Case c{s,k,{}};while(m--){W e;std::cin>>e;assert(std::cin&&__builtin_popcount(e)>=2&&e<(1u<<k));c.edges.push_back(e);}check(c,stt[s]);cs.push_back(c);}
 for(int i=0;i<3;i++)st(stt[i]); if(argc>1)return 0;
 std::cout<<std::fixed<<std::setprecision(3)<<"# group mode us[incumbentDense policy44 clique cliqueLift] paired[dense/clique policy44/clique policy44/cliqueLift clique/cliqueLift]\n";
 for(int g=0;g<4;g++)for(int m:{0,2}){std::array<int,4>order{0,1,2,3};std::vector<double> t[8];for(int j=0;j<48;j++){
 double d[4];for(int r:order){auto start=Clock::now();for(int it=0;it<4;it++)for(auto&c:cs)if(g==3||g==c.suite){switch(r){case 0:sink^=bench46<0>(c,m);break;case 1:sink^=bench46<1>(c,m);break;case 2:sink^=bench46<2>(c,m);break;case 3:sink^=bench46<3>(c,m);break;}}d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/4.;t[r].push_back(d[r]);}
 t[4].push_back(d[0]/d[2]);t[5].push_back(d[1]/d[2]);t[6].push_back(d[1]/d[3]);t[7].push_back(d[2]/d[3]);std::next_permutation(order.begin(),order.end());}std::cout<<g<<" "<<m;for(auto&v:t)std::cout<<" "<<med(v);std::cout<<"\n";}
}

#endif
