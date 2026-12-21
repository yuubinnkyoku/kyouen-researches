#!/usr/bin/env python3
"""Machine-check the ingredients of the lemmas and the closed form for the
4 x m, q=8 mu lane.

From-scratch dangerous objects (no shape-A input):
  I1: every dangerous circle has EXACTLY 8 board points (needed so that
      "S+e violates" forces |E cap C| = 1 for circles in the bijection proof),
  I2: dangerous lines are exactly the 4 rows when m>=8 and none when m<=7
      (non-horizontal lines hit <=4 of the 4 rows),
  I3: number of dangerous circles = m-3 (basis of the injection lemmas).

Injection lemmas (hand proofs, ingredients checked here):
  L-A (m<=7): every e in E is circle-witnessed (rows never block) and the
      witness map is injective  =>  |E| <= m-3.
  L-B (m>=8): every cell of a deficient row (|E cap row| > m-7) needs a
      witness circle, injectively  =>  sum of deficient-row sizes <= m-3
      =>  |E| <= (4 - #deficient rows)*(m-7) + (m-3) <= 4m-24.
  I4: L-B composition exclusion is exactly what the primary enumerator
      filters; here we verify for m=8..10 that every composition with
      total > 4m-24 is L-B-excluded (so the searched total range
      [4(m-7)+1, 4m-24] is complete), and that the searched ranges were used.
  I5: closed form mu(4,m) = min(4m, 3m+3, m+17, 28) matches every computed
      value m=1..10; the m>=11 branch is the K0077 corollary (checked
      textually in the experiment README / K item).
  I6: for m=4..7 the re-derived valid-E census satisfies max|E| = m-3
      (upper bound L-A tight).
"""
import json
from verify_witness_q8 import dangerous_objects

def main():
    data = json.load(open('output/mu4m_q8_results.json'))
    ok = True
    for m in range(1, 13):
        circs, lines = dangerous_objects(m)
        exact8 = all(len(c) == 8 for c in circs)
        nC = len(circs)
        expC = max(0, m-3)
        lines_ok = (len(lines) == (4 if m >= 8 else 0)) and all(
            all(p[1] == L[0][1] for p in L) and len(L) == m for L in lines)
        if not exact8 or nC != expC or not lines_ok:
            ok = False
        print(f"m={m}: circles={nC} (exp {expC}) exact8={exact8} lines={len(lines)} rowsOnly={lines_ok}")
    # I4: injection-bound completeness of the searched ranges
    for m in (8, 9, 10):
        lo = m - 7
        bound = 4 * m - 24
        searched = data[str(m)]['totalsSearched']
        assert searched == [4*lo+1, bound], (m, searched)
        bad = 0
        for a in range(lo, m+1):
         for b in range(lo, m+1):
          for c in range(lo, m+1):
           for d in range(lo, m+1):
            sizes = (a, b, c, d)
            total = sum(sizes)
            if sizes == (lo, lo, lo, lo): continue
            defSum = sum(s for s in sizes if s > lo)
            excluded = defSum > m - 3
            if total > bound and not excluded:
                bad += 1
        print(f"m={m}: totals>{bound} not L-B-excluded: {bad}")
        if bad: ok = False
    # I5: closed form
    def cf(m): return min(4*m, 3*m+3, m+17, 28)
    comp = {m: data[str(m)]['mu'] for m in range(1, 11)}
    match = all(cf(m) == comp[m] for m in comp)
    if not match: ok = False
    print("closed form min(4m,3m+3,m+17,28) matches m=1..10:", match)
    for m in list(range(1, 13)) + [28]:
        vals = {'4m': 4*m, '3m+3': 3*m+3, 'm+17': m+17, '28': 28}
        act = min(vals, key=vals.get)
        print(f"m={m}: mu={cf(m)} via {act}")
    # I6: m=4..7 max|E| = m-3
    sm = json.load(open('output/brute_small_py.json'))
    for m in range(4, 8):
        mx = sm[str(m)]['maxE']
        good = (mx == m-3)
        if not good: ok = False
        print(f"m={m}: maxE={mx} == m-3={m-3}: {good}")
    print("ALL_OK=%s" % ok)
    json.dump({'all_ok': ok}, open('output/check_lemma_q8.json','w'))

if __name__ == '__main__':
    main()
