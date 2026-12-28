from itertools import combinations, permutations
from math import lcm
import json
def det(rows):
    k=len(rows)
    s=0
    for p in permutations(range(k)):
        m=(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))
        for i in range(k): m*=rows[i][p[i]]
        s+=m
    return s
def circ(points):
    return det([[1,x,y,x*x+y*y] for x,y in points])==0
def lin(points):
    return all(det([[1,x,y] for x,y in q])==0 for q in combinations(points,3))
def main():
    totals=dict(boards=0,original_triples=0,original_quads=0,image_quads=0,forbidden=0)
    examples=[]
    for T in [range(-n,n+1) for n in range(1,8)]+[[-12,-8,-4,0,1,5,7],[-8,-5,-2,1,3,4,9]]:
      T=list(T)
      for a in [-5,0,3]:
       for M in [2,3,7]:
        Q=[(t,M*(t**3+a*t*t)) for t in T]
        n=max(1,max(map(abs,T)))
        c=1+M*n*n*(2*n+abs(a))
        V=[(x,y-c) for x,y in Q]
        d=[x*x+y*y for x,y in V]
        L=lcm(*d)
        P=[(L//h*x,L//h*y) for (x,y),h in zip(V,d)]+[(0,0)]
        o=len(T)
        assert len(set(P))==len(P)
        for ids in combinations(range(o),3):
            assert lin([Q[i] for i in ids])==(sum(T[i] for i in ids)==-a)
            totals['original_triples']+=1
        for ids in combinations(range(o),4):
            assert not circ([Q[i] for i in ids])
            totals['original_quads']+=1
        count=0
        for ids in combinations(range(o+1),4):
            q=[P[i] for i in ids]
            expected=o in ids and sum(T[i] for i in ids if i!=o)==-a
            assert circ(q)==expected
            assert not lin(q)
            totals['image_quads']+=1
            count+=expected
        totals['forbidden']+=count
        totals['boards']+=1
        examples.append(dict(T=T,a=a,M=M,forbidden=count,coordinate_bits=max(max(abs(x).bit_length(),abs(y).bit_length()) for x,y in P)))
    print(json.dumps(dict(status='PASS',totals=totals,boards=examples),indent=2))
if __name__=='__main__': main()
