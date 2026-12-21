import re,json
from pathlib import Path
size={}
for line in Path("triple_orbits.txt").read_text().splitlines():
    if line.startswith("#") or not line.strip(): continue
    p=line.split(); size[(int(p[1]),int(p[2]),int(p[3]))]=int(p[0])
res={}
for f in sorted(Path(".").glob("shard*.txt")):
    for line in f.read_text().splitlines():
        m=re.match(r"TRIPLE (\d+) (\d+) (\d+) nreq=(\d+) nodes=(\d+) count=(\d+)",line)
        if m:
            t=(int(m.group(1)),int(m.group(2)),int(m.group(3)))
            res[t]=dict(nreq=int(m.group(4)),nodes=int(m.group(5)),count=int(m.group(6)),orbit_size=size[t])
done=len(res); tot=sum(v["orbit_size"] for v in res.values())
nz={str(k):v for k,v in res.items() if v["count"]>0}
wtot=sum(v["orbit_size"]*v["count"] for v in res.values())
print("orbits completed:",done,"/76 ; triples covered by them:",tot,"/620620")
print("nonzero reps:",len(nz))
print("sum orbit_size*count (overcount P_upper):",wtot)
json.dump(dict(completed=done,triples_covered=tot,nonzero=nz,weighted_count=wtot,
               per_rep={str(k):v for k,v in res.items()}),open("orbit_counts_partial.json","w"),indent=1)
