import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = fix["solution"]
q = fix["q"]
geo = wplane.build(q)
n = geo["n"]
lines = geo["iso_lines"]
# map line index -> set of points
lset = [set(L) for L in lines]
Yset = set(Y)
# intersection graph of Y0 lines: count pairs intersecting
intersections = 0
pairs = 0
deg = {}
for i,a in enumerate(Y):
    for b in Y[i+1:]:
        pairs += 1
        if lset[a] & lset[b]:
            intersections += 1
print("Y size", len(Y))
print("pairs", pairs, "intersecting", intersections, "skew", pairs-intersections)
# degree in intersection graph
for a in Y:
    d = sum(1 for b in Y if b!=a and (lset[a]&lset[b]))
    deg[a]=d
from collections import Counter
print("intersection-degree distribution", Counter(deg.values()))
# point-line incidence within Y: each point should be 2
loads = {}
for p in range(n):
    k = sum(1 for L in geo["lines_through"][p] if L in Yset)
    loads[k]=loads.get(k,0)+1
print("point load in Y", loads)
# free lines count
free = [i for i in range(len(lines)) if i not in Yset]
print("free", len(free))
# how many free lines through each point
floads={}
for p in range(n):
    k = sum(1 for L in geo["lines_through"][p] if L not in Yset)
    floads[k]=floads.get(k,0)+1
print("free point load", floads)
# planes: count free lines per plane
pl = None
from extend_cnf import plane_lines
pl = plane_lines(geo)
plloads={}
for pi in range(n):
    k = sum(1 for L in pl[pi] if L not in Yset)
    plloads[k]=plloads.get(k,0)+1
print("free plane load", plloads)
# intersection of Y lines with a given free line: how many Y lines meet it?
meets = Counter()
for L in free:
    m = sum(1 for YL in Y if lset[L] & lset[YL])
    meets[m]+=1
print("free line meets Y in #points:", dict(meets))
