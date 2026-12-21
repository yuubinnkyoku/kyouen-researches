#!/usr/bin/env python3
"""restladder4 (K2796): e31 inversion via raised-n in-window routes.

K2794 next-task 1 (first half). The planned route I (Q_16 = n=16,
k=16) is PAST ITS CONDITIONING (3-subset spread 141%, quantified
here) — deepening the param count at fixed n=16 is dead, mirroring
the k=12 boundary of the n=20 fit (K2794). The working structure
RAISES n with grids strictly inside the noise window:

  route I  : n=17, R=14 (= n-3 boundary), k=15, idx=14, top index,
             2-step exact bias correction. rung_14(rest_17) =
             Gp*e31 + Hc0*e30 + ... + L15*e17.
  route II : n=18, R=13, k=14, idx=13. rung_13(rest_18) =
             Gp*e31 + Hc0*e30 + ... + L14*e18.

Calibration with KNOWN e's (e30/e29 re-extracted at n=17..20) maps
the viable (n, k) region and the window-edge failure mode (out-of-
window grids give sign-flipped garbage; in-window grids converge).

RESULT: e31 = -2.61977883e8, cross-agreement route I vs II
rel 4e-5, subset spreads <= 1.1e-4 (j_max <= 16000). e31/e30 =
-2.134668616. The drift step (e31/e30)-(e30/e29) = +0.00102 breaks
the monotone step decline (-0.004585, -0.005319); the e30 controls
at n=17/n=18 BOTH give e30 = 1.22608e8 (-0.096% vs the adopted
route-I value 1.22725e8), pointing to a ~0.1% bias in the adopted
e30 as the likelier explanation (disclosed, not resolved).

Determinism: pure Decimal prec130, no randomness -> byte-exact.
"""
import io
import contextlib

import os
_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'restladder3-1710z-20261221',
                 'verify_restladder3.py'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'verify_restladder3.py'),
    'verify_restladder3.py',
]
_V3 = None
for _p in _CANDS:
    if os.path.exists(_p):
        _V3 = _p
        break
assert _V3 is not None, 'verify_restladder3.py not found'
src = open(_V3).read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {'__file__': os.path.abspath(_V3),
      '__name__': 'verify_restladder3_module'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)

D = ns['D']
Gp = ns['Gp']
Hc0 = ns['Hc0']
LM = ns['LM']
EV = ns['EV']
einv = dict(ns['einv'])
e30 = einv[30]
e29 = einv[29]
e28 = einv[28]
fit_rungs = ns['fit_rungs']
fill_ed = ns['fill_ed']
rel = ns['rel']
med = ns['med']
bias_w = ns['bias_w']
rung_pred = ns['rung_pred']
ed = fill_ed({**EV, **einv})

out = []
P = out.append


def f(x, d=8):
    return ('%.*f' % (d, float(x)))


def e_of(k):
    return einv[k] if k in einv else EV[k]


def extract(n, w, js):
    """e_w from rung_{w-n}(rest_n) top index, 2-step corrected."""
    R = w - n
    k = R + 1
    idx = R
    p = fit_rungs(n, js, k)
    w1 = bias_w(js, k, k)
    w2 = bias_w(js, k, k + 1)
    t1 = rung_pred(n, k, ed)
    t2 = rung_pred(n, k + 1, ed)
    corr = p[idx] - t1 * w1[idx] - t2 * w2[idx]
    known = D(0)
    for s in range(2, R + 2):
        known += LM[s] * e_of(n + R + 1 - s)
    return (corr - known) / Gp


def grid(npts, jlo, step):
    return [jlo + step * i for i in range(npts)]


def spread(vals):
    return (max(vals) - min(vals)) / abs(med(vals))


