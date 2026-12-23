#!/usr/bin/env python3
"""Unified O(1) winner/verdict predictor for general resonance rays (k, t),
verified against the full published slim corpus (1283 records).

1115z fast-lane session, 2026-12-23. Builds on:
  K3039 (0652z)  exact diag window + minTT lemma + D_n + band-0 map (s* < 1/4)
  K3042 (0853z)  sigma-regime minTT theorem
  K3044 (0952z)  six-phase minTT table, D@2r / VFAM / R1+ families, 8 constants
  K3045 (0920z)  vertex-cluster position lattice + exact family forms (s* > 1/4)
  K3046 (1015z)  parity-free Theorem A' (exact diag window, all s* in (0,1))
  K3031 (0520z)  odd-k dip windows, T6 (odd k always NOFAIL for s* < 1/4)

Predictor (even k): from (k, t) alone, in O(1) with 60-digit decimal arithmetic:
  phi = atan(1/t),  s = (k*phi - pi)/(2*phi),  n = floor(s),  s* = s - n,
  kappa = (k/2) mod 4,  w = (kappa - n) mod 4,  u = s*/4.
  minTT = 2 sin(a2(s*) * phi)  with the six-phase a2 table (band -1: a2 = 4*sigma,
    sigma = 1 - s*).
  Candidate windows (exact closed forms, normalized by N^k):
    ZS (always): W = minTT
    D_n  (n in [1,6], s* in (0,1/4)):            W = minTT * cos(4n phi)
    F_n  (n in [0,6], s* in (1/4,1/3)):          W = 2 sin((1-s*)phi) cos((4n+1+s*)phi)
    E_n  (n in [0,6], s* in (1/4,1/2)):          W = minTT * cos((4n+2)phi)
    G_n  (n in [0,6], s* in (1/3,1/2)):          W = 2 sin((2-3s*)phi) cos((4n+2+s*)phi)
    J_n  (n in [0,6], s* in (1/2,2/3)):          W = 2 sin((3s*-1)phi) cos((4n+3-s*)phi)
    H_n  (n in [0,6], s* in (1/2,2/3)):          W = minTT * cos((4n+2+2s*)phi)
    H'_n (n in [0,6], s* in (2/3,3/4)):          W = 2 sin(s*phi) cos((4n+4-s*)phi)
    I_n  (n in [0,5], s* in (3/4,1)):            W = minTT * cos((4n+4)phi)
    Em   (n = 6,    s* in (3/4,1)):              W = minTT * cos((4n+2)phi)
    diag (always, Theorem A'):  W = 2 sin(phi) sin(pi/4 + 2 phi mu),
      mu = min_m dist(A_m - (2m+1)u, Z + 1/2),  A_m = frac((2m+1) w / 4).
  Winner = argmin; verdict FAIL-cand iff no candidate has W < minTT
  (equivalently W_best == minTT, since ZS always attains minTT).

Predictor (odd k): verdict = NOFAIL (K3031 T6, s* < 1/4); minTT model
  2 sin(max(4s*, 1-2s*) phi) as a numerical cross-check.

Usage:  python3 unified_predictor.py [--root REPO_ROOT] [--out OUT.txt]
"""

import argparse
import json
import os
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60

D0 = Decimal(0)
D1 = Decimal(1)
D2 = Decimal(2)
D3 = Decimal(3)
D4 = Decimal(4)
PI = None  # filled by machin_pi()
EPS = Decimal('1e-70')  # absolute Taylor break tolerance (Decimal never hits exact 0)


def machin_pi():
    """Pi via Machin's formula, 60-digit Decimal."""
    def atan_inv(x):
        # atan(1/x) = sum_{j>=0} (-1)^j / ((2j+1) x^{2j+1}) for integer x >= 2
        x = Decimal(x)
        x2 = x * x
        total = D0
        j = 0
        p = 1 / x
        while True:
            t = p / (2 * j + 1)
            if abs(t) < EPS:
                break
            total += t if j % 2 == 0 else -t
            p = p / x2
            j += 1
        return total
    # Machin: pi/4 = 4 atan(1/5) - atan(1/239)
    return D4 * (D4 * atan_inv(5) - atan_inv(239))


_ATAN_CACHE = {}


def atan_1t(t):
    """atan(1/t) for integer t >= 1, 60-digit Decimal (cached per t)."""
    if t in _ATAN_CACHE:
        return _ATAN_CACHE[t]
    if t == 1:
        r = PI / D4
    elif t >= 5:
        x = D1 / Decimal(t)
        x2 = x * x
        total = D0
        j = 0
        p = x
        while True:
            term = p / (2 * j + 1)
            if abs(term) < EPS:
                break
            total += term if j % 2 == 0 else -term
            p = p * x2
            j += 1
        r = total
    else:
        # atan(1/t) = pi/4 - atan((t-1)/(t+1)) for t in 2..4
        y = Decimal(t - 1) / Decimal(t + 1)
        y2 = y * y
        total = D0
        j = 0
        p = y
        while True:
            term = p / (2 * j + 1)
            if abs(term) < EPS:
                break
            total += term if j % 2 == 0 else -term
            p = p * y2
            j += 1
        r = PI / D4 - total
    _ATAN_CACHE[t] = r
    return r


