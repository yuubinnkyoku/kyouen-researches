from gq_generic import build_w3q, masks_from_gq
gq = build_w3q(2); mk = masks_from_gq(gq)
v,b = mk["v"], mk["b"]
lines, lines_of = mk["lines"], mk["lines_of"]
print("v,b", v, b, "line sizes", sorted(set(len(L) for L in lines)))
print("lines_of lengths", set(len(x) for x in lines_of))
print("first lines", lines[:3])

# manual CP trace, target 1
target = 1
status = [-1]*v
lsum = [0]*b
lund = [len(L) for L in lines]
depth = 0
def prop(status, lsum, lund, depth):
    changed = True
    rounds = 0
    while changed:
        changed = False
        rounds += 1
        for li in range(b):
            if lund[li] == 0:
                if lsum[li] != target: return False, "line settled wrong"
                continue
            if lsum[li] > target or lsum[li] + lund[li] < target:
                return False, "bounds"
            if lsum[li] == target or lsum[li] + lund[li] == target:
                val = 1 if lsum[li] + lund[li] == target else 0
                for q in lines[li]:
                    if status[q] == -1:
                        status[q] = val
                        for lj in lines_of[q]:
                            lund[lj] -= 1
                            if val == 1: lsum[lj] += 1
                        changed = True
                    elif status[q] != val:
                        return False, "conflict"
    return True, "ok"
print(prop(status, lsum, lund, depth))
# branch on line 0 point 0 = 1
q = lines[0][0]
status[q] = 1
for lj in lines_of[q]:
    lund[lj] -= 1; lsum[lj] += 1
print("after set q", q, "lsum", lsum, "lund", lund)
ok, why = prop(status, lsum, lund, depth+1)
print("prop2", ok, why, "status", status)
print("lund", lund, "lsum", lsum)
