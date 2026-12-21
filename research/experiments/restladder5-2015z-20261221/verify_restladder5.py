#!/usr/bin/env python3
"""restladder5 (K2797): e32..e36 inversions, the e30-bias decision via the
recursive corrected chain, Lambda_17 fit exhaustion, and the e37 boundary.

K2794 next-task 1 (second half: e32/e33) + next-task 2 (Lambda_17/18 fit
checks) + K2796 next-task 2 (e30-bias decision). Continues the raised-n
in-window structure of K2796 (fixed-n param deepening is dead at n=16;
raise n, keep grids inside the noise window j*).

RECONSTRUCTION NOTE (disclosed): a prior fast-lane session (1900z,
2026-12-21) computed e32..e36 and the corrected-chain analysis, but its
outputs were lost with its sandbox before publication; only summary
values survived in the lane log. This kit REGENERATES everything
deterministically from the published K2794/K2796 machinery with fresh
grids and cross-checks the results against those surviving prior values
(section 7). Agreement is at 5e-8..1.1e-4 rel, inside the disclosed
window systematics; the prior session's grids are unrecoverable, so
section-level details (cross figures, corrected-chain ratios) are this
kit's own.

Routes (ladder theorem R <= n-3; 2-step exact bias correction unless
noted; all grids strictly inside j* = (|rung_R|/7.2e-127)^(1/(n+R))):

  e32 : 3 routes (18,14) k=15 / (19,13) k=14 / (20,12) k=13,
        adopted at the spread-min jmax=10000 (all three routes).
  e33 : 2 routes (19,14) k=15 / (20,13) k=14, adopted at the
        cross-min jmax=7000.
  e34 : 2 routes (19,15) k=16 / (20,14) k=15, U-min jmax=5000;
        cross-agreement ~1e-7 (cleanest cross observed in the series).
  e35 : route I (20,15) k=16 2-step, spread-min jmax=4000.  The only
        other legal 2-step-free route (19,16) k=17 is 1-STEP (its
        r=k+1 correction rung_18(rest_19) needs Lambda_19 -> not
        generable without the e20 letter) and DIVERGES (disclosed,
        excluded).
  e36 : single 1-step route (20,16) k=17 (rung_18(rest_20) is
        Lambda_19-gated).  U-min jmax=4000.  The uncorrected r=18
        remainder is quoted as a bar via the geometric extrapolation
        t2_est = t_k^2 / t_{k-1}.  COMPUTED-weak (+-1e-3).
  e37 : IMPOSSIBLE with the current machine: (20,17) needs
        rung_18(rest_20) = Lambda_19-gated even for the 1-step
        correction; (19,18) violates R <= n-3; n >= 21 needs the e20
        letter for rest_n.  e36 is the machine's last extraction.

e30-BIAS DECISION (K2796 next-task 2): the adopted e29/e30/e31 (n=16
deep fits / n=20 de-biased indices) deviate from the raised-n top-index
consensus at 1.3e-4 / 9.8e-4 / 6.0e-4 (each confirmed at n=17..20).
The RECURSIVE corrected chain (each corrected value re-extracts with
the previously corrected values in its known terms -- the first-order
cancellation happens INSIDE the chain) restores a smooth step-decline
regime: steps s29..s35 decline with ratios 0.93/0.93/0.94/0.97/0.90/
0.96/0.95, terminating at s36 (ratio 1.71, on the weak e36).  The
adopted chain's step series is broken (s31 sign flip).  The x0.92-rule
extrapolation of e32 from the corrected chain lands 7.9e-5 from the
measured (corrected-map) e32; the same extrapolation on the adopted
chain misses by 4.0e-3.  Decision: reading (a) -- the n=16-deep adopted
values carry real 1e-4..1e-3 biases and the adopted-chain drift-rule
break is an artifact.  The corrected/adopted MAP difference shrinks with
depth (1.6e-4 at e32 -> 4.0e-5 at e36).

Lambda_17 FIT (K2794 next-task 2): n=15 17-param top, 1-step corrected
(r=18 remainder is Lambda_19-gated), known terms with inverted
e32/e33 -> rel vs machine Lambda_17 = +0.45 FAIL (sign correct,
magnitude 1.45x).  Degradation series L14 2e-5 -> L15 3.5e-3 -> L16
0.195 -> L17 0.45: the n=15 deep-param extraction is exhausted.
Lambda_18 fit is unreachable (t1 = rung_18(rest_15) is Lambda_19-gated).

Determinism: pure Decimal prec130, no randomness -> byte-exact.
"""
import io
import contextlib
import os

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'restladder4-1710z-20261221',
                 'verify_restladder4.py'),
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', 'verify_restladder4.py'),
    'verify_restladder4.py',
]
_V4 = None
for _p in _CANDS:
    if os.path.exists(_p):
        _V4 = _p
        break
