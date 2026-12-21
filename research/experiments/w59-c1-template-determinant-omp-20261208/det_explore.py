import itertools, json

def det4(pts):
    x0,y0=pts[0]; q0=x0*x0+y0*y0
    rows=[(x-x0,y-y0,x*x+y*y-q0) for x,y in pts[1:]]
    (a,b,c),(d,e,f),(g,h,i)=rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def template_quads(k,W):
    H=list(range(0,W+1))
    if k>W: H=H+[k]
    out=[]
    for quad in itertools.combinations(H,4):
        mags=[2*w+1 for w in quad]
        for signs in itertools.product((1,-1),repeat=4):
            if sum(s*m for s,m in zip(signs,mags))!=0: continue
            out.append((quad,signs))
    return out

def ts_of(p,quad,signs):
    h=(p-1)//2
    return [h+1+w if s>0 else h-w for w,s in zip(quad,signs)]

def D_of(p,quad,signs):
    ts=ts_of(p,quad,signs)
    pts=[(t,t*t%p) for t in ts]
    return det4(pts), ts

# pick the first pattern from k=41 W=15 example and test D across primes
k,W=41,15
qs=template_quads(k,W)
# find the one that gave clause (-16,-15,-12)
sel=None
for quad,signs in qs:
    ts=ts_of(2207,quad,signs)
    D,_=D_of(2207,quad,signs)
    if D!=0 and quad==(11,14,15,41):
        sel=(quad,signs); print("pattern",quad,signs,"ts",ts,"D",D,"D/p",D/2207)
        break
print("--- D(p) for this pattern across primes ---")
for p in [2207,2209,2213,2221,2237,2251,2267,2273,2281,2287,2293,2297]:
    D,ts=D_of(p,*sel)
    print(p,"D",D,"D/p",D/p)
