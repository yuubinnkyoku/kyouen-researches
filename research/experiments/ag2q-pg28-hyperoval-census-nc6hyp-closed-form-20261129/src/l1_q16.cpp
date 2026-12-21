// K1433 addendum: Lemma L1 machine check at q=16 (all conics of PG(2,16)).
// GF(16) = GF(2)[x]/(x^4+x+1) (mod 0x13). For every conic of PG(2,16) verifies:
//   (i)  tangents at 3 conic points concur at a point N (nucleus), and N is not on C
//   (ii) N lies on the line at infinity  <=>  |C cap l_inf| == 1
//   (iii) count by |C cap AG| in {15,16,17} matches K1429 char-free N_0/N_1/N_2.
#include <cstdio>
#include <cstring>
#include <cstdlib>
static int M[16][16], INV[16], SQ[16];
static void initGF(){
  for(int a=0;a<16;a++)for(int b=0;b<16;b++){
    int r=0,aa=a,bb=b;
    while(bb){ if(bb&1) r^=aa; bb>>=1; aa<<=1; if(aa&16) aa^=0x13; }
    M[a][b]=r&15;
  }
  for(int a=1;a<16;a++){ INV[a]=0; for(int x=1;x<16;x++) if(M[a][x]==1){INV[a]=x;break;} }
  for(int i=0;i<16;i++) SQ[i]=M[i][i];
}
static int px[273],py[273],pz[273];
static int idOf[16][16][16];
static void initPoints(){
  int n=0;
  for(int y=0;y<16;y++)for(int x=0;x<16;x++){ px[n]=x;py[n]=y;pz[n]=1;n++; }   // affine 0..255
  for(int t=0;t<16;t++){ px[n]=1;py[n]=t;pz[n]=0;n++; }                          // (1,t,0) 256..271
  px[n]=0;py[n]=1;pz[n]=0;n++;                                                   // (0,1,0) 272
  if(n!=273){ fprintf(stderr,"n=%d\n",n); exit(1); }
  memset(idOf,-1,sizeof idOf);
  for(int p=0;p<273;p++) idOf[px[p]][py[p]][pz[p]]=p;
}
static inline int normId(int x,int y,int z){
  if(z){ int iz=INV[z]; return idOf[M[x][iz]][M[y][iz]][1]; }
  if(y){ if(x){ int ix=INV[x]; return idOf[1][M[y][ix]][0]; } return idOf[0][1][0]; }
  if(x) return idOf[1][0][0];
  return -1;
}
static inline bool collinear(int p,int q,int r){
  int ax=px[p],ay=py[p],az=pz[p], bx=px[q],by=py[q],bz=pz[q], cx=px[r],cy=py[r],cz=pz[r];
  int t = M[ax][ M[by][cz]^M[bz][cy] ] ^ M[ay][ M[bz][cx]^M[bx][cz] ] ^ M[az][ M[bx][cy]^M[by][cx] ];
  return t==0;
}
int main(){
  initGF(); initPoints();
  long long nForms=0, nConics=0;
  long long cntK[18]={0};
  long long nucInfK1=0, nucAffK1=0, nucInfKnot1=0, nucAffKnot1=0;
  long long tangencyFail=0, onConicFail=0, normFail=0;
  int zs[40];
  int coef[6];
  for(coef[0]=0;coef[0]<16;coef[0]++)for(coef[1]=0;coef[1]<16;coef[1]++)for(coef[2]=0;coef[2]<16;coef[2]++)
  for(coef[3]=0;coef[3]<16;coef[3]++)for(coef[4]=0;coef[4]<16;coef[4]++)for(coef[5]=0;coef[5]<16;coef[5]++){
    int first=0; while(first<6&&coef[first]==0) first++;
    if(first==6) continue;
    if(coef[first]!=1) continue; // one representative per scalar class
    nForms++;
    int a=coef[0],b=coef[1],c=coef[2],d=coef[3],e=coef[4],g=coef[5];
    int nz=0;
    for(int p=0;p<273;p++){
      int x=px[p],y=py[p],z=pz[p];
      int v = M[a][SQ[x]]^M[b][SQ[y]]^M[c][SQ[z]]^M[d][M[x][y]]^M[e][M[x][z]]^M[g][M[y][z]];
      if(v==0){ if(nz<40) zs[nz]=p; nz++; }
    }
    if(nz!=17) continue;              // conic has q+1 = 17 points in PG(2,16)
    bool dbl=true;
    for(int i=2;i<17;i++) if(!collinear(zs[0],zs[1],zs[i])){dbl=false;break;}
    if(dbl) continue;                 // double line (17 collinear points)
    nConics++;
    auto tangent=[&](int P,int&lx,int&ly,int&lz){
      int x=px[P],y=py[P],z=pz[P];
      lx = M[d][y]^M[e][z]; ly = M[d][x]^M[g][z]; lz = M[e][x]^M[g][y];
    };
    int l1x,l1y,l1z,l2x,l2y,l2z,l3x,l3y,l3z;
    tangent(zs[0],l1x,l1y,l1z); tangent(zs[1],l2x,l2y,l2z); tangent(zs[2],l3x,l3y,l3z);
    int nx = M[l1y][l2z]^M[l1z][l2y];
    int ny = M[l1z][l2x]^M[l1x][l2z];
    int nz2 = M[l1x][l2y]^M[l1y][l2x];
    int N = normId(nx,ny,nz2);
    if(N<0){ normFail++; continue; }
    // (i) N on third tangent
    int v3 = M[l3x][px[N]]^M[l3y][py[N]]^M[l3z][pz[N]];
    if(v3!=0){ tangencyFail++; continue; }
    // N not on C
    int xN=px[N],yN=py[N],zN=pz[N];
    int fv = M[a][SQ[xN]]^M[b][SQ[yN]]^M[c][SQ[zN]]^M[d][M[xN][yN]]^M[e][M[xN][zN]]^M[g][M[yN][zN]];
    if(fv==0){ onConicFail++; continue; }
    int k=0, kinf=0;
    for(int i=0;i<17;i++){ if(zs[i]<256) k++; else kinf++; }
    if(k<15||k>17){ fprintf(stdout,"FAIL unexpected k=%d\n",k); return 1; }
    cntK[k]++;
    bool nInf = (N>=256);
    if(kinf==1){ if(nInf) nucInfK1++; else nucAffK1++; }
    else        { if(nInf) nucInfKnot1++; else nucAffKnot1++; }
  }
  long long total = cntK[15]+cntK[16]+cntK[17];
  fprintf(stdout,"forms_up_to_scalar=%lld\nconics=%lld\n",nForms,nConics);
  fprintf(stdout,"cntK15=%lld cntK16=%lld cntK17=%lld total=%lld\n",cntK[15],cntK[16],cntK[17],total);
  fprintf(stdout,"nuc_inf_when_kinf1=%lld nuc_aff_when_kinf1=%lld\n",nucInfK1,nucAffK1);
  fprintf(stdout,"nuc_inf_when_kinf_ne1=%lld nuc_aff_when_kinf_ne1=%lld\n",nucInfKnot1,nucAffKnot1);
  fprintf(stdout,"tangencyFail=%lld onConicFail=%lld normFail=%lld\n",tangencyFail,onConicFail,normFail);
  int ok = (nConics==460800+65280+522240)
        && (cntK[17]==460800) && (cntK[16]==65280) && (cntK[15]==522240)
        && (nucAffK1==0) && (nucInfKnot1==0)
        && (nucInfK1==65280) && (nucAffKnot1==460800+522240)
        && tangencyFail==0 && onConicFail==0 && normFail==0;
  fprintf(stdout, ok ? "L1-Q16 ALL=PASS\n" : "L1-Q16 FAIL\n");
  return ok?0:1;
}