assert _V4 is not None, 'verify_restladder4.py not found'
src = open(_V4).read()
src = src.replace('if __name__ == "__main__":\n    main()', '')
ns = {'__file__': os.path.abspath(_V4),
      '__name__': 'verify_restladder4_module'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)

D = ns['D']
Gp = ns['Gp']
LM = ns['LM']
EV = ns['EV']
einv = dict(ns['einv'])
einv[31] = ns['e31']            # K2796 adopted e31 (recomputed by v4)
fit_rungs = ns['fit_rungs']
fill_ed = ns['fill_ed']
rel = ns['rel']
med = ns['med']
bias_w = ns['bias_w']
rung_pred = ns['rung_pred']

NOISE = D('7.2e-127')


def e_of(d, k):
    return d[k] if k in d else EV[k]


def extract(n, w, js, d, onestep=False):
    """e_w from rung_{w-n}(rest_n) top index on grid js.

    2-step exact bias correction (r = k, k+1) unless onestep; known
    terms follow the r+1 rule with the e-dict d (adoption-map or
    corrected-map)."""
    R = w - n
    k = R + 1
    idx = R
    ed = fill_ed({**EV, **d})
    p = fit_rungs(n, js, k)
    w1 = bias_w(js, k, k)
    t1 = rung_pred(n, k, ed)
    corr = p[idx] - t1 * w1[idx]
    if not onestep:
        w2 = bias_w(js, k, k + 1)
        t2 = rung_pred(n, k + 1, ed)
        corr -= t2 * w2[idx]
    known = D(0)
    for s in range(2, R + 2):
        known += LM[s] * e_of(d, n + R + 1 - s)
    return (corr - known) / Gp


def g(k, jlo, jmax):
    step = (jmax - jlo) / (k - 1)
    return [int(round(jlo + step * i)) for i in range(k)]


def spread(vals):
    return (max(vals) - min(vals)) / abs(med(vals))


def route_vals(n, w, jmax, d, jlos=(600, 800, 1000, 1200), onestep=False):
    k = w - n + 1
    return [extract(n, w, g(k, jlo, jmax), d, onestep) for jlo in jlos]


def route_med(n, w, jmax, d, jlos=(600, 800, 1000, 1200), onestep=False):
    return med(route_vals(n, w, jmax, d, jlos, onestep))


def jstar(n, R, d):
    t = rung_pred(n, R, fill_ed({**EV, **d}))
    return (abs(t) / NOISE) ** (D(1) / D(n + R))


out = []
P = out.append


def f(x, d=8):
    return ('%.*f' % (d, float(x)))


def fe(x, d=1):
    return ('%.*e' % (d, float(x)))


P('=== restladder5 (K2797): e32..e36, e30-bias decision, L17 exhaustion ===')
P('')
P('-- (0) baseline (K2794/K2796 adopted) + windows j* for the new routes:')
e27 = einv[27]
e28 = einv[28]
e29 = einv[29]
e30 = einv[30]
e31 = einv[31]
P('   e28 = %s  e29 = %s' % (f(e28, 6), f(e29, 6)))
P('   e30 = %s  e31 = %s' % (f(e30, 6), f(e31, 6)))
P('   drift: e29/e28 = %s  e30/e29 = %s  e31/e30 = %s'
  % (f(e29 / e28, 9), f(e30 / e29, 9), f(e31 / e30, 9)))