def d_sin(x):
    """sin via Taylor, Decimal (|x| <~ 2)."""
    total = D0
    j = 0
    p = x
    while True:
        term = p / factorial(2 * j + 1)
        if abs(term) < EPS:
            break
        total += term if j % 2 == 0 else -term
        p = p * x * x
        j += 1
    return total


def d_cos(x):
    total = D0
    j = 0
    p = D1
    while True:
        term = p / factorial(2 * j)
        if abs(term) < EPS:
            break
        total += term if j % 2 == 0 else -term
        p = p * x * x
        j += 1
    return total


_FACT = {0: Decimal(1), 1: Decimal(1)}


def factorial(n):
    if n not in _FACT:
        _FACT[n] = Decimal(n) * factorial(n - 1)
    return _FACT[n]


def frac_bar(x):
    """Representative of x mod 1 in (-1/2, 1/2], Decimal."""
    r = x - x.to_integral_value(rounding='ROUND_FLOOR')
    if r > Decimal('0.5'):
        r -= D1
    return r


def dist_half(x):
    """dist(x, Z + 1/2) on the circle, Decimal."""
    return abs(frac_bar(x - Decimal('0.5')))


ONE_THIRD = Decimal(1) / Decimal(3)
TWO_THIRDS = Decimal(2) / Decimal(3)


def phase_of(sstar):
    """Vertex-side phase index 0..5 from s* (boundaries 1/4,1/3,1/2,2/3,3/4)."""
    if sstar < Decimal('0.25'):
        return 0
    if sstar < ONE_THIRD:
        return 1
    if sstar < Decimal('0.5'):
        return 2
    if sstar < TWO_THIRDS:
        return 3
    if sstar < Decimal('0.75'):
        return 4
    return 5


A2_TABLE = {
    0: lambda s: D4 * s,
    1: lambda s: D2 - D4 * s,
    2: lambda s: D2 * s,
    3: lambda s: D2 - D2 * s,
    4: lambda s: D4 * s - D2,
    5: lambda s: D4 - D4 * s,
}


def family_candidates(k, n, sstar, phi, minTT):
    """Existence-filtered family windows with exact W (normalized by N^k)."""
    out = []
    if n == -1 or sstar <= 0 or sstar >= 1:
        return out
    if sstar < Decimal('0.25'):
        if 1 <= n <= 6:
            out.append(('D%d' % n, minTT * d_cos(D4 * n * phi)))
        return out
    if Decimal('0.25') < sstar < ONE_THIRD and n <= 6:
        out.append(('F%d' % n, D2 * d_sin((D1 - sstar) * phi) * d_cos((D4 * n + D1 + sstar) * phi)))
    if Decimal('0.25') < sstar < Decimal('0.5') and n <= 6:
        out.append(('E%d' % n, minTT * d_cos((D4 * n + D2) * phi)))
    if ONE_THIRD < sstar < Decimal('0.5') and n <= 6:
        out.append(('G%d' % n, D2 * d_sin((D2 - D3 * sstar) * phi) * d_cos((D4 * n + D2 + sstar) * phi)))
    if Decimal('0.5') < sstar < TWO_THIRDS and n <= 6:
        out.append(('J%d' % n, D2 * d_sin((D3 * sstar - D1) * phi) * d_cos((D4 * n + D2 - sstar + D1) * phi)))
        out.append(('H%d' % n, minTT * d_cos((D4 * n + D2 + D2 * sstar) * phi)))
    if TWO_THIRDS < sstar < Decimal('0.75') and n <= 6:
        out.append(("H'%d" % n, D2 * d_sin(sstar * phi) * d_cos((D4 * n + D4 - sstar) * phi)))
    if Decimal('0.75') < sstar < D1:
        if n <= 5:
            out.append(('I%d' % n, minTT * d_cos((D4 * n + D4) * phi)))
        elif n == 6:
            out.append(('Em', minTT * d_cos((D4 * n + D2) * phi)))
    return out


