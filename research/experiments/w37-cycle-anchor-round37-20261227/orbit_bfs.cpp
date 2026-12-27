#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
static uint64_t adjm[400][7]; static uint16_t permg[5][400];
static inline bool has(int i,int j){return (adjm[i][j>>6]>>(j&63))&1ULL;}
static inline uint64_t mix64(uint64_t z){z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static inline uint64_t enc4(int a,int b,int c,int d){return (uint64_t)a|((uint64_t)b<<9)|((uint64_t)c<<18)|((uint64_t)d<<27);}
static inline uint64_t enc5(int a,int b,int c,int d,int e){return (uint64_t)a|((uint64_t)b<<9)|((uint64_t)c<<18)|((uint64_t)d<<27)|((uint64_t)e<<36);}
static inline void sort4(int*v){for(int i=1;i<4;i++){int x=v[i],j=i;while(j>0&&v[j-1]>x){v[j]=v[j-1];j--;}v[j]=x;}}
static inline void sort5(int*v){for(int i=1;i<5;i++){int x=v[i],j=i;while(j>0&&v[j-1]>x){v[j]=v[j-1];j--;}v[j]=x;}}
struct HT{
  uint64_t *tab; size_t cap, mask, cnt;
  HT(size_t lg){cap=1ULL<<lg; mask=cap-1; cnt=0; tab=(uint64_t*)malloc(cap*8); if(!tab){fprintf(stderr,"oom %zu\n",cap);exit(3);} memset(tab,0xff,cap*8);}
  inline bool insert(uint64_t key){
    size_t i=mix64(key)&mask;
    while(true){uint64_t x=tab[i]; if(x==key)return false; if(x==~0ULL){tab[i]=key;cnt++;return true;} i=(i+1)&mask;}
  }
};
int main(int argc,char**argv){
  int mode=argc>1?atoi(argv[1]):5;
  FILE*f=fopen("scratch/cycle-anchor-round37/adj_400x7.u64","rb"); if(!f){perror("adj");return 1;}
  if(fread(adjm,8,400*7,f)!=400*7)return 1; fclose(f);
  f=fopen("scratch/cycle-anchor-round37/generators_5x400.u16","rb"); if(!f){perror("gen");return 1;}
  if(fread(permg,2,5*400,f)!=5*400)return 1; fclose(f);
  vector<int> nb[400]; for(int i=0;i<400;i++)for(int j=i+1;j<400;j++)if(has(i,j))nb[i].push_back(j);
  size_t total = mode==4?960400ULL:27659520ULL;
  HT vis(mode==4?21:26);
  vector<uint64_t> q; q.reserve(mode==4?1000000:30000000);
  vector<uint64_t> roots; vector<size_t> orbitSizes;
  auto canon=[&](int*v,int len,uint64_t &key){if(len==4)sort4(v);else sort5(v); key= len==4?enc4(v[0],v[1],v[2],v[3]):enc5(v[0],v[1],v[2],v[3],v[4]);};
  auto bfsFrom=[&](uint64_t root){
    q.clear(); vis.insert(root); q.push_back(root);
    for(size_t qi=0; qi<q.size(); qi++){
      uint64_t key=q[qi]; int v[5]; v[0]=(key)&511; v[1]=(key>>9)&511; v[2]=(key>>18)&511; v[3]=(key>>27)&511; v[4]=(key>>36)&511;
      int len=mode==4?4:5;
      for(int g=0;g<5;g++){
        int w[5]; for(int i=0;i<len;i++)w[i]=permg[g][v[i]];
        uint64_t nk; canon(w,len,nk);
        if(vis.insert(nk))q.push_back(nk);
      }
    }
  };
  double t0=omp_get_wtime();
  // find roots by enumeration when needed
  auto enumerate=[&](auto cb){
    if(mode==4){
      for(int a=0;a<400;a++)for(size_t ii=0;ii<nb[a].size();ii++){int b=nb[a][ii];for(size_t jj=ii+1;jj<nb[a].size();jj++){int c=nb[a][jj];if(has(b,c))continue;for(int d=a+1;d<400;d++){if(has(b,d)&&has(c,d)&&!has(a,d)){int v[4]={a,b,c,d};uint64_t k;canon(v,4,k);cb(k);}}}}
    } else {
      for(int a=0;a<400;a++)for(size_t ii=0;ii<nb[a].size();ii++){int b=nb[a][ii];for(size_t jj=ii+1;jj<nb[a].size();jj++){int c=nb[a][jj];if(has(b,c))continue;for(int di=0;di<400;di++){if(!has(b,di))continue;int d=di;if(d<=a||d==c||d==b||has(a,d)||has(c,d))continue;for(int e=a+1;e<400;e++){if(e==d||e==c||e==b)continue;if(!has(c,e)||!has(d,e))continue;if(has(a,e)||has(b,e))continue;int v[5]={a,b,c,d,e};uint64_t k;canon(v,5,k);cb(k);}}}}
    }
  };
  vector<uint64_t> rootsFound;
  if(mode==4){
    for(int a=0;a<400&&rootsFound.empty();a++)for(size_t ii=0;ii<nb[a].size()&&rootsFound.empty();ii++){int b=nb[a][ii];for(size_t jj=ii+1;jj<nb[a].size()&&rootsFound.empty();jj++){int c=nb[a][jj];if(has(b,c))continue;for(int d=a+1;d<400;d++){if(has(b,d)&&has(c,d)&&!has(a,d)){int v[4]={a,b,c,d};uint64_t k;canon(v,4,k);rootsFound.push_back(k);break;}}}}
  } else {
    for(int a=0;a<400&&rootsFound.empty();a++)for(size_t ii=0;ii<nb[a].size()&&rootsFound.empty();ii++){int b=nb[a][ii];for(size_t jj=ii+1;jj<nb[a].size()&&rootsFound.empty();jj++){int c=nb[a][jj];if(has(b,c))continue;for(int di=0;di<400&&rootsFound.empty();di++){if(!has(b,di))continue;int d=di;if(d<=a||d==c||d==b||has(a,d)||has(c,d))continue;for(int e=a+1;e<400;e++){if(e==d||e==c||e==b)continue;if(!has(c,e)||!has(d,e))continue;if(has(a,e)||has(b,e))continue;int v[5]={a,b,c,d,e};uint64_t k;canon(v,5,k);rootsFound.push_back(k);break;}}}}
  }
  printf("mode C%d total=%zu first root=%llx\n",mode,total,(unsigned long long)rootsFound[0]);fflush(stdout);
  bfsFrom(rootsFound[0]); orbitSizes.push_back(q.size()); roots.push_back(rootsFound[0]);
  printf("orbit 1 size=%zu elapsed=%.2f visited=%zu\n",orbitSizes[0],omp_get_wtime()-t0,vis.cnt); fflush(stdout);
  if(vis.cnt<total){
    // enumerate all keys and start new BFS from every unseen key
    size_t unseenRoots=0;
    enumerate([&](uint64_t k){
      if(!vis.insert(k))return;
      // k unseen: start BFS from k, but insert already done so replicate
      q.clear(); q.push_back(k);
      for(size_t qi=0; qi<q.size(); qi++){
        uint64_t key=q[qi]; int v[5]; v[0]=(key)&511; v[1]=(key>>9)&511; v[2]=(key>>18)&511; v[3]=(key>>27)&511; v[4]=(key>>36)&511;
        int len=mode==4?4:5;
        for(int g=0;g<5;g++){int w[5];for(int i=0;i<len;i++)w[i]=permg[g][v[i]];uint64_t nk; canon(w,len,nk); if(vis.insert(nk))q.push_back(nk);}
      }
      orbitSizes.push_back(q.size()); roots.push_back(k); unseenRoots++;
      printf("orbit %zu size=%zu elapsed=%.2f visited=%zu\n",orbitSizes.size(),q.size(),omp_get_wtime()-t0,vis.cnt); fflush(stdout);
    });
    if(vis.cnt!=total){printf("ERROR visited %zu total %zu\n",vis.cnt,total);return 4;}
  }
  printf("DONE mode=C%d orbits=%zu sizes:",mode,orbitSizes.size());for(auto s:orbitSizes)printf(" %zu",s);printf("\n");
  return 0;
}
