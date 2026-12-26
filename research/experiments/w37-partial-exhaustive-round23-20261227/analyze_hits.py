import sys,json,itertools
from collections import Counter,defaultdict
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
N=400; full=(1<<N)-1
skew=[0]*N; pm=[0]*N
for a in range(N):
    m=0
    for p in lines[a]:
        for b in through[p]:
            if b!=a: m|=1<<b
        pm[a]|=1<<p
    skew[a]=full ^ m ^ (1<<a)
def bits(mask):
    while mask:
        b=mask&-mask; yield b.bit_length()-1; mask^=b
def analyze(crossers,label):
    # candidate P lines: skew line0 and not any crosser (all skew lines exclude crossers anyway since crossers meet line0)
    Pcand=[l for l in bits(skew[0]) if l not in crossers]
    C12mask=skew[0]
    for c in crossers: C12mask&=skew[c]
    hit=Counter(); rmask=defaultdict(list)
    for l in Pcand:
        hm=sum(1<<i for i,c in enumerate(crossers) if (skew[l]>>c)&1)
        r=hm.bit_count(); hit[r]+=1; rmask[hm].append(l)
    print(label,'crossers',crossers,'|Pcand|',len(Pcand),'|C12|',C12mask.bit_count())
    print(' hit r distribution',sorted(hit.items()),'distinct hitmasks',len(rmask))
    return Pcand,C12mask,rmask
# fixed only crossers 1,13,19 for reference
analyze([1,13,19],'fixed-only')
analyze([1,13,19,25,31,36,43,51],'hint')
analyze([1,13,19,25,34,42,44,50],'maxC12')
# for hint show hitmask counts by size
Pc,C12,rm=analyze([1,13,19,25,31,36,43,51],'hint2')
#' distribution of r: P lines needed sum r=56 with 19 lines; 19 lines selected from candidates; N_extra lines: which hit patterns? N_extra candidates C12 lines meet P lines not crossers directly; for each N_extra Y, count Pcand lines meeting Y = 8? Wait Y skew crossers, its8 points each on unique Pcand line => exactly8 Pcand lines meet Y.
# Check for C12 line: number of P lines meeting it, and hit r of those P lines
for l in list(bits(C12))[:5]:
    meet=[m for m in Pc if (skew[l]>>m)&1]
    print('C12 line',l,'meets',len(meet),'P lines; r-dist',Counter(sum(1<<i for i,c in enumerate([1,13,19,25,31,36,43,51]) if (skew[m]>>c)&1) for m in meet))
