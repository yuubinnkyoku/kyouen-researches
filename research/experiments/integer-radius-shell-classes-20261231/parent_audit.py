"""Cross-check the independent divisor enumerator with integer-residue classes."""
from pathlib import Path
import sys, importlib.util, random, math, json
from fractions import Fraction
from check import residue

def other():
    path=Path(__file__).resolve().parents[1]/'fixed-radius-divisor-census-20261231'/'divisor_census.py'
    spec=importlib.util.spec_from_file_location('divisor',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def main():
    mod=other(); r=random.Random(20261231)
    count=points=0
    radii=sorted(set(r.randrange(251,10001) for _ in range(300))|{5**7, 2*5**7, 1105, 36517})
    for N in radii:
        A=residue(N);A={c:sorted(P) for c,P in A.items() if len(P)>=3}
        B=mod.classes(N)
        assert A==B,(N,A,B)
        for c,P in B.items():
            q=math.lcm(*(x.denominator for x in c))
            assert 4*q**6<=27*N*N
            assert all((Fraction(x)-c[0])**2+(Fraction(y)-c[1])**2==N for x,y in P)
        count+=len(A);points+=sum(map(len,A.values()))
    print(json.dumps(dict(radii=len(radii),classes=count,points=points)))
if __name__=='__main__':main()
