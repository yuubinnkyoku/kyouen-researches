from itertools import combinations,product
from math import gcd,atan2
from collections import Counter
def wh(P,a,b):
 x,y=zip(*[(a*u-b*v,b*u+a*v) for u,v in P])
 return max(x)-min(x),max(y)-min(y)
def census(P,N):
 # P in CCW hull order. Exact chamber memberships via oriented cross-products.
 rays=set()
 for p,r in zip(P,P[1:]+P[:1]):
  dx,dy=r[0]-p[0],r[1]-p[1]; g=gcd(dx,dy)
  u,v=dy//g,dx//g # dot((dx,-dy),(u,v))=0
  for _ in range(4):
   rays.add((u,v));u,v=-v,u
 rays=sorted(rays,key=lambda v:atan2(v[1],v[0]))
 cnt=Counter()
 cross=lambda r,s:r[0]*s[1]-r[1]*s[0]
 for r,s in zip(rays,rays[1:]+rays[:1]):
  a,b=r[0]+s[0],r[1]+s[1]
  f=lambda p:a*p[0]-b*p[1];h=lambda p:b*p[0]+a*p[1]
  chord=lambda f:tuple(u-v for u,v in zip(max(P,key=f),min(P,key=f)))
  i,l=chord(f);n,m=chord(h);j=-l;D=i*n-j*m
  for W,H in product(range(1,N+1),repeat=2):
   if D:
    x,y=W*n-j*H,i*H-W*m
    c=[] if x%D or y%D else [(x//D,y//D)]
   elif i*H!=m*W or j*H!=n*W: c=[]
   else:
    # All fixtures contain an axial integer unit or longer axial chord on x,
    # or bounding box implies |z|<=sqrt(2)*N/diam(P)<=N.
    c=[(x,y) for x,y in product(range(-N,N+1),repeat=2) if i*x+j*y==W]
   cnt[W,H]+=sum(cross(r,p)>=0 and cross(p,s)>0 for p in c)
 return +cnt
for P in [[(1,0),(0,1),(-1,0),(0,-1)],[(5,0),(3,4),(0,5),(-5,0),(0,-5)],[(0,0),(3,0),(3,2),(0,2)]]:
 N=30
 brute=Counter(wh(P,a,b) for a,b in product(range(-N,N+1),repeat=2) if (a or b) and max(wh(P,a,b))<=N)
 assert census(P,N)==brute
 print('k',len(P),'dimension_pairs',len(brute),'multipliers',sum(brute.values()),'diagonal_10_20_30',[brute[i,i] for i in (10,20,30)])
