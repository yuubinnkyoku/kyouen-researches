import hashlib, os, sys
ok=bad=0; errs=[]
for n in (11,12,18,19,20):
    kit=f"kits/n11-pinhorizon{n}"
    man=open(os.path.join(kit,"MANIFEST-sha256")).read().splitlines()
    for line in man:
        h,p = line.split("  ",1)
        fp=os.path.join(kit,p)
        if not os.path.exists(fp): bad+=1; errs.append(("missing",p)); continue
        d=open(fp,'rb').read()
        if hashlib.sha256(d).hexdigest()==h: ok+=1
        else: bad+=1; errs.append(("hash",p))
print("MANIFEST pins ok:",ok,"bad:",bad, errs[:5])
