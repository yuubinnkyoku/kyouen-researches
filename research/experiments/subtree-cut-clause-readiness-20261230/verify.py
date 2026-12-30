"""Independent raw-mask mex vs the certified subtree / boundary-clauses DP. stdlib."""
import argparse, hashlib, json, random
from functools import lru_cache
from itertools import combinations
from collections import Counter
from pathlib import Path

def bits(m):
    while m:
        z=m&-m; yield z; m^=z
def mex(s):
    k=0
    while k in s:k+=1
    return k
def xor(xs):
    k=0
    for x in xs:k^=x
    return k
def comps(m,adj):
    r=[]
    while m:
        q=m&-m; f=q
        while f:
            z=f&-f; f^=z
            u=adj[z.bit_length()-1]&m&~q; q|=u; f|=u
        r.append(q); m^=q
    return r
def mkadj(n,es):
    a=[0]*n
    for i,j in es:a[i]|=1<<j;a[j]|=1<<i
    return a
def pairs(fs):
    return [(1<<i)|(1<<j) for i,j in combinations(range(len(fs)),2) if fs[i]&fs[j]]
def raw(n,es):
    A=(1<<n)-1; inc=[[e for e in es if e>>i&1] for i in range(n)]
    @lru_cache(None)
    def solve(s):
        return mex({solve(s|v) for v in bits(A^s) if not any(e&(s|v)==e for e in inc[v.bit_length()-1])})
    return solve

def model(n,es):  # maximal pair cliques, maximum-weight spanning tree, check RIP explicitly.
    a=mkadj(n,[tuple(v.bit_length()-1 for v in bits(e)) for e in es if e.bit_count()==2])
    cl=[]
    def bk(r,p,x):
        if not(p|x):cl.append(r);return
        h=max(bits(p|x),key=lambda u:(a[u.bit_length()-1]&p).bit_count()); todo=p&~a[h.bit_length()-1]
        for u in bits(todo):
            nb=a[u.bit_length()-1];bk(r|u,p&nb,x&nb);p^=u;x|=u
    bk(0,(1<<n)-1,0); cl.sort()
    selected={0}; tree=[]
    while len(selected)<len(cl):
        w,i,j=min((-(cl[i]&cl[j]).bit_count(),i,j) for i in selected for j in range(len(cl)) if j not in selected)
        selected.add(j);tree.append((i,j))
    a=mkadj(len(cl),tree); fs=[sum(1<<j for j,c in enumerate(cl) if c>>i&1) for i in range(n)]
    if not all(len(comps(f,a))==1 for f in fs): return None
    assert sorted(pairs(fs))==sorted(e for e in es if e.bit_count()==2)
    return a,fs
class DP:
    def __init__(self,a,fs,hi):
        self.a,self.fs,self.hi=a,fs,hi;self.host=(1<<len(a))-1;self.width=0;self.seen={};self.regions=set();self.visits=0
        assert all(f and len(comps(f,a))==1 for f in fs)
        assert all(not(fs[u.bit_length()-1]&fs[v.bit_length()-1]) for e in hi for u,v in combinations(bits(e),2))
        self.cutok=True
        for i,f in enumerate(fs):
            rr=comps(self.host^f,a); x=1<<i
            touch=sum(1<<j for j,g in enumerate(fs) if f&g)
            for e in hi:
                if e&touch&~x:continue
                if sum(any(fs[v.bit_length()-1]&r for v in bits(e&~x)) for r in rr)>1:self.cutok=False;break
            if not self.cutok:break
        self.V=lru_cache(None)(lambda R:sum(1<<i for i,f in enumerate(fs) if f&R==f))
        self.cut=lru_cache(None)(lambda R,f:comps(R&~f,a))
        self.G=lru_cache(None)(self._g)
    def _g(self,R,B):
        return mex(set(self.options(R,B)))
    def options(self,R,B):
        A=self.V(R); self.regions.add(R); self.visits+=1
        live=[]; cross=0; allcross=0
        for j,e in enumerate(self.hi):
            if e&A and e&~A:
                cross+=1;allcross|=1<<j
            if e&A and (not(e&~A) or (B>>j&1)):live.append((j,e&A))
        self.width=max(self.width,cross)
        assert B&~allcross==0
        self.seen.setdefault(R,set()).add(B)
        for x in bits(A):
            if any(e==x for _,e in live): continue
            val=[]
            for r in self.cut(R,self.fs[x.bit_length()-1]):
                C=self.V(r)
                if not C:continue
                # Child-ready iff parent's live fragment outside C is empty or {x}.
                b=sum(1<<j for j,e in live if e&C and self.hi[j]&~C and not(e&~(x|C)))
                val.append(self.G(r,b))
            yield xor(val)
    def from_pos(self,S):
        R=self.host
        for x in bits(S):R&=~self.fs[x.bit_length()-1]
        z=0
        for r in comps(R,self.a):
            C=self.V(r)
            if not C:continue
            b=sum(1<<j for j,e in enumerate(self.hi) if e&C and e&~C and not(e&~(C|S)))
            z^=self.G(r,b)
        return z
