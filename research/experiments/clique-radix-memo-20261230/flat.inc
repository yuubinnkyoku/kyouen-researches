// Same external K8125 order; compile permuted CSR incidence directly, without per-label vectors.
template<int R>struct Flat{
 W full,adj[20]{},weight[20]{},q[20]{},off[21]{},M=1,k=0;int n;std::vector<W> he,slots;std::vector<unsigned char> v;
 // R=0 subset dense, 1 full-tag bounded, 2 clique radix. All use reverse hints.
 explicit Flat(const Case& c):full((1u<<c.n)-1),n(c.n){
  int deg[20]{},hi[20]{},p[20];for(W e:c.edges){bool two=__builtin_popcount(e)==2;for(W z=e;z;z&=z-1)++(two?deg:hi)[__builtin_ctz(z)];}
  std::iota(p,p+n,0);std::sort(p,p+n,[&](int a,int b){return std::make_tuple(-deg[a],-hi[a],a)<std::make_tuple(-deg[b],-hi[b],b);});
  for(int i=0;i<n;i++){q[p[i]]=i;off[i+1]=off[i]+hi[p[i]];}
  he.resize(off[n]);W wr[20];std::copy(off,off+n,wr);
  for(W e:c.edges){W t=0;for(W z=e;z;z&=z-1)t|=1u<<q[__builtin_ctz(z)];
   W b=t&-t,d=t^b;if(!(d&(d-1))){adj[__builtin_ctz(b)]|=d;adj[__builtin_ctz(d)]|=b;}else for(W z=t;z;z&=z-1)he[wr[__builtin_ctz(z)]++]=t;
  }
  if constexpr(R==2){for(W rem=full;rem;){W a=0,options=rem,d=0;while(options){W b=options&-options;int i=__builtin_ctz(b);a|=b;weight[i]=M*++d;options&=adj[i];}if(uint64_t(M)*(d+1)>uint64_t(full)+1)throw std::overflow_error("product");M*=d+1;rem^=a;k++;}v.assign(M,255);}
  else if constexpr(R==1)slots.assign(1024,0);
  else v.assign(full+1,255);
 }
 W childkey(W key,W b,int i)const{if constexpr(R==2)return key+weight[i];else return key|b;}
 W parentkey(W key,W b,int i)const{if constexpr(R==2)return key-weight[i];else return key^b;}
 unsigned bucket(W s)const{return W(s*2654435761u)>>(32-10);}
 void hint(W key){if constexpr(R==1){auto& v=slots[bucket(key)];if(!v)v=((key+1)<<1)|1;}else v[key]=1;}
 int g(W s,W pa,W b,W key){unsigned j;if constexpr(R==1){j=bucket(key);W u=slots[j];if((u>>1)==key+1)return u&1;}else if(v[key]!=255)return v[key];
  W a=full;if(b){auto i=__builtin_ctz(b);a=pa&~(b|adj[i]);for(W j=off[i];j<off[i+1];j++){W r=he[j]&~s;if(r&&!(r&(r-1)))a&=~r;}}
  for(W m=a;m;m&=m-1){W d=m&-m;if(!g(s|d,a,d,childkey(key,d,__builtin_ctz(d)))){if constexpr(R==1)slots[j]=((key+1)<<1)|1;else v[key]=1;return 1;}}
  for(W m=s^b;m;m&=m-1){W d=m&-m;hint(parentkey(key,d,__builtin_ctz(d)));}
  if constexpr(R==1)slots[j]=(key+1)<<1;else v[key]=0;return 0;
 }
 int ask(W b){int z=g(b,full,b,b?childkey(0,b,__builtin_ctz(b)):0);if(b&&!z)hint(0);return z;}
 U result(int mode){U a=0;if(mode!=1)a=U(ask(0))<<n;if(mode)for(int i=0;i<n;++i)a|=U(ask(1u<<q[i]))<<i;return a;}
};
template<int R>U flat(const Case&c,int mode){Flat<R> a(c);return a.result(mode);}
