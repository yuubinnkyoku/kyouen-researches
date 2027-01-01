"""lead_window.py — sign structure of the lead polynomial A_{a+1}(v).

Factorized closed form:

  A_{a+1}(v) = 2 v^3 (v+1)^{a-4} - (v+1)^{a-1} - v^{a-1}
             = (v+1)^{a-4} * g(v) - v^{a-1},
  g(v) = v^3 - 3v^2 - 3v - 1.

(Check: a=42 -> A43(v) = 2v^3(v+1)^38-(v+1)^41-v^41, a=43 -> A44(v)
 matches the published lead forms.)

Consequences to verify numerically here (proofs go in the log):
  (i)  A_{a+1}(2) = -11*3^{a-4} - 2^{a-1}, A_{a+1}(3) = -10*4^{a-4} - 3^{a-1}
      — always negative.
 (ii)  g(v) > 0 iff v >= 4 (g(4) = 3, g strictly increasing for v >= 3).
(iii)  For fixed v >= 4: A > 0 iff g(v)*(1+1/v)^{a-4} > v^3, i.e.
      a > alpha*(v) = 4 + ln(v^3/g(v))/ln(1+1/v), which DECREASES to 7
      as v -> infinity — the threshold is NOT monotone in v, so the
      positive set need not be an interval in v. Map it exactly.
 (iv)  v_A(a) = min{v >= 2 : A_{a+1}(v) > 0}: exact table for a = 8..60.
  (v)  The positive set S(a) = {v : A > 0}: describe exactly for a=8..60.

Standard library only. Exact integers for signs, floats for thresholds.
"""

from math import log


def g(v):
    return v**3 - 3 * v * v - 3 * v - 1


def A(a, v):
    # A_{a+1}(v), the lead of NumL_a (L(a)); a >= 5
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)


def main():
    # sanity: published leads
    assert A(42, 3) == -10 * 4**38 - 3**41
    assert A(42, 2) == -11 * 3**38 - 2**41
    assert A(43, 3) == -10 * 4**39 - 3**42
    assert A(42, 4) == 1086557938849055368799222171  # A43(4), a=42
    assert A(43, 4) == 5437625397523735360694935559  # A44(4), a=43
    print("sanity PASS: A43/A44 published values reproduced")

    # (i) closed forms for v=2,3
    for a in range(8, 61):
        assert A(a, 2) == -11 * 3**(a - 4) - 2**(a - 1), a
        assert A(a, 3) == -10 * 4**(a - 4) - 3**(a - 1), a
    print("(i) PASS: A_{a+1}(2) = -11*3^{a-4}-2^{a-1}, A_{a+1}(3) = "
          "-10*4^{a-4}-3^{a-1} for a = 8..60 (always negative)")

    # (ii) g structure
    assert g(2) == -11 and g(3) == -10 and g(4) == 3
    for v in range(3, 300):
        assert g(v + 1) > g(v), v
    print("(ii) PASS: g(2)=-11, g(3)=-10, g(4)=3, strictly increasing "
          "for v >= 3 -> g > 0 iff v >= 4")

    # (iii) thresholds
    def alpha_star(v):
        return 4 + log(v**3 / g(v)) / log(1 + 1 / v)
    print("(iii) alpha*(v) table (decreasing to 7):")
    for v in range(4, 25):
        print("    alpha*(%2d) = %.4f  -> A > 0 iff a >= %d"
              % (v, alpha_star(v), int(alpha_star(v)) + 1))
    # verify sign-flip claim exactly on the integer grid
    for v in range(4, 80):
        thr = int(alpha_star(v)) + 1
        for a in range(8, 75):
            s = 1 if A(a, v) > 0 else 0
            expect = 1 if a >= thr else 0
            assert s == expect, ("flip mismatch", v, a, thr, alpha_star(v))
    print("(iii) PASS: sign flips exactly at a = int(alpha*(v))+1, "
          "verified v=4..79, a=8..74")

    # (iv)/(v) v_A(a) and positive set S(a)
    print("(iv) v_A(a) table (min positive v) and S(a) shape:")
    for a in range(8, 61):
        pos = [v for v in range(2, 201) if A(a, v) > 0]
        vA = pos[0]
        # contiguous from vA?
        contig = pos == list(range(pos[0], pos[-1] + 1))
        print("    a=%2d: v_A=%2d  |S|=%3d  max=%3d  contiguous=%s"
              % (a, vA, len(pos), pos[-1], contig))
    print("note: whether S(a) is an interval in v is decisive for the")
    print("lead-window claim — see the contiguous column above")


if __name__ == "__main__":
    main()
