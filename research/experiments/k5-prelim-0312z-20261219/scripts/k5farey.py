#!/usr/bin/env python3
"""k5farey.py — exact Farey sweep for conjecture C5: exact integer brute
(model brute_WD_int, equals the true integer point brute by calibration)
vs the certified interval criterion t in (a1,b1) union (a2,b2).

Zones (from k5bounds.py, Sturm-certified unique irrational roots, width<1e-9):
  a1 in (1.464136777038, 1.464136777679)
  b1 in (1.518197553232, 1.518197553995)
  a2 in (2.690453407176, 2.690453408097)
  b2 in (2.792852486178, 2.792852487000)
No rational t can lie inside a zone (rational roots certified absent).
"""
import sys, json, math, time
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from k5core import brute_WD_int, DEG, PX, PY
from poly import peval

with open(__file__.rsplit('/', 1)[0] + '/k5bounds-zones.json') as f:
    _z = json.load(f)
Z = {k: (Fr(v[0]), Fr(v[1])) for (k, v) in _z.items()}

def in_failure(t):
    for (lo, hi) in Z.values():
        assert not (lo < t < hi), f"t={t} inside zone"
    return (Z['a1'][1] < t < Z['b1'][0]) or (Z['a2'][1] < t < Z['b2'][0])

def farey_points(bmax, tlo, thi):
    pts = set()
    for B in range(1, bmax + 1):
        A0 = math.floor(tlo * B) + 1
        A1 = math.floor(thi * B)
        for A in range(A0, A1 + 1):
            if math.gcd(A, B) == 1:
                t = Fr(A, B)
                if tlo < t <= thi:
                    pts.add(t)
    return sorted(pts)

def winner_check(A, B):
    """For a failure point, verify W = 2*max(x3^s, x5^s)*B^DEG (interval 1)
    or W = 2*max(x5^s, -x4^s)*B^DEG (interval 2), exactly."""
    def ev10(p):
        return sum(c * A**i * B**(DEG - i) for i, c in enumerate(p))
    x3 = ev10(PX[2 + 8 + 0])   # pid(3,1,1) = 10? no: pid(3,1,1)=2+4*2+0=10
    x4 = ev10(PX[14])          # pid(4,1,1)=2+12+0=14
    x5 = ev10(PX[18])          # pid(5,1,1)=2+16+0=18
    W, D = brute_WD_int(A, B)
    t = Fr(A, B)
    if t < Fr(2, 1):
        v = 2 * max(x3, x5)
    else:
        v = 2 * max(x5, -x4)
    return W == v and D == v

def main():
    time
    t0 = time.time()
    total = 0; fails = 0; mism = 0; wchk_bad = 0
    detail = []
    for (bmax, tlo, thi, tag) in [(24, Fr(1), Fr(8), 'B24'),
                                  (12, Fr(8), Fr(30), 'B12-large')]:
        pts = farey_points(bmax, tlo, thi)
        print(f"{tag}: {len(pts)} Farey points in ({float(tlo)},{float(thi)}]", flush=True)
        for t in pts:
            crit = in_failure(t)
            W, D = brute_WD_int(t.numerator, t.denominator)
            br = (W == D)
            total += 1
            if br: fails += 1
            if br != crit:
                mism += 1
                detail.append((str(t), br, crit))
                print(f"  MISMATCH t={t} brute={br} criterion={crit}", flush=True)
            elif br:
                ok = winner_check(t.numerator, t.denominator)
                if not ok:
                    wchk_bad += 1
                    print(f"  WINNER-BAD t={t}", flush=True)
        print(f"  running: total={total} failures={fails} mismatches={mism}", flush=True)
    print(f"FAREY DONE: {total} points, {fails} failures, {mism} mismatches, "
          f"{wchk_bad} winner-check failures, {time.time()-t0:.1f}s")
    print("K5FAREY", "OK" if (mism == 0 and wchk_bad == 0) else "FAIL")

if __name__ == '__main__':
    main()
