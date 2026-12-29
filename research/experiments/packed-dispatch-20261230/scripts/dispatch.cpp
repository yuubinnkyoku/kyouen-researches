#define main k8045_original_main
#include "bench.cpp"
#undef main
struct DS{U legacy_calls=0,closed=0,admissions=0,packed_done=0,packed_abort=0,packed_units=0,gate_fallback=0,quota_fallback=0;};
Case compact(const kyouen_residual::State&s){Case c{-1,0,{}};int pos[64];std::fill(pos,pos+64,-1);for(U m=s.vertices;m;m&=m-1)pos[__builtin_ctzll(m)]=c.n++;for(U e:s.edges){U q=0;for(U m=e;m;m&=m-1){int p=pos[__builtin_ctzll(m)];assert(p>=0);q|=U(1)<<p;}assert(__builtin_popcountll(q)>=2);c.edges.push_back(q);}return c;}
// -2 means preflight rejected before any packed work/admission. -1 means quota abort after admission. 0/1 exact P/N.
int budget_packed(const Case&c,U&legacy,U&work,U attempt_cap,DS&st){
    assert(c.n>=0&&c.n<=20);unsigned ns=1U<<c.n,W=(ns+63)/64,hi=W-1,lo=std::min(c.n,6);
    U prep=5ULL*W;for(U e:c.edges)prep+=U(1)<<(__builtin_popcount(hi)-__builtin_popcount(unsigned(e>>6)));
    U attempt=attempt_cap;
    auto spend=[&](U x){if(x>work||x>attempt)return false;work-=x;attempt-=x;st.packed_units+=x;return true;};
    if(!legacy||!spend(prep))return -2;
    --legacy;++st.admissions;
    V A(W,~U(0)),P(W),N(W),tmp(W);if(ns<64)A[0]=(U(1)<<ns)-1;
    for(U e:c.edges){unsigned need=unsigned(e>>6),rem=hi^need;for(unsigned sub=rem;;sub=(sub-1)&rem){A[need|sub]&=~LO[e&63];if(!sub)break;}}
    std::vector<unsigned> active;active.reserve(W);for(unsigned u=0;u<W;++u)if(A[u])active.push_back(u);
    auto pred=[&](const V&x,unsigned u){U y=0;for(unsigned i=0;i<lo;++i)y|=(x[u]>>(1U<<i))&~LO[1U<<i];for(unsigned m=hi^u;m;m&=m-1)y|=x[u|(m&-m)];return y;};
    U round_cost=1+U(active.size())*(2ULL*(c.n+1)+1);unsigned rounds=0;
    while(!((P[0]|N[0])&1)){
        if(!spend(round_cost)){++st.packed_abort;return -1;}
        for(unsigned u:active){N[u]=A[u]&pred(P,u);tmp[u]=A[u]&~N[u];}
        for(unsigned u:active){P[u]=A[u]&~pred(tmp,u);assert(!(P[u]&N[u]));}
        assert(++rounds<=unsigned(c.n+1));
    }
    ++st.packed_done;return bool(N[0]&1);
}
// Input normalized minimal exact clutter. Fresh map matches residual_verdict. Legacy root quota shared by caller, separate packed-work quota.
int dispatch(kyouen_residual::State s,U&legacy,U&work,U attempt_cap,int gate,bool precompress,DS&st){using namespace kyouen_residual;
    if(!legacy)return -1;
    auto fallback=[&](){std::map<Key,int> memo;Stats old;U before=legacy;int v=outcome(s,memo,legacy,&old,true);assert(before-legacy==old.calls);st.legacy_calls+=old.calls;return v;};
    if(pc(s.vertices)>gate&&!precompress){++st.gate_fallback;return fallback();}
    int g=closed_grundy(s);if(g>=0){--legacy;++st.legacy_calls;++st.closed;return g!=0;}
    State p=precompress?compress(s):s;
    if(pc(p.vertices)>gate){++st.gate_fallback;return fallback();}
    int v=budget_packed(compact(p),legacy,work,attempt_cap,st);
    if(v>=0)return v;
    ++st.quota_fallback;return fallback();
}
struct DR{U digest=0;DS st;};
DR run_dispatch(const Case&c,int mode,int gate,bool precompress){using namespace kyouen_residual;State s{(U(1)<<c.n)-1,c.edges};DR r;U legacy=10000000,work=1000000000,attempt=100000000;
    auto call=[&](State x){int a=dispatch(std::move(x),legacy,work,attempt,gate,precompress,r.st);assert(a>=0);return a;};
    if(mode==0)r.digest=call(s);else for(int i=0;i<c.n;++i)r.digest|=U(call(play(s,i)))<<i;
    assert(10000000-legacy==r.st.legacy_calls+r.st.admissions&&1000000000-work==r.st.packed_units);return r;
}
DR cold_old(const Case&c,int mode){using namespace kyouen_residual;State s{(U(1)<<c.n)-1,c.edges};DR r;U legacy=10000000;
    auto call=[&](State x){std::map<Key,int> memo;Stats st;int a=outcome(std::move(x),memo,legacy,&st,true);assert(a>=0);r.st.legacy_calls+=st.calls;return a;};
    if(mode==0)r.digest=call(s);else for(int i=0;i<c.n;++i)r.digest|=U(call(play(s,i)))<<i;return r;
}
void merge(DS&a,const DS&b){a.legacy_calls+=b.legacy_calls;a.closed+=b.closed;a.admissions+=b.admissions;a.packed_done+=b.packed_done;a.packed_abort+=b.packed_abort;a.packed_units+=b.packed_units;a.gate_fallback+=b.gate_fallback;a.quota_fallback+=b.quota_fallback;}
int main(){int count;if(!(std::cin>>count)||count!=27)return 2;std::vector<Case> cases;
    for(int j=0;j<count;++j){Case c;int m;std::cin>>c.suite>>c.n>>m;assert(c.n>=1&&c.n<=20);c.edges.resize(m);for(U&e:c.edges)std::cin>>e;assert(std::cin);cases.push_back(std::move(c));}
    U budget_checks=0,unknown=0,packed_aborts=0;
    auto check=[&](const Case&c,bool full){using namespace kyouen_residual;State s{(U(1)<<c.n)-1,c.edges};if(full)audit(c);int expected=raw(c,0).digest;
        for(int mode=0;mode<2;++mode){U e=raw(c,mode).digest;assert(cold_old(c,mode).digest==e);for(int gate:{15,20})for(bool comp:{false,true})assert(run_dispatch(c,mode,gate,comp).digest==e);}
        for(U q:{0ULL,1ULL,2ULL,8ULL,1000ULL,10000000ULL})for(U w:{0ULL,16ULL,64ULL,256ULL,1024ULL,1000000ULL})for(U cap:{64ULL,1000000ULL}){
            U r=q,p=w;DS st;int v=dispatch(s,r,p,cap,20,false,st);assert(r<=q&&p<=w);assert(q-r==st.legacy_calls+st.admissions&&w-p==st.packed_units);assert(v==-1||v==expected);++budget_checks;unknown+=(v==-1);packed_aborts+=st.packed_abort;
        }
        // Sparse labels (noncompact live mask) test, using even indices.
        State spread{};for(int i=0;i<c.n;++i)spread.vertices|=U(1)<<(2*i);for(U e:c.edges){U x=0;for(U m=e;m;m&=m-1)x|=U(1)<<(2*__builtin_ctzll(m));spread.edges.push_back(x);}U r=10000000,p=100000000;DS st;assert(dispatch(spread,r,p,p,20,true,st)==expected);
    };
    for(auto&c:cases)check(c,true);
    std::mt19937 rng(20270101);int random=0;for(int n=1;n<=8;++n)for(int j=0;j<10;++j){Case c{-1,n,{}};for(unsigned s=1;s<(1U<<n);++s){int r=__builtin_popcount(s);if(r>=2&&r<=4&&rng()%100<15)c.edges.push_back(s);}c.edges=kyouen_residual::minimal(std::move(c.edges));check(c,true);++random;}
    std::cout<<"{\"cases\":"<<count<<",\"random_checks\":"<<random<<",\"budget_checks\":"<<budget_checks<<",\"unknown\":"<<unknown<<",\"packed_aborts\":"<<packed_aborts<<",\"suites\":[";
    const char* names[]={"array_root","legacy_root","sparse_root","dispatch15_root","dispatch20_root","dispatch20compress_root","legacy_cold_children","dispatch20_cold_children"};
    auto measure=[&](int m,const Case&c){DR z;if(m==0)z.digest=raw(c,0).digest;else if(m==1)z=cold_old(c,0);else if(m==2)z.digest=packed(c,0,true).digest;else if(m<=5)z=run_dispatch(c,0,m==3?15:20,m==5);else if(m==6)z=cold_old(c,1);else z=run_dispatch(c,1,20,false);return z;};
    for(int suite=0;suite<3;++suite){if(suite)std::cout<<',';std::cout<<"{\"suite\":"<<suite<<",\"routes\":{";
        for(int m=0;m<8;++m){if(m)std::cout<<',';DS a;for(auto&c:cases)if(c.suite==suite)merge(a,measure(m,c).st);std::cout<<'\"'<<names[m]<<"\":{\"legacy_calls\":"<<a.legacy_calls<<",\"closed\":"<<a.closed<<",\"admissions\":"<<a.admissions<<",\"packed_done\":"<<a.packed_done<<",\"packed_abort\":"<<a.packed_abort<<",\"packed_units\":"<<a.packed_units<<",\"gate_fallback\":"<<a.gate_fallback<<",\"quota_fallback\":"<<a.quota_fallback<<'}';}
        std::array<std::vector<double>,8> times;
        for(int rep=0;rep<101;++rep)for(int k=0;k<8;++k){int m=(rep%2)?7-k:k;auto t=Clock::now();for(auto&c:cases)if(c.suite==suite)sink^=measure(m,c).digest;times[m].push_back(std::chrono::duration<double,std::micro>(Clock::now()-t).count());}
        std::cout<<"},\"timing_us_min_med_max\":{";for(int m=0;m<8;++m){if(m)std::cout<<',';auto&v=times[m];std::sort(v.begin(),v.end());std::cout<<'\"'<<names[m]<<"\":["<<v.front()<<','<<v[v.size()/2]<<','<<v.back()<<']';}std::cout<<"}}";
    }
    std::cout<<"],\"repetitions\":101,\"status\":\"PASS\"}\n";
}
