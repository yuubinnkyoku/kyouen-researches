#!/usr/bin/env python3
# b1direct.py — faithful Python port of the published b1moment.mjs
# (0200z session, research/experiments/parabola-budget0-moment-0200z-20261213/).
#
# Budget-1 moment lemma (K2226, paper): on a budget-1 board
# (k != 1 mod 4, n = (C(k,3)+k-2)/2, #ext = C(k,3)-1) saturation forces
#   sum(t^2) = 2n(n+1)(2n+1)/(3D) + 2*S^2*[k^2(k-3)^2/4 - (k-2)]/D
# with D = k^2-5k+8 and |S| <= 6n/(k(k-3)).
# If no integer S in range makes sum(t^2) an integer (or all valid S die by
# parity / range), the board is KILLED.
#
# This port replicates the published scanner's semantics exactly:
#   - direct iteration over S in [-Smax, Smax]  (O(Smax) per k)
#   - parity: sum(t^2) = S (mod 2), exact big-int
#   - range checks (minSumSq/maxSumSq ports) only when sum(t^2) < 2^53
# Usage: python3 b1direct.py <kmin> <kmax> [mode]   (mode=all|kills)
import sys

def C3(k):
    return k * (k - 1) * (k - 2) // 6

def minSumSq(k, S):
    # faithful port of b1moment.mjs minSumSq (k distinct ints, sum S, min ss)
    q = S // k  # floor division (python) matches Math.floor for negatives
    half = (k - 1) // 2
    best = None
    for off in range(-2, 3):
        start = q - half + off
        arr = [start + i for i in range(k)]
        s = sum(arr)
        d = S - s
        while d > 0:
            idx = -1
            for i in range(k - 1, -1, -1):
                if i == k - 1 or arr[i] + 1 < arr[i + 1]:
                    idx = i
                    break
            if idx < 0:
                break
            arr[idx] += 1
            d -= 1
        while d < 0:
            idx = -1
            for i in range(k):
                if i == 0 or arr[i] - 1 > arr[i - 1]:
                    idx = i
                    break
            if idx < 0:
                break
            arr[idx] -= 1
            d += 1
        if d != 0:
            continue
        ss = sum(x * x for x in arr)
        if best is None or ss < best:
            best = ss
    return best

def maxSumSq(k, S, n):
    # faithful port of b1moment.mjs maxSumSq
    arr = []
    halfk = k // 2
    for i in range(halfk):
        arr.append(-(n - i))
        arr.append(n - i)
    if k % 2 == 1:
        arr.append(0)
    arr.sort()
    s = sum(arr)
    d = S - s
    while d > 0:
        done = False
        used = set(arr)
        order = sorted(arr, key=lambda x: abs(x))
        for x in order:
            for y in range(x + 1, n + 1):
                if y not in used:
                    arr[arr.index(x)] = y
                    d -= (y - x)
                    done = True
                    break
            if done:
                break
        if not done:
            return None
    while d < 0:
        done = False
        used = set(arr)
        order = sorted(arr, key=lambda x: abs(x))
        for x in order:
            for y in range(x - 1, -n - 1, -1):
                if y not in used:
                    arr[arr.index(x)] = y
                    d += (x - y)
                    done = True
                    break
            if done:
                break
        if not done:
            return None
    return sum(x * x for x in arr)

def analyze(k):
    n = (C3(k) + k - 2) // 2
    D = k * k - 5 * k + 8
    A = (k * k * (k - 3) * (k - 3)) // 4 - (k - 2)  # integer
    N = 2 * n * (n + 1) * (2 * n + 1) // 3          # integer
    Smax = (6 * n) // (k * (k - 3))
    valid = []
    for S in range(-Smax, Smax + 1):
        num = N + 2 * A * S * S
        if num % D == 0:
            valid.append({'S': S, 'st2': num // D, 'num': num})
    survivors = []
    for v in valid:
        parOK = (v['st2'] % 2) == (v['S'] % 2)
        if not parOK:
            v['dead'] = 'parity'
            continue
        if v['st2'] < 9007199254740992:  # exact Number regime (as published)
            lo = minSumSq(k, v['S'])
            hi = maxSumSq(k, v['S'], n)
            if lo is None or hi is None:
                v['dead'] = 'range-null'
                continue
            if v['st2'] < lo:
                v['dead'] = 'below-min(%d)' % lo
                continue
            if v['st2'] > hi:
                v['dead'] = 'above-max(%d)' % hi
                continue
        survivors.append(v)
    return {'k': k, 'n': n, 'D': D, 'Smax': Smax, 'valid': valid, 'survivors': survivors}

def main():
    kmin = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
    kills = 0
    robust = 0
    for k in range(kmin, kmax + 1):
        if k < 4:
            continue
        C = C3(k)
        if (C + k - 1) % 2 == 0:
            if mode == 'all':
                print(f"k={k}: budget-0 board (k=1 mod 4) - see K2223")
            continue
        r = analyze(k)
        if not r['survivors']:
            kills += 1
            why = ('no integer S (integrality kill)' if not r['valid']
                   else 'all valid S die: ' + ' '.join(f"S={v['S']}:{v.get('dead')}" for v in r['valid']))
            print(f"k={k} n={r['n']}: MOMENT-KILL ({why})")
        else:
            robust += 1
            if mode == 'all':
                print(f"k={k} n={r['n']}: survives moment - S candidates: " +
                      ', '.join(f"S={v['S']} sumsq={v['st2']}" for v in r['survivors']))
    print(f"# b1direct: k={kmin}..{kmax} (k!=1 mod 4): moment-kills={kills} survivors={robust}")

if __name__ == '__main__':
    main()