def family_rungs(k, n, sstar, name):
    """Rung set of a family window (K3045 Section 4), for winner matching."""
    half = k // 2
    if name.startswith('D') and name[1:].isdigit():
        m = int(name[1:])
        return {2 * m, half - 3 * m, half + m, k - 4 * m, k}
    if name.startswith("H'"):
        return {half - 3 * n - 2, k, k - 4 * n - 3, half + n + 1, 2 * n + 2}
    if name == 'Em':
        return {k - 1, half + n, 2 * n + 1, half - 3 * n - 2, k - 4 * n - 3}
    if name.startswith('F'):
        return {half + n, k - 4 * n - 1, k, half - 3 * n - 1, 2 * n + 1}
    if name.startswith('E'):
        return {2 * n + 1, half - 3 * n - 1, half + n + 1, k - 4 * n - 2, k}
    if name.startswith('G'):
        return {k, 2 * n + 1, k - 4 * n - 2, half + n + 1, half - 3 * n - 2}
    if name.startswith('J'):
        return {k - 4 * n - 2, 2 * n + 1, k, half - 3 * n - 2, half + n + 1}
    if name.startswith('H'):
        return {k, half - 3 * n - 2, half + n + 1, k - 4 * n - 3, 2 * n + 2}
    if name.startswith('I'):
        return {k, half + n + 1, 2 * n + 2, half - 3 * n - 3, k - 4 * n - 4}
    return None


