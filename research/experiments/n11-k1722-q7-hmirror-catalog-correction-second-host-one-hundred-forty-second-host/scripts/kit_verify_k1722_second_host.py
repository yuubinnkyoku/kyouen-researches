#!/usr/bin/env python3
"""Kit verification: second-host reproduction of four-row-q7-hmirror-catalog-correction-20261205.

Re-runs all 81 invocations of scripts/verify_m74_extension.js (sha256-pinned)
and compares against the published outputs:
  - catalog/wall/family3/incidence: byte-identical (sha256 vs MANIFEST pins)
  - pairfix/smallsum/sample jsonl: identical after removing the wall-clock
    "ms" field (the only nondeterministic field; RNG is seeded mulberry32)

Negative controls (tamper detection) run against the comparison logic.
Fail-hard: exits 1 on any failure. Deterministic output for byte-comparison
of two runs (timings are printed to stderr only).
"""
import hashlib
import json
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, 'verify_m74_extension.js')
PUB = os.path.join(HERE, 'published')

# ---- pins from the published experiment MANIFEST-sha256 (commit d8480712) ----
SCRIPT_SHA = 'e422d019f3a836a60369b17835be322f56de56d79608c2fca632f3d9b1707117'
PUB_SHA = {
    'catalog.json':    '4f678cb244dfd0a5918418f9946aa93213a0e92db42be0d9b0ceb89e9abf3d71',
    'pairfix.jsonl':   '4fec7f7edf883300b1f3b4263876e938b6d7b8d76045830642842e7999963096',
    'smallsum_s3.jsonl': '6cfb8887c9c8e67941192991de9f5b2ba8a393b01298fcfa722a89858ea72591',
    'smallsum_s4.jsonl': '04bda4bd6250ef51f1672f8c7751888949f9188f605a2c560e855b13283abc68',
    'sample_s1.jsonl': 'ec7707ec1b2df54d6d379f7cc3a51db9abb33e7e78063b2982b1eb3b979b3b8e',
    'sample_s2.jsonl': '015896b192cd1d6bfd8a2ac8706f17f423a6de36b275ca9b0a2d5bd4a2b5ab70',
    'wall.json':       '7d878cf3393bbfd5f0c29a88e70efc7d90ac782d78b1bce0a75c72e69a2a793d',
    'family3.json':    '053e7375d9dad63cac1f261eb184e8035eec7e16b0d8ae813a8928fdc881cd26',
    'incidence.json':  'a37dcaa6ad2f5682ed25be8bf69343e01bd07cec39c3b498abf63701037cc054',
}
DETERMINISTIC = ['catalog.json', 'wall.json', 'family3.json', 'incidence.json']
MS_STRIPPED = ['pairfix.jsonl', 'smallsum_s3.jsonl', 'smallsum_s4.jsonl',
               'sample_s1.jsonl', 'sample_s2.jsonl']

failures = []


def check(name, ok):
    print(('PASS' if ok else 'FAIL') + ' ' + name)
    if not ok:
        failures.append(name)


