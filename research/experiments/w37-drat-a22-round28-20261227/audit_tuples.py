import sys, collections, json, time, hashlib
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, r".")
import encode
lines=encode.get_geom()
# 1. geometry equals tracked round25 geom.txt (same order)
g=Path(r"../../research/experiments/w37-partial-a23-round25-20261227/geom.txt").read_text().split()
vals=list(map(int,g)); g2=[tuple(sorted(vals[i*8:(i+1)*8])) for i in range(400)]
assert g2==lines, "geometry ordering differs from tracked geom.txt"
print("geom.txt identical to quotient geometry ordered lines:", True)
# tuple->crossers agrees with tracked progress_final.tsv for all rows
rows=Path(r"../../research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv").read_text().splitlines()[1:]
assert len(rows)==16807
mismatch=0
for row in rows:
    f=row.split("\t"); idx=int(f[0]); cr=[int(x) for x in f[1].strip(",").split(",")]
    if encode.crossers_for_idx(idx)!=cr: mismatch+=1
print("crossers_for_idx mismatches vs tracked progress_final.tsv:",mismatch); assert mismatch==0
# also agree with tracked round24 TARGET=22 NN=14 certificate for all rows
rows24=Path(r"../../research/experiments/w37-partial-general-round24-20261227/progress_a22_final.tsv").read_text().splitlines()[1:]
assert len(rows24)==16807
mismatch24=0
for row in rows24:
    f=row.split("\t"); idx=int(f[0]); cr=[int(x) for x in f[1].strip(",").split(",")]
    if encode.crossers_for_idx(idx)!=cr: mismatch24+=1
print("crossers_for_idx mismatches vs tracked round24 progress_a22_final.tsv:",mismatch24); assert mismatch24==0
Lset=[set(L) for L in lines]
pbit=[sum(1<<p for p in L) for L in lines]
through=[0]*400
for l,L in enumerate(lines):
    for p in L: through[p]|=1<<l
line0=set(lines[0]); line0bit=pbit[0]
skew0=[l for l in range(400) if l!=0 and not (pbit[l]&line0bit)]; assert len(skew0)==343
skew0bits=sum(1<<l for l in skew0); line0bits=sum(1<<p for p in line0)
mdist=collections.Counter(); posdist=collections.Counter(); zero_y_tuples=0; zero_y_pts=0; total_zero_y_incid=0
minx=miny=99; maxx=maxy=0; maxr=0; rdist=collections.Counter()
t=time.time()
for idx in range(16807):
    cr=encode.crossers_for_idx(idx)
    crossbits=sum(1<<c for c in cr)
    # pairwise skew + line0 crossing points distinct 0..7
    pts_cross=[]
    for i,a in enumerate(cr):
        for b in cr[i+1:]: assert not (pbit[a]&pbit[b]),(idx,a,b)
        inter=pbit[a]&line0bit; assert inter.bit_count()==1,(idx,a); pts_cross.append(inter.bit_length()-1)
    assert sorted(pts_cross)==list(range(8)) and cr[:3]==[1,13,19] and (pts_cross[0],pts_cross[1],pts_cross[2])==(0,1,2),idx
    z0bits=0
    for c in cr: z0bits|=pbit[c]
    z0bits&=~line0bits; assert z0bits.bit_count()==56
    Z0pts=[p for p in range(400) if (z0bits>>p)&1]
    # nonzero-r candidates = skew0 line whose point mask intersects Z0
    posbits=0; pos=[]
    for l in skew0:
        if pbit[l]&z0bits: posbits|=1<<l; pos.append(l)
    C12bits=skew0bits & ~posbits
    C12=[l for l in skew0 if (C12bits>>l)&1]
    # general identity C12 = skew to line0 and all crossers
    c12b=skew0bits
    for c in cr: c12b&=~sum(1<<l for l in range(400) if pbit[l]&pbit[c]) # heavy but audit only
    # instead compute adj via through points of c
    c12b=skew0bits
    for c in cr:
        adjc=0
        for p in lines[c]: adjc|=through[p]
        c12b&=~adjc
    assert c12b==C12bits,idx
    # C12 lines avoid line0/Z0 automatically; check positive r for pos
    for l in C12: assert not(pbit[l]&(z0bits|line0bits)),(idx,l)
    # each Z0 point exactly 7 positive candidates among skew0
    for p in Z0pts:
        assert (through[p]&posbits).bit_count()==7,(idx,p)
    # outside points: x candidates exactly7; y candidates may be zero
    outsidebits=((1<<400)-1)&~line0bits&~z0bits; assert outsidebits.bit_count()==336
    ob=outsidebits
    zy=0; inc=0
    while ob:
        low=ob&-ob; p=low.bit_length()-1; ob-=low
        xcnt=(through[p]&skew0bits).bit_count(); assert xcnt==7,(idx,p,xcnt)
        ycnt=(through[p]&C12bits).bit_count(); inc+=ycnt
        if ycnt==0: zy+=1
    if zy: zero_y_tuples+=1; zero_y_pts+=zy
    total_zero_y_incid+=inc
    mdist[len(C12)]+=1; posdist[len(pos)]+=1
    # r distribution
    for l in pos: r=(pbit[l]&z0bits).bit_count(); rdist[r]+=1
print("AUDIT OK all 16807 tuples; elapsed",round(time.time()-t,2),"s")
print("C12 count distribution (m: tuples)",dict(sorted(mdist.items())))
print("pos count distribution",dict(sorted(posdist.items())))
print("r distribution over positive candidates (r: line-tuple incidences)",dict(sorted(rdist.items())))
print("outside points with zero y candidates: point-tuple incidences",zero_y_pts,"tuples affected",zero_y_tuples)
res={"tuples":16807,"geom_matches_tracked":True,"tuple_mapping_mismatches_round25":0,"tuple_mapping_mismatches_round24_a22":0,"skew0":343,"Z0":56,"outside":336,"C12_count_distribution":dict(sorted(mdist.items())),"pos_count_distribution":dict(sorted(posdist.items())),"r_distribution":dict(sorted(rdist.items())),"outside_points_with_zero_y_incidences":zero_y_pts,"tuples_with_zero_y_point":zero_y_tuples,"per_tuple_checks":["crossers pairwise skew","line0 crossings exact points0..7 with1,13,19 at0,1,2","|Z0|=56","C12 == r0 candidates skew to line0 and all crossers","C12 avoids Z0/line0","every Z0 point has exactly7 positive candidates","every outside point has exactly7 x candidates"],"elapsed_s":round(time.time()-t,2)}
Path("audit_tuples.json").write_text(json.dumps(res,indent=1)+"\n")