def predict(k, t):
    """Full O(1) prediction from (k, t). Returns a dict."""
    phi = atan_1t(t)
    s = (Decimal(k) * phi - PI) / (D2 * phi)
    n = int(s.to_integral_value(rounding='ROUND_FLOOR'))
    sstar = s - Decimal(n)
    kappa = (k // 2) % 4
    w = (kappa - n) % 4
    u = sstar / D4
    # minTT
    if n == -1:
        sigma = D1 - sstar
        a2 = D4 * sigma
    else:
        ph = phase_of(sstar)
        a2 = A2_TABLE[ph](sstar)
    minTT = D2 * d_sin(a2 * phi)
    # diag (Theorem A', parity-free)
    devs = []
    for m in range(4):
        A_m = (Decimal(2 * m + 1) * Decimal(w) / D4) % D1
        devs.append(dist_half(A_m - Decimal(2 * m + 1) * u))
    mu = min(devs)
    Wdiag = D2 * d_sin(phi) * d_sin(PI / D4 + D2 * phi * mu)
    # families
    fams = family_candidates(k, n, sstar, phi, minTT) if k % 2 == 0 else []
    cands = [('ZS', minTT)] + fams + [('diag', Wdiag)]
    best = min(cands, key=lambda c: c[1])
    Wbest = best[1]
    if best[0] != 'ZS' and abs(Wbest - minTT) < Decimal('1e-40'):
        # exact analytic tie W_cand = minTT (not excluded by Thm 3, which
        # covers rational event points only); flag instead of resolving
        verdict = 'TIE-AMBIGUOUS'
    else:
        verdict = 'FAIL-cand' if (Wbest >= minTT) else 'NOFAIL'
    return {
        'phi': phi, 's': s, 'n': n, 'sstar': sstar, 'kappa': kappa, 'w': w,
        'phase': phase_of(sstar) if n >= 0 else -1,
        'minTT': minTT, 'mu': mu, 'Wdiag': Wdiag,
        'fams': fams, 'winner': best[0], 'Wbest': Wbest, 'verdict': verdict,
    }


def recorded_winner(rec):
    """Recorded winner classification from the slim fields."""
    if rec['diag_beats'] and not rec['shadow_beats']:
        return 'diag'
    if rec['diag_beats'] and rec['shadow_beats']:
        return 'diag' if rec['Wdiag_over_m'] <= rec['Wshadow_over_m'] else 'shadow'
    if rec['shadow_beats']:
        return 'shadow'
    # neither beats minTT -> the shadow window is the ZS vertex straddle
    return 'ZS'


def main():
    global PI
    PI = machin_pi()
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    E = os.path.join(args.root, 'research', 'experiments')
    files = [
        ('ktpi-diag-coset-general-rays-0421z-20261223', f)
        for f in ['tscan-rays-slim.jsonl', 'sweep-16x5-slim.jsonl',
                  'sweep-38x12-slim.jsonl', 'sweep-710x226-slim.jsonl',
                  'tscan-odd-slim.jsonl', 'tscan-odd-n0-slim.jsonl']
    ] + [
        ('ktpi-odd-dip-exact-0520z-20261223', f)
        for f in ['tscan-901-1400-slim.jsonl', 'tscan-big-hits-slim.jsonl']
    ] + [
        ('sstar-hi-range-winner-map-0952z-20261223', 'hi-rays-slim.jsonl'),
    ] + [
        ('ktpi-vertex-cluster-windows-0920z-20261223', f)
        for f in ['tscan-a-broad-slim.jsonl', 'tscan-b1-slim.jsonl',
                  'tscan-b2-slim.jsonl', 'tscan-b3-slim.jsonl',
                  'tscan-b3-ediag-slim.jsonl', 'tscan-b4-slim.jsonl',
                  'tscan-c-high-slim.jsonl']
    ]
    lines = []
    tot = {'even': 0, 'odd': 0}
    agg = {'winner_ok': 0, 'winner_bad': 0, 'verdict_ok': 0, 'verdict_bad': 0,
           'minTT_bad': 0, 'Wdiag_bad': 0, 'Wbest_bad': 0}
    bad_rows = []
    ratio_devs = []
    wdiag_devs = []
    minTT_devs = []
    for kit, fn in files:
        path = os.path.join(E, kit, 'outputs', fn)
        recs = [json.loads(l) for l in open(path)]
        fok = vok = 0
        for rec in recs:
            k, t = rec['k'], rec['t']
            P = predict(k, t)
            if k % 2 == 0:
                tot['even'] += 1
                rw = recorded_winner(rec)
                pw = P['winner']
                # match predicted family name against recorded rungs
                match = None
                if pw == 'diag':
                    match = (rw == 'diag')
                elif pw == 'ZS':
                    match = (rw == 'ZS')
                else:
                    if rw == 'shadow':
                        pr = family_rungs(k, P['n'], P['sstar'], pw)
                        match = pr is not None and set(rec['shadow_rungs']) == set(pr)
                    else:
                        match = False
                vmatch = (P['verdict'] == rec['verdict_pred'])
                fok += bool(match)
                vok += vmatch
                agg['winner_ok' if match else 'winner_bad'] += 1
                agg['verdict_ok' if vmatch else 'verdict_bad'] += 1
                # numeric cross-checks
                mTT = float(P['minTT'])
                rTT = rec['minTT_over_m']
                if rTT:
                    dev = abs(mTT - rTT) / rTT
                    minTT_devs.append(dev)
                    if dev > 1e-9:
                        agg['minTT_bad'] += 1
                rWd = rec['Wdiag_over_m']
                if rWd:
                    dev = abs(float(P['Wdiag']) - rWd) / rWd
                    wdiag_devs.append(dev)
                    if dev > 1e-9:
                        agg['Wdiag_bad'] += 1
                rWb = rec['Wpred_over_m']
                if rWb:
                    dev = abs(float(P['Wbest']) - rWb) / rWb
                    ratio_devs.append(dev)
                if not match or not vmatch:
                    bad_rows.append((kit, fn, k, t, P['n'], float(P['sstar']),
                                     pw, rw, P['verdict'], rec['verdict_pred'],
                                     float(P['Wbest']) / mTT if mTT else None,
                                     rec.get('shadow_ratio')))
            else:
                tot['odd'] += 1
                vmatch = (rec['verdict_pred'] == 'NOFAIL')
                agg['verdict_ok' if vmatch else 'verdict_bad'] += 1
                fok += vmatch
                vok += vmatch
                # odd minTT cross-check: 2 sin(max(4s*, 1-2s*) phi)
                a = max(D4 * P['sstar'], D1 - D2 * P['sstar'])
                mTT = float(D2 * d_sin(a * P['phi']))
                rTT = rec['minTT_over_m']
                if rTT:
                    dev = abs(mTT - rTT) / rTT
                    minTT_devs.append(dev)
                    if dev > 1e-9:
                        agg['minTT_bad'] += 1
        lines.append('%s/%s: %d records, winner %d, verdict %d' % (kit, fn, len(recs), fok, vok))
    lines.append('')
    lines.append('TOTAL even %d odd %d' % (tot['even'], tot['odd']))
    lines.append('verdict ok/bad: %d/%d' % (agg['verdict_ok'], agg['verdict_bad']))
    lines.append('winner ok/bad: %d/%d' % (agg['winner_ok'], agg['winner_bad']))
    lines.append('minTT dev max %.3e (bad>1e-9: %d)' % (max(minTT_devs) if minTT_devs else 0, agg['minTT_bad']))
    lines.append('Wdiag dev max %.3e (bad>1e-9: %d)' % (max(wdiag_devs) if wdiag_devs else 0, agg['Wdiag_bad']))
    lines.append('Wbest dev max %.3e' % (max(ratio_devs) if ratio_devs else 0))
    lines.append('')
    lines.append('mismatch rows (kit file k t n s* pred_w rec_w pred_v rec_v pred_ratio rec_ratio):')
    for row in bad_rows:
        lines.append('  %s %s k=%d t=%d n=%d s*=%.6f pred=%s rec=%s vpred=%s vrec=%s pr=%.9f rr=%s' % row)
    report = '\n'.join(lines)
    print(report)
    if args.out:
        with open(args.out, 'w') as f:
            f.write(report + '\n')


if __name__ == '__main__':
    main()
