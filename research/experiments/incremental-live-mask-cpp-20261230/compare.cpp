#include <iomanip>
#include <tuple>
#include "lut_subset.inc" // Exact K8117 ungated strong array Solve::win; pin in verify.sh.
struct Inc : Solve {
    explicit Inc(const Case& c): Solve(c,0) {}
    W next(W t,W A,W b,int i) const {
        W out=A & ~(b|pair[i]);
        for (W e:he[i]) {
            const W r=e & ~t;
            // t is safe so r is nonzero; include this test explicitly.
            if (r && !(r & (r-1))) out &= ~r;
        }
        return out;
    }
    // Same direct strong loop specialized to use==0; no unused runtime gate branch.
    int direct(W s) {
        auto &v=memo[s]; if(v!=255)return v;
        ++calls;
        for(W m=full^s;m;m&=m-1){
            W b=m & -m;
            int i=__builtin_ctz(b);
            if(pair[i]&s)continue;
            W t=s|b;bool ok=true;
            for(W e:he[i])if((t&e)==e){ok=false;break;}
            if(ok&&!direct(t))return v=1;
        }
        return v=0;
    }
    int eager(W s,W A) {
        auto &v=memo[s]; if(v!=255)return v;
        ++calls;
        for(W m=A;m;m&=m-1) {
            W b=m & -m,t=s|b;
            if(!eager(t,next(t,A,b,__builtin_ctz(b))))return v=1;
        }
        return v=0;
    }
    int lazy(W s,W parentA,W b) {
        auto &v=memo[s]; if(v!=255)return v;
        ++calls;
        W A=b?next(s,parentA,b,__builtin_ctz(b)):full;
        for(W m=A;m;m&=m-1) {
            W d=m & -m;
            if(!lazy(s|d,A,d))return v=1;
        }
        return v=0;
    }
};
// Mode 0: root. 1: all singleton children, but no root request (K8117).
// Mode 2: root FIRST, then all children in the same board-specific memo (K8120).
template<int R>
U query(Inc &a,int n,int mode) {
    auto f=[&](W s)->int {
        if constexpr(R==0) return a.win(s);
        if constexpr(R==3) return a.direct(s);
        if constexpr(R==1) return a.eager(s,s?a.next(s,a.full,s,__builtin_ctz(s)):a.full);
        return a.lazy(s,a.full,s);
    };
    U result=0;
    if(mode!=1) result=U(f(0))<<n;
    if(mode!=0) for(int j=0;j<n;++j) result|=U(f(1u<<j))<<j;
    return result;
}
template<int R> U solve(const Case& c,int mode) {
    Inc a(c);
    return query<R>(a,c.n,mode);
}

struct Counts {uint64_t legal=0, arcs=0;};
Counts audit_all(const Case& c) {
    Inc a(c);
    const W N=a.full+1;
    std::vector<int> rawsg(N,-1), incsg(N,-1);
    std::vector<W> live(N,0);
    Counts out;
    for(W s=N;s--;) {
        bool bad=false;
        for(U e:c.edges) if((e&s)==e){bad=true;break;}
        if(bad)continue;
        ++out.legal;
        W z=0;
        for(W m=a.full^s;m;m&=m-1) {
            W b=m & -m;
            if(rawsg[s|b]>=0) {
                z |= 1u<<rawsg[s|b]; live[s] |= b;
            }
        }
        rawsg[s]=__builtin_ctz(~z);
    }
    assert(live[0]==a.full);
    std::function<int(W,W)> rec=[&](W s,W A) {
        // Compared even at memo hits, so all incoming arcs are checked.
        assert(A==live[s]);
        if(incsg[s]>=0)return incsg[s];
        W z=0;
        for(W m=A;m;m&=m-1) {
            W b=m & -m,t=s|b;
            ++out.arcs;
            z|=1u<<rec(t,a.next(t,A,b,__builtin_ctz(b)));
        }
        return incsg[s]=__builtin_ctz(~z);
    };
    rec(0,a.full);
    assert(rawsg==incsg);
    for(int m=0;m<3;++m) {
        Inc x(c),y(c),w(c),d(c);
        U v=query<0>(x,c.n,m);
        assert(v==query<1>(y,c.n,m) && v==query<2>(w,c.n,m) && v==query<3>(d,c.n,m));
        assert(x.calls==y.calls && x.calls==w.calls && x.memo==y.memo && x.memo==w.memo && x.calls==d.calls && x.memo==d.memo);
        U ref=(m!=1)?(U(rawsg[0]!=0)<<c.n):0;
        if(m!=0)for(int i=0;i<c.n;++i) ref|=U(rawsg[1u<<i]!=0)<<i;
        assert(v==ref);
    }
    return out;
}
int main(){
    int ncase=0; std::cin>>ncase; assert(ncase==27);
    std::vector<Case> C; uint64_t states=0,arcs=0;
    for(int j=0;j<ncase;j++) {
        Case c;int nedge;
        std::cin>>c.suite>>c.n>>nedge;assert(c.suite>=0 && c.suite<3 && c.n>=1 && c.n<=20);
        c.edges.resize(nedge);
        for(auto &e:c.edges){std::cin>>e; assert((e>>c.n)==0 && __builtin_popcountll(e)>=2);}
        assert(std::cin);
        auto q=audit_all(c);states+=q.legal;arcs+=q.arcs;C.push_back(c);
    }
    assert(states==6367);
    std::cout<<"legal="<<states<<" arcs="<<arcs<<" cases="<<ncase<<" all-state SG, legal masks and three query traces PASS\n";
    // Each measurement includes preprocessing, memo allocation/fill, search and destruction.
    // All 24 permutations repeated four times, per-round timings averaged over 4 cold batches.
    constexpr int rounds=96,batch=4;
    std::cout<<std::fixed<<std::setprecision(3)<<"suite mode miss med_us(K8117,eager,lazy,direct) paired_speedup_median(K8117/eager,K8117/lazy,direct/eager,direct/lazy)\n";
    for(int suite:{0,1,2})for(int mode:{0,1,2}) {
        unsigned misses=0;for(const auto &c:C)if(c.suite==suite){Inc a(c);query<0>(a,c.n,mode);misses+=a.calls;}
        std::vector<double> ts[4],rat[4];
        std::array<int,4> perm={0,1,2,3};
        for(int rep=0;rep<rounds;rep++){
            double local[4]{};
            for(int r:perm){
                auto start=Clock::now();
                for(int it=0;it<batch;it++)for(const auto &c:C)if(c.suite==suite)
                    sink^=r==0?solve<0>(c,mode):r==1?solve<1>(c,mode):r==2?solve<2>(c,mode):solve<3>(c,mode);
                auto dur=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/batch;
                assert(dur>0);ts[r].push_back(dur);local[r]=dur;
            }
            std::next_permutation(perm.begin(),perm.end());
            for(int i=0;i<2;i++){
                rat[i].push_back(local[0]/local[i+1]);
                rat[2+i].push_back(local[3]/local[i+1]);
            }
        }
        auto med=[](std::vector<double>&v){std::sort(v.begin(),v.end());return (v[rounds/2-1]+v[rounds/2])/2;};
        std::cout<<suite<<" "<<mode<<" "<<misses;
        for(auto &t:ts)std::cout<<" "<<med(t);
        for(auto &t:rat)std::cout<<" "<<med(t);
        std::cout<<"\n";
    }
}
