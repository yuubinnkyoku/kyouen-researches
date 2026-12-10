"""Geometric max-filter factor G = int_0^1 g(t) dt for the supply A(m).

Model (heuristic, theta-equidistribution of representation angles):
solutions (U,V,W) of 2V^2 = U^2 + W^2 + 8 with V <= x have (U,W) ~
sqrt(2)*V*(cos t, sin t), t uniform on [0, pi/2] (Kubota-type
equidistribution, averaged over V). The max-filter keeps solutions with
max(U,V,W) <= m-1; since max(U,W) >= sqrt(V^2-4) ~ V, the binding
constraint is max(U,W) <= m-1, i.e. sqrt(2)*V*M(t) <= m-1 with
M(t) = max(cos t, sin t). Hence

  A(m) ~ S_V(m-1) * G,   G = int_0^1 g(u) du,
  g(u) = P_t(sqrt(2)*u*M(t) <= 1)
       = 1                        (u <= 1/sqrt2)
       = 1 - (4/pi) arccos(1/(sqrt2 u))   (1/sqrt2 < u < 1)
       = 0                        (u >= 1).

Predicted A(m)/m -> (5/8)*G. The script (a) computes G numerically,
(b) brute-force verifies A/S_V -> G on all solutions with V <= 20000.
"""
import math

def g(u):
    if u <= 1.0 / math.sqrt(2): return 1.0
    if u >= 1.0: return 0.0
    return 1.0 - 4.0 * math.acos(1.0 / (math.sqrt(2) * u)) / math.pi

def main():
    N = 4000000
    G = sum(g((i + 0.5) / N) for i in range(N)) / N
    print("G = int_0^1 g =", round(G, 6))
    print("predicted A(m)/m = 5/8 * G =", round(0.625 * G, 6))
    L = 20000
    sols = []
    for V in range(1, L + 1):
        n = 2 * V * V - 8
        if n < 1: continue
        for W in range(1, math.isqrt(n) + 1):
            U2 = n - W * W
            U = math.isqrt(U2)
            if U >= 1 and U * U == U2:
                sols.append((U, V, W))
    print("solutions with V <=", L, ":", len(sols))
    for mm in [1000, 2000, 5000, 10000, 19999]:
        a = sum(1 for s in sols if max(s) <= mm)
        sv = sum(1 for s in sols if s[1] <= mm)
        print(f"m-1={mm}: A={a} S_V={sv} A/S_V={a/sv:.4f} A/m={a/(mm+1):.4f}")

if __name__ == "__main__":
    main()
