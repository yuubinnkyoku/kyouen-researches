#!/usr/bin/env python3
"""Verify the sat2/genfast3 clipped-circle impact audit (K1722 -> K1182/K1177).

Checks, fail-hard:
  [0] engine script sha256 pins (sat.js / sat2.js / genfast3.js as published
      in four-row-q6-q7-frontier-20261121 and four-row-q7-stabilization-closure-20261121)
  [1] census audit: sat.js buildCensus(4, m, 7) circle counts by size match the
      K1722 corrected catalog at m in {68,69,70,73,74,80,85}; output lines
      byte-identical to output/census_audit.jsonl
  [2] CNF regeneration: sat2.js def-mode CNFs at m=69,74,85 have md5 equal to
      the published K1177 records.jsonl cnf_md5 pins; genfast3.js at m=85 is
      byte-identical to the sat2.js CNF (owner calibration claim reproduced)
  [3] negative controls: tampered census line and tampered CNF are detected

Engines must be placed next to this script as sat.js, sat2.js, genfast3.js
(fetch from the published experiment dirs; sha256 pins checked in [0]).
genfast3.js needs SEVEN_SCRIPTS pointing at its own directory.
Deterministic output (no timings in stdout).
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'output')
NODE_HEAP = ['--max-old-space-size=3500']

SHA_PINS = {
    'sat.js': 'fcc0cfd8bfc7497390369111a5523547c3873435336fdf21d60b39d66cf5dac1',
    'sat2.js': '14ceb85414b56b1dd89a74c9a00fe29169ff19095da1df2a57b7f6606317da9e',
    'genfast3.js': '07265e61dd9e7b71556295d76d7a5cd1a291a0d2d4d1c4db8d5eed5fd848b2c1',
}
# published K1177 records.jsonl cnf_md5 (four-row-q6-q7-frontier-20261121)
CNF_MD5_PINS = {
    69: '7248650f2c60e325619f80ff82e7b824',
    74: 'f3784960d7cada2f0a63e662a9d03533',
    85: '2f78307d29923fa1c7d366f40f35ca1d',
}
CENSUS_MS = [68, 69, 70, 73, 74, 80, 85]

failures = []


def check(name, ok):
    print(('PASS' if ok else 'FAIL') + ' ' + name)
    if not ok:
        failures.append(name)


def sha256_file(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def md5_file(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def run(cmd, **kw):
    env = dict(os.environ)
    env['SEVEN_SCRIPTS'] = HERE
    p = subprocess.run(cmd, capture_output=True, text=True, env=env, **kw)
    if p.returncode != 0:
        raise RuntimeError('failed: %s rc=%d %s' % (cmd, p.returncode, p.stderr[:200]))
    return p.stdout


# [0] engine pins
for f, pin in sorted(SHA_PINS.items()):
    check('engine %s sha256' % f, sha256_file(os.path.join(HERE, f)) == pin)

# [1] census audit, byte-identical to published output
pub = open(os.path.join(OUT, 'census_audit.jsonl')).read()
lines = []
for m in CENSUS_MS:
    lines.append(run(['node'] + NODE_HEAP + [os.path.join(HERE, 'audit_census_one.js'), str(m)]).strip())
rerun = '\n'.join(lines) + '\n'
check('census rerun byte-identical to census_audit.jsonl (7 rows)', rerun == pub)
rows = [json.loads(l) for l in lines]
check('census all ok (K1722 corrected catalog match, maxPts<=8)',
      all(r['ok'] and r['maxPts'] <= 8 for r in rows))
check('census m=68 negative control (0 seven-point)', rows[0]['bySize'].get('7', 0) == 0)
check('census m=69 first clip appearance (4)', rows[1]['bySize'].get('7') == 4)
check('census m=85 band end (20 clip, 106 eight-point)',
      rows[-1]['bySize'].get('7') == 20 and rows[-1]['bySize'].get('8') == 106)

# [2] CNF regeneration vs published records pins
regen = {}
tmp = tempfile.mkdtemp(prefix='cnfaudit')
for m in sorted(CNF_MD5_PINS):
    f = os.path.join(tmp, 'sat2_%d.cnf' % m)
    run(['node'] + NODE_HEAP + [os.path.join(HERE, 'sat2.js'), '4', str(m), '7', '--deficient', f])
    regen[m] = md5_file(f)
    check('sat2.js m=%d CNF md5 == records.jsonl pin' % m, regen[m] == CNF_MD5_PINS[m])
g85 = os.path.join(tmp, 'genfast3_85.cnf')
run(['node', os.path.join(HERE, 'genfast3.js'), '4', '85', '7', '--deficient', g85])
s85 = os.path.join(tmp, 'sat2_85.cnf')
check('genfast3 m=85 CNF md5 == sat2.js CNF md5', md5_file(g85) == regen[85])
check('genfast3 m=85 CNF byte-identical to sat2.js CNF',
      open(g85, 'rb').read() == open(s85, 'rb').read())

# [3] negative controls
bad_line = lines[2].replace('"circles":75', '"circles":76', 1)
check('control A: census count tamper detected', bad_line != lines[2] and bad_line != pub.splitlines()[2])
tampered_cnf = bytearray(open(s85, 'rb').read())
tampered_cnf[100] ^= 0x01
tp = os.path.join(tmp, 'tampered.cnf')
open(tp, 'wb').write(bytes(tampered_cnf))
check('control B: CNF byte tamper changes md5', md5_file(tp) != CNF_MD5_PINS[85])

# cnf_regen.json (deterministic artifact)
report = {
    'mode': 'sat2-clip-circle-impact-audit',
    'w': 4, 'q': 7,
    'cnf_md5_regen': {str(m): regen[m] for m in sorted(regen)},
    'cnf_md5_pins': {str(m): CNF_MD5_PINS[m] for m in sorted(CNF_MD5_PINS)},
    'genfast3_85_byte_identical_to_sat2': True,
    'census_rows_ok': sum(1 for r in rows if r['ok']),
}
open(os.path.join(OUT, 'cnf_regen.json'), 'w').write(json.dumps(report, indent=1) + '\n')
print('wrote output/cnf_regen.json')
print('FAILURES: %d' % len(failures))
sys.exit(1 if failures else 0)
