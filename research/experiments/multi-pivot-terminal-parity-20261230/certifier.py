"""Multi-pivot certificates for finite, reduced, normal-play forbidden clutters."""
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'terminal-parity-local-affine-components-20261230'))
from certificate import grouping, canon, bits, label, ONE
from verify import minimal

def validate(n,E):
    E=tuple(E)
    if not isinstance(n,int) or n<0:raise ValueError('invalid size')
    full=(1<<n)-1
    if any(not isinstance(e,int) or e<=0 or e&~full or e.bit_count()<2 for e in E):raise ValueError('not reduced')
    if set(minimal(E))!=set(E) or len(E)!=len(set(E)):raise ValueError('not a minimal clutter')
    return E

def make(n,E,mode='direct',max_clique=4):
    """Return selected identities and pivot terms, or None (unknown)."""
    E=validate(n,E); full=(1<<n)-1; V=list(bits(full))
    inc={v:tuple(e for e in E if e&v) for v in V}
    P={e for e in E if e.bit_count()==2}
    adj={v:sum(w for w in V if v|w in P) for v in V}
    cols={ONE:1,**{label(v):v<<1 for v in V}}
    B={};rows=[]
    def col(c):
        if c not in cols:cols[c]=1<<len(cols)
        return cols[c]
    def reduce(a,s=0):
        while a and a.bit_length() in B:
            z,r=B[a.bit_length()];a^=z;s^=r
        return a,s
    def add(r,a):
        s=1<<len(rows);rows.append(r);a,s=reduce(a,s)
        if a:B[a.bit_length()]=(a,s)
    for v in V:
        if not inc[v]:add(('isolated',v),(v<<1)^1)
    for e in E:
        if all(all(f&b for f in inc[a]) or all(f&a for f in inc[b]) for a,b in combinations(bits(e),2)):
            add(('edge',e),(e<<1)^((e.bit_count()-1)&1))
    seen={}
    for v in V:
        A=tuple(sorted(e^v for e in inc[v]))
        if A in seen:add(('twin',v,seen[A]),(v|seen[A])<<1)
        else:seen[A]=v
        if all(a.bit_count()==1 for a in A) and all(a|b in P for a,b in combinations(A,2)):
            add(('simp',v),1^((v|sum(A))<<1))
        G=grouping(A,E);a=1^(v<<1)
        for g in G:a^=col(canon(g))
        add(('split',v,G),a)
    def test(Z,target,form):
        a,s=reduce((full<<1)^target)
        if a<=1:return {'z':Z,'b':a,'form':form,'rows':[rows[i.bit_length()-1] for i in bits(s)]}
    for z in [0,*V]:
        ans=test(z,z<<1,'clique')
        if ans is not None:return ans
    if mode=='single':return None
    def cliques(k,remaining,Z=0):
        if not k:yield Z;return
        while remaining.bit_count()>=k:
            v=remaining&-remaining;remaining^=v
            yield from cliques(k-1,remaining&adj[v],Z|v)
    for k in range(2,min(n,max_clique)+1):
        for Z in cliques(k,full):
            ans=test(Z,Z<<1,'clique')
            if ans is not None:return ans
    if mode=='clique':return None
    # Existing shared OR variable of singleton blocker events is exactly hit(Z),
    # even when the support is not a forbidden-pair clique.
    for k,x in list(cols.items()):
        if k[0]=='or' and all(v.bit_count()==1 for v in k[1]):
            Z=sum(k[1]);ans=test(Z,x,'direct')
            if ans is not None:return ans
    return None

def check(n,E,cert):
    """Independently verify each terminal identity, sum, target OR semantics, P/N."""
    E=validate(n,E);full=(1<<n)-1;V=set(bits(full));E=set(E)
    def require(p):
        if not p:raise ValueError('bad certificate')
    Z,b,form=cert['z'],cert['b'],cert['form']
    require(isinstance(Z,int) and Z>=0 and not Z&~full and b in (0,1))
    P={e for e in E if e.bit_count()==2}
    if form=='clique':
        require(all(a|d in P for a,d in combinations(bits(Z),2)))
        target={('lin',v) for v in bits(full^Z)}
    elif form=='direct':
        require(Z.bit_count()>=2)
        target={('lin',v) for v in V}|{('or',tuple(bits(Z)))}
    else:raise ValueError('bad form')
    if b:target.add(ONE)
    def toggle(s,x):
        if x in s:s.remove(x)
        else:s.add(x)
    total=set()
    for R in cert['rows']:
        typ,*args=R;v=args[0]
        if typ=='edge':
            require(v in E)
            for t,u in combinations(bits(v),2):
                require(not any(e&t and not e&u for e in E) or not any(e&u and not e&t for e in E))
            rr=[('lin',u) for u in bits(v)]+([ONE] if (v.bit_count()-1)%2 else [])
        else:
            require(v in V);I=sorted(e^v for e in E if e&v)
            if typ=='isolated':require(not I);rr=[('lin',v),ONE]
            elif typ=='twin':
                u=args[1];require(u in V and u!=v and I==sorted(e^u for e in E if e&u));rr=[('lin',v),('lin',u)]
            elif typ=='simp':
                require(all(u in V for u in I) and all(a|d in P for a,d in combinations(I,2)))
                rr=[ONE,('lin',v)]+[('lin',u) for u in I]
            elif typ=='split':
                G=args[1];require(all(A for A in G) and sorted(u for A in G for u in A)==I)
                for A,D in combinations(G,2):
                    for a in A:
                        for d in D:require(any((a|d)&e==e for e in E))
                rr=[ONE,('lin',v)]
                for A in G:
                    A=tuple(sorted(A))
                    if len(A)==1:rr.append(('lin',A[0]) if A[0].bit_count()==1 else ('mon',A[0]))
                    else:rr.append(('or',A))
            else:raise ValueError('bad identity')
        for x in rr:toggle(total,x)
    require(total==target)
    if not Z:return bool(b)
    if not b:return True
    return any(all(v|z in P for z in bits(Z)) for v in bits(full^Z))
