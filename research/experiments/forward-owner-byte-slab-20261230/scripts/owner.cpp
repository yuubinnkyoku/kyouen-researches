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
U calc(const Case&c,int algo,int task){if(algo==2&&task<2)return packed(c,task,true).digest;if(algo==3)return run_dispatch(c,task!=0,20,false).digest;
 auto solve=[&](int i){if(algo==0||algo==4){Owner x(c,1u<<20,algo==4);assert(!x.memo.empty());if(i!=-2)return U(x.win(i<0?0:1u<<i));U a=0;for(int j=0;j<c.n;j++)a|=U(x.win(1u<<j))<<j;return a;}
 if(algo==1){if(i==-2)return raw(c,1).digest;Direct x(c);return U(x.win(i<0?0:1u<<i));}
 using namespace kyouen_residual;State s{(1u<<c.n)-1,c.edges};auto p=play(s,i);int g=closed_grundy(p);return g>=0?U(g!=0):packed(compact(p),0,true).digest;};
 if(task<2)return solve(task==0?-1:-2);U a=0;for(int j=0;j<c.n;j++)a|=solve(j)<<j;return a;}
int main(){int n;std::cin>>n;assert(n==27);std::vector<Case> cs;for(int j=0;j<n;j++){Case c;int l;std::cin>>c.suite>>c.n>>l;c.edges.resize(l);for(auto&e:c.edges)std::cin>>e;assert(std::cin);cs.push_back(c);}
 unsigned total=0,safe=0;for(auto&c:cs){Owner x(c,1u<<20);assert(x.slots&&Owner(c,x.slots-1).memo.empty());total+=x.slots;std::vector<int> sg(1u<<c.n,-1);std::vector<bool> used(x.slots);
 for(int s=sg.size()-1;s>=0;s--){bool ok=true;for(auto e:c.edges)if((s&e)==e){ok=false;break;}if(!ok)continue;safe++;unsigned ix=x.index(s);assert(ix<x.slots&&!used[ix]);used[ix]=true;unsigned seen=0;for(unsigned m=x.full^s;m;m&=m-1){int g=sg[s|(m&-m)];if(g>=0)seen|=1u<<g;}sg[s]=__builtin_ctz(~seen);assert(x.win(s)==bool(sg[s]));}
 for(int t=0;t<3;t++)for(int a=1;a<5;a++)assert(calc(c,a,t)==calc(c,0,t));}
 std::cout<<"capacity "<<total<<" safe "<<safe<<"\nsuite task owner direct packed dispatch strong_array (median_us; 21 repetitions)\n";for(int s=0;s<3;s++)for(int t=0;t<3;t++){std::vector<double> z[5];for(int r=0;r<21;r++)for(int k=0;k<5;k++){int a=(r+k)%5;auto start=Clock::now();for(auto&c:cs)if(c.suite==s)sink^=calc(c,a,t);z[a].push_back(std::chrono::duration<double,std::micro>(Clock::now()-start).count());}std::cout<<s<<" "<<t;for(auto&v:z){std::sort(v.begin(),v.end());std::cout<<" "<<v[10];}std::cout<<"\n";}}