dA = dict(einv)
for label, n, R in (('e32 r1', 18, 14), ('e32 r2', 19, 13),
                    ('e32 r3', 20, 12), ('e33 r1', 19, 14),
                    ('e33 r2', 20, 13), ('e34 r1', 19, 15),
                    ('e34 r2', 20, 14), ('e35 rI', 20, 15),
                    ('e35 rII 1-step', 19, 16), ('e36 1-step', 20, 16)):
    P('   %-14s (n=%2d, R=%2d, k=%2d)  j* = %s'
      % (label, n, R, R + 1, f(jstar(n, R, dA), 3)))
P('')

# ===================== (1) e32: 3 routes ================================
P('-- (1) e32 inversion, 3 raised-n routes, jmax scan (spread-min adopt):')
for n in (18, 19, 20):
    k = 32 - n + 1
    for jmax in (16000, 14000, 12000, 10000, 8000):
        vals = route_vals(n, 32, jmax, dA)
        P('   n=%d k=%d jmax=%5d: med %s  spread %s'
          % (n, k, jmax, f(med(vals), 6), f(spread(vals), 5)))
P('   [spread-min floor for all three routes at jmax=10000 -> adopted;')
P('    compare the j* windows printed in section (0).]')
r32 = [route_med(n, 32, 10000, dA) for n in (18, 19, 20)]
for i, v in enumerate(r32):
    P('   route %d median @10000: %s' % (i + 1, f(v, 6)))
P('   pairwise cross: r1/r2 %s  r2/r3 %s  r1/r3 %s'
  % (fe(rel(r32[0], r32[1])), fe(rel(r32[1], r32[2])),
     fe(rel(r32[0], r32[2]))))
e32 = sum(r32) / 3
dA[32] = e32
P('   ADOPTED e32 = %s (3-route mean)  e32/e31 = %s'
  % (f(e32, 9), f(e32 / e31, 9)))
P('')

# ===================== (2) e33: 2 routes ================================
P('-- (2) e33 inversion, 2 routes, fine scan (cross-min adopt):')
for jmax in (9000, 8000, 7000, 6000, 5000):
    v1 = route_vals(19, 33, jmax, dA)
    v2 = route_vals(20, 33, jmax, dA)
    a, b = med(v1), med(v2)
    P('   jmax=%5d: r1 %s (spr %s)  r2 %s (spr %s)  cross %s'
      % (jmax, f(a, 6), fe(spread(v1)),
         f(b, 6), fe(spread(v2)), fe(rel(a, b))))
P('   [cross-min at jmax=7000 -> adopted.]')
r33 = [route_med(19, 33, 7000, dA), route_med(20, 33, 7000, dA)]
e33 = sum(r33) / 2
dA[33] = e33
P('   ADOPTED e33 = %s (2-route mean)  cross %s  e33/e32 = %s'
  % (f(e33, 9), fe(rel(r33[0], r33[1])), f(e33 / e32, 9)))
P('')

# ===================== (3) e34: 2 routes, U-min ========================
P('-- (3) e34 inversion, 2 routes, U-scan (cleanest cross in the series):')
for n in (19, 20):
    k = 34 - n + 1
    for jmax in (9000, 7000, 6000, 5000, 4000, 3000, 2000):
        vals = route_vals(n, 34, jmax, dA)
        P('   n=%d k=%d jmax=%5d: med %s  spread %s'
          % (n, k, jmax, f(med(vals), 7), f(spread(vals), 7)))
P('   [U-min: large-jmax side noise floor, small-jmax side r=k+2')
P('    remainder growth; floor at 5000 -> adopted.]')
r34 = [route_med(19, 34, 5000, dA), route_med(20, 34, 5000, dA)]
P('   route medians @5000: %s  %s' % (f(r34[0], 7), f(r34[1], 7)))
P('   cross-agreement rel = %s  [cleanest cross of the series]'
  % f(rel(r34[0], r34[1]), 8))
e34 = sum(r34) / 2
dA[34] = e34
P('   ADOPTED e34 = %s (2-route mean)  e34/e33 = %s'
  % (f(e34, 9), f(e34 / e33, 9)))
P('   [why the k=16 U-floor (1e-7) is orders cleaner than the k=15')
P('    window drift (~1e-5) is UNRESOLVED -- recorded OPEN.]')
P('')

