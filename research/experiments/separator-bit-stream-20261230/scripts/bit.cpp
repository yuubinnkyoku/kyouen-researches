#include "dispatch_subset.inc"
struct Owner {
 bool dense;unsigned full,slots=1; unsigned f[20]{},off[20]{},pairs[20]{};std::vector<unsigned> high[20]; std::vector<unsigned char> memo;
 Owner(const Case&c,unsigned cap,bool dense_=false):dense(dense_),full((1u<<c.n)-1){
 unsigned adj[20];for(int i=0;i<c.n;i++)adj[i]=full^(1u<<i);
 for(unsigned e:c.edges)for(unsigned m=e;m;m&=m-1){int i=__builtin_ctz(m);if(__builtin_popcount(e)==2){pairs[i]|=e^(1u<<i);adj[i]&=~(e^(1u<<i));}else high[i].push_back(e);}
 if(dense){slots=full+1;if(slots<=cap)memo.assign(slots,255);return;}
 for(unsigned left=full;left;){int i=-1,k=21;for(unsigned m=left;m;m&=m-1){int j=__builtin_ctz(m),s=__builtin_popcount(adj[j]&left);if(s<k)i=j,k=s;}
 left^=1u<<i; f[i]=adj[i]&left;off[i]=slots;slots+=1u<<k;}
 if(slots<=cap)memo.assign(slots,255);
 }
 unsigned index(unsigned s){if(dense)return s;if(!s)return 0;int owner=__builtin_ctz(s);for(unsigned m=s;m;m&=m-1){int j=__builtin_ctz(m);if(off[j]<off[owner])owner=j;}
 unsigned ix=0,b=1;for(unsigned m=f[owner];m;m&=m-1,b<<=1)if(s&(m&-m))ix|=b;return off[owner]+ix;}
 int win(unsigned s){auto&v=memo[index(s)];if(v!=255)return v;for(unsigned m=full^s;m;m&=m-1){int i=__builtin_ctz(m);if(pairs[i]&s)continue;unsigned t=s|(m&-m);bool ok=true;for(unsigned e:high[i])if((t&e)==e){ok=false;break;}if(ok&&!win(t))return v=1;}return v=0;}
};
using MaskVec=std::vector<unsigned>;
using Key=std::tuple<unsigned,unsigned,unsigned,unsigned>;
unsigned pc(unsigned x){return __builtin_popcount(x);}
struct Bit {
 const Case& c; unsigned full,adj[20]{},bad[20]{},K=0,peak=0,cappeak=0;
 std::vector<unsigned> high[20]; MaskVec comps;
 bool ok(unsigned s,unsigned b){int i=__builtin_ctz(b);if(s&bad[i])return false;for(auto e:high[i])if(((s|b)&e)==e)return false;return true;}
 template<class F>void visit(unsigned s,unsigned a,unsigned need,int depth,F&fn){
 if(!need||(s&need))fn(s);else if(!(a&need))return;
 if(!depth)return;
 while(a){unsigned b=a&-a;a-=b;if(ok(s,b))visit(s|b,a&adj[__builtin_ctz(b)],need,depth-1,fn);}
 }
 Bit(const Case&cc,int rank):c(cc),full((1u<<c.n)-1){
 for(int i=0;i<c.n;i++)adj[i]=full^(1u<<i);
 for(unsigned e:c.edges)for(unsigned a=e;a;a&=a-1){int i=__builtin_ctz(a);if(pc(e)==2){bad[i]|=e^(1u<<i);adj[i]&=~(e^(1u<<i));}else high[i].push_back(e);}
 Key best{~0u,0,0,0};for(int i=0;i<c.n;i++){unsigned k=adj[i];if(std::find(adj,adj+i,k)!=adj+i)continue;MaskVec cs;unsigned width=0,dense=0,maxext=0;
 for(unsigned left=full^k;left;){unsigned f=left&-left,col=0;while(f){unsigned b=f&-f;f-=b;col|=b;left&=~b;f|=adj[__builtin_ctz(b)]&left;}cs.push_back(col);unsigned w=pc(col|k);width=std::max(width,w);dense+=1u<<w;}
 if(cs.size()<2)continue;unsigned boundary=0;if(rank){auto cb=[&](unsigned){boundary++;};visit(0,k,0,rank,cb);
 for(auto x:cs){unsigned count=0;auto ce=[&](unsigned){count++;};visit(0,k|x,x,rank,ce);maxext=std::max(maxext,count);}}
 Key key{boundary+maxext,width,dense,k};if(key<best){best=key;K=k;comps=cs;}}assert(!comps.empty());}
 MaskVec table(unsigned domain,unsigned need){unsigned count=0;auto inc=[&](unsigned){count++;};visit(0,domain,need,20,inc);MaskVec v;v.reserve(count);auto append=[&](unsigned x){v.push_back(2*x);};visit(0,domain,need,20,append);std::sort(v.begin(),v.end());return v;}
 int get(const MaskVec&v,unsigned s){auto it=std::lower_bound(v.begin(),v.end(),2*s);return it==v.end()||(*it>>1)!=s?-1:int(*it&1);}
 U run(bool children,const std::vector<int>*sg=nullptr){
 MaskVec B=table(K,0);unsigned digest=0;
 auto tally=[&](unsigned s,bool win){if(sg)assert((*sg)[s]>=0 && bool((*sg)[s])==win);if(pc(s)==1 &&win)digest|=s;};
 auto dp=[&](MaskVec&v,unsigned domain){for(auto it=v.rbegin();it!=v.rend();++it){unsigned s=*it>>1;
 for(unsigned a=domain^s;!(*it&1)&&a;a&=a-1)if(get(v,s|(a&-a))==0)*it|=1;tally(s,*it&1);}};
 for(auto x:comps){MaskVec e=table(K|x,x);peak=std::max<unsigned>(peak,B.size()+e.size());cappeak=std::max<unsigned>(cappeak,B.capacity()+e.capacity());dp(e,K|x);
 for(auto&b:B)for(unsigned a=x;!(b&1)&&a;a&=a-1)if(get(e,(b>>1)|(a&-a))==0)b|=1;}
 dp(B,K);return children?digest:(B[0]&1);}
};
int main(){int n;std::cin>>n;assert(n==27);std::vector<Case> cs;unsigned sums[3]{},caps[3]{},safe=0;
 for(int j=0;j<n;j++){Case c;int m;std::cin>>c.suite>>c.n>>m;assert(c.n>0&&c.n<=20);c.edges.resize(m);for(auto&e:c.edges)std::cin>>e;assert(std::cin);cs.push_back(c);
 std::vector<int> sg(1u<<c.n,-1);for(int s=int(sg.size())-1;s>=0;s--){bool ok=true;for(auto e:c.edges)if((s&e)==e){ok=false;break;}if(!ok)continue;safe++;unsigned seen=0;for(unsigned a=(sg.size()-1)^s;a;a&=a-1){int g=sg[s|(a&-a)];if(g>=0)seen|=1u<<g;}sg[s]=__builtin_ctz(~seen);}
 int jx=0;for(int rank:{0,2,3}){Bit z(c,rank);for(int t:{0,1})assert(z.run(t,&sg)==packed(c,t,true).digest);sums[jx]+=z.peak;caps[jx++]+=z.cappeak;}
 }
 assert(safe==6367 && sums[0]==4655 && sums[1]==4403 && sums[2]==4333);
 std::cout<<"safe "<<safe<<" slots "<<sums[0]<<" "<<sums[1]<<" "<<sums[2]<<" capacity "<<caps[0]<<" "<<caps[1]<<" "<<caps[2]<<"\nsuite task dense pair triple packed strong_array (median us, 15 rotations)\n";
 auto solve=[](const Case&c,int a,int t)->U{if(a<3){Bit b(c,a==0?0:a+1);return b.run(t);}if(a==3)return packed(c,t,true).digest;Owner o(c,1u<<20,true);if(!t)return o.win(0);U d=0;for(int j=0;j<c.n;j++)d|=U(o.win(1u<<j))<<j;return d;};
 for(auto&c:cs)for(int t:{0,1})assert(solve(c,3,t)==solve(c,4,t));
 for(int s:{0,1,2})for(int t:{0,1}){std::vector<double> times[5];for(int r=0;r<15;r++)for(int k=0;k<5;k++){int a=(r+k)%5;auto st=Clock::now();for(auto&c:cs)if(c.suite==s)sink^=solve(c,a,t);times[a].push_back(std::chrono::duration<double,std::micro>(Clock::now()-st).count());}std::cout<<s<<" "<<t;for(auto&v:times){std::sort(v.begin(),v.end());std::cout<<" "<<v[7];}std::cout<<"\n";}
}
