"""Independent certificate checks, a connected separating family, and opt-in local timing."""
import verify as V, certificate as C, itertools as I, random, copy, json,sys,time,statistics
def glued(m,q=4):
 # Two independent guards per tile joined to q disjoint right edges. Complete bipartite glue across consecutive guard pairs.
 n=m*(2+2*q);es=[]
 for i in range(m):
  off=i*(2+2*q);L=[1<<off,1<<(off+1)]
  for j in range(q):
   a=1<<(off+2+2*j);b=a<<1;es.append(a|b);es.extend(u|v for u in L for v in [a,b])
  if i:es.extend(u|(v>>(2+2*q)) for u in L for v in L)
 return n,tuple(sorted(es))
def extra():
 tested=0;proofs=0;rejected=0
 def one(n,es,sg,terms=None):
  nonlocal tested,proofs,rejected
  r=V.recognize(n,es,'comp');c=C.make(n,es)
  assert (r is None)==(c is None);tested+=1
  if c is None:return
  assert c['z']==r[0] and c['b']==r[1] and C.check(n,es,c)==bool(sg)
  if terms is not None:assert all(((t.bit_count()&1)^bool(t&c['z']))==c['b'] for t in terms)
  proofs+=1
  try:C.check(n,es,dict(c,b=1-c['b']))
  except ValueError:rejected+=1
  else:assert False
 rng=random.Random(519)
 for n in range(1,6):
  pairs=[a|b for a,b in I.combinations(V.bits((1<<n)-1),2)]
  for i in range(1<<len(pairs)):
   E=tuple(p for j,p in enumerate(pairs) if i>>j&1);sg,T,_=V.oracle(n,E);one(n,E,sg,T)
 for i in range(500):
  n=5+i%5;E=V.minimal(m for m in range(1,1<<n) if 2<=m.bit_count()<=4 and rng.random()<.03);sg,T,_=V.oracle(n,E);one(n,E,sg,T)
 smallest={}
 for name in ['fixed27','holdout36','fresh36']:
  for j,(n,es) in enumerate(V.read(name)):
   for a in [0,*V.bits((1<<n)-1)]:
    v,f=V.child(n,es,a) if a else (n,es);sg,T,_=V.oracle(v,f);one(v,f,sg,T)
    if not a and V.recognize(v,f,'struct') is None and V.recognize(v,f,'comp') is not None:
     smallest[name]=dict(row=j,n=v,edges=f,certificate=C.make(v,f))
 fam=[]
 for m,q in [(1,2),(2,2),(1,4),(2,4),(8,4),(12,4)]:
  n,e=glued(m,q);assert V.recognize(n,e,'struct') is None
  c=C.make(n,e);assert c and c['z']==0 and c['b']==0 and not C.check(n,e,c)
  d=dict(m=m,q=q,n=n,rows=len(c['rows']))
  if n<=20:
   sg,T,s=V.oracle(n,e);assert sg==0 and all(t.bit_count()%2==0 for t in T);d.update(safe=s,sizes=sorted({t.bit_count() for t in T}))
  fam.append(d)
 return dict(tested=tested,proofs=proofs,perturbed_rejected=rejected,strict_root_witness=smallest,glued_family=fam)
def bench(reps=5):
 methods=['raw','base','struct','comp','comp:8','patch','patchfast'];out={'reps':reps,'seconds':{},'protocol':'CPython perf_counter; each normalized input is a separate root; includes gate setup + raw fallback, no cross-case state. Rotation, no certificate witness serialization or offline audit.'}
 for name in ['fixed27','holdout36','fresh36']:
  roots=list(V.read(name))
  for label,data in [('roots',roots),('children',[V.child(n,es,v) for n,es in roots for v in V.bits((1<<n)-1)])]:
   expected=[V.pn(n,es) for n,es in data];times={m:[] for m in methods}
   def run(mode):
    got=[]
    for n,es in data:
     a=None if mode=='raw' else V.recognize(n,es,mode)
     got.append(V.pn(n,es) if a is None else V.outcome(a,es))
    return got
   for m in methods:assert run(m)==expected
   for rep in range(reps):
    for m in methods[rep%len(methods):]+methods[:rep%len(methods)]:
     t=time.perf_counter();r=run(m);dt=time.perf_counter()-t;assert r==expected;times[m].append(round(dt,6))
   out['seconds'][name+'-'+label]=times
 return out
if __name__=='__main__':print(json.dumps(bench(int(sys.argv[2]) if len(sys.argv)>2 else 5) if sys.argv[1:2]==['bench'] else extra(),indent=2,sort_keys=True))
