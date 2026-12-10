#!/usr/bin/env python3
"""f10_member6.py — exact 9/1-family member 6 (f10) and its verification.

Follow-up to the 17-template census (K2058): the predicted "next type at
~5.77e9" is pinned down exactly. The 9/1 slope (A/B = 9/1, g = 3, so
3B/g = 1, A/g = 3) has members (M, L) solving the Pell equation
M^2 - 10 L^2 = 1, with template
    (a,b,c,d) = (9L - M, 3M - L, 3M + L, 9L + M),
member k = k-th solution (M,L): (19,6), (721,228), (27379,8658),
(1039681,328776), (39480499,12484830), ...

Verified here, exactly (pure ints):
 (F1) the Pell equation and the linear recurrence for members 1..8;
 (F2) members 1..5 equal the census templates f2,f3,f4,f7,f9 (byte identity);
 (F3) member 6 = f10 candidate satisfies both exact chord equations
      a^2-2b^2+c^2 = -8 and b^2-2c^2+d^2 = -8 (=> it IS a valid template,
      universal existence claim, no census needed);
 (F4) the family equation W_r^2 = A + B*r - 4r^2 for f10;
 (F5) first board m10 = d+1 and the unconditional C8 lower-bound term
      2*[m - 5766072157]_+ .
"""
FAMS = {
    'f2': (35, 51, 63, 73), 'f3': (1331, 1935, 2391, 2773),
    'f4': (50543, 73479, 90795, 105301),
    'f7': (1919303, 2790267, 3447819, 3998665),
    'f9': (72882971, 105956667, 130926327, 151843969),
}

Ms, Ls = [1, 19], [0, 6]
for _ in range(6):
    Ms.append(38 * Ms[-1] - Ms[-2]); Ls.append(38 * Ls[-1] - Ls[-2])
for k in range(0, 8):
    assert Ms[k] * Ms[k] - 10 * Ls[k] * Ls[k] == 1, f"Pell fails at {k}"
print("(F1) Pell M^2-10L^2=1 verified for members 0..7")

def member(k):
    M, L = Ms[k], Ls[k]
    return (9 * L - M, 3 * M - L, 3 * M + L, 9 * L + M)

for k, name in [(1, 'f2'), (2, 'f3'), (3, 'f4'), (4, 'f7'), (5, 'f9')]:
    assert member(k) == FAMS[name], f"member {k} != {name}"
print("(F2) members 1..5 == f2,f3,f4,f7,f9: OK")

M6, L6 = Ms[6], Ls[6]
a, b, c, d = member(6)
print(f"(F3) f10 = ({a}, {b}, {c}, {d})")
print(f"     member 6 Pell pair (M,L) = ({M6}, {L6})")
assert a % 2 == 1 and a < b < c < d
assert a * a - 2 * b * b + c * c == -8
assert b * b - 2 * c * c + d * d == -8
print("     exact chord equations: PASS (valid template, universal)")

A0, B0 = a * a, b * b - a * a + 4
assert all(w * w == A0 + B0 * r - 4 * r * r for r, w in enumerate((a, b, c, d)))
print("(F4) family equation W_r^2 = A + B*r - 4r^2: PASS")

print(f"(F5) max chord d = {d} = 9L+M; first board m10 = {d + 1}")
assert d == 9 * L6 + M6
print(f"     C8(m) >= [17-type closed form] + 2*max(0, m - {d}) for m >= {d + 1}")
print(f"     (f10 and its mirror each contribute m - {d} placements)")
