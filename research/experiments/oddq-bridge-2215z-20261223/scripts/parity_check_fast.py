"""Fast P1/P3/P4 verification for large q (23, 29, 31).

P2 (C' system-wide kill of every nonempty S) is NOT re-run here: it is
already verified for q <= 31 by the zkill DFS kit (K3078).

Row solvability is decided by a subset-mask DP over achievable sums:
  achievable[j][mask] = { sum_i (z1_i*d1 + z2_i*d2) : i in mask },
which is small because all deltas lie in {0, +-1, +-2}.

  (P1) row j alone unsolvable  <=>  tau_j notin S and |S| odd
  (P3) for even |S| every row is individually solvable (corollary of P1)
  (P4) tau : asym rep lines -> pair reps is a bijection
"""
import sys
import json
import time

sys.path.insert(0, 'scripts')
from parity_check import build


def check(q):
    t0 = time.time()
    B = build(q)
    tb = time.time() - t0
    pair_reps = B['pair_reps']; rowvals = B['rowvals']; tang = B['tang']
    reps = B['asym_rep']
    h = len(pair_reps)
    idx_of = {p: t for t, p in enumerate(pair_reps)}
    full = (1 << h) - 1
    p4_ok = (len(set(tang.values())) == len(reps)) and \
            set(tang.values()) == set(pair_reps)
    p1_ok = True
    # per row: mask DP over achievable sums
    for j in reps:
        dppair = []
        for p in pair_reps:
            d1, d2 = rowvals(j, p)
            dppair.append((d1, d2))
        # achievable sums per mask
        ach = [None] * (full + 1)
        ach[0] = {0}
        for mask in range(1, full + 1):
            low = mask & (-mask)
            prev = ach[mask ^ low]
            d1, d2 = dppair[low.bit_length() - 1]
            s = set()
            for x in prev:
                s.add(x + d1 + d2); s.add(x + d1 - d2)
                s.add(x - d1 + d2); s.add(x - d1 - d2)
            ach[mask] = s
        tj_mask = 1 << idx_of[tang[j]] if tang[j] in idx_of else 0
        for mask in range(1, full + 1):
            k = bin(mask).count('1')
            want_solvable = (mask & tj_mask) != 0 or (k % 2 == 0)
            if (0 in ach[mask]) != want_solvable:
                p1_ok = False
                print(f"  q={q} P1 FAIL j={j} mask={mask:0{h}b}")
                break
    p3_ok = p1_ok  # P3 is the even-k half of P1
    dt = time.time() - t0
    print(f"q={q}: h={h} P1(row-solvability law)={p1_ok} "
          f"P3(even=multi-row)={p3_ok} P4(tau bijection)={p4_ok} "
          f"[build {tb:.1f}s total {dt:.1f}s]")
    return {'q': q, 'h': h, 'P1': p1_ok, 'P3': p3_ok, 'P4': p4_ok,
            'build_s': round(tb, 1), 'total_s': round(dt, 1)}


def main():
    qs = [int(x) for x in sys.argv[1:]] or [23, 29, 31]
    res = [check(q) for q in qs]
    json.dump(res, open('outputs/parity_check_fast.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