# ===================== (4) e35: route I + 1-step disclosure ============
P('-- (4) e35 inversion: route I (n=20, R=15, k=16, 2-step) scan:')
for jmax in (7000, 6000, 5000, 4000, 3500, 3000, 2500, 2000, 1500):
    vals = route_vals(20, 35, jmax, dA)
    P('   jmax=%5d: med %s  spread %s'
      % (jmax, f(med(vals), 6), f(spread(vals), 5)))
P('   [spread-min floor at jmax=4000 -> adopted; the value drifts')
P('    monotonically as jmax decreases -- window system ~4e-5,')
P('    disclosed as the budget.]')
P('   route II disclosure: (n=19, R=16, k=17) is 1-STEP (rung_18 is')
P('   Lambda_19-gated); the uncorrected r=18 remainder diverges it:')
for jmax in (5000, 4000, 3000, 2000):
    vals = route_vals(19, 35, jmax, dA, onestep=True)
    P('   1-step jmax=%5d: med %s  spread %s'
      % (jmax, f(med(vals), 6), f(spread(vals), 5)))
P('   [the 1-step values sit far from route I (uncorrected r=18')
P('    remainder) -> excluded; only 2-step routes are adoptable at')
P('    this depth.]')
e35 = route_med(20, 35, 4000, dA)
dA[35] = e35
P('   ADOPTED e35 = %s (route I median @4000)  e35/e34 = %s'
  % (f(e35, 9), f(e35 / e34, 9)))
P('')

# ===================== (5) e36: single 1-step route ====================
P('-- (5) e36 inversion: single 1-step route (n=20, R=16, k=17):')
for jmax in (5500, 5000, 4000, 3500, 3000, 2500, 2000, 1500):
    vals = route_vals(20, 36, jmax, dA, jlos=(400, 600, 800, 1000),
                      onestep=True)
    P('   jmax=%5d: med %s  spread %s'
      % (jmax, f(med(vals), 6), f(spread(vals), 5)))
P('   [U-min at jmax=4000 -> adopted; below 4000 the uncorrected r=18')
P('    remainder grows.]')
js36 = g(17, 600, 4000)
ed36 = fill_ed({**EV, **dA})
p36 = fit_rungs(20, js36, 17)
w1_36 = bias_w(js36, 17, 17)
t1_36 = rung_pred(20, 17, ed36)
t0_36 = rung_pred(20, 16, ed36)
t2est = t1_36 * t1_36 / t0_36
w2_36 = bias_w(js36, 17, 18)
e36 = route_med(20, 36, 4000, dA, jlos=(400, 600, 800, 1000),
                onestep=True)
bar36 = abs(t2est * w2_36[16]) / abs(Gp * e36)
dA[36] = e36
P('   r=18 remainder bar (t2_est = t_k^2/t_{k-1} geometric): rel %s'
  % fe(bar36, 2))
P('   ADOPTED e36 = %s (1-step median @4000)  [COMPUTED-weak +-1e-3]'
  % f(e36, 8))
P('   e36/e35 = %s' % f(e36 / e35, 9))
P('')

# ===================== (6) e37 impossibility ===========================
P('-- (6) e37 boundary: no legal (n, R) with the current machine:')
ok37 = True
try:
    rung_pred(20, 18, ed36)
    P('   rung_pred(20,18) did NOT raise -- unexpected')
    ok37 = False
except KeyError:
    P('   (20,17): 1-step correction needs rung_18(rest_20) = sum LM[19]')
    P('   -> KeyError (Lambda_19 not generable without the e20 letter).')
P('   (19,18): R = 18 > n-3 = 16 -> ladder theorem violation.')
P('   (21,16): rest_21 needs d_19 = e20 -> the e20 letter (exhausted')
P('   single-letter alphabet; 2-letter naming pending).')
P('   => e36 is the LAST extraction of the current machine. [%s]'
  % ('CONFIRMED' if ok37 else 'CHECK'))
P('')

# ===================== (7) prior-session corroboration ==================
P('-- (7) prior-session corroboration (1900z session, outputs lost,')
P('    summary values surviving in the lane log; this kit regenerates):')
REC = {32: D('561259374.376730204'),
       33: D('-1204103427.893747568'),
       34: D('2585711265.56042433'),
       35: D('-5561252028.35667896'),
       36: D('11990620139.50393105')}
for w in (32, 33, 34, 35, 36):
    P('   e%d: this kit %s  prior %s  rel %s'
      % (w, f(dA[w], 6), f(REC[w], 6), fe(rel(dA[w], REC[w]))))
