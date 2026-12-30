#include <functional>
#include <unordered_map>
#include "dispatch_subset.inc"
using W=uint32_t;
std::array<std::unordered_map<W,unsigned char>,6> tab;
unsigned mex(W a){return __builtin_ctz(~a);}
unsigned sg5(W code){int g[32];for(int s=31;s>=0;s--){bool ok=true;for(W e=code;e;e&=e-1){unsigned x=__builtin_ctz(e);if((s&x)==x){ok=false;break;}}g[s]=-1;if(!ok)continue;W a=0;for(W m=31^s;m;m&=m-1)if(g[s|(m&-m)]>=0)a|=1u<<g[s|(m&-m)];g[s]=mex(a);}return g[0];}
void build(){for(int n=0;n<=5;n++){W full=(1u<<n)-1;std::vector<unsigned> E;for(W e=1;e<=full;e++)if(__builtin_popcount(e)>=2)E.push_back(e);std::function<void(size_t,W)> gen=[&](size_t i,W c){if(i==E.size()){tab[n][c]=sg5(c)^((5-n)&1);return;}gen(i+1,c);unsigned e=E[i];for(W t=c;t;t&=t-1){unsigned x=__builtin_ctz(t);if((x&e)==x||(x&e)==e)return;}gen(i+1,c|(1u<<e));};gen(0,0);}}
struct Solve{
 W full,pair[20]{};std::vector<W> he[20],all;std::vector<unsigned char> memo;int use;unsigned calls=0,hits=0;
 Solve(const Case&c,int u):full((1u<<c.n)-1),memo(full+1,255),use(u){for(auto e:c.edges){all.push_back(e);for(W m=e;m;m&=m-1){int i=__builtin_ctz(m);if(__builtin_popcount(e)==2)pair[i]|=e^(1u<<i);else he[i].push_back(e);}}}
 int lookup(W s){W block=0,core=0;for(W e:all){W r=e&~s;if(!(r&(r-1)))block|=r;}
 // Cheap available-vertex gate before exact minimal-edge support normalization.
 if(use==2){W avail=full&~(s|block);int k=__builtin_popcount(avail);if(k>5)return -1;W code=0;for(W e:all){W r=e&~s;if(r&block)continue;W x=0,b=1;for(W m=avail;m;m&=m-1,b<<=1)if(r&(m&-m))x|=b;code|=1u<<x;}for(W c=code;c;c&=c-1){unsigned e=__builtin_ctz(c);for(unsigned t=e&(e-1);t;t=(t-1)&e)if(code&(1u<<t)){code&=~(1u<<e);break;}}return tab[k].at(code);}
 std::vector<W> D;for(W e:all){W r=e&~s;if(r&block)continue;D.push_back(r);}
 std::sort(D.begin(),D.end());D.erase(std::unique(D.begin(),D.end()),D.end());
 std::vector<W> E;for(W r:D){bool minimal=true;for(W t:E)if((t&r)==t){minimal=false;break;}if(minimal){E.push_back(r);core|=r;}}
 int k=__builtin_popcount(core);if(k>5)return -1;W code=0;
 for(W r:E){W x=0,b=1;for(W m=core;m;m&=m-1,b<<=1)if(r&(m&-m))x|=b;code|=1u<<x;}
 return tab[k].at(code)^(__builtin_popcount(full&~(s|block|core))&1);
 }
 int win(W s){auto &v=memo[s];if(v!=255)return v;++calls;if(use){int z=lookup(s);if(z>=0){++hits;return v=bool(z);}}
 for(W m=full^s;m;m&=m-1){int i=__builtin_ctz(m);if(pair[i]&s)continue;W t=s|(m&-m);bool ok=true;for(W e:he[i])if((t&e)==e){ok=false;break;}if(ok&&!win(t))return v=1;}return v=0;}
};
unsigned independent(int n,W code){W full=(1u<<n)-1;std::array<std::vector<W>,5> inc;for(W t=code;t;t&=t-1){W e=__builtin_ctz(t);for(W m=e;m;m&=m-1)inc[__builtin_ctz(m)].push_back(e);}
 int memo[32];std::fill(memo,memo+32,-1);std::function<int(W)> sg=[&](W s){if(memo[s]>=0)return memo[s];W seen=0;for(W m=full^s;m;m&=m-1){W b=m&-m,u=s|b;bool ok=true;for(W e:inc[__builtin_ctz(b)])if((u&e)==e){ok=false;break;}if(ok)seen|=1u<<sg(u);}return memo[s]=mex(seen);};return sg(0);}
int main(){auto start=Clock::now();build();std::cout<<"counts";for(auto&t:tab)std::cout<<" "<<t.size();std::cout<<" build_us "<<std::chrono::duration<double,std::micro>(Clock::now()-start).count()<<"\n";size_t expect[6]={1,1,2,9,114,6894};unsigned count=0;for(int i=0;i<6;i++){assert(tab[i].size()==expect[i]);for(auto [key,value]:tab[i]){assert(independent(i,key)==value);count++;}}assert(count==7021);std::cout<<"independent table entries "<<count<<"\n";int N;std::cin>>N;std::vector<Case> C;unsigned eligible=0,eligible2=0,total=0;for(int j=0;j<N;j++){Case c;int m;std::cin>>c.suite>>c.n>>m;c.edges.resize(m);for(auto&e:c.edges)std::cin>>e;C.push_back(c);Solve a(c,1),b(c,2);std::vector<int> ref(1u<<c.n,-1);for(int s=ref.size()-1;s>=0;s--){bool legal=true;for(auto e:c.edges)if((s&e)==e){legal=false;break;}if(!legal)continue;W seen=0;for(W m=a.full^s;m;m&=m-1){auto z=ref[s|(m&-m)];if(z>=0)seen|=1u<<z;}ref[s]=mex(seen);total++;int z=a.lookup(s);if(z>=0){eligible++;assert(z==ref[s]);}z=b.lookup(s);if(z>=0){eligible2++;assert(z==ref[s]);}}}
 std::cout<<"checked "<<total<<" eligible "<<eligible<<" "<<eligible2<<"\n";auto solve=[](const Case&c,int mode,int route){if(route==3)return packed(c,mode,true).digest;Solve s(c,route);if(!mode)return U(s.win(0));U d=0;for(int j=0;j<c.n;j++)d|=U(s.win(1u<<j))<<j;return d;};
 for(auto&c:C)for(int m:{0,1})assert(solve(c,m,0)==solve(c,m,1)&&solve(c,m,0)==solve(c,m,2)&&solve(c,m,0)==solve(c,m,3));
 for(int s:{0,1,2})for(int m:{0,1}){std::vector<double> tm[4];unsigned calls[3]{},hits[3]{};for(auto&c:C)if(c.suite==s)for(int r:{0,1,2}){Solve q(c,r);if(m)for(int i=0;i<c.n;i++)q.win(1u<<i);else q.win(0);calls[r]+=q.calls;hits[r]+=q.hits;}
 for(int t=0;t<15;t++)for(int j=0;j<4;j++){int r=(t+j)%4;auto b=Clock::now();for(auto&c:C)if(c.suite==s)sink^=solve(c,m,r);tm[r].push_back(std::chrono::duration<double,std::micro>(Clock::now()-b).count());}
 std::cout<<s<<" "<<m<<" calls "<<calls[0]<<" "<<calls[1]<<" "<<calls[2]<<" hits "<<hits[1]<<" "<<hits[2]<<" us";for(auto&t:tm){std::sort(t.begin(),t.end());std::cout<<" "<<t[7];}std::cout<<"\n";}
}
