#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
// GF(8) mod x^3+x+1 (0xB)
namespace gf {
inline int add(int a,int b){ return a^b; }
inline int mul(int a,int b){
  int r=0;
  while(b){ if(b&1) r^=a; b>>=1; a<<=1; if(a&8) a^=0xB; }
  return r&7;
}
inline int inv(int a){ for(int x=1;x<8;x++) if(mul(a,x)==1) return x; return -1; }
}
// PG(2,8) points: 0..63 affine (x + 8*y, z=1); 64..71: (1,t,0); 72: (0,1,0)
struct PG {
  int px[73], py[73], pz[73];
  uint64_t lmask[73][2];
  int linePts[73][9];
  int pairLine[73][73];
  PG(){
    for(int y=0;y<8;y++)for(int x=0;x<8;x++){int id=x+8*y; px[id]=x;py[id]=y;pz[id]=1;}
    for(int t=0;t<8;t++){int id=64+t; px[id]=1;py[id]=t;pz[id]=0;}
    px[72]=0;py[72]=1;pz[72]=0;
    int nlines=0;
    int la[73],lb[73],lc[73];
    for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++){
      if(!a&&!b&&!c) continue;
      if(a==0&&b==0){ if(c!=1) continue; }
      else if(a==0){ if(b!=1) continue; }
      else { if(a!=1) continue; }
      la[nlines]=a;lb[nlines]=b;lc[nlines]=c;nlines++;
    }
    if(nlines!=73){fprintf(stderr,"nlines=%d\n",nlines);exit(1);}
    for(int l=0;l<73;l++){
      int cnt=0;
      for(int p=0;p<73;p++){
        if(gf::add(gf::add(gf::mul(la[l],px[p]),gf::mul(lb[l],py[p])),gf::mul(lc[l],pz[p]))==0){ linePts[l][cnt++]=p; }
      }
      if(cnt!=9){fprintf(stderr,"line %d cnt %d\n",l,cnt);exit(1);}
    }
    memset(lmask,0,sizeof lmask);
    for(int l=0;l<73;l++) for(int k=0;k<9;k++){ int p=linePts[l][k]; lmask[p][l>>6] |= 1ULL<<(l&63); }
    for(int p=0;p<73;p++)for(int q=p+1;q<73;q++){
      int L=-1;
      uint64_t x = lmask[p][0]&lmask[q][0], y=lmask[p][1]&lmask[q][1];
      for(int l=0;l<73;l++) if(((l<64? x>>(l):0)&1) || ((l>=64? y>>(l-64):0)&1)){L=l;break;}
      if(L<0){fprintf(stderr,"no line %d %d\n",p,q);exit(1);}
      pairLine[p][q]=L; pairLine[q][p]=L;
    }
  }
};
inline PG& pg(){ static PG p; return p; }
struct Mask73 {
  uint64_t m[2]={0,0};
  inline void set(int p){ m[p>>6] |= 1ULL<<(p&63); }
  inline bool test(int p) const { return (m[p>>6]>>(p&63))&1; }
};
