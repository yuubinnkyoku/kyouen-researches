#include "kyouen_residual_micro.hpp"
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
#include <map>
#include <algorithm>
using U=uint64_t; using V=std::vector<U>;
using Clock=std::chrono::steady_clock;
struct Case{int suite,n; V edges;};
static const auto LO=[](){std::array<U,64> a{}; for(unsigned e=0;e<64;++e)for(unsigned s=0;s<64;++s)if((s&e)==e)a[e]|=U(1)<<s;return a;}();
inline bool bit(const V& a,unsigned s){return (a[s>>6]>>(s&63))&1ULL;}
inline void setbit(V& a,unsigned s){a[s>>6]|=U(1)<<(s&63);}
struct Retro{V A,P,N; unsigned rounds=0;};
Retro retro(const Case& c,int mode,bool sparse=false){ // 0 root, 1 all singleton children, 2 full states
    const unsigned ns=1U<<c.n,W=(ns+63)/64,high=W-1,lo=std::min(c.n,6);
    Retro r{V(W,~U(0)),V(W,0),V(W,0),0};
    if(ns<64)r.A[0]=(U(1)<<ns)-1;
    for(U e:c.edges){unsigned need=unsigned(e>>6),remain=high^need;U pat=LO[e&63];
        for(unsigned sub=remain;;sub=(sub-1)&remain){r.A[need|sub]&=~pat;if(!sub)break;}}
    V tmp(W); // A minus N
    std::vector<unsigned> active; if(sparse){for(unsigned u=0;u<W;++u)if(r.A[u])active.push_back(u);}
    auto pred_at=[&](const V& x,unsigned u){U a=0,word=x[u];
        for(unsigned i=0;i<lo;++i)a|=(word>>(1U<<i))&~LO[1U<<i];
        for(unsigned m=high^u;m;m&=m-1){unsigned b=m&-m;a|=x[u|b];}return a;};
    auto done=[&](){if(mode==0)return bool((r.P[0]|r.N[0])&1);
        if(mode==1){for(int i=0;i<c.n;++i)if(!bit(r.P,1U<<i)&&!bit(r.N,1U<<i))return false;return true;}
        if(sparse){for(unsigned u:active)if(r.A[u]&~(r.P[u]|r.N[u]))return false;}else{for(unsigned u=0;u<W;++u)if(r.A[u]&~(r.P[u]|r.N[u]))return false;}return true;};
    while(!done()){
        auto stepN=[&](unsigned u){r.N[u]=r.A[u]&pred_at(r.P,u);tmp[u]=r.A[u]&~r.N[u];};
        auto stepP=[&](unsigned u){r.P[u]=r.A[u]&~pred_at(tmp,u);assert(!(r.P[u]&r.N[u]));};
        if(sparse){for(unsigned u:active)stepN(u);for(unsigned u:active)stepP(u);}else{for(unsigned u=0;u<W;++u)stepN(u);for(unsigned u=0;u<W;++u)stepP(u);}
        ++r.rounds;assert(r.rounds<=unsigned(c.n+1));
    }return r;
}
struct Direct{const Case&c; unsigned full; std::vector<int8_t> memo; std::vector<V> inc; U calls=0,expanded=0,hits=0;
    Direct(const Case&x):c(x),full((1U<<x.n)-1),memo(1U<<x.n,-1),inc(x.n){for(U e:c.edges)for(int i=0;i<c.n;++i)if(e&(1ULL<<i))inc[i].push_back(e);}
    int win(unsigned s){++calls;if(memo[s]>=0){++hits;return memo[s];}++expanded;
        for(unsigned m=full^s;m;m&=m-1){unsigned b=m&-m,t=s|b;int i=__builtin_ctz(b);bool safe=true;
            for(U e:inc[i])if((t&e)==e){safe=false;break;}if(safe&&!win(t))return memo[s]=1;}
        return memo[s]=0;
    }
};
struct Result{U digest=0,calls=0,expanded=0,hits=0;};
Result raw(const Case&c,int mode){Direct d(c);U r=0;if(mode==0)r=d.win(0);else for(int i=0;i<c.n;++i)r|=U(d.win(1U<<i))<<i;return {r,d.calls,d.expanded,d.hits};}
Result existing(const Case&c,int mode){using namespace kyouen_residual;State s{(1ULL<<c.n)-1,c.edges};std::map<Key,int> memo;Stats st;U budget=10000000,r=0;
    auto solve=[&](State x){int y=outcome(std::move(x),memo,budget,&st,true);if(y<0)throw std::runtime_error("bounded baseline exhausted");return y;};
    if(mode==0)r=solve(s);else for(int i=0;i<c.n;++i)r|=U(solve(play(s,i)))<<i;return {r,st.calls,U(memo.size()),st.memo_hits};}
