from itertools import combinations
from time import perf_counter_ns
from statistics import median
import json,sys
def bits(m):
    while m:a=m&-m;yield a;m^=a
def prep(n,es):
    size=1<<n;ALL=(1<<size)-1;one=[]
    for i in range(n):
        stride=1<<i;p=((1<<stride)-1)<<stride;span=2*stride
        while span<size:p|=p<<span;span*=2
        one.append(p)
    bad=0
    for e in es:
        m=ALL
        for v in bits(e):m&=one[v.bit_length()-1]
        bad|=m
    return ALL&~bad,[ALL^m for m in one]
rows=[]
for n in (16,18,20,22):
 for dense_forbidden in (False,True):
    es=tuple((1<<u)|(1<<v) for u,v in combinations(range(n),2)) if dense_forbidden else ()
    prep_times=[];solve_times=[]
    for rep in range(3):
        t=perf_counter_ns();A,z=prep(n,es);prep_times.append((perf_counter_ns()-t)/1e6);t=perf_counter_ns()
        def pred(x):
            ans=0
            for i,m in enumerate(z):ans|=(x>>(1<<i))&m
            return ans
        P=N=0;r=0
        while A&~(P|N):
            N=A&pred(P);P=A&~pred(A&~N);r+=1;assert not P&N
        solve_times.append((perf_counter_ns()-t)/1e6)
        if dense_forbidden:
            assert N==1 and P==sum(1<<(1<<i) for i in range(n)) and r==2
        else:
            assert P.bit_count()==N.bit_count()==1<<(n-1)
            assert bool(P&1)==(n%2==0)
            assert all(bool(N>>(1<<i)&1)==(n%2==0) for i in range(n))
    rows.append(dict(n=n,family='complete_pair_forbidden' if dense_forbidden else 'free_cube',safe=A.bit_count(),rounds=r,bitmap_bytes=(1<<n)//8,
        coordinate_python_bytes=sum(sys.getsizeof(x) for x in z),prep_ms_median=round(median(prep_times),3),solve_ms_median=round(median(solve_times),3)))
print(json.dumps(rows,indent=2))
