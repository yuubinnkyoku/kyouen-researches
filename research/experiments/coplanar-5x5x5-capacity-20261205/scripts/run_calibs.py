import json, subprocess, os

def run(args, env=None, timeout=250):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(['node', 'capW2.js'] + args, capture_output=True, text=True, timeout=timeout, env=e)
    return json.loads(r.stdout)

cal = {}
# search calibrations
cal['search'] = {}
for args in [('2','2','2','5'),('3','3','3','8'),('3','4','4','9'),('4','4','4','10'),('4','4','5','11'),('4','5','5','12'),('4','4','6','12')]:
    d = run(list(args) + ['search','1','400000','60000'])
    cal['search']['x'.join(args)] = {'found': d['found'], 'verify': d['verify'], 'pattern': d.get('pattern'), 'nodes': d['nodes'], 'wall_ms': d['wall_ms']}
# excl calibrations
cal['excl'] = {}
for args in [('2','2','2','6'),('3','3','3','9'),('4','4','4','11'),('4','4','5','12'),('4','4','4','12')]:
    d = run(list(args) + ['excl','1','0','80000'])
    cal['excl']['x'.join(args)] = {'found': d['found'], 'nodes': d['nodes'], 'wall_ms': d['wall_ms']}
# enum identity checks (restricted weighted == NOREP total) + EXT calibrations
cal['identity'] = {}
cal['ext'] = {}
for args in [('3','3','3','8'),('4','4','4','10'),('4','4','5','11')]:
    key = 'x'.join(args)
    restr = run(list(args) + ['enum','1','0','100000'])
    norep = run(list(args) + ['enum','1','0','100000'], {'NOREP': '1'})
    ext = run(list(args) + ['enum','1','0','100000'], {'EXT': '1'})
    ids = {}
    exts = {}
    ok = True
    for k in restr:
        if not k.startswith('result_'): continue
        w = restr[k]['weighted']; n = norep[k]['witnesses']
        ids[k] = {'restricted': restr[k]['witnesses'], 'weighted': w, 'norep': n, 'ok': w == n}
        exts[k] = ext[k]['witnesses']
        ok = ok and (w == n)
    cal['identity'][key] = {'per_pattern': ids, 'all_ok': ok}
    cal['ext'][key] = {'per_pattern_witnesses': exts, 'total': sum(exts.values()), 'ext_found': ext['found']}
# xval
cal['xval'] = {}
for cfg in [('5','5','5'),('4','4','5'),('4','5','5')]:
    d = run(list(cfg) + ['0','xval','7','3000'])
    cal['xval']['x'.join(cfg)] = {'tested': d['tested'], 'mismatch': d['mismatch'], 'accepted': d['accepted']}
json.dump(cal, open('outputs/calibrations.json', 'w'), indent=1)
print('search all found+OK:', all(v['found'] and v['verify'] == 'OK' for v in cal['search'].values()))
print('excl all not-found:', all(not v['found'] for v in cal['excl'].values()))
print('identity all ok:', all(v['all_ok'] for v in cal['identity'].values()))
print('ext totals (2/1814/349 expected):', {k: v['total'] for k, v in cal['ext'].items()}, 'none extendable:', all(not v['ext_found'] for v in cal['ext'].values()))
print('xval mismatch 0:', all(v['mismatch'] == 0 for v in cal['xval'].values()), 'total tested:', sum(v['tested'] for v in cal['xval'].values()))