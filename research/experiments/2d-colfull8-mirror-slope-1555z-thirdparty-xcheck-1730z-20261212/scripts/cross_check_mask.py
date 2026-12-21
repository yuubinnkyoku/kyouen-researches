from fractions import Fraction
import sys
indep_path, engine_path = sys.argv[1], sys.argv[2]
indep = {}
for line in open(indep_path):
    k, m = line.strip().split(':')
    indep[tuple(map(int, k.split(',')))] = int(m)
bad_mask = 0; bad_slope = 0; total = 0
for line in open(engine_path):
    parts = line.strip().split(':')
    key = parts[0]; emask = int(parts[1]); eslope = parts[2]
    c1, y, y2, c2, za, c3 = map(int, key.split(','))
    total += 1
    if indep.get((c1,y,y2,c2,za,c3)) != emask:
        bad_mask += 1
        if bad_mask <= 5: print("MASK MISMATCH", key, indep.get((c1,y,y2,c2,za,c3)), emask)
    s = y + y2; u1 = y*y2 - c1*c1
    u2 = za*(s-za) - c2*c2
    fr = Fraction(u2-u1, c2-c1)
    en, ed = map(int, eslope.split('/'))
    if fr.numerator != en or fr.denominator != ed:
        bad_slope += 1
        if bad_slope <= 5: print("SLOPE MISMATCH", key, fr, eslope)
print(f"total={total} bad_mask={bad_mask} bad_slope={bad_slope}")
print("MASK_CROSS_OK" if bad_mask == 0 and bad_slope == 0 else "MASK_CROSS_BAD")
