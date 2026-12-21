// rank of the point-line incidence matrix of W(3,5) mod p  -> dim ker over F_p
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
#define NP 156
static unsigned char pts[NP][4]; static int ptIdx[625]; static int nPts=0;
static int modp(int a,int p){a%=p; if(a<0)a+=p; return a;}
static int form(const unsigned char*x,const unsigned char*y,int p){
  return modp(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2],p);}
static int inv(int a,int p){for(int i=1;i<p;i++) if(modp(a*i,p)==1) return i; return 0;}
static int normP(const unsigned char*v,unsigned char*out,int p){
  int f=0; while(f<4&&v[f]==0)f++; if(f==4) return -1;
  int iv=inv(v[f],p); for(int i=0;i<4;i++) out[i]=(unsigned char)modp(v[i]*iv,p);
  int key=((out[0]*5+out[1])*5+out[2])*5+out[3]; return ptIdx[key];}
int main(int argc,char**argv){
  int p = (argc>1)?atoi(argv[1]):46337;
  memset(ptIdx,-1,sizeof ptIdx);
  for(int a=0;a<625;a++){unsigned char v[4],w[4];int t=a,nz=0;
    for(int i=0;i<4;i++){v[i]=t%5;t/=5;if(v[i])nz=1;} if(!nz)continue;
    int f=0; while(v[f]==0)f++; int iv=inv(v[f],5);
    for(int i=0;i<4;i++) w[i]=(unsigned char)modp(v[i]*iv,5);
    int key=((w[0]*5+w[1])*5+w[2])*5+w[3];
    if(ptIdx[key]<0){ptIdx[key]=nPts;memcpy(pts[nPts],w,4);nPts++;}}
  // lines
  static int lines[200][6]; int nl=0;
  static int sets[200][6];
  for(int i=0;i<nPts;i++)for(int j=i+1;j<nPts;j++){
    if(form(pts[i],pts[j],5)!=0) continue;
    int idx[6],k=0,ok=1;
    for(int aa=0;aa<5&&ok;aa++)for(int bb=0;bb<5&&ok;bb++){
      if(!aa&&!bb)continue; unsigned char v[4],w[4];
      for(int t=0;t<4;t++) v[t]=(unsigned char)((aa*pts[i][t]+bb*pts[j][t])%5);
      int q=normP(v,w,5); if(q<0){ok=0;break;}
      int dup=0; for(int z2=0;z2<k;z2++) if(idx[z2]==q)dup=1;
      if(!dup) idx[k++]=q;}
    if(!ok||k!=6)continue;
    for(int x=0;x<6;x++)for(int y=x+1;y<6;y++) if(idx[y]<idx[x]){int t2=idx[x];idx[x]=idx[y];idx[y]=t2;}
    int found=0; for(int L=0;L<nl&&!found;L++){int s2=1;for(int z2=0;z2<6;z2++) if(sets[L][z2]!=idx[z2]){s2=0;break;} if(s2)found=1;}
    if(!found){for(int z2=0;z2<6;z2++) sets[nl][z2]=idx[z2]; nl++;}}
  printf("p=%d points=%d lines=%d\n",p,nPts,nl);
  // A is nl x nPts ; compute rank mod p
  static int A[200][156];
  for(int L=0;L<nl;L++){for(int j=0;j<156;j++)A[L][j]=0; for(int z2=0;z2<6;z2++)A[L][sets[L][z2]]=1;}
  int rank=0; int where[200];
  for(int col=0;col<nPts && rank<nl;col++){
    int piv=-1; for(int r=rank;r<nl;r++) if(modp(A[r][col],p)){piv=r;break;}
    if(piv<0)continue;
    for(int c=0;c<nPts;c++){int t=A[piv][c];A[piv][c]=A[rank][c];A[rank][c]=t;}
    int iv=inv(A[rank][col],p);
    for(int c=0;c<nPts;c++) A[rank][c]=modp(A[rank][c]*iv,p);
    for(int r=0;r<nl;r++) if(r!=rank && modp(A[r][col],p)){
      int f2=A[r][col];
      for(int c=0;c<nPts;c++) A[r][c]=modp(A[r][c]-f2*A[rank][c],p);
    }
    where[rank]=col; rank++;
  }
  printf("rank(A) mod p = %d ; dim ker = %d\n",rank,nPts-rank);
  return 0;
}
