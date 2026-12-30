"""Polynomial (unexpanded) blocker-component certificate generator and independent checker.
All vertices individually playable, normal play. Input: n and minimal forbidden masks.
Outputs an XOR combination of locally verifiable identities, not a game tree.
"""
from itertools import combinations
def bits(a):
 while a:
  v=a&-a; yield v; a^=v
def label(i):return ('lin',i)
ONE=('one',)
def toggle(s,x):
 if x in s:s.remove(x)
 else:s.add(x)
def canon(a):
 if len(a)==1:
  b=a[0];return label(b) if b.bit_count()==1 else ('mon',b)
 return ('or',tuple(sorted(a)))
def grouping(A,E):
 # Connected components of jointly possible blocker events.
 A=set(A);G=[]
 while A:
  todo=[min(A)];A.remove(todo[0]);i=0
  while i<len(todo) and A:
   v=todo[i];i+=1
   new=[u for u in A if not any(f&(v|u)==f for f in E)]
   todo.extend(new);A.difference_update(new)
  G.append(tuple(sorted(todo)))
 return tuple(sorted(G))
def make(n,E):
 V=list(bits((1<<n)-1));inc={v:tuple(e for e in E if e&v) for v in V};P={e for e in E if e.bit_count()==2}
 def allrows():
  for v in V:
   if not inc[v]:yield ('isolated',v)
  for e in E:
   if all(all(f&b for f in inc[a]) or all(f&a for f in inc[b]) for a,b in combinations(bits(e),2)):
    yield ('edge',e)
  seen={}
  for v in V:
   A=tuple(sorted(e^v for e in inc[v]))
   if A in seen:yield ('twin',v,seen[A])
   else:seen[A]=v
   if all(a.bit_count()==1 for a in A) and all((a|b) in P for a,b in combinations(A,2)):yield ('simp',v)
  for v in V:yield ('split',v,grouping((e^v for e in inc[v]),E))
 # Generation and checker share the notation but not their proof of the local predicates.
 rows=[];B={};cols={ONE:1,**{label(v):v<<1 for v in V}};full=(1<<n)-1
 def col(x):
  if x not in cols:cols[x]=1<<len(cols)
  return cols[x]
 def reduce(a,s):
  while a and a.bit_length() in B:
   z,r=B[a.bit_length()];a^=z;s^=r
  return a,s
 for R in allrows():
  typ,*args=R;v=args[0];s=1<<len(rows);rows.append(R)
  if typ=='isolated':a=(v<<1)^1
  elif typ=='edge':a=(v<<1)^((v.bit_count()-1)&1)
  elif typ=='twin':a=(v|args[1])<<1
  elif typ=='simp':a=1^(v<<1)
  else:
   a=1^(v<<1)
   for A in args[1]:a^=col(canon(A))
  if typ=='simp':
   for e in inc[v]:a^=(e^v)<<1
  a,s=reduce(a,s)
  if a:B[a.bit_length()]=a,s
 for z in [0,*V]:
  a,s=reduce((full^z)<<1,0)
  if a in (0,1):return dict(z=z,b=a,rows=[rows[j.bit_length()-1] for j in bits(s)])
 return None

def check(n,E,cert):
 # Recheck evidence directly. A split need not list *connected* components;
 # an exhaustive partition with cross-part incompatibility is sufficient.
 full=(1<<n)-1;V=list(bits(full));E=set(E)
 if not all(isinstance(e,int) and e>0 and not(e&~full) and e.bit_count()>=2 for e in E):raise ValueError('invalid edges')
 z,b=cert['z'],cert['b']
 if z not in [0,*V] or b not in [0,1]:raise ValueError('invalid target')
 def require(p):
  if not p:raise ValueError('bad certificate')
 agg=set()
 for R in cert['rows']:
  typ,*args=R;v=args[0];I=sorted(e^v for e in E if e&v)
  if typ=='edge':
   require(v in E)
   for t,u in combinations(bits(v),2):
    require(not any((e&t) and not(e&u) for e in E) or not any((e&u) and not(e&t) for e in E))
   rr=[label(u) for u in bits(v)]+([ONE] if (v.bit_count()-1)%2 else [])
  else:
   require(v in V)
   if typ=='isolated':require(not I);rr=[label(v),ONE]
   elif typ=='twin':
    u=args[1];require(u in V and u!=v and I==sorted(e^u for e in E if e&u));rr=[label(v),label(u)]
   elif typ=='simp':
    require(all(u in V for u in I) and all((a|d) in E for a,d in combinations(I,2)));rr=[ONE,label(v)]+[label(u) for u in I]
   elif typ=='split':
    G=args[1];require(all(A for A in G) and sorted(u for A in G for u in A)==I)
    for A,D in combinations(G,2):
     for a in A:
      for d in D:require(any((a|d)&e==e for e in E))
    rr=[ONE,label(v)]+[canon(A) for A in G]
   else:raise ValueError('unknown identity')
  for term in rr:toggle(agg,term)
 target=set(label(v) for v in bits(full^z))
 if b:target.add(ONE)
 require(agg==target)
 return bool(b) if not z else (not b or any(e&z and e.bit_count()==2 for e in E))
if __name__=='__main__':
 import sys,json
 d=json.load(sys.stdin);c=make(d['n'],d['edges'])
 print(json.dumps({'certificate':c,'win':None if c is None else check(d['n'],d['edges'],c)}))
