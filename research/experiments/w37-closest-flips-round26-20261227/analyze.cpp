// analyze.cpp -- component decomposition of signed differences t-s among closest known covers
#include <bits/stdc++.h>
using namespace std;
static const int NL=400, NW=7;
static inline bool getbit(const array<uint64_t,NW>&a,int l){return (a[l>>6]>>(l&63))&1ULL;}
static inline int popc(const array<uint64_t,NW>&a){int s=0;for(int w=0;w<NW;w++)s+=__builtin_popcountll(a[w]);return s;}
static string hexmask(const array<uint64_t,NW>&a){
    // 100 hex chars, big int: digit d (from left) covers bits 399-4d..; rightmost digit = bits 3..0 = lines 3..0 (line0 = LSB)
    string s; s.reserve(100);
    for(int d=99;d>=0;d--){int v=0;for(int b=3;b>=0;b--){int l=d*4+b; if(l<NL && getbit(a,l))v|=1<<b;} s.push_back("0123456789abcdef"[v]);}
    return s;
}
int main(int argc,char**argv){
    if(argc<4){fprintf(stderr,"usage: %s known.bin prefix min_overlap\n",argv[0]);return 2;}
    int N=10080;
    vector<array<uint64_t,NW>> M(N);
    FILE*f=fopen(argv[1],"rb"); if(!f){perror("open");return 2;}
    if(fread(M.data(),sizeof(uint64_t)*NW,N,f)!=(size_t)N){fprintf(stderr,"short read\n");return 2;}
    fclose(f);
    string prefix=argv[2]; int thr=atoi(argv[3]);
    vector<array<uint8_t,400>> H(400);
    f=fopen("scratch/closest-flips-round26/H400.bin","rb"); if(!f){perror("H");return 2;}
    if(fread(H.data(),1,400*400,f)!=400*400){fprintf(stderr,"short H\n");return 2;} fclose(f);
    vector<int> lp(400); f=fopen("scratch/closest-flips-round26/line_perm_B.bin","rb"); if(fread(lp.data(),4,400,f)!=400)return 2; fclose(f);
    FILE*det=fopen((prefix+"_details.tsv").c_str(),"w");
    FILE*cand=fopen((prefix+"_rawcandidates.tsv").c_str(),"w");
    long long npair=0, nnb=0, nonstable_comps=0; 
    map<string,long long> sigcount;
    map<int,long long> ncompcount;
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
        int ov=0; for(int w=0;w<NW;w++) ov+=__builtin_popcountll(M[i][w]&M[j][w]);
        if(ov<thr) continue;
        npair++;
        array<uint64_t,NW> diff; for(int w=0;w<NW;w++) diff[w]=M[i][w]^M[j][w];
        vector<int> sup; for(int l=0;l<NL;l++) if(getbit(diff,l)) sup.push_back(l);
        int n=sup.size(); int a=n/2;
        vector<int> comp(n,-1); int nc=0;
        for(int s=0;s<n;s++) if(comp[s]<0){ queue<int>q; q.push(s); comp[s]=nc; while(!q.empty()){int u=q.front();q.pop(); for(int v=0;v<n;v++) if(comp[v]<0 && H[sup[u]][sup[v]]){comp[v]=nc;q.push(v);}} nc++; }
        vector<vector<int>> cl(nc); for(int x=0;x<n;x++) cl[comp[x]].push_back(sup[x]);
        // component info
        struct CI{int kmin,kplus,size;bool bstable;bool s_in_B;};
        vector<CI> info(nc);
        bool anynonstable=false; string sig; vector<string> sizes_str;
        for(int c=0;c<nc;c++){
            int kmin=0,kplus=0,size=cl[c].size(); int fixedink=0;
            for(int l:cl[c]){ bool in_s=getbit(M[i],l); if(in_s)kmin++; else kplus++; if(lp[l]==l)fixedink++; }
            // B stability of set cl[c]; and sign invariance
            bool stable=true;
            vector<char> inset(NL,0); for(int l:cl[c]) inset[l]=1;
            for(int l:cl[c]) if(!inset[lp[l]]) {stable=false;break;}
            info[c]={kmin,kplus,size,stable,false};
            if(!stable){anynonstable=true; nonstable_comps++;}
            char buf[128]; snprintf(buf,sizeof(buf),"%d%c",size,stable?'S':'N'); sizes_str.push_back(buf);
        }
        // B permutation of component ids
        vector<int> bmap(nc,-1);
        for(int c=0;c<nc;c++){ int l=cl[c][0]; int il=lp[l]; int idx=-1; for(int x=0;x<n;x++) if(sup[x]==il){idx=comp[x];break;} bmap[c]=idx; }
        // B-fixedness of s xor C: if bmap[c]==c then stable (already). nonstable components count
        // signature
        vector<string> items; for(int c=0;c<nc;c++){char b[64];snprintf(b,sizeof(b),"%d%c",info[c].size,info[c].bstable?'S':'N');items.push_back(b);} sort(items.begin(),items.end());
        sig.clear(); for(auto&x:items){sig+=x; sig+=",";} 
        sigcount[sig]++; ncompcount[nc]++;
        if(npair<=30 || (anynonstable && npair<=80)){
            fprintf(det,"%d\t%d\t%d\t%d\t%d\t",i,j,ov,a,nc);
            for(int c=0;c<nc;c++) fprintf(det,"%s(%dm%d p%d b%d) ",c?",":"",info[c].size,info[c].kmin,info[c].kplus,(int)info[c].bstable);
            fprintf(det,"\n");
        }
        if(anynonstable){
            nnb++;
            // emit flips of each nonstable component from s and from t
            for(int c=0;c<nc;c++) if(!info[c].bstable){
                array<uint64_t,NW> cm; cm.fill(0); for(int l:cl[c]) cm[l>>6]|=1ULL<<(l&63);
                for(int side=0;side<2;side++){
                    array<uint64_t,NW> out; for(int w=0;w<NW;w++) out[w]=(side==0?M[i][w]:M[j][w])^cm[w];
                    // check popcount 100
                    if(popc(out)!=100){fprintf(stderr,"bad popcount candidate\n");continue;}
                    string h=hexmask(out);
                    fprintf(cand,"%s\t%d\t%d\t%d\t%d\t%d\t%d\n",h.c_str(),i,j,c,side,info[c].size,info[c].kmin);
                }
            }
        }
    }
    fclose(det); fclose(cand);
    printf("threshold=%d pairs=%lld pairs_with_nonstable_component=%lld nonstable_components=%lld\n",thr,npair,nnb,nonstable_comps);
    printf("ncomp distribution:\n"); for(auto&kv:ncompcount)printf("  ncomp=%d : %lld pairs\n",kv.first,kv.second);
    printf("component signature distribution (size S=stable N=not-B-stable):\n"); for(auto&kv:sigcount)printf("  %-30s %lld\n",kv.first.c_str(),kv.second);
    return 0;
}
