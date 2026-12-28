import itertools as it, math, random, json
def det(q):
    (x0,y0),*rest=q
    (a,b,c),(d,e,f),(g,h,i)=[(x-x0,y-y0,x*x+y*y-x0*x0-y0*y0) for x,y in rest]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def area(q):
    (x,y),(u,v),(a,b)=q
    return (u-x)*(b-y)-(v-y)*(a-x)
def audit(P):
    E=[q for q in it.combinations(range(7),4) if det([P[i] for i in q])==0]
    assert all(not all(det([P[i] for i in q])==0 for q in it.combinations(r,4)) for r in it.combinations(range(7),5))
    assert len(E)<=6
    return [list(q) for q in E]
def sts():
    vs=set(range(7)); pairs={tuple(x) for x in it.combinations(vs,2)}
    allT=list(it.combinations(vs,3))
    pp={t:set(it.combinations(t,2)) for t in allT}
    def rec(left,T):
        if not left:
            yield tuple(T);return
        a=min(left)
        for t in allT:
            if a in pp[t] and pp[t]<=left:
                yield from rec(left-pp[t],T+[t])
    s=list(rec(pairs,[]))
    assert len(s)==30
    checks=0
    for T in s:
        E=[vs-set(t) for t in T]
        assert len({tuple(sorted(q)) for e in E for q in it.combinations(e,3)})==28
        assert not any(set(t)<=e for t in T for e in E)
        checks+=1
    return checks
def main():
    P=[(5*x//(3-z),5*y//(3-z)) for x,y,z in it.product((-1,1),(-2,2),(-2,2)) if (x,y,z)!=(1,2,2)]
    E=audit(P);assert len(E)==6
    # Center outside every generalized circle of three board points
    for t in range(71):
        C=(t,21)
        if all(det(list(q)+[C])!=0 for q in it.combinations(P,3)):break
    else:raise AssertionError
    V=[(x-C[0],y-C[1]) for x,y in P]
    ds=[x*x+y*y for x,y in V];L=math.lcm(*ds)
    I=[(L//d*x,L//d*y) for (x,y),d in zip(V,ds)]
    EI=audit(I)
    assert E==EI and all(area(q)!=0 for q in it.combinations(I,3))
    rng=random.Random(20261229);count=0;hist={}
    for _ in range(250):
        R=rng.sample(list(it.product(range(-5,6),repeat=2)),7)
        if any(all(det(q)==0 for q in it.combinations(r,4)) for r in it.combinations(R,5)):continue
        e=audit(R);count+=1;hist[len(e)]=hist.get(len(e),0)+1
    print(json.dumps(dict(status='PASS',witness=P,witness_edges=E,center=C,integer_inverted=I,true_circle_edges=EI,all_triples_noncollinear=True,labelled_STS=sts(),random_accepted=count,random_histogram=hist),indent=2))
if __name__=='__main__':main()
