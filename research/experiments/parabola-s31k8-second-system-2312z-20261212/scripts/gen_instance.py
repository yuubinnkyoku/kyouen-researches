import itertools, json, sys

def gen(n):
    pts = list(range(-n, n+1))
    idx = {t: k for k, t in enumerate(pts)}
    quads = []
    for quad in itertools.combinations(pts, 4):
        if sum(quad) == 0:
            quads.append(sorted(idx[t] for t in quad))
    return {"points": pts, "quads": quads}

n = int(sys.argv[1])
out = sys.argv[2]
with open(out, "w") as f:
    f.write(json.dumps(gen(n)))
