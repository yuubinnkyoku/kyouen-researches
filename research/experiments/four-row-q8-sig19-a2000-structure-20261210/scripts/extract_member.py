# Extract the full member (M, L) and chords (a,b,c,d) for the smallest new
# realized slope (A,B)=(1161,95), case 2, by direct big-int CF reconstruction.
import sys
from math import isqrt
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from sig19_slope_solver import family_coeffs, scan_slope

A, B, case = 1161, 95, 2
P, Q = family_coeffs(A, B, case)
pr = scan_slope(A, B, case)
assert pr["verdict"] == "found", pr
kind, ipos, t, lam, val = pr["found"]
N = 8 * Q
Dt = 81 * P * Q
a0 = isqrt(Dt)
m1, d1 = a0, Dt - a0 * a0
a1 = (a0 + m1) // d1
m, d, a = m1, d1, a1
p_im2, p_im1 = 1, a0
q_im2, q_im1 = 0, 1
i = 1
while True:
    if kind == "conv" and i == ipos:
        Pc, Qc = p_im1, q_im1
        break
    if kind == "semiconv" and i == ipos:
        Pc, Qc = p_im2 + t * p_im1, q_im2 + t * q_im1
        break
    ai = a
    m_n = d * ai - m
    d_n = (Dt - m_n * m_n) // d
    a_n = (a0 + m_n) // d_n
    m, d, a = m_n, d_n, a_n
    p_i = ai * p_im1 + p_im2
    q_i = ai * q_im1 + q_im2
    p_im2, p_im1 = p_im1, p_i
    q_im2, q_im1 = q_im1, q_i
    i += 1
X = lam * Pc
Y = lam * Qc
assert X * X - Dt * Y * Y == N
M = X // Q
L = 9 * Y
g = 3
a_ = A * L - (3 // g) * B * M
b_ = (A // g) * M - B * L
c_ = (A // g) * M + B * L
d_ = A * L + (3 // g) * B * M
assert Q * M * M - P * L * L == 8
assert (a_*a_ - 2*b_*b_ + c_*c_ == -8) and (b_*b_ - 2*c_*c_ + d_*d_ == -8)
assert (a_*a_ % 27, b_*b_ % 27, c_*c_ % 27, d_*d_ % 27) == (19, 0, 0, 19)
with open("member_1161_95.txt", "w") as f:
    f.write(f"# Smallest newly realized member, slope (A,B)=(1161,95), case 2 (A=27*43, A'=43).\n")
    f.write(f"# CF match: kind={kind} ipos={ipos} t={t} lam={lam} val={val}\n")
    f.write(f"# family: P={P} Q={Q}, Q*M^2 - P*L^2 = 8 (verified), 9|L (verified)\n")
    f.write(f"# signature (a^2,b^2,c^2,d^2) mod 27 = (19,0,0,19) (verified), chords verified\n")
    f.write(f"M ({len(str(M))} digits) =\n{M}\n")
    f.write(f"L ({len(str(L))} digits) =\n{L}\n")
    f.write(f"a ({len(str(a_))} digits) =\n{a_}\n")
    f.write(f"b ({len(str(b_))} digits) =\n{b_}\n")
    f.write(f"c ({len(str(c_))} digits) =\n{c_}\n")
    f.write(f"d ({len(str(d_))} digits) =\n{d_}\n")
print("digits:", len(str(M)), len(str(L)), len(str(a_)), len(str(b_)), len(str(c_)), len(str(d_)))
print("M =", M)
