#!/usr/bin/env python3
"""Pack a search2.js DONE log into the maximal_nN_kK.json result format.
Usage: pack_result.py N K logfile outfile"""
import json, re, sys
N, K, logf, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
txt = open(logf).read()
m = re.search(r'DONE nodes=(\d+) leaves=(\d+) witnesses=(\d+)', txt)
if not m: sys.exit('no DONE line')
pr = re.search(r'prunes: (.+)', txt)
dn = re.search(r'depthNodes: (\[.*?\])', txt)
el = re.search(r'elapsed_s ([\d.]+)', txt)
wits = [json.loads(l[8:]) for l in txt.splitlines() if l.startswith('WITNESS ')]
def d4maps(N):
    fs = [(lambda x,y:(x,y)),(lambda x,y:(N-1-x,y)),(lambda x,y:(x,N-1-y)),
          (lambda x,y:(N-1-x,N-1-y)),(lambda x,y:(y,x)),(lambda x,y:(N-1-y,x)),
          (lambda x,y:(y,N-1-x)),(lambda x,y:(N-1-y,N-1-x))]
    return [[f(x,y)[0]+N*f(x,y)[1] for y in range(N) for x in range(N)] for f in fs]
maps = d4maps(N)
hist = {}
for w in wits:
    s = set(w)
    size = len({tuple(sorted(m[p] for p in w)) for m in maps})
    hist[size] = hist.get(size, 0) + 1
out = {"N":N,"K":K,
 "done":{"status":"DONE","nodes":int(m.group(1)),"leaves":int(m.group(2)),"witnesses":int(m.group(3))},
 "prunes":pr.group(1),"depthNodes":json.loads(dn.group(1)),"elapsed_s":float(el.group(1)),
 "orbits":len(wits),"orbit_size_histogram":hist,
 "total_configurations":sum(int(k)*v for k,v in hist.items()),
 "witnesses":wits}
json.dump(out, open(outf,'w'), separators=(',',':'))
print(f'packed {outf}: orbits={len(wits)} total={out["total_configurations"]}')