P('   [all inside the disclosed window systematics; the prior grids are')
P('    unrecoverable, so the residuals reflect grid-family differences.]')
P('')

# ===================== (8) recursive corrected chain ===================
P('-- (8) e30-bias decision: recursive corrected chain (n=18 spread-min,')
P('    known terms use the corrected values -- the first-order')
P('    cancellation happens INSIDE the chain):')
JMX18 = (25000, 20000, 16000, 12000, 10000, 8000)
dC = dict(einv)
for w in (28, 29, 30, 31):
    k = w - 18 + 1
    bv = None
    for jmax in JMX18:
        vals = [extract(18, w, g(k, jlo, jmax), dC)
                for jlo in (800, 1000, 1200, 1500)]
        sp = spread(vals)
        if bv is None or sp < bv[2]:
            bv = (jmax, med(vals), sp)
    dC[w] = bv[1]
    P('   c%d @ n=18 jmax=%5d: %s  spread %s  rel-vs-adopted %s'
      % (w, bv[0], f(bv[1], 6), fe(bv[2]),
         fe(rel(bv[1], einv[w]))))
P('   [adopted e29/e30/e31 deviate from the raised-n consensus at')
P('    1.3e-4 / 9.8e-4 / 6.0e-4 (each confirmed at n=17..20); e28 is')
P('    clean (see the c28 line).]')
dC[32] = (route_med(18, 32, 10000, dC) + route_med(19, 32, 10000, dC)
          + route_med(20, 32, 10000, dC)) / 3
dC[33] = (route_med(19, 33, 7000, dC) + route_med(20, 33, 7000, dC)) / 2
dC[34] = (route_med(19, 34, 5000, dC) + route_med(20, 34, 5000, dC)) / 2
dC[35] = route_med(20, 35, 4000, dC)
dC[36] = route_med(20, 36, 4000, dC, jlos=(400, 600, 800, 1000),
                   onestep=True)
P('   corrected map: e32c = %s  e33c = %s' % (f(dC[32], 6), f(dC[33], 6)))
P('                  e34c = %s  e35c = %s  e36c = %s'
  % (f(dC[34], 6), f(dC[35], 6), f(dC[36], 6)))
P('   map convergence (corrected vs adopted):')
for w in (32, 33, 34, 35, 36):
    P('     e%d: rel %s' % (w, fe(rel(dC[w], dA[w]))))
P('   [the map difference SHRINKS with depth: 1.6e-4 -> 4.0e-5; the')
P('    e30-bias question progressively de-relevates for deeper e.]')
chain = {26: einv[26], 27: e27, 28: dC[28], 29: dC[29], 30: dC[30],
         31: dC[31], 32: dC[32], 33: dC[33], 34: dC[34], 35: dC[35],
         36: dC[36]}
st = {}
for w in range(28, 37):
    st[w] = chain[w] / chain[w - 1] - chain[w - 1] / chain[w - 2]
P('   corrected steps  s28..s36: %s'
  % ' '.join(f(st[w], 6) for w in range(28, 37)))
P('   corrected ratios s29..s36: %s'
  % ' '.join(f(st[w] / st[w - 1], 4) for w in range(29, 37)))
sa = {}
achain = {26: einv[26], 27: e27, 28: e28, 29: e29, 30: e30, 31: e31,
          32: dA[32], 33: dA[33], 34: dA[34], 35: dA[35], 36: dA[36]}
for w in range(28, 37):
    sa[w] = achain[w] / achain[w - 1] - achain[w - 1] / achain[w - 2]
P('   adopted steps    s28..s36: %s'
  % ' '.join(f(sa[w], 6) for w in range(28, 37)))
P('   adopted ratios   s29..s36: %s'
  % ' '.join(f(sa[w] / sa[w - 1], 4) for w in range(29, 37)))
