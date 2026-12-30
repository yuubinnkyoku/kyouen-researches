#include <numeric>
#include "k8122_subset.inc" // exact Inc and original query, pinned upstream
// Permutation p[new]=old; q[old]=new. Preserve original edge enumeration order.
struct Perm {
    Case c;
    std::array<int,20> p{},q{};
    explicit Perm(const Case &x):c{x.suite,x.n,{}} {
        std::array<int,20> deg{},hi{};
        for(W e:x.edges) {
            auto &a=(__builtin_popcount(e)==2)?deg:hi;
            for(W m=e;m;m&=m-1) ++a[__builtin_ctz(m)];
        }
        std::iota(p.begin(),p.begin()+x.n,0);
        std::sort(p.begin(),p.begin()+x.n,[&](int i,int j){
            return std::make_tuple(-deg[i],-hi[i],i)<std::make_tuple(-deg[j],-hi[j],j);
        });
        for(int j=0;j<x.n;++j)q[p[j]]=j;
        c.edges.reserve(x.edges.size());
        for(W e:x.edges)c.edges.push_back(to_new(e));
    }
    W to_new(W s) const {
        W x=0;for(W m=s;m;m&=m-1)x|=W(1)<<q[__builtin_ctz(m)];return x;
    }
    W to_old(W s) const {
        W x=0;for(W m=s;m;m&=m-1)x|=W(1)<<p[__builtin_ctz(m)];return x;
    }
};
U perm_query(Inc &s,const Perm &p,int mode,bool scheduled=false) {
    // Both routes return bits in original ID coordinates. By default external singleton
    // requests retain original order. scheduled=true is a separate scheduling ablation.
    U out=0;
    if(mode!=1)out=U(s.lazy(0,s.full,0))<<p.c.n;
    if(mode!=0)for(int j=0;j<p.c.n;++j) {
        int old=scheduled?p.p[j]:j;
        W b=1u<<p.q[old];
        out|=U(s.lazy(b,s.full,b))<<old;
    }
    return out;
}
template<int R> U run(const Case &c,int mode) {
    if constexpr(R==0){Inc a(c);return query<2>(a,c.n,mode);}
    else {Perm p(c);Inc a(p.c);return perm_query(a,p,mode,R==2);}
}
struct Record {
    uint64_t counts[3][3]{};
    uint64_t legal=0,arcs=0;
};
void audit(const Case&c,Record &r) {
    Perm p(c);
    for(size_t j=0;j<c.edges.size();++j)assert(p.to_old(p.c.edges[j])==c.edges[j]);
    for(int j=0;j<c.n;++j)assert(p.p[p.q[j]]==j);
    // Independent reference in original coordinates; full subset legality, reverse mex.
    const W N=1u<<c.n;
    std::vector<int> g(N,-1);
    std::vector<W> A(N);
    for(W s=N;s--;) {
        bool bad=false;for(W e:c.edges)if((e&s)==e){bad=true;break;}
        if(bad)continue;
        ++r.legal;
        W z=0;
        for(W m=(N-1)^s;m;m&=m-1){W b=m&-m;if(g[s|b]>=0){A[s]|=b;z|=1u<<g[s|b];++r.arcs;}}
        g[s]=__builtin_ctz(~z);
    }
    Inc all(p.c);
    std::vector<int> perm_sg(N,-1);
    std::function<int(W,W)> rec=[&](W s,W a) {
        W old=p.to_old(s);
        assert(p.to_new(old)==s&&p.to_old(a)==A[old]&&g[old]>=0);
        if(perm_sg[s]>=0)return perm_sg[s];
        W z=0;
        for(W m=a;m;m&=m-1){W b=m&-m;z|=1u<<rec(s|b,all.next(s|b,a,b,__builtin_ctz(b)));}
        int v=__builtin_ctz(~z);assert(g[old]==v);return perm_sg[s]=v;
    };
    assert(rec(0,N-1)==g[0]);
    for(W s=0;s<N;++s)assert(g[s]==perm_sg[p.to_new(s)]);
    for(int m=0;m<3;++m) {
        U ref=0;if(m!=1)ref=U(g[0]!=0)<<c.n;
        if(m!=0)for(int i=0;i<c.n;++i)ref|=U(g[1u<<i]!=0)<<i;
        Inc a(c),b(p.c),d(p.c);
        assert(query<2>(a,c.n,m)==ref);
        assert(perm_query(b,p,m)==ref);
        assert(perm_query(d,p,m,true)==ref);
        for(W s=0;s<N;++s) {
            if(a.memo[s]!=255)assert(g[s]>=0&&a.memo[s]==bool(g[s]));
            W t=p.to_new(s);
            if(b.memo[t]!=255)assert(g[s]>=0&&b.memo[t]==bool(g[s]));
            if(d.memo[t]!=255)assert(g[s]>=0&&d.memo[t]==bool(g[s]));
        }
        r.counts[m][0]+=a.calls;r.counts[m][1]+=b.calls;r.counts[m][2]+=d.calls;
    }
}
double median(std::vector<double> v){std::sort(v.begin(),v.end());auto n=v.size();return .5*(v[(n-1)/2]+v[n/2]);}
int main(int argc,char**argv) {
    bool timing=argc==1;
    int nc;std::cin>>nc;assert(nc>0);std::vector<Case>C;Record R[3];
    for(int j=0;j<nc;++j){Case c;int m;std::cin>>c.suite>>c.n>>m;assert(c.suite>=0&&c.suite<3&&c.n>=1&&c.n<=20);c.edges.resize(m);for(auto&e:c.edges){std::cin>>e;assert(e<(1u<<c.n)&&__builtin_popcountll(e)>=2);}assert(std::cin);audit(c,R[c.suite]);C.push_back(c);}
    uint64_t legal=0,arcs=0;for(auto&r:R){legal+=r.legal;arcs+=r.arcs;}
    std::cout<<"cases "<<nc<<" safe "<<legal<<" arcs "<<arcs<<" all-state SG, original output, Boolean memo and legal masks PASS\n";
    std::cout<<"suite mode misses_baseline perm_original_query perm_scheduled_query\n";
    for(int s=0;s<4;++s){for(int m=0;m<3;++m){std::cout<<s<<" "<<m;for(int i=0;i<3;++i)std::cout<<" "<<(s==3?R[0].counts[m][i]+R[1].counts[m][i]+R[2].counts[m][i]:R[s].counts[m][i]);std::cout<<"\n";}}
    if(!timing)return 0;
    // Timed primary comparison and ablation. Each round includes fresh full setup, query
    // and teardown of every board in suite. All six execution orders x 8, four batches.
    constexpr int rounds=48,batch=4;
    std::cout<<std::fixed<<std::setprecision(3)<<"suite mode median_us(baseline,perm_original_query,perm_scheduled_query) median_paired_speedups(original,scheduled)\n";
    for(int suite:{0,1,2})for(int mode:{0,1,2}){
        std::vector<double> t[3],ratio[2];std::array<int,3> order={0,1,2};
        for(int rep=0;rep<rounds;++rep){
            double d[3]{};
            for(int r:order) {
                auto start=Clock::now();
                for(int it=0;it<batch;++it)for(const auto &c:C)if(c.suite==suite)
                    sink ^= r==0?run<0>(c,mode):r==1?run<1>(c,mode):run<2>(c,mode);
                d[r]=std::chrono::duration<double,std::micro>(Clock::now()-start).count()/batch;
                assert(d[r]>0);t[r].push_back(d[r]);
            }
            for(int j=0;j<2;++j)ratio[j].push_back(d[0]/d[j+1]);
            std::next_permutation(order.begin(),order.end());
        }
        std::cout<<suite<<" "<<mode;
        for(auto&v:t)std::cout<<" "<<median(v);
        for(auto&v:ratio)std::cout<<" "<<median(v);
        std::cout<<"\n";
    }
}
