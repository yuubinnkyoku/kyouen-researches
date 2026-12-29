import sys
sys.path.insert(0, '.')
from x3_prove_mt import sig, class_reps, p3c_window

# SAT set
SAT = set()
for J in range(0, 12):
    for D in range(0, 16):
        for ZR in list(range(-12, 10)) + [98, 99]:
            for B1 in (0, 1):
                for Z0 in (0, 1):
                    if class_reps(J, D, ZR, B1, Z0):
                        SAT.add((J, D, ZR, B1, Z0))
print("SAT set:", len(SAT))

def realized(b_hi, m_hi, j_hi, z_hi):
    S = set()
    for b in range(1, b_hi + 1):
        for m in range(b, m_hi + 1):
            for j in range(0, j_hi + 1):
                for z in range(0, z_hi + 1):
                    S.add(sig(m, b, j, z))
    return S

W1 = realized(12, 30, 11, 30)
W2 = realized(6, 60, 15, 40)
print("W1 realized:", len(W1), " subset of SAT:", W1 <= SAT)
print("W2 realized:", len(W2), " equals SAT:", W2 == SAT)
print("W1 subset of W2:", W1 <= W2)