def audit_one(a,fs,hi,full=True):
    d=DP(a,fs,hi)
    if not d.cutok:return None
    es=pairs(fs)+hi;n=len(fs);g=raw(n,es);root=g(0); rr=g.cache_info().currsize
    # independent oracle checks all safe histories via root recursion, not merely root.
    if full:
        def walk(s,lo):
            nonlocal states
            states+=1
            assert d.from_pos(s)==g(s),(s,fs,hi)
            for j in range(lo,n):
                t=s|(1<<j)
                if not any(t&e==e for e in es):walk(t,j+1)
        states=0;walk(0,0);assert states==rr
    assert d.G(d.host,0)==root
    return dict(sg=root,states=rr,keys=d.G.cache_info().currsize,b=d.width,h=len(a),l=sum(v.bit_count()<=1 for v in a),
                ambiguous=sum(len(bs)>1 for bs in d.seen.values()))
def family(t):
    # Three arms of t sites. One hub move meets all three distinguished singletons.
    a=mkadj(1+3*t,[(0 if j==0 else i*t+j,i*t+j+1) for i in range(3) for j in range(t)])
    f=[1<<(i*t+1) for i in range(3)]
    fs=f+[1|sum(f)]+[3<<(i*t+j+1) for i in range(3) for j in range(t-1)]
    return a,fs,[7]
@lru_cache(None)
def path_sg(n):
    return mex({path_sg(max(0,j-1))^path_sg(max(0,n-j-2)) for j in range(n)})
@lru_cache(None)
def yp(arms,q,hub):
    # Each arm is its still core-attached prefix of a node-Kayles path.
    opts=set()
    if hub:opts.add(xor(path_sg(max(0,m-2)) for m in arms))
    for i,m in enumerate(arms):
        for j in range(m):
            if j==0 and q==2:continue
            child=list(arms);child[i]=max(0,j-1)
            opts.add(path_sg(max(0,m-j-2))^yp(tuple(sorted(child)),q+(j==0),hub and j>=2))
    return mex(opts)
def indep(n):
    x,y=1,2
    for _ in range(n):x,y=y,x+y
    return x
def regress():
    # Dropping the member-cut gate / dropping outside-move cut gate is not sound.
    for n,e,x,actual,split in [(3,7,2,1,0),(4,13,2,0,1)]:
        a=mkadj(n,[(j,j+1) for j in range(n-1)]);fs=[1<<j for j in range(n)]
        d=DP(a,fs,[e]); assert not d.cutok and raw(n,[e])(x)==actual and d.from_pos(x)==split
    # Same component after a or its distinct unmarked duplicate; SG differs.
    a=mkadj(4,[(0,i) for i in (1,2,3)]);fs=[2,4,8,2];d=DP(a,fs,[7])
    assert d.cutok and d.from_pos(1)==1 and d.from_pos(8)==0 and d.G.cache_info().currsize
    return 'all three ablations rejected by independent raw mex' if raw(4,[7,9])(1)==1 and raw(4,[7,9])(8)==0 else None
def parse(p):
    text=p.read_bytes();lines=text.decode().splitlines();rr=[]
    for line in lines[1:]:
        suite,n,m,*es=map(int,line.split());assert len(es)==m;rr.append((suite,n,es))
    assert len(rr)==int(lines[0]);return hashlib.sha256(text).hexdigest(),rr
def residual(n,es,S):
    vals=[v for v in bits(((1<<n)-1)&~S) if not any((S|v)&e==e for e in es)]
    V=sum(vals)
    cs={sum(1<<j for j,v in enumerate(vals) if e&v) for e in es if not(e&~(S|V))}
    return len(vals),sorted(e for e in cs if all(c==e or c&e!=c for c in cs))
