from math import gcd,atan2
from collections import Counter
from itertools import combinations

def hull(points):
 pts=sorted(set(points))
 def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 def half(seq):
  r=[]
  for p in seq:
   while len(r)>=2 and cross(*r[-2:],p)<=0:r.pop()
   r.append(p)
  return r
 return half(pts)[:-1]+half(reversed(pts))[:-1]
def fan(h):
 rays=set()
 for a,b in zip(h,h[1:]+h[:1]):
  x,y=b[0]-a[0],a[1]-b[1];g=gcd(x,y);x//=g;y//=g
  for _ in range(4):
   rays.add((x,y));x,y=-y,x
 rays=sorted(rays,key=lambda p:atan2(p[1],p[0]))
 out=[]
 for a,b in zip(rays,rays[1:]+rays[:1]):
  x,y=a[0]+b[0],a[1]+b[1]
  mx=lambda p:x*p[0]-y*p[1]
  my=lambda p:y*p[0]+x*p[1]
  p,q=max(h,key=mx),min(h,key=mx);r,s=max(h,key=my),min(h,key=my)
  u=(p[0]-q[0],q[1]-p[1]);v=(r[1]-s[1],r[0]-s[0])
  out.append((a,b,u,v))
 return out
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def direct(h,z):
 x,y=z
 xx=[x*a-y*b for a,b in h]; yy=[y*a+x*b for a,b in h]
 return max(xx)-min(xx),max(yy)-min(yy)

def main():
 fixtures=0; checks=0; max_count=0; nonexceptional=0; exceptional=0
 for rad in [5,25,50,65,85,125,169,185]:
  pts=[(x,y) for x in range(-rad,rad+1) for y in range(-rad,rad+1) if x*x+y*y==rad]
  for k in [3,4,5]:
   for subset in list(combinations(pts,k))[:140]:
    h=hull(subset)
    if len(h)<3:continue
    f=fan(h);assert len(f)<=4*len(h)
    singular=set()
    for a,b,u,v in f:
     if cross(u,v)==0:
      # W,H from arbitrary interior ray
      w,t=dot(u,(a[0]+b[0],a[1]+b[1])),dot(v,(a[0]+b[0],a[1]+b[1]))
      assert w>0 and t>0
      g=gcd(w,t);singular.add((w//g,t//g))
    cnt=Counter()
    for x in range(-7,8):
     for y in range(-7,8):
      if not(x or y):continue
      z=(x,y);d=direct(h,z)
      ms=[(dot(u,z),dot(v,z)) for a,b,u,v in f if cross(a,z)>=0 and cross(z,b)>0]
      assert ms==[d],(h,z,ms,d)
      cnt[d]+=1;checks+=1
    for (w,t),c in cnt.items():
     g=gcd(w,t)
     if (w//g,t//g) not in singular:
      assert c<=len(f);max_count=max(max_count,c);nonexceptional+=1
     else:exceptional+=1
    fixtures+=1
 print(dict(fixtures=fixtures,checks=checks,nonexceptional=nonexceptional,exceptional=exceptional,max_nonexceptional_count=max_count))
if __name__=='__main__':main()
P=[(5,0),(0,5),(-5,0),(0,-5),(3,4)]
M=100
counts=Counter(direct(P,(a,b)) for a in range(-M,M+1) for b in range(-M,M+1) if a or b)
for t in range(1,10*M+1):
 assert counts[t,t] == (4*(t//10//2+t//10//3+1) if t%10==0 else 0),(t,counts[t,t])
print("pentagon formula verified all W=H 1..1000")
