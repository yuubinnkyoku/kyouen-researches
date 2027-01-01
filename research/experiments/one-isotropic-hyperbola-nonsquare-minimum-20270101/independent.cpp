#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
struct Point{long long x,y,z;};
int mod(long long a,int p){int v=a%p;return v<0?v+p:v;}
int pw(int a,int b,int p){int r=1;for(;b;b>>=1,a=mod(1LL*a*a,p))if(b&1)r=mod(1LL*r*a,p);return r;}
int chi(int a,int p){a=mod(a,p);return !a?0:pw(a,(p-1)/2,p)==1?1:-1;}
Point pt(int u,int v,int i,int p){
 long long x=mod(1LL*(u+v)*((p+1)/2),p),y=mod(1LL*(u-v)*((p+1)/2)*pw(i,p-2,p),p);
 return {x,y,mod(x*x+y*y,p)};
}
long long det(Point a,Point b,Point c,Point d){
 long long x=b.x-a.x,y=b.y-a.y,z=b.z-a.z,X=c.x-a.x,Y=c.y-a.y,Z=c.z-a.z;
 return (y*Z-z*Y)*(d.x-a.x)+(z*X-x*Z)*(d.y-a.y)+(x*Y-y*X)*(d.z-a.z);
}
int main(){
 for(int p:{13,17,29,37,41,53}){
  int i=1;while(mod(i*i+1,p))++i;
  int k=1;while(chi(k,p)!=-1)++k;
  vector<Point> S;
  for(int u=1;u<p;++u)S.push_back(pt(u,mod(u+1LL*k*pw(u,p-2,p),p),i,p));
  long long checks=0,nex=0;int minN=1000000,min_count=0;
  const int target=((p-1)*(p-6)+5)/6;
  for(int r=0;r<p;r++)for(int s=0;s<p;s++){
   if(!mod(1LL*r*(s-r)-k,p))continue;
   Point P=pt(r,s,i,p);int count=0;
   for(int a=0;a<p-1;a++)for(int b=a+1;b<p-1;b++)for(int c=b+1;c<p-1;c++){
    count+=!mod(det(S[a],S[b],S[c],P),p);checks++;
   }
   int H=0,lambda=mod(1LL*(r-s)*pw(k,p-2,p),p);
   for(int x=1;x<p;x++)H+=!mod(1LL*lambda*x*x*x+3LL*x*x-3LL*r*x+1LL*r*s-k,p);
   int J=1+chi(s*s-4*k,p);
   int correction=10-4*(r==s)-6*(r==0)-4*(!mod(1LL*r*s-k,p))+p*J+2*H;
   assert(6*count==(p-1)*(p-6)+correction);
   bool eq=(r==0 && s==0)||(p%12==5 && r==0 && s!=0 && J==0 && H==0);
   assert(count>=target && (count==target)==eq);
   minN=min(minN,count);min_count+=eq;++nex;
  }
  assert(minN==target);assert(min_count==(p%12==1?1:(p+4)/3));
  cout<<"p="<<p<<" k="<<k<<" external="<<nex<<" determinants="<<checks<<" minimum="<<minN<<" minimizers="<<min_count<<" OK\n";
 }
}
