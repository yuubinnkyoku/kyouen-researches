// Every smooth conic over F_13, coefficients projectively normalized; no geometry-type oracle.
// Direct original-coordinate 4x4 determinant, testing all deletion masks with >=12 points.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
constexpr int p=13;
int mod(int a){a%=p;return a+(a<0?p:0);}
int det(int a,int b,int c,int d,int e,int f,int g,int h,int i){return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);}
struct Point{int x,y,z;array<int,6> terms;};
int main(){
 vector<Point> plane;for(int x=0;x<p;x++)for(int y=0;y<p;y++)plane.push_back({x,y,mod(x*x+y*y),{x*x%p,x*y%p,y*y%p,x,y,1}});
 int64_t all=0,smooth=0,count[15]={},shapes[15][15]={},tests=0;int co[6]={};
 for(int k=0;k<6;k++){int end=1;for(int j=k+1;j<6;j++)end*=p;
 for(int n=0;n<end;n++){int m=n;fill(co,co+6,0);co[k]=1;for(int j=k+1;j<6;j++){co[j]=m%p;m/=p;}all++;
 int A=co[0],B=co[1],C=co[2],D=co[3],E=co[4],F=co[5];
 if(mod(det(2*A,B,D,B,2*C,E,D,E,2*F))==0)continue;
 smooth++;vector<Point> pts;for(auto &q:plane){int s=0;for(int j=0;j<6;j++)s+=co[j]*q.terms[j];if(s%p==0)pts.push_back(q);}
 int len=pts.size();assert(len>=12&&len<=14);vector<int> dels={0};
 if(len>=13)for(int a=0;a<len;a++)dels.push_back(1<<a);
 if(len>=14)for(int a=0;a<len;a++)for(int b=0;b<a;b++)dels.push_back((1<<a)|(1<<b));
 for(int a=0;a<len&&!dels.empty();a++)for(int b=0;b<a&&!dels.empty();b++)for(int c=0;c<b&&!dels.empty();c++)for(int d=0;d<c&&!dels.empty();d++){
  const auto &P=pts[a],&Q=pts[b],&R=pts[c],&S=pts[d];tests++;
  if(mod(det(P.x-S.x,P.y-S.y,P.z-S.z,Q.x-S.x,Q.y-S.y,Q.z-S.z,R.x-S.x,R.y-S.y,R.z-S.z))!=0)continue;
  int mask=(1<<a)|(1<<b)|(1<<c)|(1<<d);size_t w=0;for(int t:dels)if(t&mask)dels[w++]=t;dels.resize(w);
 }
 for(int t:dels){int sz=len-__builtin_popcount((unsigned)t);count[sz]++;shapes[len][sz]++;}
 }}
 cout<<"{\n  \"prime\":13, \"projective_forms\":"<<all<<", \"smooth_conics\":"<<smooth<<",\n"
  <<"  \"direct_determinant_tests\":"<<tests<<",\n"
  <<"  \"safe13\":"<<count[13]<<", \"safe12\":"<<count[12]<<", \"safe14\":"<<count[14]<<",\n"
  <<"  \"safe12_on_12_point_conics\":"<<shapes[12][12]<<", \"safe12_on_13_point_conics\":"<<shapes[13][12]<<", \"safe12_on_14_point_conics\":"<<shapes[14][12]<<", \"safe13_on_14_point_conics\":"<<shapes[14][13]<<"\n}\n";
 assert(count[13]==4056&&count[12]==101400&&count[14]==0);
}
