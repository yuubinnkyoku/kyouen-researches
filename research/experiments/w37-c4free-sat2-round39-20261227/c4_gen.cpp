// Clean-room induced-C4 enumerator for W(3,7) line collinearity graph.
// Reads adj_400x7.u64 (400 rows x 7 little-endian uint64), verifies symmetry/degree.
// Writes c4_tuples.u16: sorted 4-tuples, each vertex uint16, each induced C4 once.
#include <bits/stdc++.h>
using namespace std;
static uint64_t adj[400][7];
static inline int has(int i,int j){ return (int)((adj[i][j>>6]>>(j&63))&1ULL); }
int main(int argc,char**argv){
    const char* adjpath = argc>1?argv[1]:"adj_400x7.u64";
    const char* outpath = argc>2?argv[2]:"c4_tuples.u16";
    FILE*f=fopen(adjpath,"rb");
    if(!f){perror("adj");return 1;}
    if(fread(adj,sizeof(uint64_t),400*7,f)!=400*7){fprintf(stderr,"short read\n");return 1;} fclose(f);
    for(int i=0;i<400;i++){
        if(has(i,i)){fprintf(stderr,"loop\n");return 1;}
        int c=0; for(int j=0;j<400;j++){c+=has(i,j); if(has(i,j)!=has(j,i)){fprintf(stderr,"nonsym %d %d\n",i,j);return 1;}}
        if(c!=56){fprintf(stderr,"deg %d=%d\n",i,c);return 1;}
    }
    auto t0=chrono::steady_clock::now();
    // Enumerate by nonadjacent opposite pair (b,c), b<c. Common neighbours a,d
    // must be nonadjacent to each other. Each induced C4 is met twice (one per
    // nonedge opposite pair); emit only when (b,c) is the lexicographically
    // smaller of the two opposite nonedge pairs.
    vector<array<uint16_t,4>> out;
    out.reserve(960400);
    long long events=0, nonedge_pairs=0;
    for(int b=0;b<400;b++){
        for(int c=b+1;c<400;c++){
            if(has(b,c)) continue;
            nonedge_pairs++;
            uint64_t common[7];
            for(int w=0;w<7;w++) common[w]=adj[b][w]&adj[c][w];
            // list common neighbours
            int nb[400],nn=0;
            for(int w=0;w<7;w++){
                uint64_t x=common[w];
                while(x){int t=__builtin_ctzll(x); int v=w*64+t; if(v<400) nb[nn++]=v; x&=x-1;}
            }
            for(int ii=0;ii<nn;ii++) for(int jj=ii+1;jj<nn;jj++){
                int a=nb[ii], d=nb[jj];
                if(has(a,d)) continue;
                events++;
                // other opposite nonedge pair: either (a,d) or (a? wait)
                // In C4 a-b-d-c-a: edges a-b,b-d,d-c,c-a; nonedges (b,c) and (a,d).
                // Correct: common neighbours of b,c are a,d and they are nonadjacent,
                // so the cycle is b-a-c-d-b OR b-a-d-c-b? Let's see: b,c nonadjacent;
                // a adjacent to both b,c; d adjacent to both b,c; a,d nonadjacent.
                // Edges: ab,ac,db,dc => cycle b-a-c-d-b; opposite nonedges (b,c) and (a,d).
                int x=min(a,d), y=max(a,d);
                if(!(b<x || (b==x && c<y))) continue; // require (b,c) < (a,d) lex
                int v[4]={a,b,c,d}; sort(v,v+4);
                out.push_back({(uint16_t)v[0],(uint16_t)v[1],(uint16_t)v[2],(uint16_t)v[3]});
            }
        }
    }
    auto t1=chrono::steady_clock::now();
    // Verify uniqueness/strict ordering by sorting a copy
    vector<array<uint16_t,4>> chk=out;
    sort(chk.begin(),chk.end());
    bool sorted_strict=true;
    for(size_t i=1;i<chk.size();i++) if(chk[i]==chk[i-1]){sorted_strict=false;break;}
    bool canon_sorted=out==chk;
    long long cnt=out.size();
    FILE*g=fopen(outpath,"wb");
    if(!g){perror("out");return 1;}
    if(cnt && fwrite(out.data(),sizeof(array<uint16_t,4>),cnt,g)!=(size_t)cnt){perror("write");return 1;}
    fclose(g);
    printf("{\"c4_count\":%lld,\"events\":%lld,\"nonedge_pairs\":%d,\"unique\":%s,\"output_file_sorted\":%s,\"emit_s\":%.3f}\n",
           cnt,events,nonedge_pairs,sorted_strict?"true":"false",canon_sorted?"true":"false",
           chrono::duration<double>(t1-t0).count());
    return 0;
}
