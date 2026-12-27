// pairs.cpp -- enumerate overlaps among N known masks (7 uint64 words)
#include <bits/stdc++.h>
using namespace std;
static const int NL=400, NW=7;
int main(int argc,char**argv){
    if(argc<3){fprintf(stderr,"usage: %s known.bin mode [arg]\n",argv[0]);return 2;}
    int N=10080;
    vector<array<uint64_t,NW>> M(N);
    FILE*f=fopen(argv[1],"rb"); if(!f){perror("open");return 2;}
    if(fread(M.data(),sizeof(uint64_t)*NW,N,f)!=(size_t)N){fprintf(stderr,"short read\n");return 2;}
    fclose(f);
    string mode=argv[2];
    if(mode=="hist"){
        vector<long long> hist(101,0); vector<int> best(N,0); vector<int> bestcnt(N,0);
        auto t0=chrono::steady_clock::now();
        long long tot=0; int mx=-1;
        for(int i=0;i<N;i++){
            int bi=-1,bc=0;
            for(int j=i+1;j<N;j++){
                int ov=0;
                for(int w=0;w<NW;w++) ov+=__builtin_popcountll(M[i][w]&M[j][w]);
                hist[ov]++; tot++; if(ov>mx) mx=ov;
                if(ov>bi){bi=ov;bc=1;} else if(ov==bi) bc++;
            }
            best[i]=bi; bestcnt[i]=bc;
        }
        double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
        printf("pairs=%lld max_overlap=%d time_s=%.3f\n",tot,mx,el);
        for(int o=100;o>=0;o--) if(hist[o]) printf("overlap %d : %lld\n",o,hist[o]);
        FILE*g=fopen("scratch/closest-flips-round26/histogram.txt","w");
        for(int o=100;o>=0;o--) if(hist[o]) fprintf(g,"%d %lld\n",o,hist[o]);
        fclose(g);
        // per-cover nearest distribution
        int sumover=accumulate(best.begin(),best.end(),0);
        vector<int> cnts(101,0); for(int x:best)cnts[x]++;
        FILE*h=fopen("scratch/closest-flips-round26/per_cover_nearest.txt","w");
        for(int o=100;o>=0;o--) if(cnts[o]) fprintf(h,"nearest_overlap %d : %d covers\n",o,cnts[o]);
        fprintf(h,"mean_nearest_overlap %.4f\n",(double)sumover/N);
        fclose(h);
        printf("mean nearest overlap %.4f\n",(double)sumover/N);
        for(int o=100;o>=0;o--) if(cnts[o]) printf("per-cover nearest %d : %d covers\n",o,cnts[o]);
    } else if(mode=="dump"){
        int thr=atoi(argv[3]);
        FILE*g=fopen(argv[4],"w");
        for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
            int ov=0; for(int w=0;w<NW;w++) ov+=__builtin_popcountll(M[i][w]&M[j][w]);
            if(ov>=thr) fprintf(g,"%d\t%d\t%d\n",i,j,ov);
        }
        fclose(g);
    } else if(mode=="stats"){
        // For every pair? compute per-distance stats maybe later
    }
    return 0;
}

