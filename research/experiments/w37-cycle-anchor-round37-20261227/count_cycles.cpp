#include <bits/stdc++.h>
using namespace std;
static uint64_t adjm[400][7];
static inline bool has(int i,int j){return (adjm[i][j>>6]>>(j&63))&1ULL;}
int main(int argc,char**argv){
  FILE*f=fopen("scratch/cycle-anchor-round37/adj_400x7.u64","rb");
  if(!f){perror("adj");return 1;}
  if(fread(adjm,sizeof(uint64_t),400*7,f)!=400*7){return 1;} fclose(f);
  // verify symmetry degree
  for(int i=0;i<400;i++){int c=0;for(int j=0;j<400;j++){if(has(i,j))c++; if(has(i,j)!=has(j,i)){printf("nonsym\n");return 1;}} if(c!=56){printf("deg %d=%d\n",i,c);return 1;}}
  long long c4=0,c5=0;
  // neighbors lists
  vector<int> nb[400];
  for(int i=0;i<400;i++)for(int j=i+1;j<400;j++)if(has(i,j))nb[i].push_back(j);
  // C4 via min a
  for(int a=0;a<400;a++){
    for(size_t ii=0;ii<nb[a].size();ii++){
      int b=nb[a][ii];
      for(size_t jj=ii+1;jj<nb[a].size();jj++){
        int c=nb[a][jj];
        if(has(b,c))continue;
        // common neighbors of b,c not adjacent to a
        for(int d=a+1;d<400;d++){
          if(has(b,d)&&has(c,d)&&!has(a,d))c4++;
        }
      }
    }
  }
  printf("C4=%lld\n",c4); fflush(stdout);
  // C5 via min a: unordered neighbor pair b<c; d in N(b), d>a, d not c,b, not N(a), not N(c); e in N(c)&N(d)&~N(a)&~N(b), e>a distinct
  long long raw5=0;
  for(int a=0;a<400;a++){
    for(size_t ii=0;ii<nb[a].size();ii++){
      int b=nb[a][ii];
      for(size_t jj=ii+1;jj<nb[a].size();jj++){
        int c=nb[a][jj];
        if(has(b,c))continue;
        // iterate d in N(b), d>a, d not adjacent a, d not adjacent c
        for(int di=0; di<400; di++){
          if(!has(b,di))continue;
          int d=di;
          if(d<=a||d==c||d==b||has(a,d)||has(c,d))continue;
          // e in N(c)&N(d), e>a, not in N(a), not in N(b), e!=d,c,b
          for(int e=a+1;e<400;e++){
            if(e==d||e==c||e==b)continue;
            if(!has(c,e)||!has(d,e))continue;
            if(has(a,e)||has(b,e))continue;
            raw5++;
          }
        }
      }
    }
  }
  printf("C5_raw=%lld\n",raw5);
  return 0;
}
