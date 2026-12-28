from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
import json


def det(a):
    if not a:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in a[1:]])
               for i,x in enumerate(a[0]))


def invert(p):
    x,y=p
    x,y=F(x)-1,F(y)-1
    v=x*x+y*y
    return x/v,y/v


def board(a,b,c):
    points=[(x,0) for x in a]+[(0,y) for y in b]
    if c==2:points=[invert(p) for p in points+[(0,0)]]+[(F(0),F(0))]
    elif c==1:points+=[(0,0)]
    assert len(set(points))==len(points)
    return points


def edges(a,b,c):
    points=board(a,b,c); n=len(points); m=len(a)
    out=[]
    for q in combinations(range(n),4):
        real=det([[x*x+y*y,x,y,1] for x,y in (points[i] for i in q)])==0
        ca=sum(i<m for i in q);cb=sum(m<=i<m+len(b) for i in q);ct=4-ca-cb
        expected=(ca+ct==4 or cb+ct==4 or
                  ca==cb==2 and a[q[0]]*a[q[1]]==b[q[2]-m]*b[q[3]-m])
        assert real==expected
        if real:out.append(sum(1<<i for i in q))
    return out


@lru_cache(None)
def reduced(a,b,t,c):
    r=3-t
    children=set()
    if a<r:children.add(reduced(a+1,b,t,c))
    if b<r:children.add(reduced(a,b+1,t,c))
    if t<c and a<r and b<r:children.add(reduced(a,b,t+1,c))
    g=0
    while g in children:g+=1
    return g


def full(a,b,c):
    n=len(a)+len(b)+c
    ed=edges(a,b,c)
    inc=[[] for _ in range(n)]
    for mask in ed:
        for i in range(n):
            if mask>>i&1:inc[i].append(mask^(1<<i))
    ac=(1<<len(a))-1;bc=((1<<len(b))-1)<<len(a)
    tc=((1<<c)-1)<<(len(a)+len(b))
    @lru_cache(None)
    def g(s):
        children={g(s|1<<i) for i in range(n) if not s>>i&1 and not any(s&e==e for e in inc[i])}
        x=0
        while x in children:x+=1
        assert x==reduced((s&ac).bit_count(),(s&bc).bit_count(),(s&tc).bit_count(),c)
        return x
    root=g(0)
    return dict(c=c,n=n,edges=len(ed),root_g=root,safe=g.cache_info().currsize)


def witness(t,c):
    if t==0:
        # To avoid 1/2, choose on axes A=(1,2), B=(6,10,14):
        a=[1,2,60,84,140,30,42,70];b=[6,10,14,16,18,20,22,24];sa=[0,1];sb=[0,1,2]
    elif t==1:
        a=[1,15];b=[3,5,7];sa=[0];sb=[0,1]
    else:
        a=[];b=[3];sa=[];sb=[0]
    e=edges(a,b,c);n=len(a)+len(b)+c
    s=sum(1<<i for i in sa)+sum(1<<(len(a)+i) for i in sb)+sum(1<<(len(a)+len(b)+i) for i in range(t))
    assert all(s&f!=f for f in e)
    assert all(s>>i&1 or any((s|1<<i)&f==f for f in e) for i in range(n))
    rr=reduced(len(sa),len(sb),t,c)
    assert rr==1
    return dict(t=t,c=c,a=a,b=b,occupied_a=sa,occupied_b=sb,terminal=True,reduced_g=rr)

if __name__=='__main__':
    # integer axes, positive and signed directions, then inversion control
    cases=[full(list(range(1,10)),list(range(1,10)),c) for c in range(3)]
    cases+=[full([-4,-3,-2,-1,1,2,3,4,5],[-5,-4,-3,-2,-1,1,2,3,4],c) for c in (1,2)]
    wit=[witness(t,c) for c in (0,1,2) for t in range(c+1)]
    tables={c:{t:[[reduced(a,b,t,c) for b in range(4-t)] for a in range(4-t)] for t in range(c+1)} for c in range(3)}
    print(json.dumps(dict(cases=cases,witnesses=wit,tables=tables),indent=2))
