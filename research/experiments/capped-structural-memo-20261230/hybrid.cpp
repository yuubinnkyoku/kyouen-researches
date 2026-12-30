#define P47_LIBRARY_ONLY
#include "cache.cpp"
struct HY:Flat<-1>{
 int route,bitsN=0,sh=0;W mask=0,low=0;
 std::vector<uint8_t> small;std::vector<uint16_t> big;std::vector<W> pack;
 explicit HY(const Case&c):Flat<-1>(c){
  for(W rem=full;rem;){W opt=rem,cl=0,d=0;while(opt){W b=opt&-opt;int i=__builtin_ctz(b);cl|=b;weight[i]=M*(++d);opt&=adj[i];}
   if(M>uint64_t(full+1)/(d+1))throw std::overflow_error("invalid clique product");M*=d+1;rem^=cl;}
  while((1u<<bitsN)<M)++bitsN;mask=(1u<<bitsN)-1;
  if(M<=4096){route=0;small.resize(M);}
  else if(M<=16384){route=1;pack.resize((M+15)/16);}
  else if(bitsN<=18){route=2;small.resize(4096);sh=bitsN-12;}
  else{route=3;big.resize(2048);sh=bitsN-11;}
  low=(1u<<sh)-1;
  assert(small.size()+big.size()*2+pack.size()*4<=4096&&
   (route<2||(uint64_t(low+1)*2+1)<=(route==2?255:65535)));
 }
 template<int R> int get(W key)const{if constexpr(R==0)return int(small[key])-1;
  if constexpr(R==1)return int((pack[key>>4]>>(2*(key&15)))&3)-1;
  if constexpr(R>=2){W y=(key*2654435761u)&mask,j=y>>sh,v=R==2?small[j]:big[j];return (v>>1)==(y&low)+1?int(v&1):-1;}
 }
 template<int R,bool Hint>void put(W key,int z){
  if constexpr(R==0)small[key]=z+1;
  if constexpr(R==1){unsigned off=2*(key&15);W &v=pack[key>>4];v=(v&~(3u<<off))|(W(z+1)<<off);}
  if constexpr(R>=2){W y=(key*2654435761u)&mask,j=y>>sh,v=(((y&low)+1)<<1)|W(z);
   if constexpr(R==2){if(!Hint||!small[j])small[j]=uint8_t(v);}
   else{if(!Hint||!big[j])big[j]=uint16_t(v);}}
 }
 template<int R>int rec(W s,W a,W b,W key){
  int z=get<R>(key);if(z>=0)return z;
  if(b){int i=__builtin_ctz(b);a&=~(b|adj[i]);for(W j=off[i];j<off[i+1];j++){W r=he[j]&~s;if(r&&!(r&(r-1)))a&=~r;}}
  for(W m=a;m;m&=m-1){W d=m&-m;if(!rec<R>(s|d,a,d,key+weight[__builtin_ctz(d)])){put<R,false>(key,1);return 1;}}
  for(W m=s^b;m;m&=m-1)put<R,true>(key-weight[__builtin_ctz(m)],1);
  put<R,false>(key,0);return 0;
 }
 template<int R>U solve(int m){U v=0;if(m!=1)v=U(rec<R>(0,full,0,0))<<n;
  if(m)for(int i=0;i<n;i++){W j=q[i],b=1u<<j;int z=rec<R>(b,full,b,weight[j]);if(!z)put<R,true>(0,1);v|=U(z)<<i;}return v;}
 U result(int m){switch(route){case 0:return solve<0>(m);case 1:return solve<1>(m);case 2:return solve<2>(m);default:return solve<3>(m);}}
};
int hyv(int r,const Case&c,int m){switch(r){
case 0:return flat<1>(c,m);case 1:return flat<2>(c,m);case 2:return HY(c).result(m);
case 3:return run<7>(c,m);default:return bench46<1>(c,m);}}
template<class X>void allquery(X &x,const Case&c,const Perm&p,const std::vector<int>&sg,const std::vector<W>&live){
 for(W N=1u<<c.n,s=N;s--;)if(sg[s]>=0){
  W t=p.to_new(s),b=t&-t,pa=b?p.to_new(live[p.to_old(t^b)]):N-1;int z;
  if constexpr(std::is_same_v<X,HY>){W key=0;for(W m=t;m;m&=m-1)key+=x.weight[__builtin_ctz(m)];
   switch(x.route){case 0:z=x.template rec<0>(t,pa,b,key);break;case 1:z=x.template rec<1>(t,pa,b,key);break;case 2:z=x.template rec<2>(t,pa,b,key);break;default:z=x.template rec<3>(t,pa,b,key);}}
  else z=x.g(t,pa,b);
  assert(z==bool(sg[s]));
 }
}
u64 aq=0,ae=0;
void au(const Case&c){
 Perm p(c);W N=1u<<c.n;std::vector<int>sg(N,-1);std::vector<W>live(N);
 for(W s=N;s--;){if(std::any_of(c.edges.begin(),c.edges.end(),[&](W e){return (e&s)==e;}))continue;W seen=0;
  for(W m=(N-1)^s;m;m&=m-1){W b=m&-m;if(sg[s|b]>=0){live[s]|=b;seen|=1u<<sg[s|b];++ae;}}sg[s]=mex(seen);++aq;}
 HY a(c);allquery(a,c,p,sg,live);
#define AA(A,H,Q,K,V) {Set<A,H,Q,K,V> x(c);allquery(x,c,p,sg,live);}
 AA(1,true,false,10,W) AA(2,true,false,10,W) AA(4,true,false,10,W) AA(1,false,false,10,W) AA(2,false,false,10,W)
 AA(1,true,true,10,W) AA(1,true,true,10,uint16_t) AA(1,true,true,11,uint16_t) AA(2,true,true,11,uint16_t) AA(2,true,true,11,W)
}
template<int R>void codec(HY &h){
 for(W k=0;k<h.M;k++) {
   int z=__builtin_parity(k);h.template put<R,false>(k,z);assert(h.template get<R>(k)==z);
   if constexpr(R<2) {
     if(k)assert(h.template get<R>(k-1)==__builtin_parity(k-1)); // packed neighbor not clobbered
   }else {
     W inv=1;for(int i=0;i<5;i++)inv*=2-2654435761u*inv;
     W y=(k*2654435761u)&h.mask,other=((y^1u)*inv)&h.mask;
     assert(other!=k&&other<h.M&&h.template get<R>(other)==-1);
     h.template put<R,true>(other,1);assert(h.template get<R>(k)==z);
     h.template put<R,false>(other,0);assert(h.template get<R>(k)==-1&&h.template get<R>(other)==0);
   }
 }
}
int main(int argc,char**argv){std::string arg=argc>1?argv[1]:"time";
 if(arg=="codec"){for(int n=1;n<=20;n++){HY h(Case{0,n,{}});assert(h.M==(1u<<n));switch(h.route){case 0:codec<0>(h);break;case 1:codec<1>(h);break;case 2:codec<2>(h);break;default:codec<3>(h);}}std::cout<<"all-key collision and packed boundary audit OK n=1..20 (no game search)\n";return 0;}
 if(arg=="small"){unsigned count=0;for(int n=1;n<=5;n++){std::vector<W>E,C;for(W e=1;e<(1u<<n);e++)if(__builtin_popcount(e)>=2)C.push_back(e);
  std::function<void(unsigned)>go=[&](unsigned i){if(i==C.size()){Case c{0,n,{}};for(W e:E)c.edges.push_back(e);au(c);count++;return;}go(i+1);W e=C[i];for(W f:E)if((e&f)==e||(e&f)==f)return;E.push_back(e);go(i+1);E.pop_back();};go(0);}std::cout<<"small "<<count<<" "<<aq<<" "<<ae<<"\n";return 0;}
 int ct;std::cin>>ct;assert(std::cin&&ct>0);std::vector<Case> cs;int hit[4]{};for(int i=0;i<ct;i++){int s,n,m;std::cin>>s>>n>>m;assert(std::cin&&n>=1&&n<=20&&m>=0);Case c{s,n,{}};
 while(m--){W e;std::cin>>e;assert(std::cin&&e<(1u<<n)&&__builtin_popcount(e)>=2);c.edges.push_back(e);}
 if(arg=="check")au(c);for(int mode=0;mode<3;mode++){U ref=bench46<1>(c,mode);for(int r=0;r<5;r++)assert(hyv(r,c,mode)==ref);}cs.push_back(c);hit[HY(c).route]++;}
 std::cout<<"buckets";for(int h:hit)std::cout<<" "<<h;std::cout<<" exact "<<aq<<" "<<ae<<"\n";if(arg=="check")return 0;
 for(int m:{0,2}){
 std::vector<double>tu[5],r[4];std::array<int,5>ord{0,1,2,3,4};
 do{double d[5];for(int k:ord){auto start=Clock::now();for(int it=0;it<8;it++)for(auto&c:cs)sink^=hyv(k,c,m);
  d[k]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/8.;tu[k].push_back(d[k]);}
  for(int j:{0,1,3,4})r[j<2?j:j-1].push_back(d[j]/d[2]);
 }while(std::next_permutation(ord.begin(),ord.end()));std::cout<<"hy "<<m;for(auto&a:tu)std::cout<<" "<<med(a);std::cout<<" paired";for(auto&a:r)std::cout<<" "<<med(a);std::cout<<"\n";}
}
