import json, model as M
out={}
for q in (5,7):
    brd = M.board(q); ch = M.Chart(brd); B = brd["B"]; pts = brd["pts"]
    ok_perp=0; tot=0; in_line=0; ncos=0
    for d,U in ch.dirs:
        for C in ch.cosets(d):
            ncos+=1
            ids=[ch.of[c] for c in C]
            tot+=1
            if all(B(pts[ids[i]],pts[ids[j]])==0 for i in range(len(ids)) for j in range(i+1,len(ids))):
                ok_perp+=1
            lis=[li for li in brd["inc"][ids[0]] if set(ids) <= set(brd["lines"][li])]
            if lis: in_line+=1
    out[f"q{q}"]=dict(cosets=ncos, pairwise_perp=ok_perp, contained_in_gq_line=in_line,
                      coset_size=len(next(iter(ch.cosets(ch.dirs[0][0])))))
print(json.dumps(out))
