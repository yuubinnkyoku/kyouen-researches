import sys, json, glob
sys.path.insert(0, '.')
from crosscheck import class_points, brute_w
files = ["outputs-q012-0-1000000.json"] + sorted(glob.glob("out4e7/*.json"))
recs = []
for fn in files:
    j = json.load(open(fn))
    for f in j["failureList"]:
        if 40 < f["size"] <= 60:
            recs.append((fn, f))
print(f"records with 40 < size <= 60: {len(recs)}")
for fn, f in recs:
    pts = class_points(f["M"], f["q0"], f["w0"])
    W = brute_w(pts)
    D = brute_w([(x-y, x+y) for (x, y) in pts])
    ok = (W == f["W"] and D == f["d"] and W == D and len(pts) == f["size"])
    print(f"M={f['M']} q0={f['q0']} size={f['size']} pyW={W} pyD={D} recW={f['W']} recD={f['d']} {'OK' if ok else 'MISMATCH'}")
