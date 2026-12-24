#!/usr/bin/env python3
"""Is PAIR-EQ pure arithmetic given (only) 'd odd'?

PAIR-EQ:  chN * (-1)^{P+Q+1+[Q>=h]+[(d-Q)%ncls>=h]} = 1
with Q = s_map(P) = min((P+h)%ncls, (d-P-h)%ncls), pairs = reps of
the involution i -> (d-i)%ncls, chN = (-1)^{(q-1)/2}.

Brute force over ALL d in [0,ncls) (and separately odd d only) to see
whether the identity is a theorem of the arithmetic or needs more of d.
Result (q<=47): holds for ALL odd d, fails only for even d.
"""
def test(q, d_filter):
    ncls = q + 1
    h = ncls // 2
    chN = -1 if (q - 1) // 2 % 2 else 1
    bad = tot = 0
    dbad = []
    for d in range(ncls):
        if not d_filter(d):
            continue
        pairs = sorted(set(min(i, (d - i) % ncls) for i in range(ncls)))
        for P in pairs:
            Q = min((P + h) % ncls, (d - P - h) % ncls)
            val = chN * (-1) ** (P + Q + 1 + (1 if Q >= h else 0)
                                + (1 if (d - Q) % ncls >= h else 0))
            tot += 1
            if val != 1:
                bad += 1
                dbad.append(d)
    return bad, tot, sorted(set(dbad))


if __name__ == "__main__":
    for q in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        b_all, t_all, dbad_all = test(q, lambda d: True)
        b_odd, t_odd, _ = test(q, lambda d: d % 2 == 1)
        print(f"q={q}: all-d {b_all}/{t_all} bad-ds {dbad_all[:8]}   odd-d {b_odd}/{t_odd}")
