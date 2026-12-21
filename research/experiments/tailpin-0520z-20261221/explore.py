#!/usr/bin/env python3
# Float exploration for the tailpin design: margins M_C(k) = eps(k) - eps_reqC(k),
# M_S(k) = eps(k) - eps_reqS(k), allowed interval widths, FAR threshold A(j).
import math, sys

PI = math.pi

def tLo(j, k):
    u = PI / (4 * k - 3)
    return math.cos(2 * u - PI / 4) + 2 * math.sin((j + 2) * u + PI / 4) * math.sin((2 * j + 1) * u / 2)

def eps_lo(j, k):
    return math.acos(min(1.0, tLo(j, k)))

def explore(j, Klo, Cstar, Sstar):
    kStart = Klo + 2
    print(f"=== j={j} K_lo'={Klo} C*={Cstar} S*={Sstar} kStart={kStart}")
    # margins at sample points
    for k in [kStart, kStart + 100, kStart + 10000, Klo + 1000000, Klo + 3000000,
              Klo + 6000000, Klo + 9457121, 2 * kStart, 50000000, 200000000]:
        if k < kStart: continue
        e = eps_lo(j, k)
        eC = 2 * PI * (k - Cstar) / (4 * k - 3) - PI / 4
        eS = PI / 4 - 2 * PI * Sstar / (4 * k - 3)
        wC = (e - eC) * (4 * k - 3) / (2 * PI)   # allowed width (c-side, b=a+w)
        print(f"k={k:>12} eps={e:.6f} eps_reqC={eC:.6f} M_C={e-eC:+.6f} wC={wC:>12.1f}  eps_reqS={eS:.6f} M_S={e-eS:+.6f}")
    # FAR threshold A: smallest A>=kStart with dhat(A)<=pi/4 and far conditions
    Y = (4 * j + 5) / 2
    def dhat(k):
        u = PI / (4 * k - 3)
        return 4 * u + 2 * Y * u + Y * u * u
    def chat(A):
        return PI * (1 + (4 * j + 5) / 4) * (1 + 3 / (4 * A - 3)) + (4 * j + 5) ** 2 * PI ** 2 * A / (4 * (4 * A - 3) ** 2)
    A = kStart
    while True:
        okd = dhat(A) <= PI / 4
        ch = chat(A)
        okc = Cstar >= 0.75 + 2 * ch / PI
        oks = Sstar >= 2 * ch / PI
        if okd and okc and oks:
            break
        A += max(1, A // 1000)
        if A > 10 ** 12: print("A not found"); return
    print(f"FAR A={A} dhat(A)={dhat(A):.6f} chat={chat(A):.3f} 2chat/pi={2*ch/PI:.1f} C*-0.75={Cstar-0.75} S*={Sstar}")
    # simulate the recursive certified covering: greedy from kStart, take max width
    # with safety factor 0.5 on wC (c-side) and check s-side too
    k = kStart
    n = 0
    splits = 0
    while k < A:
        e = eps_lo(j, k)
        wC = 0.5 * (e - (2 * PI * (k - Cstar) / (4 * k - 3) - PI / 4)) * (4 * k - 3) / (2 * PI)
        # s-side: b <= pi*S*/(2*(pi/4-eps)) + 0.75 if eps < pi/4 else unbounded
        if e < PI / 4:
            wS = 0.5 * (PI * Sstar / (2 * (PI / 4 - e)) + 0.75 - k)
        else:
            wS = A - k
        w = max(1, min(wC, wS, A - k))
        b = min(A, k + w)
        # verify the certified conditions hold on [k, b] in float
        eC = 2 * PI * (b - Cstar) / (4 * k - 3) - PI / 4
        eS = PI / 4 - 2 * PI * Sstar / (4 * b - 3)
        if e < eC or (e < eS and 4 * b - 3 <= 8 * Sstar + 3 is False and eS > 0):
            print(f"  FAIL at k={k} b={b} e={e} eC={eC} eS={eS}")
            splits += 1
            w = max(1, w // 2)
            b = min(A, k + w)
        k = b
        n += 1
    print(f"pointwise intervals ~{n} (safety 0.5), manual splits {splits}, range [{kStart},{A}]")

explore(2781506, 12193533, 6096767, 6096768)
explore(52404, 229734, 114868, 114868)
