import json,re
from pathlib import Path
p=json.load(open("orbit_counts_partial.json"))
out={}
for k,v in p["per_rep"].items():
    nums=[int(x) for x in re.findall(r"\d+",k)]
    out[" ".join(map(str,nums[-3:]))]=v
p["per_rep"]=out
json.dump(p,open("orbit_counts_partial.json","w"),indent=1)
print(len(out),"reps rekeyed; sample:",list(out.items())[:1])
