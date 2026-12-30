"""Parent checks rational shell theorem via exact circumcentres from independently enumerated triples."""
from itertools import combinations,product
from fractions import Fraction as F
from collections import defaultdict
import importlib.util
from math import gcd,lcm
import json,sys
from pathlib import Path
def module(path,name):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main(path):
    R=module(path,'rational')
    trip=defaultdict(set); ntrip=0
    for W,H in [(5,5),(6,4),(4,6),(6,6)]:
        for a,b,c in combinations(product(range(W),range(H)),3):
            x,y=b[0]-a[0],b[1]-a[1];u,v=c[0]-a[0],c[1]-a[1]
            D=x*v-y*u
            if not D:continue
            X=F((x*x+y*y)*v-(u*u+v*v)*y,2*D)+a[0]
            Y=F(x*(u*u+v*v)-u*(x*x+y*y),2*D)+a[1]
            T=(X-a[0])**2+(Y-a[1])**2
            assert all((p[0]-X)**2+(p[1]-Y)**2==T for p in [a,b,c])
            if T.denominator==1:continue
            q=lcm(X.denominator,Y.denominator);A=T.numerator;B=T.denominator
            k=2 if ((B&-B).bit_length()-1)%2 else 1
            assert q*q%B==0
            assert q*q<=(2 if q%2 else 4*k)*A
            assert 4*q**6<=27*(gcd(2,q)*k*A)**2
            i,j=int(X//1),int(Y//1);C=(X-i,Y-j)
            trip[(T,C)].update([(p[0]-i,p[1]-j) for p in [a,b,c]])
            ntrip+=1
    # Complete circles in a moderate-numerator fixture slice. Verify all seen points.
    tests={T for T,C in trip if T.numerator<=600 and T.denominator<=60}
    ntested=pts=0
    for T in sorted(tests):
        centers=R.shellcent(T.numerator,T.denominator)
        for (r,C),P in trip.items():
            if r!=T:continue
            assert P<=centers[C]
            ntested+=1;pts+=len(P)
    print(json.dumps(dict(rational_triples=ntrip,distinct_radius_center_pairs=len(trip),tested_radii=len(tests),compared_classes=ntested,compared_point_incidences=pts),indent=2))
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'verify.py')
