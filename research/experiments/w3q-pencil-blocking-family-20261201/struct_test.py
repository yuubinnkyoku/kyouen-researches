# Labeling-invariant structural test: is a blocking set W of B(r,T)-form?
# B(r,T) = (r^perp \ (T u {r})) u (T^perp \ {r}), T a projective line of the
# plane r^perp avoiding r (in W(3,q): equivalently T has q+1 points, one on
# each t.i. line through r, pairwise non-collinear).
# Combinatorial characterization used (all from the incidence file):
#   there is a point r NOT in W with
#   (i)  Pi := perp(r); |Pi \ W| = q+2 and r in Pi\W;
#   (ii) T := Pi \ W \ {r}: |T| = q+1, one point on each of the q+1 lines thru r,
#        no two points of T collinear;
#   (iii) M := W \ Pi has size q, and every m in M has perp(m) cap Pi == T
#        (i.e. all q+1 t.i. lines through m meet Pi exactly in T).
import sys
board=sys.argv[1]; q=int(sys.argv[2]); known=sys.argv[3]
toks=open(board).read().split()
NP,NL=int(toks[0]),int(toks[1]); SPL=(len(toks)-2)//NL
assert SPL==q+1
lines=[]; idx=2
for li in range(NL):
    lines.append(frozenset(int(toks[idx+j]) for j in range(SPL))); idx+=SPL
coll=[set() for _ in range(NP)]
for L in lines:
    for p in L: coll[p]|=L-{p}
onlines=[set() for _ in range(NP)]
for p in range(NP):
    for L in lines:
        if p in L: onlines[p].add(L)
def perp(p): return coll[p]|{p}
def test(W):
    Ws=set(W)
    cand_r=[r for r in range(NP) if r not in Ws]
    for r in cand_r:
        Pi=perp(r)
        if len(Pi)!=q*q+q+1: return "badboard"
        rem=Pi-Ws
        if len(rem)!=q+2 or r not in rem: continue
        T=rem-{r}
        # one point on each line through r, pairwise non-collinear
        linr=[L for L in lines if r in L]
        if len(linr)!=q+1: continue
        if not all(len(L&T)==1 for L in linr): continue
        ok=True
        Tl=list(T)
        for i in range(len(Tl)):
            for j in range(i+1,len(Tl)):
                if Tl[j] in coll[Tl[i]]: ok=False;break
            if not ok: break
        if not ok: continue
        M=Ws-Pi
        if len(M)!=q: continue
        if not all(perp(m)&Pi==T for m in M): continue
        return r
    return None
n=0; fam=0; ex=[]
for l in open(known):
    l=l.strip()
    if not l: continue
    W=[int(x) for x in l.split()]
    r=test(W)
    n+=1
    if r is not None: fam+=1
    elif len(ex)<3: ex.append(W)
print(f"tested {n} witnesses; B(r,T)-form: {fam}; non-family: {n-fam}")
for w in ex: print("non-family example:",sorted(w))
