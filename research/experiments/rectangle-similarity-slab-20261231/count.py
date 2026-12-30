"""Exact direct labelled similarity copies of a fixed Gaussian-primitive template."""
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import combinations
from math import gcd,comb

def sub(p,q): return p[0]-q[0],p[1]-q[1]
def dot(p,q): return p[0]*q[0]+p[1]*q[1]
def cross(p,q): return p[0]*q[1]-p[1]*q[0]
def ceildiv(a,b): return -((-a)//b)
def wx(p): return (p[0],-p[1])
def wy(p): return (p[1],p[0])

def primitive(P):
    def cm(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
    def num(z,w):return cm(z,(w[0],-w[1]))
    def gg(z,w):
        while w!=(0,0):
            d=dot(w,w)
            q=tuple(round(Q(v,d)) for v in num(z,w))
            z,w=w,sub(z,cm(q,w))
        return z
    h=[sub(p,P[0]) for p in P]
    g=(0,0)
    for z in h:g=gg(g,z)
    den=dot(g,g)
    return [tuple(v//den for v in num(z,g)) for z in h]

def get_fan(P):
    P=primitive(P)
    rays={(1,0),(0,1),(-1,0),(0,-1)}
    for p,q in combinations(P,2):
        for a,b in (wx(sub(p,q)),wy(sub(p,q))):
            d=gcd(a,b)
            if d:rays.update(((b//d,-a//d),(-b//d,a//d)))
    def half(p):return 0 if p[1]>0 or (p[1]==0 and p[0]>0) else 1
    def cmp(p,q):
        if half(p)!=half(q): return half(p)-half(q)
        c=cross(p,q);return (c<0)-(c>0)
    rs=sorted(rays,key=cmp_to_key(cmp));cones=[]
    for r,s in zip(rs,rs[1:]+rs[:1]):
        assert cross(r,s)>0
        test=(r[0]+s[0],r[1]+s[1])
        def width(U):
            return sub(max(U,key=lambda p:dot(p,test)),min(U,key=lambda p:dot(p,test)))
        u=width([wx(p) for p in P]);v=width([wy(p) for p in P])
        cones.append((r,s,u,v))
    return cones

def floor_antiderivative(x,y,line,coef,W,H):
    # x<=a<=y, upper b=floor((A*a+C)/d). For lower L=ceil(f), shift C by -1 to get L-1.
    A,C,d=line;(u1,u2),(v1,v2)=coef
    def phi(a,b): # indefinite sum of the weight from 1 to b: valid for negative b
        e=W-u1*a;f=H-v1*a
        return e*f*b-(e*v2+f*u2)*(b*(b+1)//2)+u2*v2*(b*(b+1)*(2*b+1)//6)
    total=0
    for n in range(min(d,y-x+1)):
        a=x+n; b=(A*a+C)//d; length=(y-a)//d+1
        vals=[phi(a+j*d,b+j*A) for j in range(4)]
        for j in range(4):
            if length>j:total+=comb(length,j+1)*vals[0]
            vals=[y-x for x,y in zip(vals,vals[1:])]
    return total

def cone_count(r,s,u,v,W,H,stats):
    a_min=-(W+H);a_max=W+H;ub=[];lb=[]
    # left ray inclusive, right ray excluded (det(w,s) >= 1).
    ineq=[(r[1],-r[0],0),(-s[1],s[0],-1),(*u,W-1),(*v,H-1)]
    for A,B,C in ineq:
        if B>0:ub.append((-A,C,B))
        elif B<0:lb.append((A,-C,-B))
        elif A>0:a_max=min(a_max,C//A)
        elif A<0:a_min=max(a_min,ceildiv(C,A))
        elif C<0:return 0
    if a_min>a_max:return 0
    M=W+H
    # implied because at least one primitive edge has length >= 1.
    ub.append((0,M,1));lb.append((0,-M,1))
    cuts={a_min,a_max+1}
    for (p,q,d),(e,f,h) in combinations(ub+lb,2):
        den=p*h-e*d
        if den:
            k=(d*f-q*h)//den
            for z in [k,k+1]:
                if a_min<z<a_max+1:cuts.add(z)
    out=0
    for x,z in zip(sorted(cuts),sorted(cuts)[1:]):
        y=z-1;mid=Q(x+y,2)
        val=lambda L:(L[0]*mid+L[1])/L[2]
        U=min(ub,key=val);L=max(lb,key=val)
        if val(L)>val(U):continue
        a,b,c=L
        out+=floor_antiderivative(x,y,U,(u,v),W,H)-floor_antiderivative(x,y,(a,b-1,c),(u,v),W,H)
        if stats is not None:
            stats['slabs']+=1;stats['residues']+=min(y-x+1,U[2])+min(y-x+1,c)
    return out

def count(fan,W,H,stats=None):
    if W<=0 or H<=0:return 0
    return sum(cone_count(r,s,u,v,W,H,stats) for r,s,u,v in fan)
def rho(fan):
    return max(Q(dot(u,r),dot(v,r)) for r,s,u,v in fan)

def eg(a,b):
    if b==0:return (abs(a),1 if a>=0 else -1,0)
    g,u,v=eg(b,a%b);return g,v,u-(a//b)*v

def unimod_fan(fan):
    """Split closed angle into determinant-one cones: only used for maxima, so overlaps harmless."""
    for p,q,u,v in fan:
        r=p
        while (d:=cross(r,q))>1:
            g,x,y=eg(*r);assert g==1
            t=(-y,x) # det(r,t)=1
            c=cross(q,t);m=ceildiv(c,d)
            t=(t[0]+m*r[0],t[1]+m*r[1])
            assert cross(r,t)==1 and 0<cross(t,q)<d
            yield r,t,u,v
            r=t
        yield r,q,u,v

def menu(fan):
    out=set()
    for r,s,u,v in unimod_fan(fan):
        a,b=dot(u,r),dot(v,r);c,d=dot(u,s),dot(v,s)
        assert min(a,b,c,d)>0
        if a*d<c*b:a,b,c,d=c,d,a,b
        out.add((a,b,c,d))
    return sorted(out)
def turnon(M,k):
    # Largest horizontal span subject to vertical span <= k, including origin of span 0.
    return max(a*((k-d*j)//b)+c*j for a,b,c,d in M for j in range(1+min(k//d,b//gcd(b,d)-1)))

def periodic_onset(M):
    from math import lcm
    R=max(Q(a,b) for a,b,c,d in M)
    opt=[(a,b,c,d) for a,b,c,d in M if Q(a,b)==R]
    J=max(d*(b//gcd(b,d)-1) for a,b,c,d in opt)
    alpha=min(a for a,b,c,d in opt)
    weak=[Q(a,b) for a,b,c,d in M if Q(a,b)<R]
    if weak:J=max(J,ceildiv(alpha*(R-max(weak)).denominator,(R-max(weak)).numerator))
    return J,lcm(*(b for a,b,c,d in opt)),R
