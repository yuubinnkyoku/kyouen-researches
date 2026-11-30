import json, itertools, os
def canon(v):
    for a in v:
        a%=3
        if a:
            i=1 if a==1 else 2
            return tuple((x*i)%3 for x in v)
points=sorted({canon(v) for v in itertools.product(range(3),repeat=4) if any(v)})
P={p:i for i,p in enumerate(points)}
def symp(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%3
def span2(u,v): return frozenset(canon(tuple((a*u[k]+b*v[k])%3 for k in range(4))) for a in range(3) for b in range(3) if (a,b)!=(0,0))
sp={}
for i in range(40):
    for j in range(i+1,40):
        s=span2(points[i],points[j]); sp[s]=sp.get(s,0)+1
lines=sorted(tuple(sorted(P[x] for x in s)) for s in sp if symp(*sorted(s)[:2])==0)
A=[[0]*40 for _ in range(40)]
for li,L in enumerate(lines):
    for p in L: A[li][p]=1
d=json.load(open('result.json',encoding='utf-8'))
req=["board","counting_bound","K","count_maximum","linear_algebra_dimension","method","maximum_sets","seconds"]
print("required keys present:",all(k in d for k in req))
print("board verified flag:",d['board']['verified'],"| lines in board:",len(d['board']['lines_as_point_indices']))
print("counting_bound:",d['counting_bound'],"| K:",d['K'],"| dim:",d['linear_algebra_dimension'])
sets=d['maximum_sets']
print("count_maximum:",d['count_maximum'],"| len(maximum_sets):",len(sets),"| distinct:",len({tuple(s) for s in sets}))
ok=all(len(s)==20 and sorted(s)==list(s) and all(0<=i<40 for i in s) for s in sets)
print("all sets size 20, sorted, in range:",ok)
ok2=all(sum(x in set(s) for x in L)==2 for s in sets for L in lines)
print("all sets meet every line exactly twice:",ok2)
ok3=all(sum(A[i][p] for p in s)==2 for s in sets for i in range(40))
print("matrix check A x = 2:",ok3)
S0=[0,1,2,3,5,7,8,9,15,16,17,20,24,26,27,28,33,34,36,39]
print("SUMMARY explicit set is a member:",S0 in sets,"and is maximum:",sum(x in set(S0) for x in lines[0])==2)
print("seconds field:",d['seconds'],"| orbit:",d['symmetry']['num_orbits'],d['symmetry']['orbit_sizes'],"| stabilizer:",d['symmetry']['stabilizer_order'])
print("cross_checks keys:",list(d['cross_checks'].keys()))
print("files:")
for f in sorted(os.listdir('.')): print("  ",f,os.path.getsize(f))
