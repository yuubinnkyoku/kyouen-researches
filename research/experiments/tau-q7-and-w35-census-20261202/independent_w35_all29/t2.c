#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define P 5
#define NP 156
#define NL 156
#define DEG 6
static int pts[NP][4]; static int IDXof[P][P][P][P]; static int L[NL][DEG];
static int sortedL[NL][DEG];
static int inv5(int a){return a==1?1:a==2?3:a==3?2:4;}
static int canonize(const int*v,int*out){int k=-1;for(int i=0;i<4;i++)if(v[i]%P){k=i;break;}if(k<0)return 0;int iv=inv5(((v[k]%P)+P)%P);for(int i=0;i<4;i++)out[i]=(((v[i]%P)+P)%P)*iv%P;return 1;}
static int cmp4(const void*a,const void*b){const int*x=a,*y=b;for(int i=0;i<4;i++)if(x[i]!=y[i])return x[i]-y[i];return 0;}
static void sort6(int*s){for(int i=1;i<DEG;i++){int v=s[i],j=i-1;while(j>=0&&s[j]>v){s[j+1]=s[j];j--;}s[j+1]=v;}}
#define TBL 8192
static int tbl[TBL]; static unsigned long long tkey[TBL];
static unsigned long long fnv6(const int*s){unsigned long long h=1469598103934665603ULL;for(int i=0;i<DEG;i++){h^=(unsigned)s[i];h*=1099511628211ULL;}return h;}
static void build_line_table(void){for(int i=0;i<TBL;i++){tbl[i]=-1;tkey[i]=0;}for(int l=0;l<NL;l++){unsigned long long h=fnv6(sortedL[l]);int i=(int)(h&(TBL-1));while(tbl[i]>=0)i=(i+1)&(TBL-1);tbl[i]=l;tkey[i]=h;}}
static int findLine(const int*s6){int s[DEG];memcpy(s,s6,sizeof s);sort6(s);unsigned long long h=fnv6(s);int i=(int)(h&(TBL-1));while(tbl[i]>=0){if(tkey[i]==h){int same=1;for(int j=0;j<DEG;j++)if(sortedL[tbl[i]][j]!=s[j]){same=0;break;}if(same)return tbl[i];}i=(i+1)&(TBL-1);}return -1;}
int main(void){
  static int reps[NP][4]; int n=0,v[4],w[4];
  for(v[0]=0;v[0]<P;v[0]++)for(v[1]=0;v[1]<P;v[1]++)for(v[2]=0;v[2]<P;v[2]++)for(v[3]=0;v[3]<P;v[3]++){if(!canonize(v,w))continue;int dup=0;for(int i=0;i<n;i++){int s=1;for(int j=0;j<4;j++)if(reps[i][j]!=w[j]){s=0;break;}if(s){dup=1;break;}}if(!dup)memcpy(reps[n++],w,sizeof w);}
  qsort(reps,NP,sizeof reps[0],cmp4); for(int i=0;i<NP;i++)memcpy(pts[i],reps[i],sizeof reps[0]);
  for(int a=0;a<P;a++)for(int b=0;b<P;b++)for(int c=0;c<P;c++)for(int d=0;d<P;d++)IDXof[a][b][c][d]=-1;
  for(int i=0;i<NP;i++)IDXof[pts[i][0]][pts[i][1]][pts[i][2]][pts[i][3]]=i;
  FILE*f=fopen("C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt","r");
  int nn,mm; if(fscanf(f,"%d %d",&nn,&mm)!=2)return 1;
  for(int l=0;l<NL;l++)for(int j=0;j<DEG;j++)if(fscanf(f,"%d",&L[l][j])!=1)return 1;
  fclose(f);
  for(int l=0;l<NL;l++){memcpy(sortedL[l],L[l],sizeof L[l]);sort6(sortedL[l]);}
  build_line_table();
  int okc=0; for(int l=0;l<NL;l++) if(findLine(L[l])==l) okc++;
  printf("identity line lookups ok: %d/156\n", okc);
  int bogus[6]={0,1,2,3,4,5};
  printf("bogus {0,1,2,3,4,5} -> %d\n", findLine(bogus));
  int bogus2[6]={0,1,2,3,4,6};
  printf("bogus2 -> %d\n", findLine(bogus2));
  /* single transvection image of spread line 0 */
  return 0;
}

  /* single transvection: image of each spread line */
  int spread[26]; int used[NP]; memset(used,0,sizeof used); int ncl=0;
  for(int p=0;p<NP&&ncl<26;p++){ if(used[p])continue; int ch=-1;
    for(int t=0;t<DEG;t++){ int l=-1; for(int z=0;z<NL;z++){int has=0;for(int j=0;j<DEG;j++)if(L[z][j]==p)has=1;if(has&&l<0)l=z;} }
    for(int l=0;l<NL;l++){ int has=0; for(int j=0;j<DEG;j++)if(L[l][j]==p)has=1; if(!has)continue; int okk=1; for(int j=0;j<DEG;j++)if(used[L[l][j]])okk=0; if(okk){ch=l;break;} }
    if(ch<0)break; spread[ncl++]=ch; for(int j=0;j<DEG;j++)used[L[ch][j]]=1; }
  printf("spread ncls=%d\n",ncl);
  int M[4][4]; int vv[4]={0,0,1,0};
  for(int i=0;i<4;i++){ int e[4]={0,0,0,0}; e[i]=1; int b=0; b=(e[0]*vv[1]-e[1]*vv[0]+e[2]*vv[3]-e[3]*vv[2])%5;
    for(int j=0;j<4;j++) M[i][j]=((i==j?1:0)+b*vv[j])%5; }
  printf("M rows:"); for(int i=0;i<4;i++){printf(" [");for(int j=0;j<4;j++)printf("%d",M[i][j]);printf("]");} printf("\n");
  int perm[NP];
  for(int i=0;i<NP;i++){ int y[4],w2[4]; for(int j=0;j<4;j++){int s2=0;for(int k=0;k<4;k++)s2+=M[k][j]*pts[i][k]; y[j]=((s2%5)+5)%5;} canonize(y,w2); perm[i]=IDXof[w2[0]][w2[1]][w2[2]][w2[3]]; }
  int cg=0; for(int i=0;i<ncl;i++){ int img[6]; for(int j=0;j<6;j++)img[j]=perm[L[spread[i]][j]]; if(findLine(img)>=0)cg++; }
  printf("single transvection keeps %d/26 spread lines\n",cg);
  return 0;
}