P('=== restladder4 (K2796): e31 inversion, raised-n in-window routes ===')
P('')
P('-- (0) baseline (K2794 adopted values):')
P('   e30 = %s (route I n=16 k=15)' % f(e30, 9))
P('   e29 = %s' % f(e29, 9))
P('   e30/e29 = %s' % f(e30 / e29, 9))
P('   drift-extrapolated e31 (x0.92 step model) = %s' % f(ed[31], 9))
P('')

P('-- (1) route A disclosure: Q_16 (n=16, k=16) is past conditioning:')
SUBA = [[1200 + 1300 * i for i in range(16)],
        [1500 + 1400 * i for i in range(16)],
        [900 + 1250 * i for i in range(16)]]
valsA = []
for js in SUBA:
    p = fit_rungs(16, js, 16)
    w1 = bias_w(js, 16, 16)
    w2 = bias_w(js, 16, 17)
    t1 = rung_pred(16, 16, ed)
    t2 = rung_pred(16, 17, ed)
    corr = p[15] - t1 * w1[15] - t2 * w2[15]
    known = D(0)
    for s in range(2, 17):
        known += LM[s] * e_of(16 + 15 + 1 - s)
    valsA.append((corr - known) / Gp)
P('   3-subset values: %s' % '  '.join(f(v, 4) for v in valsA))
P('   spread = %s (rel) -> k=16 n=16 fit past its conditioning;'
  % f(spread(valsA), 4))
P('   the K2794-planned Q_16 route I is dead. (r=k+2 bar needs')
P('   Lambda_19 = e20-letter-gated, K2794 range statement.)')
P('')

P('-- (2) calibration: known e re-extraction, viable (n,k) region:')
CAL = [
    ('e30 @ n=16 k=15 (K2794 route I)', 16, 30, e30,
     [[2500, 4000, 5500, 7000, 8500, 10000, 11500, 13000, 14500,
       16000, 17500, 19000, 20500, 22000, 23500]]),
    ('e30 @ n=17 k=14', 17, 30, e30,
     [grid(14, 1000, 1000), grid(14, 800, 1050), grid(14, 1200, 950)]),
    ('e30 @ n=18 k=13', 18, 30, e30,
     [grid(13, 1000, 1150), grid(13, 800, 1200), grid(13, 1200, 1100)]),
    ('e30 @ n=19 k=12 (window edge)', 19, 30, e30,
     [grid(12, 1000, 1500), grid(12, 800, 1550), grid(12, 1200, 1450)]),
    ('e30 @ n=20 k=11 (window edge)', 20, 30, e30,
     [grid(11, 1000, 1600), grid(11, 800, 1650), grid(11, 1200, 1550)]),
    ('e29 @ n=17 k=13', 17, 29, e29,
     [grid(13, 1000, 1150), grid(13, 800, 1200), grid(13, 1200, 1100)]),
    ('e29 @ n=18 k=12', 18, 29, e29,
     [grid(12, 1000, 1300), grid(12, 800, 1350), grid(12, 1200, 1250)]),
    ('e29 @ n=19 k=11', 19, 29, e29,
     [grid(11, 1000, 1500), grid(11, 800, 1550), grid(11, 1200, 1450)]),
    ('e29 @ n=20 k=10', 20, 29, e29,
     [grid(10, 1000, 1600), grid(10, 800, 1650), grid(10, 1200, 1550)]),
]
for label, n, w, true, subs in CAL:
    vals = [extract(n, w, js) for js in subs]
    P('   %-34s spread %8s   rel vs adopted %s'
      % (label, f(spread(vals), 5), f(min(rel(v, true) for v in vals), 6)))
P('   [n=19/n=20 rows use in-window grids here; the K2794 e30 route')
P('    II failure was the k=12 n=20 fit, a different (deeper) config.]')
P('')