def sha256_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def run_node(args):
    p = subprocess.run(['node', SCRIPT] + args, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError('node failed: %s -> rc=%d stderr=%s' % (args, p.returncode, p.stderr[:200]))
    return p.stdout


def join_lines(outputs):
    return ''.join(s.strip() + '\n' for s in outputs if s.strip())


def strip_ms_line(line):
    o = json.loads(line)
    o.pop('ms', None)
    return json.dumps(o, sort_keys=True, separators=(',', ':'))


def canon_jsonl(text):
    return [strip_ms_line(l) for l in text.splitlines() if l.strip()]


# ---- 1. script sha256 ----
check('script sha256 == MANIFEST pin', sha256_file(SCRIPT) == SCRIPT_SHA)

# ---- 2. published reference sha256s ----
for f, pin in sorted(PUB_SHA.items()):
    check('published %s sha256' % f, sha256_file(os.path.join(PUB, f)) == pin)

# ---- 3. live re-execution of all 81 commands ----
rerun = {}
rerun['catalog.json'] = run_node(['catalog'])
rerun['wall.json'] = run_node(['wall'])
rerun['family3.json'] = run_node(['family3'])
rerun['incidence.json'] = run_node(['incidence'])
rerun['pairfix.jsonl'] = join_lines([run_node(['pairfix', str(m)]) for m in range(68, 91)])
rerun['smallsum_s3.jsonl'] = join_lines([run_node(['smallsum', str(m), '3']) for m in range(69, 91)])
rerun['smallsum_s4.jsonl'] = join_lines([run_node(['smallsum', str(m), '4']) for m in (73, 74)])
rerun['sample_s1.jsonl'] = join_lines([run_node(['sample', str(m), '20000', '12345']) for m in range(69, 91)])
s2 = []
for m in (69, 73, 74, 90):
    s2.append(run_node(['sample', str(m), '20000', '777']))
    s2.append(run_node(['sample', str(m), '20000', '20261205']))
rerun['sample_s2.jsonl'] = join_lines(s2)

# ---- 4. comparison ----
for f in DETERMINISTIC:
    pub = open(os.path.join(PUB, f)).read()
    check('rerun %s byte-identical' % f, rerun[f] == pub)

for f in MS_STRIPPED:
    pub = canon_jsonl(open(os.path.join(PUB, f)).read())
    run = canon_jsonl(rerun[f])
    check('rerun %s ms-stripped identical (%d lines)' % (f, len(run)), pub == run)

# control E: raw (unstripped) comparison must differ for at least one jsonl,
# proving the ms field is genuinely wall-clock and stripping is doing real work
raw_differs = any(open(os.path.join(PUB, f)).read() != rerun[f] for f in MS_STRIPPED)
check('control E: raw outputs differ in ms only (strip is non-vacuous)', raw_differs)

# ---- 5. semantic assertions on rerun outputs ----
cat = json.loads(rerun['catalog.json'])
check('catalog allOk', cat.get('allOk') is True)
pf = [json.loads(l) for l in rerun['pairfix.jsonl'].splitlines() if l.strip()]
check('pairfix 23 rows all pointSetsEqual', len(pf) == 23 and all(r['pointSetsEqual'] for r in pf))
ss3 = [json.loads(l) for l in rerun['smallsum_s3.jsonl'].splitlines() if l.strip()]
ss4 = [json.loads(l) for l in rerun['smallsum_s4.jsonl'].splitlines() if l.strip()]
check('smallsum S=3 22 rows violations=0', len(ss3) == 22 and all(r['violations'] == 0 for r in ss3))
check('smallsum S=4 2 rows violations=0', len(ss4) == 2 and all(r['violations'] == 0 for r in ss4))
check('smallsum S=4 m=73 combos=18682672', ss4[0]['combos'] == 18682672)
check('smallsum S=4 m=74 combos=19731028', ss4[1]['combos'] == 19731028)
s1 = [json.loads(l) for l in rerun['sample_s1.jsonl'].splitlines() if l.strip()]
s2r = [json.loads(l) for l in rerun['sample_s2.jsonl'].splitlines() if l.strip()]
check('sample_s1 22 rows violations=0', len(s1) == 22 and all(r['violations'] == 0 for r in s1))
check('sample_s2 8 rows violations=0', len(s2r) == 8 and all(r['violations'] == 0 for r in s2r))
wall = json.loads(rerun['wall.json'])
check('wall allOk', wall.get('allOk') is True)
fam = json.loads(rerun['family3.json'])
check('family3 all good', all(c.get('good') is True for c in fam['checks'] if 'good' in c))
inc = json.loads(rerun['incidence.json'])
check('incidence allOk', inc.get('allOk') is True)

# ---- 6. negative controls on comparison logic ----
# A: tamper a deterministic output (count 65 -> 66 in catalog m=68)
tampered = rerun['catalog.json'].replace('"count":65', '"count":66', 1)
check('control A: catalog count tamper detected', tampered != rerun['catalog.json'] and
      tampered != open(os.path.join(PUB, 'catalog.json')).read())
# B: tamper pairfix pointSetsEqual
bad_pf = rerun['pairfix.jsonl'].replace('"pointSetsEqual":true', '"pointSetsEqual":false', 1)
check('control B: pairfix tamper detected', canon_jsonl(bad_pf) != canon_jsonl(open(os.path.join(PUB, 'pairfix.jsonl')).read()))
# C: tamper smallsum_s4 violations
bad_ss = rerun['smallsum_s4.jsonl'].replace('"violations":0', '"violations":1', 1)
check('control C: smallsum_s4 tamper detected', canon_jsonl(bad_ss) != canon_jsonl(open(os.path.join(PUB, 'smallsum_s4.jsonl')).read()))
# D: tampered script must fail sha check
bad_script = open(SCRIPT).read().replace('modeCatalog', 'modeCatalogX', 1)
check('control D: script tamper changes sha256',
      hashlib.sha256(bad_script.encode()).hexdigest() != SCRIPT_SHA)
# E2: dropping a line must be detected
trunc = canon_jsonl(rerun['pairfix.jsonl'])[:-1]
check('control E2: truncated pairfix detected (22 vs 23 lines)',
      len(trunc) == 22 and trunc != canon_jsonl(open(os.path.join(PUB, 'pairfix.jsonl')).read()))

# ---- 7. canonical sha256 of ms-stripped rerun outputs (host-independent pins) ----
print('--- canonical (ms-stripped, sorted-keys) sha256 of rerun outputs ---')
for f in sorted(MS_STRIPPED):
    c = '\n'.join(canon_jsonl(rerun[f])) + '\n'
    print('%s  %s' % (hashlib.sha256(c.encode()).hexdigest(), f))

print('FAILURES: %d' % len(failures))
sys.exit(1 if failures else 0)
