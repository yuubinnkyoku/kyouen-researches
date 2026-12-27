// fastcross.cpp -- exact-overlap decomposition using CROSS-SIGN intersection components.
// For d=t-s, vertices = support lines. Edge only between a plus line (in t\\s) and a
// minus line (in s\\t) sharing a point. At every point incident support lines form
// equal-sized plus and minus sets, so each cross-sign component is a balanced trade.
#include <bits/stdc++.h>
using namespace std;
static const int NL=400, NW=7;
using Mask=array<uint64_t,NW>;
static inline bool getbit(const Mask&a,int l){return (a[l>>6]>>(l&63))&1ULL;}
static inline int popc(const Mask&a){int s=0;for(int w=0;w<NW;w++)s+=__builtin_popcountll(a[w]);return s;}
static string hexmask(const Mask&a){string s;for(int d=99;d>=0;d--){int v=0;for(int b=3;b>=0;b--){int l=d*4+b;if(l<NL&&getbit(a,l))v|=1<<b;}s.push_back("0123456789abcdef"[v]);}return s;}
struct Level{long long pairs=0,connected=0,disconnected=0,nb_pairs=0,nb_comps=0;map<int,long long> nch;map<string,long long> sig;vector<string> examples;};
int main(int argc,char**argv){
    if(argc<3){fprintf(stderr,"usage: %s known.bin [minov=0] [maxov=100] [candprefix]\n",argv[0]);return 2;}
    int minov=argc>2?atoi(argv[2]):0; int maxov=argc>3?atoi(argv[3]):100; string candprefix=argc>4?argv[4]:"";
    int N=10080; vector<Mask> M(N);
    FILE*f=fopen(argv[1],"rb"); if(!f){perror("open");return 2;} if(fread(M.data(),sizeof(uint64_t)*NW,N,f)!=(size_t)N){fprintf(stderr,"short read\n");return 2;} fclose(f);
    static uint8_t H8[NL][NL]; static uint64_t Hrow[NL][NW];
    f=fopen("scratch/closest-flips-round26/H400.bin","rb"); if(!f){perror("H");return 2;} if(fread(H8,1,400*400,f)!=400*400){fprintf(stderr,"short H\n");return 2;} fclose(f);
    for(int u=0;u<NL;u++)for(int v=0;v<NL;v++)if(H8[u][v])Hrow[u][v>>6]|=1ULL<<(v&63);
    vector<int> lp(400); f=fopen("scratch/closest-flips-round26/line_perm_B.bin","rb"); if(fread(lp.data(),4,400,f)!=400)return 2; fclose(f);
    FILE*cand=candprefix.empty()?nullptr:fopen((candprefix+"_rawcandidates.tsv").c_str(),"w");
    FILE*det=candprefix.empty()?nullptr:fopen((candprefix+"_details.tsv").c_str(),"w");
    vector<Level> L(101); auto t0=chrono::steady_clock::now();
    for(int i=0;i<N;i++){
        const Mask &A=M[i];
        for(int j=i+1;j<N;j++){
            const Mask &B=M[j]; int ov=0; Mask diff;
            for(int w=0;w<NW;w++){ov+=__builtin_popcountll(A[w]&B[w]); diff[w]=A[w]^B[w];}
            if(ov<minov||ov>maxov) continue;
            Level &lv=L[ov]; lv.pairs++;
            Mask minusMask{}, plusMask{}; for(int w=0;w<NW;w++){minusMask[w]=diff[w]&A[w]; plusMask[w]=diff[w]&~A[w];}
            Mask rem=diff; int nc=0; Mask comps[200]; int sizes[200];
            while(true){
                int seed=-1; for(int w=0;w<NW;w++) if(rem[w]){seed=w*64+__builtin_ctzll(rem[w]);break;}
                if(seed<0)break;
                Mask frontier{}; frontier[seed>>6]|=1ULL<<(seed&63); Mask comp{};
                while(true){
                    bool nz=false; for(int w=0;w<NW;w++) if(frontier[w]){nz=true;break;} if(!nz)break;
                    for(int w=0;w<NW;w++){comp[w]|=frontier[w];rem[w]&=~frontier[w];}
                    Mask neigh{};
                    for(int w=0;w<NW;w++){
                        uint64_t x=frontier[w]&minusMask[w]; while(x){int b=__builtin_ctzll(x);x&=x-1;int u=(w<<6)+b;for(int t=0;t<NW;t++)neigh[t]|=Hrow[u][t]&plusMask[t];}
                        x=frontier[w]&plusMask[w]; while(x){int b=__builtin_ctzll(x);x&=x-1;int u=(w<<6)+b;for(int t=0;t<NW;t++)neigh[t]|=Hrow[u][t]&minusMask[t];}
                    }
                    for(int w=0;w<NW;w++)frontier[w]=neigh[w]&rem[w];
                }
                comps[nc]=comp;sizes[nc]=popc(comp);nc++;
            }
            if(nc==1){lv.connected++;lv.sig[to_string(popc(diff))+"S"]++;continue;}
            lv.disconnected++;lv.nch[nc]++;
            bool anynon=false;vector<string>items,desc;
            for(int c=0;c<nc;c++){
                Mask &cm=comps[c];int size=sizes[c],kmin=0;Mask img{};
                for(int w=0;w<NW;w++){uint64_t x=cm[w];while(x){int b=__builtin_ctzll(x);x&=x-1;int l=(w<<6)+b;if(getbit(A,l))kmin++;img[lp[l]>>6]|=1ULL<<(lp[l]&63);}}
                bool stable=(img==cm);if(!stable){anynon=true;lv.nb_comps++;}
                items.push_back(to_string(size)+(stable?"S":"N"));
                char buf[160];snprintf(buf,sizeof(buf),"{sz=%d m=%d p=%d %s hex=%s}",size,kmin,size-kmin,stable?"S":"N",hexmask(cm).c_str());desc.push_back(buf);
                if(anynon && !stable && cand){ // we do not know yet whether pair flagged; emit only nonstable comps anyway
                    // emit flips from s and t later below after loop
                }
            }
            sort(items.begin(),items.end());string sig="";for(auto&x:items){sig+=x;sig+=",";}
            lv.sig[sig]++;
            if(anynon){
                lv.nb_pairs++;
                if(lv.examples.size()<16){string ex=to_string(i)+" "+to_string(j)+" ov="+to_string(ov)+" nc="+to_string(nc);for(auto&d:desc)ex+=d;lv.examples.push_back(ex);}
                if(cand){
                    for(int c=0;c<nc;c++){
                        Mask&cm=comps[c];Mask img{};for(int w=0;w<NW;w++){uint64_t x=cm[w];while(x){int b=__builtin_ctzll(x);x&=x-1;int l=(w<<6)+b;img[lp[l]>>6]|=1ULL<<(lp[l]&63);}}
                        if(img==cm)continue;
                        for(int side=0;side<2;side++){
                            Mask out;for(int w=0;w<NW;w++)out[w]=(side==0?M[i][w]:M[j][w])^cm[w];
                            if(popc(out)!=100){fprintf(stderr,"bad candidate pop\n");continue;}
                            fprintf(cand,"%s\t%d\t%d\t%d\t%d\t%d\t%d\n",hexmask(out).c_str(),i,j,c,side,sizes[c],ov);
                        }
                    }
                }
            }
            if(det){fprintf(det,"%d\t%d\t%d\t%d\t",i,j,ov,nc);for(auto&d:desc)fprintf(det,"%s ",d.c_str());fprintf(det,"\n");}
        }
    }
    if(cand)fclose(cand);if(det)fclose(det);
    double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
    printf("CROSS-SIGN scanned overlaps [%d,%d] time_s=%.2f\n",minov,maxov,el);
    for(int o=100;o>=0;o--){Level&lv=L[o];if(!lv.pairs)continue;
        printf("ov=%d pairs=%lld connected=%lld disconnected=%lld nonstable_pairs=%lld nonstable_comps=%lld\n",o,lv.pairs,lv.connected,lv.disconnected,lv.nb_pairs,lv.nb_comps);
        if(lv.disconnected){printf("  ncomp_hist:");for(auto&kv:lv.nch)printf(" nc%d=%lld",kv.first,kv.second);printf("\n");
            printf("  signatures:");int shown=0;for(auto&kv:lv.sig){if(shown++>16){printf(" ...");break;}printf(" %s:%lld",kv.first.c_str(),kv.second);}printf("\n");
            for(auto&ex:lv.examples)printf("  EXAMPLE %s\n",ex.c_str());
        }
    }
    return 0;
}
