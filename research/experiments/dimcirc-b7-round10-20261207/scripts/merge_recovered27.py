#!/usr/bin/env python3
# merge_recovered27.py — merge recovered run records (lost in the 13:52Z env reset) into the
# compiled round27 SA aggregate. Input: compile27.py output on stdin. Output: final JSON on stdout.
#
# Provenance of recovered values: the 13:52Z pre-reset compile27 aggregate (printed in the
# session record before the second env reset destroyed the pre-reset campaign27w.log /
# sweep27.log lines). Recovered runs are seed-disjoint from fresh log-preserved runs: the
# pre-reset runs' .done markers made the re-launched drivers SKIP them, so every run in the
# current logs is a genuinely fresh execution. found=false for every recovered run is
# additionally evidenced by (a) .done markers (driver touches only after node exit) and
# (b) absence of FLUSH witness files. Heuristic record (non-proof) either way.
#
# NOT recovered (values fully lost, re-run by lane9): (2,7,16) T=35 seed 121212 cold and
# (2,7,14) T=33 warm w11 sa12345/777. Next session adds them from lane9.log.
import json, sys

d = json.load(sys.stdin)
runs = d['runs']

RECOVERED_WARM = {  # (m, T): bests multiset (8 runs each: w11/w22/w33/w44 x sa12345/777)
    (10, 26): [1, 1, 1, 1, 1, 1, 2, 2],
    (10, 29): [4, 4, 4, 5, 5, 6, 6, 7],
    (11, 30): [3, 3, 4, 4, 5, 5, 5, 6],
    (12, 31): [1, 2, 2, 3, 3, 3, 4, 4],
    (13, 32): [1, 2, 2, 3, 3, 3, 3, 5],
}
RECOVERED_COLD = {  # (m, T): bests multiset (pre-reset sweep27 runs, lines lost)
    (14, 33): [1, 1, 2, 2, 3, 3],   # seeds 12345/777/31337/121212/424242/999983
    (15, 34): [1, 1, 1, 1, 2, 3],
    (16, 35): [1, 1, 3],            # seeds 12345/777/31337 (121212 value lost -> lane9)
}

def fresh_count(m, T, warm):
    return sum(1 for r in runs if r['m'] == m and r['T'] == T and bool(r['warm']) == warm)

for (m, T), bests in RECOVERED_WARM.items():
    # lane9 re-runs these 8 runs; once its log-preserved entries exist, skip the recovered copies
    n_missing = max(0, len(bests) - fresh_count(m, T, True))
    for b in bests[:n_missing]:
        runs.append({'m': m, 'T': T, 'seed': None, 'iters': 2000000,
                     'tool': 'anneal_2bm_any2.js+WARM(sum2-perfect-full-cover)',
                     'warm': 'recovered(w11/w22/w33/w44 x sa12345/777; per-run attribution lost)',
                     'found': False, 'best': b, 'output': True,
                     'close': 'recovered-post-reset', 'recovered': True,
                     'provenance': '13:52Z pre-reset compile27 aggregate; campaign27w.log lines lost in env reset'})

for (m, T), bests in RECOVERED_COLD.items():
    # (14,33)/(15,34): never re-run, fresh count stays 0 -> all 6 added.
    # (16,35): recovered seeds 12345/777/31337 never re-run either -> all 3 added; the
    # fresh entries (424242/999983, and lane9's 121212) are disjoint seeds. No guard needed.
    for b in bests:
        runs.append({'m': m, 'T': T, 'seed': None, 'iters': 2000000,
                     'tool': 'anneal_2bm_any2.js', 'warm': None,
                     'found': False, 'best': b, 'output': True,
                     'close': 'recovered-post-reset', 'recovered': True,
                     'provenance': '13:52Z pre-reset compile27 aggregate; sweep27.log lines lost in env reset'})

agg = {}
for r in runs:
    key = (r['m'], r['T'], r['tool'])
    a = agg.setdefault(key, {'runs': 0, 'found': 0, 'best': None, 'recovered_runs': 0})
    a['runs'] += 1
    if r.get('recovered'): a['recovered_runs'] += 1
    if r['found']: a['found'] += 1
    if r['best'] is not None and (a['best'] is None or r['best'] < a['best']): a['best'] = r['best']

d['runs'] = runs
d['aggregate'] = [{'m': k[0], 'T': k[1], 'tool': k[2], **v} for k, v in sorted(agg.items())]
d['recovery_note'] = (
    '13:52Z env reset destroyed the pre-reset campaign27w.log and sweep27.log lines. Runs '
    'marked recovered=true completed pre-reset (.done markers exist; no FLUSH witness files '
    'exist) with best-values preserved in the pre-reset compiled aggregate (multiset per '
    'target; per-run attribution lost). Recovered runs are seed-disjoint from the current '
    'logs (re-launched drivers skipped marked runs). lane9 (resume-safe) re-runs the 40 warm '
    'm=10..13+(2,6,10) runs and the 3 fully-lost runs ((2,7,16) s121212 cold, (2,7,14) warm '
    'w11 x2) for log-preservation; next session replaces recovered entries with lane9 values.')
json.dump(d, sys.stdout, indent=1, ensure_ascii=False)
