#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using L=long long;
using V=std::array<L,3>;
using Q=std::array<int,4>;
using U=uint32_t;
L det(const std::array<std::array<L,4>,4>& m){
 std::array<int,4> p{0,1,2,3};L d=0;
 do{int inv=0;L val=1;for(int i=0;i<4;i++){val*=m[i][p[i]];for(int j=0;j<i;j++)inv+=p[j]>p[i];}d+=(inv%2?-val:val);}while(std::next_permutation(p.begin(),p.end()));return d;
}
V norm(V x){L g=std::gcd(std::gcd(x[0],x[1]),x[2]);if(!g)return x;for(auto &a:x)a/=g;for(auto a:x)if(a){if(a<0)for(auto &b:x)b=-b;break;}return x;}
V coeff(Q q,int n){V v{};for(int s=0;s<3;s++){std::array<std::array<L,4>,4> m{};for(int i=0;i<4;i++){L x=q[i]/n,y=q[i]%n;m[i]={1,x,y,s==0?x*x:s==1?2*x*y:y*y};}v[s]=det(m);}return norm(v);}
U mask(Q q){U b=0;for(int i:q)b|=U(1)<<i;return b;}
V cross(V a,V b){return norm({a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]});}
L dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
bool square(L n){if(n<0)return false;L s=std::sqrt((long double)n);while(s*s<n)s++;return s*s==n;}
bool normsum(L d){if(d<=0)return false;for(L a=0;a*a<=d;a++)if(square(d-a*a))return true;return false;}
std::pair<int,int> game(const std::vector<U>&e){
 constexpr U N=1u<<16, F=N-1;
 std::vector<int> g(N,-1);std::vector<char> unsafe(N,0);
 for(U x:e){U complement=F^x;for(U s=complement;;s=(s-1)&complement){unsafe[s|x]=1;if(!s)break;}}
 int count=0;for(int s=F;s>=0;s--)if(!unsafe[s]){U seen=0;for(U c=F^U(s);c;c&=c-1){int t=g[s|(c&-c)];if(t>=0)seen|=1u<<t;}g[s]=__builtin_ctz(~seen);count++;}
 std::array<std::vector<U>,16> incident;for(U x:e)for(U c=x;c;c&=c-1){auto i=__builtin_ctz(c);incident[i].push_back(x);}
 std::vector<int> memo(N,-1);int count2=0;
 std::function<int(U)> dfs=[&](U s){if(memo[s]!=-1)return memo[s];U seen=0;for(U c=F^s;c;c&=c-1){U b=c&-c,t=s|b;bool ok=true;for(U x:incident[__builtin_ctz(b)])if((x&t)==x){ok=false;break;}if(ok)seen|=1u<<dfs(t);}count2++;return memo[s]=__builtin_ctz(~seen);};
 int z=dfs(0);assert(z==g[0]&&count2==count&&memo==g);return {z,count};
}
std::vector<U> orbit(const std::vector<U>&e,int n){std::vector<U> best;for(int s=0;s<8;s++){std::vector<U> r;for(U m:e){U q=0;for(U c=m;c;c&=c-1){int i=__builtin_ctz(c),x=i/n,y=i%n;if(s&1)std::swap(x,y);if(s&2)x=n-1-x;if(s&4)y=n-1-y;q|=1u<<(x*n+y);}r.push_back(q);}std::sort(r.begin(),r.end());if(s==0||r<best)best=r;}return best;}
int main(){
 for(int n=2;n<=5;n++){
 std::map<V,std::vector<U>> cs;int total=0;
 for(int i=0;i<n*n;i++)for(int j=i+1;j<n*n;j++)for(int k=j+1;k<n*n;k++)for(int l=k+1;l<n*n;l++){Q q{i,j,k,l};cs[coeff(q,n)].push_back(mask(q));total++;}
 std::vector<U> automatic=cs[V{}];cs.erase(V{});std::vector<V> vs;for(auto&[v,m]:cs)vs.push_back(v);
 std::set<V> pd;for(size_t i=0;i<vs.size();i++)for(size_t j=i+1;j<vs.size();j++){auto g=cross(vs[i],vs[j]);if(g[0]>0&&g[0]*g[2]-g[1]*g[1]>0)pd.insert(g);}
 std::vector<std::vector<U>> patterns{automatic};int singleton=0, rank2=0;
 for(V v:vs){L d=v[1]*v[1]-4*v[0]*v[2];if(!normsum(d))continue;singleton++;auto p=automatic;p.insert(p.end(),cs[v].begin(),cs[v].end());patterns.push_back(std::move(p));}
 for(V g:pd){if(!square(g[0]*g[2]-g[1]*g[1]))continue;rank2++;auto p=automatic;int c=0;for(V v:vs)if(dot(v,g)==0){c++;p.insert(p.end(),cs[v].begin(),cs[v].end());}assert(c>=2);patterns.push_back(std::move(p));}
 for(auto&p:patterns)std::sort(p.begin(),p.end());
 assert(std::set<std::vector<U>>(patterns.begin(),patterns.end()).size()==patterns.size());
 std::cout<<n<<"x"<<n<<" quadruples="<<total<<" automatic="<<automatic.size()<<" classes="<<vs.size()<<" singleton="<<singleton<<" pd_rank2="<<pd.size()<<" square_rank2="<<rank2<<" patterns="<<patterns.size()<<"\n";
 if(n!=4)continue;
 std::map<int,int> hist,ohist;std::map<std::vector<U>,int> orbits;L states=0;
 for(auto&p:patterns){auto [z,c]=game(p);hist[z]++;states+=c;auto canon=orbit(p,n);if(orbits.count(canon))assert(orbits[canon]==z);else orbits[canon]=z;}
 for(auto&[p,z]:orbits)ohist[z]++;
 std::cout<<"hist";for(auto [z,c]:hist)std::cout<<" "<<z<<":"<<c;std::cout<<" states="<<states<<"\norbits="<<orbits.size()<<" hist";for(auto [z,c]:ohist)std::cout<<" "<<z<<":"<<c;std::cout<<"\n";
 std::vector<U> ordinary=automatic,shear=automatic;for(V v:vs){if(dot(v,{1,0,1})==0)ordinary.insert(ordinary.end(),cs[v].begin(),cs[v].end());if(dot(v,{2,1,1})==0)shear.insert(shear.end(),cs[v].begin(),cs[v].end());}
 // Verify both transforms directly on every quadruple, independent of coefficient predicate.
 for(int mode=0;mode<2;mode++){std::vector<U> direct;for(int i=0;i<16;i++)for(int j=i+1;j<16;j++)for(int k=j+1;k<16;k++)for(int l=k+1;l<16;l++){Q q{i,j,k,l};std::array<std::array<L,4>,4> m{};for(int a=0;a<4;a++){L x=q[a]/4,y=q[a]%4,X=mode?-x-y:x,Y=mode?-x:y;m[a]={1,X,Y,X*X+Y*Y};}if(!det(m))direct.push_back(mask(q));}auto p=mode?shear:ordinary;std::sort(p.begin(),p.end());std::sort(direct.begin(),direct.end());assert(direct==p);}
 auto [g0,c0]=game(ordinary);auto [gg,cg]=game(automatic);auto [g1,c1]=game(shear);
 std::cout<<"ordinary="<<g0<<" generic="<<gg<<" A[[-1,-1],[-1,0]]="<<g1<<" edges="<<ordinary.size()<<"/"<<automatic.size()<<"/"<<shear.size()<<"\n";
 }
}
