import hashlib, json, sys, os
def bs(d): return hashlib.sha1(b"blob %d\x00"%len(d)+d).hexdigest()
total=ok=mism=0; mm=[]
for n in (11,12,18,19,20):
    listing=json.load(open(f"listing{n}.json"))
    stage=f"kits/n11-pinhorizon{n}"
    for e in listing:
        if e["p"].startswith("output/"): continue
        lp=os.path.join(stage,e["p"])
        if not os.path.exists(lp): continue
        total+=1
        if bs(open(lp,'rb').read())==e["sha"]: ok+=1
        else: mism+=1; mm.append(e["p"])
print(json.dumps({"checked":total,"ok":ok,"mismatch":mism,"mm":mm}))
