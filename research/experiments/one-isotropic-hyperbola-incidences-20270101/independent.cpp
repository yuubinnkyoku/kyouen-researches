#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int mod(long long x,int p){int m=x%p;return m<0?m+p:m;}
int powmod(int x,int n,int p){int y=1;for(;n;n>>=1,x=mod(1LL*x*x,p))if(n&1)y=mod(1LL*x*y,p);return y;}
int chi(int x,int p){x=mod(x,p);if(!x)return 0;return powmod(x,(p-1)/2,p)==1?1:-1;}
struct Pt{long long x,y,z;};
Pt point(int u,int v,int i,int p){long long x=mod((u+v)*1LL*((p+1)/2),p),y=mod((u-v)*1LL*((p+1)/2)*powmod(i,p-2,p),p);return {x,y,mod(x*x+y*y,p)};}
long long det(Pt a,Pt b,Pt c,Pt d){long long x=b.x-a.x,y=b.y-a.y,z=b.z-a.z,X=c.x-a.x,Y=c.y-a.y,Z=c.z-a.z,U=d.x-a.x,V=d.y-a.y,W=d.z-a.z;return (y*Z-z*Y)*U+(z*X-x*Z)*V+(x*Y-y*X)*W;}
int formula(int p,int k,int r,int s){
 int lam=mod(1LL*(r-s)*powmod(k,p-2,p),p),n=p-1;
 int A=n-(lam!=0)-(r!=0), B=n-(r!=0)-(r!=0 && mod(1LL*r*s-k,p)!=0),D=1+chi(s*s-4*k,p);
 int a=0,b=0,c=0;for(int x=1;x<p;x++){a+=mod(1LL*lam*x*x+2*x-r,p)==0;b+=mod(1LL*x*x-2*r*x+1LL*r*s-k,p)==0;c+=mod(1LL*lam*x*x*x+3LL*x*x-3LL*r*x+1LL*r*s-k,p)==0;}
 int d=mod(s*s-4*k,p)==0;
 int T=n*n-A-B+p*D,E=n-a-b+p*d,num=T-3*E+2*c;assert(num>=0&&num%6==0);return num/6;
}
int main(){
 for(int p:{5,13,17,29,37,41}){
  int i=1;while(mod(i*i+1,p))i++;
  long long checks=0,ext=0;int mn=INT32_MAX,mx=0,kcount=0;
  for(int k=1;k<p;k++){
   if(p>=29 && k!=1 && k!=(p==29?2:p==37?2:3))continue;
   kcount++;
   vector<Pt> pts;
   for(int u=1;u<p;u++)pts.push_back(point(u,mod(u+1LL*k*powmod(u,p-2,p),p),i,p));
   for(int r=0;r<p;r++)for(int s=0;s<p;s++){
    if(mod(1LL*r*(s-r)-k,p)==0)continue;
    Pt q=point(r,s,i,p);int got=0;
    for(int x=0;x<p-1;x++)for(int y=x+1;y<p-1;y++)for(int z=y+1;z<p-1;z++){got+=mod(det(pts[x],pts[y],pts[z],q),p)==0;checks++;}
    int expected=formula(p,k,r,s);if(got!=expected){cerr<<"mismatch "<<p<<" "<<k<<" "<<r<<" "<<s<<" "<<got<<" "<<expected<<endl;return 1;}
    if(p>=13 && chi(k,p)==1){int minimum=(p-4)*(p-5)/6;bool special=mod(s*s-4*k,p)==0 && (r==0 || r==s || mod(4*r-s,p)==0);assert(got>=minimum && (got==minimum)==special);}
    if(p>=13 && chi(k,p)==-1)assert(6*got>=(p-1)*(p-6));
    mn=min(mn,got);mx=max(mx,got);ext++;
   }
  }
  cout<<"p="<<p<<" k="<<kcount<<" external="<<ext<<" determinant_checks="<<checks<<" min="<<mn<<" max="<<mx<<" OK\n";
 }
}
