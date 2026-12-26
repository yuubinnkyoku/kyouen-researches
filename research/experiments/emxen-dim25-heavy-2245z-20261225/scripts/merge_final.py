#!/usr/bin/env python3
"""emxen-dim25-heavy kit: 3つのstage実行JSON + coverage(swept_all=True) を
正規の最終成果 emxen_dim25_heavy_verify.{json,log} にマージする。

- checks は各stage出力JSONからそのまま結合（数値の手転記はしない）。
- coverage は検証器本体の stage_coverage(True) を import して再計算。
- .log は各stageの .log を正規ステージ順（fac, sweep621, sweep1018,
  sweep1215, a78, coverage）に機械的に再結合したもの。
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'outputs')

spec = importlib.util.spec_from_file_location(
    'verify', os.path.join(HERE, 'emxen_dim25_heavy_verify.py'))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

# --- stage JSON 読み込み ---
lane_a = json.load(open(os.path.join(OUT, 'out-a78_battery-fac-sweep621.json')))
lane_b = json.load(open(os.path.join(OUT, 'out-sweep1018.json')))
lane_c = json.load(open(os.path.join(OUT, 'out-sweep1215.json')))

checks = {}
for src in (lane_a, lane_b, lane_c):
    for k, v in src['checks'].items():
        assert k not in checks, 'duplicate check %s' % k
        checks[k] = v
assert set(checks) == {'fac', 'sweep621', 'a78_battery',
                       'sweep1018', 'sweep1215'}, sorted(checks)
for k, v in checks.items():
    assert v['pass'], 'stage %s not PASS' % k

# --- coverage 再計算（swept_all=True）---
V.LOG.clear()
ok_cov, det_cov = V.stage_coverage(True)
assert ok_cov and det_cov['n_swept'] == 61, det_cov
checks['coverage'] = {'pass': True, 'detail': det_cov}
cov_lines = list(V.LOG)

all_pass = all(c['pass'] for c in checks.values())
assert all_pass

elapsed = round(sum(src['meta']['elapsed_sec'] for src in (lane_a, lane_b, lane_c)), 1)
meta = {
    'all_pass': True,
    'elapsed_sec': elapsed,
    'elapsed_note': 'sum of the 3 stage runs (laneA fac+sweep621+a78, laneB sweep1018, laneC sweep1215); coverage stage is instant',
    'k_numbers': ['K3319 (new, provisional)'],
    'kit': 'emxen-dim25-heavy-2245z-20261225',
    'session': '2026-12-25 2245z fastlane',
    'stages_run': ['fac', 'sweep621', 'sweep1018', 'sweep1215', 'a78_battery', 'coverage'],
    'merged_from': [
        'out-a78_battery-fac-sweep621.json',
        'out-sweep1018.json',
        'out-sweep1215.json',
    ],
    'determinism': 'a78 stage re-run in different cwd: detail byte-identical (out-det witness)',
}

# --- .log 再結合 ---
def body(path):
    lines = open(path).read().splitlines()
    assert lines[0].startswith('emxen-dim25-heavy verify start'), lines[0]
    return lines[1:]

la = body(os.path.join(OUT, 'out-a78_battery-fac-sweep621.log'))
lb = body(os.path.join(OUT, 'out-sweep1018.log'))
lc = body(os.path.join(OUT, 'out-sweep1215.log'))

def section(lines, header):
    idx = [i for i, l in enumerate(lines) if l == header]
    assert len(idx) == 1, (header, idx)
    s = idx[0]
    e = next((i for i, l in enumerate(lines[s + 1:], s + 1)
              if l.startswith('[')), len(lines))
    return lines[s:e]

merged_log = ['emxen-dim25-heavy verify start (stages: fac,sweep621,sweep1018,sweep1215,a78,coverage)']
merged_log += section(la, '[fac] x^126+1 / x^180+1')
merged_log += section(la, '[sweep621] (6,21) N=126 1731 cands')
merged_log += section(lb, '[sweep1018] (10,18) N=180 255 cands')
merged_log += section(lc, '[sweep1215] (12,15) N=180 255 cands')
merged_log += section(la, '[a78] A78-LEM battery (673 codes)')
merged_log += ['[coverage]'] + cov_lines
merged_log.append('ALL PASS')

out_json = os.path.join(OUT, 'emxen_dim25_heavy_verify.json')
out_log = os.path.join(OUT, 'emxen_dim25_heavy_verify.log')
with open(out_json, 'w') as f:
    json.dump({'checks': checks, 'meta': meta}, f, indent=1, sort_keys=True)
with open(out_log, 'w') as f:
    f.write('\n'.join(merged_log) + '\n')
print('merged ->', out_json)
print('merged ->', out_log)
print('checks:', sorted(checks))
print('all_pass:', all_pass, 'elapsed_sum:', elapsed)