def frozen(path):
    sha,data=parse(path);rows=[];mixed_children=[];counts=Counter()
    for i,(suite,n,es) in enumerate(data):
        for S in [0]+[1<<i for i in range(n)]:
            m,ee=residual(n,es,S);ty='root' if not S else 'child';hi=[e for e in ee if e.bit_count()>2]; mix='higher' if hi else 'paironly'
            counts[ty+'/'+mix+'/total']+=1;mo=model(m,ee)
            if mo is None:continue
            counts[ty+'/'+mix+'/chordal']+=1
            r=audit_one(*mo,hi)
            if r:
                counts[ty+'/'+mix+'/certified']+=1
                if not S:rows.append([i,suite,m,len(hi),r])
                elif hi:
                    gp=raw(m,[e for e in ee if e.bit_count()==2])
                    gr=raw(m,ee);diff=0
                    def compare(t,j0):
                        nonlocal diff
                        diff+=int(gp(t)!=gr(t))
                        for j in range(j0,m):
                            z=t|(1<<j)
                            if not any(z&e==e for e in ee): compare(z,j+1)
                    compare(0,0)
                    mixed_children.append(dict(case=i,move=S.bit_length()-1,n=m,high_edges=len(hi),paironly_root=gp(0),different_safe_nimbers=diff,result=r))
                counts[ty+'/'+mix+'/raw_safe_states_checked']+=r['states']
    return dict(input_sha256=sha,counts=dict(sorted(counts.items())),roots=rows,mixed_children=mixed_children)
def run(root):
    o={'ablations':regress()};assert o['ablations']
    rng=random.Random(480103);counts=Counter()
    for k in range(320):
        h=rng.randrange(3,11);a=mkadj(h,[(i,rng.randrange(i)) for i in range(1,h)]);n=rng.randrange(4,10)
        fs=[]
        for i in range(n):
            f=1<<rng.randrange(h)
            while rng.randrange(4)==0:
                nb=0
                for x in bits(f):nb|=a[x.bit_length()-1]
                if not nb&~f:break
                f|=rng.choice(list(bits(nb&~f)))
            fs.append(f)
        opts=list(combinations(range(n),3))+list(combinations(range(n),4))
        rng.shuffle(opts);hi=[]
        for inds in opts:
            e=sum(1<<i for i in inds)
            if any(fs[i]&fs[j] for i,j in combinations(inds,2)) or any(c&e in (c,e) for c in hi):continue
            if rng.randrange(3):continue
            hi.append(e)
            if len(hi)==3:break
        r=audit_one(a,fs,hi);cat='higher' if hi else 'paironly'
        counts[cat+'/total']+=1
        if r:counts[cat+'/pass']+=1;counts[cat+'/states']+=r['states']
    # Constructive positive controls: duplicated leaves create live *or* dead
    # external endpoints; several overlapping irredundant triple/quad clauses.
    positive=Counter()
    for _ in range(96):
        k=rng.randint(3,5);a=mkadj(1+2*k,[(0,1+i) for i in range(k)]+[(1+i,1+k+i) for i in range(k)])
        fs=[];sp=[]
        for i in range(k):
            sp.append([])
            for j in range(1+rng.randrange(2)):
                sp[-1].append(len(fs));fs.append(1<<(1+i))
        fs+=[1|sum(1<<(1+i) for i in range(k))]+[(1<<(1+i))|(1<<(1+k+i)) for i in range(k)]
        hi=[]
        for j in range(25):
            e=sum(1<<rng.choice(sp[v]) for v in rng.sample(range(k),rng.randrange(3,min(4,k)+1)))
            if all(e&z not in (e,z) for z in hi):hi.append(e)
            if len(hi)==5:break
        r=audit_one(a,fs,hi);assert r
        positive['models']+=1;positive['safe_states']+=r['states']
        positive['multiple_signature_regions']+=r['ambiguous']
        positive['max_visited_boundary']=max(positive['max_visited_boundary'],r['b'])
    o['constructed_positive']=dict(sorted(positive.items()))
    o['random']=dict(sorted(counts.items()));o['family']=[]
    for t in [2,3,4,5,6,10,20]:
        a,fs,hi=family(t);d=DP(a,fs,hi);assert d.cutok
        v=d.G(d.host,0);r=dict(t=t,n=len(fs),sg=v,keys=d.G.cache_info().currsize,regions=len(d.regions),visited_b=d.width,safe_lower_bound=2**(3*((t-1)//2)))
        r['exact_safe_count']=indep(t)**3; r['independent_sg']=yp((t,t,t),0,True);assert r['independent_sg']==v
        if t<=5:
            r['raw_all']=audit_one(a,fs,hi)['states'];assert r['raw_all']==r['exact_safe_count']
        o['family'].append(r)
    for name,file in [('fixed27','packed-dispatch-20261230/output/cases.txt'),('holdout36','static-order-lazy-mask-20261230/holdout.txt')]:
        o[name]=frozen(root/'research/experiments'/file if root else Path(__file__).with_name(name+'.txt'))
    return o
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repo',type=Path,nargs='?');args=p.parse_args()
    print(json.dumps(run(args.repo),indent=2,sort_keys=True))
