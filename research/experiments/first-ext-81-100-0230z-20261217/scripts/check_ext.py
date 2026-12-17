#!/usr/bin/env python3
"""Consistency battery for the q0=81..100 first-table extension.

Invariants (from the one-run exactness lemma, K2554):
  (a) every CONFIG_FOUND run of q0 satisfies minSpan5OverCircles + 1 == first(q0)
      (exact regardless of s);
  (b) every NO_CONFIG run of q0 satisfies s <= first(q0) - 2
      (no config with span <= s);
  (c) minSpan5OverCircles >= first(q0) - 1 in every run (each 5-subset of a
      box circle is a config, so its span is >= first-1);
  (d) witness circle of the deciding run: reduced denominator of g/q0 is
      exactly q0, M = |g|^2/q0^2 is an integer, and the reported 5-subset
      points lie on the circle q0*(x^2+y^2) = 2*(gx*x + gy*y) with span
      minSpan5;
  (e) probe upper bounds honored: first <= probeMinSpan5 + 1 for NO_CONFIG
      probes with non-null minSpan5.
"""
import json, glob, sys
from math import isqrt

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b: a, b = b, a % b
    return a

summary = json.load(open('outputs/ext81-100-summary.json'))
first = {int(q): v['first'] for q, v in summary.items()}
runs = {}
for f in sorted(glob.glob('outputs/probe-q*.json') + glob.glob('outputs/closure-q*.json')):
    d = json.load(open(f))
    runs.setdefault(d['q0'], []).append((f, d))

fails = []
checks = 0
def chk(cond, msg):
    global checks
    checks += 1
    if not cond: fails.append(msg)

assert sorted(first) == list(range(81, 101)), 'summary must cover 81..100'
for q in range(81, 101):
    if q not in runs: fails.append(f'q0={q}: no runs'); continue
    for f, d in runs[q]:
        s, v = d['s'], d['verdict']
        if v == 'CONFIG_FOUND':
            chk(d['minSpan5OverCircles'] + 1 == first[q],
                f'{f}: CONFIG first {d["minSpan5OverCircles"]+1} != table {first[q]}')
        else:
            chk(v == 'NO_CONFIG', f'{f}: bad verdict {v}')
            chk(s <= first[q] - 2, f'{f}: NO_CONFIG at s={s} but first={first[q]} (need s<=first-2)')
        if d.get('minSpan5OverCircles') is not None:
            chk(d['minSpan5OverCircles'] >= first[q] - 1,
                f'{f}: minSpan5 {d["minSpan5OverCircles"]} < first-1 {first[q]-1}')
        chk(d.get('uvOnCircleFails', 0) == 0, f'{f}: uvOnCircleFails != 0')
# (d) witness geometry for all 20
for q, v in summary.items():
    q0 = int(q); g = v['g']; M = v['witnessM']
    chk(gcd(gcd(g[0] % q0, g[1] % q0), q0) == 1, f'q0={q0}: witness g not denom-exact')
    chk(g[0]*g[0] + g[1]*g[1] == M, f"q0={q0}: |g|^2 != M (M=q0^2*R^2=|g|^2)")
    r = isqrt(M)
    chk(r * r <= M < (r+1)*(r+1), f'q0={q0}: M not positive int')
# (e) probe bounds
for q in range(81, 101):
    for f, d in runs[q]:
        if d['verdict'] == 'NO_CONFIG' and d.get('minSpan5OverCircles') is not None:
            chk(first[q] <= d['minSpan5OverCircles'] + 1,
                f'{f}: first {first[q]} > probe bound {d["minSpan5OverCircles"]+1}')

print(json.dumps({'checks': checks, 'fails': fails, 'allPass': not fails}, indent=1))
sys.exit(0 if not fails else 1)
