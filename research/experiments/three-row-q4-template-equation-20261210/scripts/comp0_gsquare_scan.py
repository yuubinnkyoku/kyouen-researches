# comp0_gsquare_scan.py — Pell 型補題「G(a,b) 平方 ⟺ (a,b) = ±(1,1)」の有限検証
# G = s^2 p^2 + 8 s^2 p - 4 p^2 - s^4, s = a+b, p = ab
import math, sys
B = int(sys.argv[1]) if len(sys.argv) > 1 else 40
def G(a, b):
    s = a + b; p = a * b
    return s*s*p*p + 8*s*s*p - 4*p*p - s**4
hits = []
total = 0
for a in range(-B, B+1):
    for b in range(-B, B+1):
        if a == 0 or b == 0 or a + b == 0: continue
        total += 1
        g = G(a, b)
        if g < 0: continue
        r = math.isqrt(g)
        if r*r == g:
            hits.append((a, b, g, r))
print(f"G-square scan |a|,|b|<={B}: tested={total} hits={len(hits)}")
for (a, b, g, r) in hits:
    print(f"  G({a},{b}) = {g} = {r}^2")
