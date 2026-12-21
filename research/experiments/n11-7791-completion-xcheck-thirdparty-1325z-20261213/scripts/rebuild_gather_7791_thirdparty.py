#!/usr/bin/env python3
"""Independent full reconstruction of lane-output-gather-7791.txt (684 sections)
from the kit's own published consolidated raws + CSV, with no lane-container access.
Validates against published sha256 and git blob sha-1."""
import hashlib, sys

KIT = '/home/user/x7791/kit'
OUT = KIT + '/output'

def rd(p):
    with open(p, 'rb') as f:
        return f.read()

raw_gate = rd(OUT + '/raw-gate-passes.txt').decode()
raw_third = rd(OUT + '/raw-third.txt').decode()
raw_k18 = rd(OUT + '/raw-k18cal.txt').decode()
csv_text = rd(OUT + '/results-gate-7791.csv').decode()

# --- parse CSV ---
rows = {}
csv_lines = csv_text.strip('\n').split('\n')
hdr = csv_lines[0].split(',')
assert hdr == ['row','key','legal','cap','verdict','nodes','third_verdict','third_nodes','third_cap','third_pair'], hdr
for ln in csv_lines[1:]:
    p = ln.split(',')
    r = dict(zip(hdr, p))
    rows[int(r['row'])] = r
assert len(rows) == 56 and sorted(rows) == list(range(2500, 2556))

# --- parse raw-gate-passes: groups of 4 prefixed lines per pass ---
gate_lines = raw_gate.split('\n')
assert gate_lines[-1] == ''
gate_lines = gate_lines[:-1]
assert len(gate_lines) == 896, len(gate_lines)
pp_files = {}   # (row, pp) -> list of 4 content lines
for i in range(0, 896, 4):
    grp = gate_lines[i:i+4]
    prefixes = set()
    for g in grp:
        pre = g.split(',', 3)
        prefixes.add((pre[0], pre[1], pre[2]))
    assert len(prefixes) == 1, (i, grp[0][:60])
    row, cap, pp = prefixes.pop()
    row = int(row[1:]); pp = int(pp[2:])
    body = [g.split(',', 3)[3] for g in grp]
    assert (row, pp) not in pp_files
    pp_files[(row, pp)] = body
assert len(pp_files) == 224

# --- parse raw-third ---
third_lines = raw_third.split('\n')
assert third_lines[-1] == ''
third_lines = third_lines[:-1]
assert len(third_lines) == 112
third_files = {}  # (row, side) -> content line
for ln in third_lines:
    p = ln.split(',', 3)
    row, cap, side = int(p[0][1:]), p[1], p[2]
    assert cap == '30000000' and side in ('A', 'B')
    assert (row, side) not in third_files
    third_files[(row, side)] = p[3]

# --- parse raw-k18cal ---
k18_lines = raw_k18.split('\n')
assert k18_lines[-1] == ''
k18_lines = k18_lines[:-1]
k18_pp = {'pp1': [], 'pp2': []}
k18_third = None
for ln in k18_lines:
    p = ln.split(',', 3)
    assert p[0] == 'k18cal' and p[1] == '15000000', ln[:50]
    if p[2] in ('pp1', 'pp2'):
        k18_pp[p[2]].append(p[3])
    elif p[2] == 'third':
        assert k18_third is None
        k18_third = p[3]
    else:
        raise AssertionError('unknown k18cal section: ' + ln[:50])
assert len(k18_pp['pp1']) == 4 and len(k18_pp['pp2']) == 4 and k18_third is not None

# --- build section map ---
sections = {}
for (row, pp), body in pp_files.items():
    sections['r%d.15000000.pp%d.out' % (row, pp)] = ('\n'.join(body) + '\n').encode()
    sections['r%d.15000000.pp%d.err' % (row, pp)] = b''
for row, r in rows.items():
    sections['r%d.done' % row] = ('%s %s %s\n' % (r['verdict'], r['nodes'], r['cap'])).encode()
    sections['r%d.third.A.30000000' % row] = (third_files[(row, 'A')] + '\n').encode()
    sections['r%d.third.B.30000000' % row] = (third_files[(row, 'B')] + '\n').encode()
    assert r['third_pair'] == 'identical', r
    sections['r%d.third.done' % row] = ('%s %s %s pair-identical\n' % (r['third_verdict'], r['third_nodes'], r['third_cap'])).encode()
sections['k18cal.gate.ok'] = b'ok\n'
sections['k18cal.pp1.out'] = ('\n'.join(k18_pp['pp1']) + '\n').encode()
sections['k18cal.pp2.out'] = ('\n'.join(k18_pp['pp2']) + '\n').encode()
sections['k18cal.pp1.err'] = b''
sections['k18cal.pp2.err'] = b''
sections['k18cal.third.txt'] = (k18_third + '\n').encode()
for f in ['lane7791.log', 'raw-gate-passes.txt', 'raw-k18cal.txt', 'raw-third.txt',
          'results-gate-7791.csv', 'verify-report-7791.txt']:
    sections[f] = rd(OUT + '/' + f)

assert len(sections) == 684, len(sections)

# --- assemble in byte-sorted order (ls -1 | sort, C locale) ---
gather = bytearray()
for name in sorted(sections):
    data = sections[name]
    gather += ('==> %s %d\n' % (name, len(data))).encode()
    gather += data

blob = bytes(gather)
sha256 = hashlib.sha256(blob).hexdigest()
blob_sha1 = hashlib.sha1(b'blob %d\0' % len(blob) + blob).hexdigest()
print('bytes=%d sections=%d' % (len(blob), len(sections)))
print('sha256=' + sha256)
print('blob_sha1=' + blob_sha1)
ok256 = sha256 == 'd205ff407396b65e5e0c589d7da13d62520289ac146316e054a40b35ce21373a'
ok1 = blob_sha1 == '30afc3b23d0e2e3b9ac84837ffa2f75ed5f22966'
print('sha256_match=%s blob_sha1_match=%s' % (ok256, ok1))
with open('/home/user/x7791/gather-rebuilt.txt', 'wb') as f:
    f.write(blob)
if not (ok256 and ok1):
    # dump per-section size mismatches vs published listing
    published = {}
    with open('/home/user/x7791/published-sizes.txt') as f:
        for ln in f:
            ln = ln.strip()
            if not ln: continue
            name, sz = ln.rsplit(' ', 1)
            published[name] = int(sz)
    mism = [(n, published.get(n), len(sections[n])) for n in sorted(sections) if published.get(n) != len(sections[n])]
    print('size mismatches: %d' % len(mism))
    for m in mism[:20]:
        print('  MISMATCH', m)
    print('order match:', sorted(sections) == sorted(published))
    sys.exit(1)
print('GATHER_FULL_BYTE_EXACT_RECONSTRUCTION=PASS')
