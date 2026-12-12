# Independent K2170 equivalence check (3rd-party, no engine code shared):
# For EVERY [2,1,1] quad on (a,b): 4-point concyclicity (raw 4x4 det,
# expanded along the 4th row via fixed 3x3 minors) <=> transformed
# collinearity (README formula). Also dumps the engine-independent forbid
# mask for cross-check against colfull8's precompute.
import sys, json

def det3(r1, r2, r3):
    return (r1[0]*(r2[1]*r3[2]-r2[2]*r3[1]) - r1[1]*(r2[0]*r3[2]-r2[2]*r3[0])
            + r1[2]*(r2[0]*r3[1]-r2[1]*r3[0]))

def check(a, b):
    total = 0; bad = 0
    mask = {}  # (c1,y,y2,c2,za) -> {c3: bitmask}
    for c1 in range(a):
        for y in range(b):
            for y2 in range(y+1, b):
                s = y + y2; u1 = y*y2 - c1*c1
                A1a = c1*c1 + y*y;  A1b = c1*c1 + y2*y2
                r1 = [A1a, c1, y, 1]; r2 = [A1b, c1, y2, 1]
                for c2 in range(a):
                    if c2 == c1: continue
                    for za in range(b):
                        u2 = za*(s-za) - c2*c2
                        r3 = [c2*c2+za*za, c2, za, 1]
                        # 3x3 minors of rows 1..3 (delete col j -> minor M4j)
                        m3 = [r[1:4] for r in (r1,r2,r3)]
                        M41 = det3(m3[0], m3[1], m3[2])                     # cols 2,3,4
                        m3 = [[r[0],r[2],r[3]] for r in (r1,r2,r3)]
                        M42 = det3(m3[0], m3[1], m3[2])                     # cols 1,3,4
                        m3 = [[r[0],r[1],r[3]] for r in (r1,r2,r3)]
                        M43 = det3(m3[0], m3[1], m3[2])                     # cols 1,2,4
                        m3 = [r[0:3] for r in (r1,r2,r3)]
                        M44 = det3(m3[0], m3[1], m3[2])                     # cols 1,2,3
                        for c3 in range(a):
                            if c3 == c1 or c3 == c2: continue
                            m = 0
                            for zb in range(b):
                                u3 = zb*(s-zb) - c3*c3
                                A3 = c3*c3 + zb*zb
                                det = A3*M41 - c3*M42 + zb*M43 - M44
                                con = (det == 0)
                                coll = (u2-u1)*(c3-c1) == (u3-u1)*(c2-c1)
                                total += 1
                                if con != coll:
                                    bad += 1
                                    if bad <= 5:
                                        print(f"MISMATCH ({c1},{y},{y2}) ({c2},{za}) ({c3},{zb}) det={det} coll={coll}")
                                if coll: m |= 1 << zb
                            mask[(c1,y,y2,c2,za,c3)] = m
    print(f"({a},{b}): total={total} bad={bad} -> {'OK' if bad==0 else 'BAD'}")
    return bad, mask

bad_total = 0
masks = {}
for (a,b) in [(3,6),(5,10),(7,13)]:
    bad, mask = check(a,b)
    bad_total += bad
    masks[f"{a}x{b}"] = mask
print("INDEP_K2170_ALL_OK" if bad_total == 0 else "INDEP_K2170_BAD")
# dump (7,13) mask for engine cross-check
import struct
keys = sorted(masks["7x13"].keys())
with open("output/indep_forbid_7x13.txt", "w") as f:
    for k in keys:
        f.write(f"{k[0]},{k[1]},{k[2]},{k[3]},{k[4]},{k[5]}:{masks['7x13'][k]}\n")
print("mask dumped:", len(keys), "lines")
