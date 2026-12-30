"""Exact planar template similarity counts via 4-D Ehrhart denominator + finite differences."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd,lcm,isqrt,comb
from collections import Counter,defaultdict
import json
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def sub(z,w):return z[0]-w[0],z[1]-w[1]
def norm(z):return z[0]*z[0]+z[1]*z[1]
def div(z,w):
    a,b=mul(z,(w[0],-w[1]));d=norm(w)
    assert a%d==b%d==0
    return a//d,b//d
def gcdg(z,w):
    while w!=(0,0):
        x,y=mul(z,(w[0],-w[1]));d=norm(w)
        q=(int(round(F(x,d))),int(round(F(y,d))))
        z,w=w,sub(z,mul(q,w))
    return z
def primitive(P):
    Z=[sub(p,P[0]) for p in P]
    g=(0,0)
    for v in Z:g=gcdg(g,v)
    assert g!=(0,0)
    return tuple(div(v,g) for v in Z),g

def solve(M,b):
    A=[list(map(F,row))+[F(t)] for row,t in zip(M,b)]; n=len(b)
    for i in range(n):
        j=next((j for j in range(i,n) if A[j][i]),None)
        if j is None:return None
        A[i],A[j]=A[j],A[i];q=A[i][i];A[i]=[x/q for x in A[i]]
        for k in range(n):
            if k!=i:
                q=A[k][i]
                if q:A[k]=[x-q*y for x,y in zip(A[k],A[i])]
    return tuple(row[-1] for row in A)

def denominator(P):
    # 0 <= a*x-b*y+t_x <=1 ; 0<=b*x+a*y+t_y<=1
    M=[]
    for x,y in P:
        for row in ((x,-y,1,0),(y,x,0,1)):
            M.extend([(row,1),(tuple(-x for x in row),0)])
    V=set()
    for Q in combinations(M,4):
        p=solve([row for row,b in Q],[b for row,b in Q])
        if p is not None and all(sum(x*y for x,y in zip(row,p))<=b for row,b in M):V.add(p)
    return lcm(*(x.denominator for p in V for x in p)),len(V)

def orient(A,B,C):
    x,y=sub(B,A);u,v=sub(C,A);return x*v-y*u
def symmetries(P):
    D={(i,j):norm(sub(P[i],P[j])) for i,j in combinations(range(len(P)),2)}
    I=next((i,j,k) for i,j,k in combinations(range(len(P)),3) if orient(P[i],P[j],P[k]))
    s=pos=0;i,j,k=I
    for Q in permutations(P):
        if all(norm(sub(Q[i],Q[j]))==d for (i,j),d in D.items()):
            s+=1
            pos+=orient(Q[i],Q[j],Q[k])*orient(P[i],P[j],P[k])>0
    return s,pos

def counts(P,N):
    # n vertices on each side; w != 0. Sum exact rectangle-translation counts.
    # Use any edge: |w|^2 <= 2(N-1)^2/|delta|^2. Strongest using longest.
    D=max(norm(sub(u,v)) for u,v in combinations(P,2)); R=isqrt(2*(N-1)**2//D)
    B=defaultdict(lambda:[0,0,0])
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            if not (a or b) or (a*a+b*b)*D>2*(N-1)**2:continue
            U=[mul((a,b),z) for z in P]; xs,ys=zip(*U)
            x=max(xs)-min(xs);y=max(ys)-min(ys)
            if max(x,y)>=N:continue
            L=B[max(x,y)];L[0]+=1;L[1]+=x+y;L[2]+=x*y
    out=[0];C=S=Q=0
    for n in range(1,N+1):
        c,s,q=B[n-1];C+=c;S+=s;Q+=q
        out.append(C*n*n-S*n+Q)
    return out

def diffs(v):
    out=[]
    while v:
        out.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    return out
def eval_row(row,t):return sum(c*comb(t,k) for k,c in enumerate(row) if t>=k)

def brute(P,n,full=True):
    # Independent enumeration of unordered subsets, checking full labelled distance matrices using all permutations.
    pairs=list(combinations(range(len(P)),2))
    D=[norm(sub(P[i],P[j])) for i,j in pairs]; mn=min(D);mx=max(D)
    I=next((i,j,k) for i,j,k in combinations(range(len(P)),3) if orient(P[i],P[j],P[k]))
    sd=sorted(D);cnt=0
    for S in combinations(product(range(n),repeat=2),len(P)):
        ds=[norm(sub(S[i],S[j])) for i,j in pairs];a=min(ds)
        if any(x*mn!=y*a for x,y in zip(sorted(ds),sd)):continue
        for Q in permutations(S):
            if not all(norm(sub(Q[i],Q[j]))*mn==d*a for (i,j),d in zip(pairs,D)):continue
            i,j,k=I
            if full or orient(P[i],P[j],P[k])*orient(Q[i],Q[j],Q[k])>0:
                cnt+=1;break
    return cnt

def fixed_scale_audit(P):
    Q,g=primitive(P); G=norm(g); edge=sub(P[1],P[0]); E=norm(edge)
    # Independently enumerate possible target vectors for the first labelled edge,
    # recover multiplier, and check integrality of all other transformed differences.
    n=0
    for target_norm in range(1,41):
        # scale^2=target_norm/E. Allowed w norm is target_norm*G/E.
        R=isqrt(target_norm)
        direct=set()
        for x,y in product(range(-R,R+1),repeat=2):
            if x*x+y*y!=target_norm:continue
            a,b=mul((x,y),(edge[0],-edge[1]))
            if all(all(t%E==0 for t in mul((a,b),sub(p,P[0]))) for p in P):
                direct.add((x,y))
        M=F(target_norm*G,E)
        if M.denominator==1:
            r=isqrt(int(M));expected=sum(a*a+b*b==M for a,b in product(range(-r,r+1),repeat=2))
        else:expected=0
        assert len(direct)==expected
        n+=1
    return n

def main():
    fixtures={
      'unit_square':[(0,0),(1,0),(1,1),(0,1)],
      'rectangle_2x1':[(0,0),(2,0),(2,1),(0,1)],
      'chiral_noncyclic':[(0,0),(1,0),(1,2),(-1,1)],
      'chiral_cyclic':[(1,2),(2,1),(-2,1),(-1,-2)],
      'scaled_rotated_square':[(7,2),(9,3),(8,5),(6,4)],
      'triangle_1_2':[(0,0),(1,0),(0,2)],
      'trapezoid':[(0,0),(3,0),(2,1),(1,1)],
    }
    out={}
    for name,original in fixtures.items():
        P,g=primitive(original);r,nv=denominator(P);s,sp=symmetries(P)
        # T = n-1; polynomial in each residual T mod r, through 5 points then 2 held-out.
        N=7*r
        if N>2000: raise ValueError((name,r))
        v=counts(P,N);rows=[]
        for h in range(r):
            vals=[v[1+h+q*r] for q in range(7)]
            row=diffs(vals[:5]);assert all(eval_row(row,q)==vals[q] for q in range(5,7)),(name,h,row,vals)
            rows.append(row)
        checks=0
        for n in (2,3,4,5):
            if len(P)>5:continue
            if n>N:continue
            v0=v[n];assert v0%sp==0 and (2*v0)%s==0
            assert brute(original,n)==2*v0//s
            assert brute(original,n,False)==v0//sp
            checks+=2
            if name in ('unit_square','scaled_rotated_square'):
                assert 2*v0//s==n*n*(n*n-1)//12
        huge=10**12+17;h=(huge-1)%r;q=(huge-1)//r
        nval=eval_row(rows[h],q);assert (2*nval)%s==0
        out[name]=dict(primitive=P,gaussian_gcd=g,denominator=r,vertices=nv,symmetries=s,direct_symmetries=sp,heldout_checks=2*r,independent_subset_checks=checks,huge_board=huge,huge_copies=str(2*nval//s),fixed_scale_checks=fixed_scale_audit(original),sample_rows=rows[:min(r,5)],period_rows=rows if r<=40 else None)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
