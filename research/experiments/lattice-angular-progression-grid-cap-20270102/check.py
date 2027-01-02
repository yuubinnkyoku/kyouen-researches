"""Enumerate ordered non-unit equal-angle point sequences in a square.
All ratios and successive displacements use integer arithmetic.
"""
from collections import Counter
from itertools import product

def counts(n):
    points = list(product(range(n), repeat=2))
    pointset = set(points)
    displacements = {}
    for x,y in product(range(1-n,n),repeat=2):
        if x or y:
            displacements.setdefault(x*x+y*y,[]).append((x,y))
    ordered = Counter()
    unordered = {4:set(),5:set()}
    for a,b in points:
        for c,d in points:
            x,y=c-a,d-b
            norm=x*x+y*y
            if not norm: continue
            for s,t in displacements[norm]:
                if (s,t) in ((x,y),(-x,-y),(-y,x),(y,-x)): continue
                # ratio (s+it)/(x+iy)
                r,im=s*x+t*y,t*x-s*y
                seq=[(a,b),(c,d)]
                u,v=x,y
                for length in range(3,6):
                    p,q=r*u-im*v,im*u+r*v
                    if p%norm or q%norm: break
                    u,v=p//norm,q//norm
                    e,f=seq[-1]
                    z=e+u,f+v
                    if z not in pointset or z in seq: break
                    seq.append(z)
                    if length>=4:
                        ordered[length]+=1
                        unordered[length].add(tuple(sorted(seq)))
    return tuple((ordered[k],len(unordered[k])) for k in (4,5))

if __name__=='__main__':
    expected={9:((416,208),(0,0)),10:((664,332),(0,0)),
              11:((1040,520),(0,0)),12:((1640,820),(8,4))}
    for n in expected:
        result=counts(n)
        assert result==expected[n],(n,result)
        print(f'n={n}: L4 ordered/sets={result[0]}, L5 ordered/sets={result[1]}')
