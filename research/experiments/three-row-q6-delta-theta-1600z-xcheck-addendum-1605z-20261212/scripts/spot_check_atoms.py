# 独立スポット検証: 反射法で得た原子をPython Fraction外接円で直接検証
from fractions import Fraction
import subprocess, json

# m=5..7 の原子を node 側から取り出す
js = '''
const fs=require("fs");
function geomAtoms(m){const seen=new Set();const atoms=[];
for(let x0=0;x0<m;x0++){const p0n=x0*x0;
for(let x1=0;x1<m;x1++){const Ax=x1-x0;const u=(x1*x1+1)-p0n;
for(let x2=0;x2<m;x2++){const Bx=x2-x0;const c=2*Ax-Bx;if(c===0)continue;
const v=(x2*x2+4)-p0n;const Nx=2*u-v;if(Nx%c!==0)continue;const cx2=Nx/c;
const r0b=cx2-x0;if(r0b===x0||r0b<0||r0b>=m)continue;
const r1b=cx2-x1;if(r1b===x1||r1b<0||r1b>=m)continue;
const r2b=cx2-x2;if(r2b===x2||r2b<0||r2b>=m)continue;
const a=[[Math.min(x0,r0b),Math.max(x0,r0b)],[Math.min(x1,r1b),Math.max(x1,r1b)],[Math.min(x2,r2b),Math.max(x2,r2b)]];
const key=a.map(p=>p[0]+","+p[1]).join(";");
if(!seen.has(key)){seen.add(key);atoms.push(a);}}}}
return atoms;}
const out={};for(const m of [5,6,7,8,9,10]) out[m]=geomAtoms(m);
console.log(JSON.stringify(out));
'''
res = subprocess.run(["node","-e",js],capture_output=True,text=True)
atoms_by_m = json.loads(res.stdout)

def circumcircle(p,q,r):
    # Fraction 外接円 (center, R^2)
    ax,ay=p; bx,by=q; cx,cy=r
    d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    if d==0: return None
    a2=ax*ax+ay*ay; b2=bx*bx+by*by; c2=cx*cx+cy*cy
    ux=Fraction(a2*(by-cy)+b2*(cy-ay)+c2*(ay-by),d)
    uy=Fraction(a2*(cx-bx)+b2*(ax-cx)+c2*(bx-ax),d)
    r2=(ax-ux)**2+(ay-uy)**2
    return (ux,uy,r2)

ok=0; bad=0
for m,atoms in ((int(k),v) for k,v in atoms_by_m.items()):
    pts=[(x,y) for y in range(3) for x in range(m)]
    for a in atoms:
        six=[(a[0][0],0),(a[0][1],0),(a[1][0],1),(a[1][1],1),(a[2][0],2),(a[2][1],2)]
        c=circumcircle(six[0],six[2],six[4])
        assert c is not None
        ux,uy,r2=c
        on=[p for p in pts if (p[0]-ux)**2+(p[1]-uy)**2==r2]
        if sorted(on)==sorted(six) and len(on)==6:
            ok+=1
        else:
            bad+=1; print("BAD",m,a,sorted(on))
print(f"SPOT_CHECK ok={ok} bad={bad} (m=5..10, 全原子 {sum(len(v) for v in atoms_by_m.values())} 個)")