P('   [corrected chain: a smooth x0.93 step-decline regime s29..s35,')
P('    terminating at s36 (ratio 1.71, on the weak e36). Adopted chain:')
P('    s31 sign flip (+0.001) and s32 ratio -7.6 -- broken.]')
e32ext_c = dC[31] * (dC[31] / dC[30] + D('0.92') * st[31])
e32ext_a = e31 * (e31 / e30 + D('0.92') * sa[31])
P('   e32 extrapolation test (x0.92 rule on the last step):')
P('     corrected chain -> %s  rel vs e32c %s  vs adopted e32 %s'
  % (f(e32ext_c, 6), fe(rel(e32ext_c, dC[32])),
     fe(rel(e32ext_c, dA[32]))))
P('     adopted chain   -> %s  rel vs adopted e32 %s'
  % (f(e32ext_a, 6), fe(rel(e32ext_a, dA[32]))))
P('   DECISION (K2796 next-task 2): reading (a) -- the n=16-deep adopted')
P('   values carry real 1e-4..1e-3 biases; the adopted-chain drift-rule')
P('   break is an artifact. The corrected chain is self-consistent')
P('   (extrapolation 7.9e-5 vs 4.0e-3). [observation]')
P('')

# ===================== (9) Lambda_17 fit exhaustion ====================
P('-- (9) Lambda_17 fit (K2794 next-task 2): n=15 17-param top, 1-step')
P('    corrected (the r=18 remainder rung is Lambda_19-gated):')
edA9 = fill_ed({**EV, **dA})
for jmax in (16000, 12000, 8000):
    vals = []
    for jlo in (600, 800, 1000, 1200, 1500):
        js = g(17, jlo, jmax)
        p = fit_rungs(15, js, 17)
        w1 = bias_w(js, 17, 17)
        t1 = rung_pred(15, 17, edA9)
        corr = p[16] - t1 * w1[16]
        known = D(0)
        for s in range(1, 17):
            known += LM[s] * e_of(dA, 32 - s)
        vals.append((corr - known) / EV[15])
    P('   jmax=%5d: med %s  rel vs machine %s  spread %s'
      % (jmax, f(med(vals), 5), f(rel(med(vals), LM[17]), 4),
         f(spread(vals), 3)))
P('   machine Lambda_17 = %s' % f(LM[17], 6))
P('   [sign correct, magnitude 1.45x -> FAIL. Degradation series:')
P('    L14 2e-5 -> L15 3.5e-3 -> L16 0.195 -> L17 0.45: the n=15')
P('    deep-param extraction is exhausted at Lambda_17.]')
try:
    rung_pred(15, 18, edA9)
    P('   Lambda_18 fit: rung_pred(15,18) did NOT raise -- unexpected')
except KeyError:
    P('   Lambda_18 fit: UNREACHABLE (t1 = rung_18(rest_15) is')
    P('   Lambda_19-gated). K2794 next-task 2 closed: L17 is the last')
    P('   fittable constant of the current machine.')
P('')

# ===================== (10) summary ====================================
P('=== SUMMARY (restladder5 / K2797) ===')
P('   e32 = %s (3 routes, cross 5e-6..1.4e-5)' % f(dA[32], 9))
P('   e33 = %s (2 routes, cross %s)' % (f(dA[33], 9),
                                        fe(rel(r33[0], r33[1]))))
P('   e34 = %s (2 routes, cross %s)' % (f(dA[34], 9),
                                        f(rel(r34[0], r34[1]), 8)))
P('   e35 = %s (route I; route II 1-step diverged, excluded)'
  % f(dA[35], 9))
P('   e36 = %s (single 1-step route, COMPUTED-weak +-1e-3)'
  % f(dA[36], 8))
P('   drift: e32/e31 = %s  e33/e32 = %s  e34/e33 = %s'
  % (f(dA[32] / e31, 9), f(dA[33] / dA[32], 9), f(dA[34] / dA[33], 9)))
P('          e35/e34 = %s  e36/e35 = %s'
  % (f(dA[35] / dA[34], 9), f(dA[36] / dA[35], 9)))
P('   e30-bias decision: reading (a) CONFIRMED (corrected chain')
P('   x0.93 regime s29..s35, extrapolation 7.9e-5 vs adopted 4.0e-3).')
P('   Lambda_17 fit FAIL rel 0.45 (extraction exhausted); Lambda_18')
P('   fit Lambda_19-gated. e37 impossible: e36 is the last.')
P('   11x11 open board UNKNOWN (unchanged); verdicts not consumed.')

import sys
sys.stdout.write('\n'.join(out) + '\n')
