import numpy as np, random, json, time
root='research/experiments/'
S=np.load(root+'w37-bminus-round24-20261227/out/S_known.npy').astype(np.int8)
H=np.load(root+'w37-bminus-round24-20261227/out/H.npy').astype(np.int8)
N=np.load(root+'w37-bminus-round24-20261227/out/N.npy').astype(np.int8)
lp=np.load(root+'w37-bminus-round24-20261227/out/line_perm_B.npy')
assert np.array_equal(H,(N.T@N>0).astype(np.int8)-np.eye(400,dtype=np.int8))
adj=[]
for l in range(400):
    m=0
    for v in np.where(H[l])[0]:
        m|=1<<int(v)
    adj.append(m)
def comps_all(supp):
    rem=supp; comps=[]
    while rem:
        seed=rem&-rem; comp=0; front=seed
        while front:
            comp|=front; rem&=~front
            nb=0; x=front
            while x:
                b=x&-x; x-=b; nb|=adj[b.bit_length()-1]
            front=nb&rem
        comps.append(comp)
    return comps
def comps_cross(plus,minus):
    rem=plus|minus; comps=[]
    while rem:
        seed=rem&-rem; comp=0; front=seed
        while front:
            comp|=front; rem&=~front
            nb=0; x=front&minus
            while x:
                b=x&-x; x-=b; nb|=adj[b.bit_length()-1]&plus
            x=front&plus
            while x:
                b=x&-x; x-=b; nb|=adj[b.bit_length()-1]&minus
            front=nb&rem
        comps.append(comp)
    return comps
def mask(i):
    r=0
    for l in np.where(S[i])[0]: r|=1<<int(l)
    return r
M=[mask(i) for i in range(10080)]
rng=random.Random(20261227)
# 400 uniform random pairs
checked=0; ovhist={}
for _ in range(400):
    i=rng.randrange(10080); j=rng.randrange(10079); j+= j>=i
    a,b=M[i],M[j]; supp=a^b; plus=b&~a; minus=a&~b; ov=(a&b).bit_count()
    ca=comps_all(supp); cc=comps_cross(plus,minus)
    assert len(ca)==1 and len(cc)==1, (i,j,ov,len(ca),len(cc))
    assert plus.bit_count()==minus.bit_count()==100-ov
    ovhist[ov]=ovhist.get(ov,0)+1; checked+=1
# targeted low-overlap pairs found by scanning
low=[]; x=random.Random(99)
t0=time.time()
while len(low)<60 and time.time()-t0<20:
    i=x.randrange(10080); j=x.randrange(10079); j+=j>=i
    ov=(M[i]&M[j]).bit_count()
    if ov<=8: low.append((i,j,ov))
for i,j,ov in low:
    a,b=M[i],M[j]; supp=a^b; plus=b&~a; minus=a&~b
    assert len(comps_all(supp))==1 and len(comps_cross(plus,minus))==1,(i,j,ov)
print('uniform random pairs checked all-support+cross connected:',checked,'low-overlap pairs additionally:',len(low),'low overlaps',sorted(set(o for _,_,o in low)))
print('uniform overlap range',min(ovhist),max(ovhist))
# nearest pairs: all pairs at max overlap 76, using C++ dumped list
pairs=[]
p='scratch/closest-flips-round26/nearest_ov76.tsv'
try:
    for line in open(p):
        i,j,ov=map(int,line.split()); pairs.append((i,j,ov))
except FileNotFoundError:
    pass
if pairs:
    for i,j,ov in pairs:
        a,b=M[i],M[j]; supp=a^b; plus=b&~a; minus=a&~b
        assert len(comps_all(supp))==1 and len(comps_cross(plus,minus))==1
        assert plus.bit_count()==minus.bit_count()==24
        # B invariance and flip check
        img=0; x=supp
        while x:
            bb=x&-x; x-=bb; img|=1<<int(lp[bb.bit_length()-1])
        assert img==supp
        s2=a^supp; assert s2==b and (b&~a).bit_count()==24
        # verify loads of flipped s2=t directly
        bits=[l for l in range(400) if (s2>>l)&1]
        assert len(bits)==100 and np.all(N[:,np.array(bits)].sum(1)==2)
    print('nearest ov=76 pairs independently checked (connected all-support & cross-sign, B-stable, flip==t):',len(pairs))