Result packed(const Case&c,int mode,bool sparse=false){auto r=retro(c,mode,sparse);U d=0;if(mode==0)d=bit(r.N,0);else for(int i=0;i<c.n;++i)d|=U(bit(r.N,1U<<i))<<i;return {d,r.rounds,0,0};}
void audit(const Case&c){unsigned ns=1U<<c.n;std::vector<int> g(ns,-1);auto br=retro(c,2), sr=retro(c,2,true);assert(br.A==sr.A&&br.P==sr.P&&br.N==sr.N&&br.rounds==sr.rounds);
    for(int s=int(ns)-1;s>=0;--s){bool safe=true;for(U e:c.edges)if((U(s)&e)==e){safe=false;break;}
        assert(bit(br.A,s)==safe);if(!safe){assert(!bit(br.P,s)&&!bit(br.N,s));continue;}
        U seen=0;
        for(unsigned m=(ns-1)^unsigned(s);m;m&=m-1){unsigned t=unsigned(s)|(m&-m);if(g[t]>=0)seen|=U(1)<<g[t];}
        int mex=0;while((seen>>mex)&1)++mex;g[s]=mex;assert(bit(br.N,s)==bool(mex)&&bit(br.P,s)==!mex);
    }
    for(int mode=0;mode<2;++mode){auto a=raw(c,mode),b=packed(c,mode),d=existing(c,mode),sp=packed(c,mode,true);U expected=0;if(mode==0)expected=g[0]!=0;else for(int i=0;i<c.n;++i)expected|=U(g[1U<<i]!=0)<<i;
        assert(a.digest==expected&&b.digest==expected&&d.digest==expected&&sp.digest==expected);}
}
volatile U sink=0;
int main(){int count;if(!(std::cin>>count)||count!=18)return 2;std::vector<Case> cases;
    for(int j=0;j<count;++j){Case c;int m;std::cin>>c.suite>>c.n>>m;assert(c.n>=1&&c.n<=20);c.edges.resize(m);for(U&e:c.edges)std::cin>>e;assert(std::cin);cases.push_back(std::move(c));}
    for(const auto&c:cases)audit(c);
    std::mt19937 gen(20261231);int random_checks=0;
    for(int n=1;n<=9;++n)for(int j=0;j<20;++j){Case c{-1,n,{}};for(unsigned s=1;s<(1U<<n);++s){int r=__builtin_popcount(s);if(r>=2&&r<=4&&gen()%100<15)c.edges.push_back(s);}c.edges=kyouen_residual::minimal(std::move(c.edges));audit(c);++random_checks;}
    std::cout<<"{\"random_checks\":"<<random_checks<<",\"suites\":[";
    const char* names[]={"array_root","array_all","existing_root","existing_all","packed_root","packed_all","sparse_root","sparse_all"};
    auto measure=[&](int method,const Case&c){int mode=method%2;return method<2?raw(c,mode):method<4?existing(c,mode):packed(c,mode,method>=6);};
    for(int suite=0;suite<2;++suite){if(suite)std::cout<<',';std::cout<<"{\"suite\":"<<suite<<",\"records\":[";bool first=true;
        for(const auto&c:cases)if(c.suite==suite){if(!first)std::cout<<',';first=false;auto r=retro(c,2);U safe=0;for(U a:r.A)safe+=__builtin_popcountll(a);std::cout<<"{\"n\":"<<c.n<<",\"edges\":"<<c.edges.size()<<",\"safe\":"<<safe<<",\"rounds\":"<<r.rounds<<",\"root_N\":"<<bit(r.N,0)<<'}';}
        std::cout<<"],\"metrics\":{";
        for(int m=0;m<8;++m){if(m)std::cout<<',';U calls=0,expanded=0,hits=0;for(auto&c:cases)if(c.suite==suite){auto z=measure(m,c);calls+=z.calls;expanded+=z.expanded;hits+=z.hits;}
            std::cout<<'\"'<<names[m]<<"\":{\"calls_or_rounds\":"<<calls<<",\"memo_entries_or_expansions\":"<<expanded<<",\"hits\":"<<hits<<'}';}
        std::array<std::vector<double>,8> times;
        for(int rep=0;rep<101;++rep){for(int k=0;k<8;++k){int m=(rep%2)?7-k:k;auto t=Clock::now();for(const auto&c:cases)if(c.suite==suite)sink^=measure(m,c).digest;times[m].push_back(std::chrono::duration<double,std::micro>(Clock::now()-t).count());}}
        std::cout<<"},\"timing_us_min_med_max\":{";for(int m=0;m<8;++m){if(m)std::cout<<',';auto&v=times[m];std::sort(v.begin(),v.end());std::cout<<'\"'<<names[m]<<"\":["<<v.front()<<','<<v[v.size()/2]<<','<<v.back()<<']';}std::cout<<"}}";
    }
    std::cout<<"],\"repetitions\":101,\"status\":\"PASS\"}\n";
}
