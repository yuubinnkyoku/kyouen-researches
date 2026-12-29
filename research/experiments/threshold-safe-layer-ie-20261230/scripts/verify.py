from collections import Counter,defaultdict
from itertools import combinations
from math import comb,gcd
import json

def B(n,k):return comb(n,k) if 0<=k<=n else 0
def carriers_xy(xy):
 C=defaultdict(set)
 for (i,(x,y)),(j,(X,Y)),(k,(u,v)) in combinations(enumerate(xy),3):
  p=x*x+y*y;q=X*X+Y*Y;r=u*u+v*v;a=(X-x)*(v-y)-(u-x)*(Y-y)
  if a:b=(q-p)*(v-y)-(r-p)*(Y-y);c=(X-x)*(r-p)-(u-x)*(q-p)
  else:b=Y-y;c=x-X
  d=a*p-b*x-c*y;g=gcd(a,b,c,d)*(1 if (a or b or c)>0 else -1)
  C[(a//g,b//g,c//g,d//g)].update((i,j,k))
 return [tuple(sorted(s)) for s in C.values() if len(s)>=4]
def carriers(n):return carriers_xy([(i%n,i//n) for i in range(n*n)])
def pair_types(C):
 def pairs(hist):
  out=Counter()
  for a in hist:
   out[a,a]+=B(hist[a],2)
   for b in hist:
    if a<b:out[a,b]+=hist[a]*hist[b]
  return out
 H=Counter(map(len,C));seen1=defaultdict(Counter);seen2=defaultdict(Counter)
 for c in C:
  for x in c:seen1[x][len(c)]+=1
  for p in combinations(c,2):seen2[p][len(c)]+=1
 total=pairs(H);I1=Counter();I2=Counter()
 for h in seen1.values():I1.update(pairs(h))
 for h in seen2.values():I2.update(pairs(h))
 out={}
 for a,b in total:
  r2=I2[a,b];r1=I1[a,b]-2*r2;r0=total[a,b]-r1-r2
  assert min(r0,r1,r2)>=0
  for r,x in enumerate((r0,r1,r2)):
   if x:out[a,b,r]=x
 assert sum(out.values())==B(len(C),2)
 return out
def pair_event(N,q,k,a,b,r):
 return sum(B(r,i)*B(a-r,j)*B(b-r,l)*B(N-a-b+r,k-i-j-l) for i in range(r+1) for j in range(max(0,q-i),min(a-r,k-i)+1) for l in range(max(0,q-i),min(b-r,k-i-j)+1))
def pair_graph_triples(N,C):
 ids={p:i for i,p in enumerate(combinations(range(N),2))};adj=[0]*len(ids)
 for c in C:
  for a,b,d,e in combinations(c,4):
   for u,v in [((a,b),(d,e)),((a,d),(b,e)),((a,e),(b,d))]:
    i,j=sorted((ids[u],ids[v]));assert not adj[i]>>j&1;adj[i]|=1<<j
 edges=sum(s.bit_count() for s in adj);tri=0
 for i,s in enumerate(adj):
  x=s
  while x:
   y=x&-x;x-=y;j=y.bit_length()-1;tri+=(s&adj[j]).bit_count()
 same=15*sum(B(len(c),6) for c in C)
 return tri-same,dict(pair_graph_edges=edges,pair_graph_triangles=tri,same_carrier_triangles=same)
def triple_boundary(C,q):
 idx=defaultdict(list)
 for i,c in enumerate(C):
  for p in combinations(c,2):idx[p].append(i)
 adj=[{} for _ in C]
 for p,ids in idx.items():
  for i,j in combinations(ids,2):
   assert j not in adj[i];adj[i][j]=p
 W=[B(len(c)-4,q-4) for c in C];count=0;valid=0;tri=0
 for i,ns in enumerate(adj):
  for j,p in ns.items():
   for k in ns.keys()&adj[j].keys():
    tri+=1
    if len(set(p)|set(ns[k])|set(adj[j][k]))==6:
     valid+=1;count+=W[i]*W[j]*W[k]
 return count,dict(carrier_graph_edges=sum(map(len,adj)),carrier_graph_triangles=tri,valid_triangles=valid)
def census(N,C,q,k):
 C=[c for c in C if len(c)>=q];H=Counter(map(len,C));P=pair_types(C)
 A1=sum(m*sum(B(a,j)*B(N-a,k-j) for j in range(q,min(a,k)+1)) for a,m in H.items())
 A2=sum(m*pair_event(N,q,k,a,b,r) for (a,b,r),m in P.items());A3=0;details={}
 if q==4 and k==6:A3,details=pair_graph_triples(N,C)
 elif k<3*q-6:pass
 elif q>=7 and k==3*q-6:A3,details=triple_boundary(C,q)
 else:raise ValueError('unsupported')
 return dict(q=q,k=k,carriers=len(C),sizes=dict(sorted(H.items())),pair_types=len(P),A1=A1,A2=A2,A3=A3,total=B(N,k),safe=B(N,k)-A1+A2-A3,**details)
def brute(N,C,q,k):
 masks=[sum(1<<v for v in c) for c in C if len(c)>=q];hist=Counter()
 for X in combinations(range(N),k):
  s=sum(1<<v for v in X);t=sum((s&c).bit_count()>=q for c in masks);hist[t]+=1
 return hist[0],dict(hist)
def event_dp(N,C,q,k):
 caps=tuple(len(c)-q for c in C);D={(0,tuple(0 for _ in C)):1};sets=[set(c) for c in C]
 for v in range(N):
  inc=tuple(int(v in c) for c in sets);nd=dict(D)
  for (s,counts),value in D.items():
   if s>=N-k:continue
   ns=tuple(a+b for a,b in zip(counts,inc))
   if all(a<=b for a,b in zip(ns,caps)):nd[(s+1,ns)]=nd.get((s+1,ns),0)+value
  D=nd
 return sum(v for (s,_),v in D.items() if s==N-k)
def exact_ie(N,C,q,k):return [sum(event_dp(N,cs,q,k) for cs in combinations(C,t)) for t in range(1,len(C)+1)]
def main():
 small=[]
 for n in [3,4]:
  C=carriers(n)
  for q,k in [(4,4),(4,5),(4,6),(5,8),(6,10),(6,11),(7,15)]:
   if k>n*n:continue
   row=census(n*n,C,q,k);b,h=brute(n*n,C,q,k);assert row['safe']==b
   small.append(dict(n=n,**row,brute_hist=h))
 n=11;C=carriers(n);assert sum(B(len(c),4) for c in C)==95670;grid=[]
 for q,k in [(4,6),(5,8),(6,10),(6,11),(7,12),(7,13),(7,14),(7,15),(8,14),(8,16),(8,17),(8,18),(9,16),(9,20),(9,21)]:
  grid.append(census(121,C,q,k))
 assert grid[0]['safe']==3251956656
 coords=[[0,4420],[0,-4420],[4420,4420],[4420,-4420],[8840,8840],[8840,-8840],[-2210,-2210],[1326,-4862],[2080,-4940],[2550,-4930],[3315,-7735],[11271,-8177],[12480,-7540],[13175,-7055],[15028,-9724],[17680,-8840],[18980,-8060],[19720,-7480]]
 C=[c for c in carriers_xy(coords) if len(c)>=7];assert len(C)==3 and all(len(c)==8 for c in C)
 row=census(18,C,7,15);b,h=brute(18,C,7,15);ie=exact_ie(18,C,7,15)
 assert row['safe']==b==8 and ie==[row['A1'],row['A2'],row['A3']]==[1440,696,64]
 rational=dict(coords=coords,C=C,census=row,brute=h,ie=ie)
 C=[[] for _ in range(4)];v=0
 for i,j in combinations(range(4),2):C[i].extend([v,v+1]);C[j].extend([v,v+1]);v+=2
 for c in C:c.extend(range(v,v+4));v+=4
 C=[tuple(sorted(c)) for c in C];assert v==28
 ie=exact_ie(v,C,9,24);b,h=brute(v,C,9,24);safe=B(v,24)+sum((-1)**(i+1)*a for i,a in enumerate(ie))
 assert safe==b==51 and ie==[44880,31500,7300,256] and ie[-1]==B(4,3)**4
 abstract=dict(C=C,ie=ie,total=B(v,24),safe=safe,brute=h)
 print(json.dumps(dict(small=small,grid11=grid,integer_witness=rational,abstract_t4=abstract),indent=2))
if __name__=='__main__':main()
