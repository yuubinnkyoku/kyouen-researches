import itertools as it, math, random, json
def det4(q):
    (x0,y0), *rest=q
    (a,b,c),(d,e,f),(g,h,i)=[(x-x0,y-y0,x*x+y*y-x0*x0-y0*y0) for x,y in rest]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def expected(q):
    xs={x for x,y in q}; ys={y for x,y in q}
    return len(xs)==1 or len(ys)==1 or len(xs)==len(ys)==2
def scan(xs,ys):
    count=0; forbidden=0
    for q in it.combinations(it.product(xs,ys),4):
        pred=expected(q)
        if (det4(q)==0)!=pred:
            return None
        forbidden+=pred; count+=1
    return count,forbidden
def main():
    rng=random.Random(20261229)
    boards=[]
    for m,n in [(1,6),(2,2),(2,6),(3,3),(3,4),(4,4),(4,5),(5,5),(5,6),(7,7),(7,8)]:
        D=4*math.comb(m*n,4)+math.comb(m,2)+math.comb(n,2)
        for attempt in range(1,101):
            xs=sorted(rng.sample(range(D+1),m));ys=sorted(rng.sample(range(D+1),n))
            result=scan(xs,ys)
            if result is not None: break
        else: raise AssertionError('no sample')
        count,forbidden=result
        assert forbidden==m*math.comb(n,4)+n*math.comb(m,4)+math.comb(m,2)*math.comb(n,2)
        boards.append(dict(m=m,n=n,D=D,xs=xs,ys=ys,attempt=attempt,quadruples=count,forbidden=forbidden))
    constructions=[]
    for k in range(7,101):
        edges={(i,(i+d)%k) for i in range(k) for d in (0,1,3)}
        neighbors=[{j for i2,j in edges if i2==i} for i in range(k)]
        assert len(edges)==3*k
        assert all(len(s)==3 for s in neighbors)
        assert all(sum(j in s for s in neighbors)==3 for j in range(k))
        assert all(len(a&b)<=1 for a,b in it.combinations(neighbors,2))
        constructions.append(dict(k=k,edges=len(edges),pair_checks=math.comb(k,2)))
    print(json.dumps(dict(status='PASS',boards=boards,constructions=constructions,totals=dict(boards=len(boards),quadruples=sum(b['quadruples'] for b in boards),forbidden=sum(b['forbidden'] for b in boards),constructions=len(constructions),pair_checks=sum(b['pair_checks'] for b in constructions))),indent=2))
if __name__=='__main__': main()
