#!/usr/bin/env python3
"""window_structure_check.py — machine-check Corollaries C1/C2 of the witness-window theorem
on every failure with a recorded witness chord.

C1 (circle structure): for a failure class (type c WLOG, center (0, w0y/q0), radius sqrt(M)/q0),
every witness chord (equal-y pair, half-width b, at height y_c) satisfies:
  (i) t2' = y_c - w0y/q0 != 0  (the chord is not a diameter),
  (ii) every other window point ("single") lies strictly on the t2'-side of the chord:
       sign(q0*y_s - w0y) = sign(q0*y_c - w0y),
  (iii) |t'| >= max(b, |t2'|) for every single, where t' = y_s - w0y/q0 (scaled by q0).
C2 (parity structure): |X ∩ window| = 2 + 2k + eps with eps in {0,1}; an even-size type c/d
class has no axis point (eps = 0), hence an even-size failure needs >= 6 window points.
Type d classes are transposed first (criterion and geometry are transpose-symmetric).
"""
import json, sys
from math import isqrt
from itertools import combinations

def reps_of(M):
    out = set(); x = 0
    while x * x <= M:
        y2 = M - x * x; y = isqrt(y2)
        if y * y == y2:
            for sx in ((0,) if x == 0 else (1, -1)):
                for sy in ((0,) if y == 0 else (1, -1)):
                    out.add((x * sx, y * sy))
        x += 1
    return sorted(out)

def build_class(M, q0, w0, transpose):
    wx, wy = (-w0[0]) % q0, (-w0[1]) % q0
    zs = [z for z in reps_of(M) if z[0] % q0 == wx and z[1] % q0 == wy]
    if len(zs) < 5: return None
    pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
    if transpose: pts = [(y, x) for (x, y) in pts]
    return pts

def check_failure(M, q0, w0, chords, size):
    """w0 as given (type c) — caller transposes type d. Returns list of violations."""
    v = []
    for ch in chords:
        if ch.get('orient') != 'h':
            v.append(('orient', ch)); continue
        b = ch['b']; yc = ch['y']; x1 = ch['x1']; x2 = ch['x2']
        mx = (x1 + x2) / 2.0
        t2s = q0 * yc - w0[1]  # q0 * t2'
        if t2s == 0: v.append(('diameter-chord', ch))
        singles = []
        for (x, y) in build_class(M, q0, w0, False) or []:
            if abs(x - mx) + abs(y - yc) <= b + 1e-9:
                if (x, y) not in ((x1, yc), (x2, yc)): singles.append((x, y))
        for (x, y) in singles:
            ts = q0 * y - w0[1]
            if ts * t2s <= 0: v.append(('wrong-side', ch, (x, y)))
            if abs(ts) < max(q0 * b, abs(t2s)): v.append(('height-below-max(b,|t2|)', ch, (x, y)))
    return v

def main():
    import glob
    files = [(p, None) for p in sorted(glob.glob("outputs/outputs-wit-*.json"))]
    total = 0; checked = 0; violations = []
    even_size_failures = 0; even_window6 = 0
    for path, _ in files:
        try:
            with open(path) as fh: data = json.load(fh)
        except FileNotFoundError:
            continue
        for wit in data.get('witnesses', []):
            meta = wit['meta']; q0 = meta['q0']; M = meta['M']; w0 = meta['w0']
            size = wit.get('size')
            total += 1
            # type determination: axis classes have w0=(0,b) or (b,0); transpose if x-axis type
            transpose = (w0[0] != 0)
            w0c = (w0[1], w0[0]) if transpose else tuple(w0)
            # after transpose, chord orient flips too; normalize chords by transposing class instead
            chords = []
            for ch in wit['chords']:
                if transpose:
                    if ch['orient'] == 'v':
                        chords.append({'orient': 'h', 'x1': ch['y1'], 'x2': ch['y2'], 'y': ch['x'], 'b': ch['b'], 'cnt': ch['cnt']})
                    # 'h' chords in a transposed class stay 'h' in original orientation — check in original coords
                    else:
                        chords.append(ch)
                else:
                    chords.append(ch)
            # check 'h' chords in the (possibly transposed) type-c coordinate
            vv = []
            for ch in wit['chords']:
                if transpose:
                    if ch['orient'] == 'v':
                        c2 = {'orient': 'h', 'x1': ch['y1'], 'x2': ch['y2'], 'y': ch['x'], 'b': ch['b'], 'cnt': ch['cnt']}
                        vv += check_failure(M, q0, (w0[1], w0[0]), [c2], size)
                    else:
                        vv += check_failure(M, q0, tuple(w0), [ch], size)
                else:
                    vv += check_failure(M, q0, tuple(w0), [ch], size)
            if vv:
                violations.append({'q0': q0, 'M': M, 'w0': w0, 'violations': str(vv)[:400]})
            else:
                checked += 1
            # C2 bookkeeping
            if size is not None and size % 2 == 0:
                even_size_failures += 1
                if any(c.get('cnt', 0) >= 6 for c in wit['chords']): even_window6 += 1
    out = {"failures_with_witness": total, "c1_clean": checked, "c1_violations": len(violations),
           "violation_samples": violations[:10],
           "even_size_failures": even_size_failures, "even_with_window6": even_window6}
    with open("outputs/outputs-window-structure.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'violation_samples'}))
    if violations: print(json.dumps(violations[:3], indent=1))

if __name__ == "__main__":
    main()
