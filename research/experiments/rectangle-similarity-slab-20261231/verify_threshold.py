from count import *
from itertools import product
from math import isqrt
import json

def exhaustive(P,k):
    # Cramer's rule: two independent differences e,f, |w_y e_x+w_x e_y|, |w_y f_x+w_x f_y|<=k.
    Q=primitive(P);E=[sub(p,Q[0]) for p in Q[1:]]
    for e,f in combinations(E,2):
        if (det:=abs(cross(e,f))):break
    ra=k*(abs(e[0])+abs(f[0]))//det;rb=k*(abs(e[1])+abs(f[1]))//det
    m=0
    for a,b in product(range(-ra,ra+1),range(-rb,rb+1)):
        ys=[a*y+b*x for x,y in Q]
        if max(ys)-min(ys)<=k:
            xs=[a*x-b*y for x,y in Q];m=max(m,max(xs)-min(xs))
    return m

def main():
    fixtures={'square':[(0,0),(1,0),(1,1),(0,1)],'rectangle':[(0,0),(2,0),(2,1),(0,1)],'chiral_cyclic':[(1,2),(2,1),(-2,1),(-1,-2)],'thin_triangle':[(0,0),(9,1),(-1,0)],'oblique_quad':[(0,0),(5,2),(-2,7),(-3,4)],'trapezoid':[(0,0),(3,0),(2,1),(1,1)]}
    out={}
    for name,P in fixtures.items():
        f=get_fan(P);M=menu(f);h,L,R=periodic_onset(M)
        for k in range(19):assert turnon(M,k)==exhaustive(P,k),(name,k)
        for k in [h,h+1,h+2,10**50,10**50+19]+list(range(h,h+min(1000,2*L))):
            assert turnon(M,k+L)==turnon(M,k)+R*L
        for H in range(1,13):
            t=turnon(M,H-1)
            assert count(f,t+2,H)-2*count(f,t+1,H)+count(f,t,H)==0
            if t>1:assert count(f,t+1,H)-2*count(f,t,H)+count(f,t-1,H)>0
        out[name]=dict(unimodular_cones=len(list(unimod_fan(f))),reduced_menu=len(M),ratio=str(R),threshold_bound=h,period_bound=L,thresholds=[turnon(M,k) for k in range(19)],huge_k=str(10**50+19),huge_max=str(turnon(M,10**50+19)),pair_count_tests=12)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