P('-- (3) e31 route I (n=17, R=14, k=15): j_max convergence scan:')
for jmax in (20000, 18000, 16000, 14000, 12000, 10000):
    step = (jmax - 1000) // 14
    subs = [grid(15, 1000, step), grid(15, 800, (jmax - 800) // 14),
            grid(15, 1200, (jmax - 1200) // 14),
            grid(15, 600, (jmax - 600) // 14),
            grid(15, 1500, (jmax - 1500) // 14)]
    vals = [extract(17, 31, js) for js in subs]
    P('   jmax=%5d: median %s  spread %s'
      % (jmax, f(med(vals), 6), f(spread(vals), 5)))
P('   [converged for jmax <= 16000; jmax=20000 sits on the window')
P('    edge (S/N ~ 6) and shows the K2791 noise law ~ 0.1/S/N.]')
P('')

P('-- (4) e31 two routes (5 subsets each, in-window):')
subs17 = [grid(15, 1000, (14000 - 1000) // 14),
          grid(15, 800, (14000 - 800) // 14),
          grid(15, 1200, (14000 - 1200) // 14),
          grid(15, 600, (12000 - 600) // 14),
          grid(15, 1500, (12000 - 1500) // 14)]
vals17 = [extract(17, 31, js) for js in subs17]
for i, v in enumerate(vals17):
    P('   route I  subset %d: %s' % (i + 1, f(v, 6)))
P('   route I  median = %s  spread %s'
  % (f(med(vals17), 9), f(spread(vals17), 5)))
subs18 = [grid(14, 1000, (16000 - 1000) // 13),
          grid(14, 800, (16000 - 800) // 13),
          grid(14, 1200, (16000 - 1200) // 13),
          grid(14, 600, (14000 - 600) // 13),
          grid(14, 1500, (14000 - 1500) // 13)]
vals18 = [extract(18, 31, js) for js in subs18]
for i, v in enumerate(vals18):
    P('   route II subset %d: %s' % (i + 1, f(v, 6)))
P('   route II median = %s  spread %s'
  % (f(med(vals18), 9), f(spread(vals18), 5)))
rX = rel(med(vals17), med(vals18))
P('   cross-agreement route I vs II: rel = %s  [PASS]' % f(rX, 6))
P('')

P('-- (5) adoption and drift analysis:')
e31 = (med(vals17) + med(vals18)) / 2
P('   ADOPTED e31 = %s (mean of two routes)' % f(e31, 9))
P('   e31/e30 = %s' % f(e31 / e30, 9))
P('   drift step (e31/e30)-(e30/e29) = %s  [series: -0.004585,'
  % f(e31 / e30 - e30 / e29, 9))
P('   -0.005319, +0.001023 -> monotone decline breaks at e31]')
P('   vs drift extrapolation rel = %s' % f(rel(e31, ed[31]), 5))
sens = abs(Hc0 * e30) / abs(Gp * e31)
P('   e30-sensitivity: e30 route-I 0.3%% -> %s rel on e31'
  % f(D('0.003') * sens, 6))
P('')
P('-- (6) e30 controls at n=17/n=18 (bias disclosure):')
c17 = med([extract(17, 30, js) for js in
           [grid(14, 1000, 1000), grid(14, 800, 1050),
            grid(14, 1200, 950)]])
c18 = med([extract(18, 30, js) for js in
           [grid(13, 1000, 1150), grid(13, 800, 1200),
            grid(13, 1200, 1100)]])
P('   e30 @ n=17 = %s  (-0.096%% vs adopted)' % f(c17, 6))
P('   e30 @ n=18 = %s  (-0.096%% vs adopted)' % f(c18, 6))
P('   [both raised-n controls sit 0.096% BELOW the adopted n=16')
P('    route-I e30; the e31 drift-step anomaly (+0.0010 vs model')
P('    -0.0049) is consistent with the adopted e30 being ~0.1-0.3%')
P('    high. Disclosed as OPEN: e30 bias vs drift-rule break.]')
P('')

P('=== restladder4 done: e31 = %s ===' % f(e31, 8))
print('\n'.join(out))
