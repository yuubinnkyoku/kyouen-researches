#!/usr/bin/env python3
"""X5R36 recount: post-batch-34/35/30M open pin-obligation set
re-derivation (0145z long-lane session continuation, 2026-12-16).
Primary sources only: whole-mount marker walk (ALL _n11* dirs, no
in-flight exclusions -- b34 (reclaim-complete), b35 and the 30M
side are all published), pinned probe worklist, partner lane raws.
No kit code, no table input. Expected end state: the entire
same-cap qualifying obligation set is discharged (0 qualifying open
far rows); only the 10 standing exclusions remain (8 cross-cap
groups, 1 gate-only group, 1 INDEF-third group)."""
import re, csv, os, sys
from collections import defaultdict

MOUNT = '/home/user/knowledge/kyouen-research'
WALK = '/home/user/kwork/x5r35/walk-all-0250z.txt'
WORKLIST = MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv'

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

# ---------- marker sets ----------
done, third_m, esc_m = set(), set(), set()
thirddone_dirs = set()
nfiles = defaultdict(int)
for line in open(WALK):
    p = line.strip()
    if not p: continue
    m = re.search(r'^(.*)/r(\d+)\.third\.done$', p)
    if m: third_m.add(int(m.group(2))); thirddone_dirs.add(m.group(1)); nfiles['third'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.esc\.done$', p)
    if m: esc_m.add(int(m.group(2))); nfiles['esc'] += 1; continue
    m = re.search(r'^(.*)/r(\d+)\.done$', p)
    if m: done.add(int(m.group(2))); nfiles['done'] += 1
allmark = done | third_m | esc_m
ck('X5: walk done files==3291 (3274+b34 6+b35 3+30M 8)', nfiles['done'] == 3291,
   'got %d' % nfiles['done'])
ck('X5: walk third files==3146 esc==13', nfiles['third'] == 3146 and nfiles['esc'] == 13,
   'got %d/%d' % (nfiles['third'], nfiles['esc']))
ck('X5: distinct marked rows==3203', len(allmark) == 3203, 'got %d' % len(allmark))

# ---------- discharged rows now marked ----------
B34 = {44301, 15854, 48688, 61005, 9147, 11142}
B35 = {11371, 37658, 17382}
M30 = {41097, 57155, 48689, 57244, 31481, 37333, 44392, 59388}
ck('X5: b34 rows all marked (done+third)', all(r in done and r in third_m for r in B34),
   'missing %s' % (B34 - allmark))
ck('X5: b35 rows all marked (done+third)', all(r in done and r in third_m for r in B35),
   'missing %s' % (B35 - allmark))
ck('X5: 30M rows all marked (done+third)', all(r in done and r in third_m for r in M30),
   'missing %s' % (M30 - allmark))

# ---------- worklist ----------
rows = {}
groups = defaultdict(list)
with open(WORKLIST) as f:
    for r in csv.DictReader(f):
        po = int(r['probe_order'])
        rows[po] = r
        groups[r['lo'] + ':' + r['hi']].append(po)
dupg = {k: v for k, v in groups.items() if len(v) > 1}
ck('X5: worklist rows==63758', len(rows) == 63758)
ck('X5: dup groups==3597', len(dupg) == 3597, 'got %d' % len(dupg))

# ---------- open groups ----------
open_groups = []
for key, members in dupg.items():
    meas = [m for m in members if m in allmark]
    far = [m for m in members if m not in allmark and m > 544]
    if meas and far:
        assert len(meas) == 1
        open_groups.append({'key': key, 'partner': meas[0], 'far': far, 'size': len(members)})
ck('X5: open groups==10 (26-16 discharged)', len(open_groups) == 10, 'got %d' % len(open_groups))
ck('X5: open far rows==13', sum(len(g['far']) for g in open_groups) == 13,
   'got %d' % sum(len(g['far']) for g in open_groups))

# ---------- partner raws ----------
pids = sorted(set(g['partner'] for g in open_groups))
import subprocess
pf = subprocess.run(['bash','-c',
  "cd %s && find _n11* -maxdepth 4 -type f \\( -name 'r*.done' -o -name 'r*.out' -o -name 'r*.A.*' -o -name 'r*.B.*' -o -name 'r*.fields4-8' -o -name 'r*.witness' \\) 2>/dev/null | grep -E '/r(%s)[.]' | sort" % (MOUNT, '|'.join(str(p) for p in pids))],
  capture_output=True, text=True)
open('/home/user/kwork/x5r35/partner-files-0250z.txt','w').write(pf.stdout)
pfiles = defaultdict(list)
for line in pf.stdout.splitlines():
    p = line.strip()
    m = re.match(r'.*/r(\d+)\.(.+)$', p)
    if m: pfiles[int(m.group(1))].append(p)

def read_gate(pid):
    caps = defaultdict(list)
    for f in pfiles[pid]:
        m = re.search(r'/r%d\.(\d+)\.pp[1-4]\.out$' % pid, f)
        if m:
            for ln in open(MOUNT + '/' + f):
                if ln.startswith('replay,'):
                    caps[int(m.group(1))].append(ln.rstrip('\n').split(','))
    out = {}
    for cap, passes in caps.items():
        f48 = [','.join(pp[3:8]) for pp in passes]
        ok = len(passes) == 4 and len(set(f48)) == 1
        out[cap] = (ok, int(passes[0][6]), int(passes[0][7]))
    return out

def read_third(pid):
    per = defaultdict(dict)
    for f in pfiles[pid]:
        m = re.search(r'^(.*)/r%d\.third\.([AB])\.(\d+)$' % pid, f)
        if not m or m.group(1) not in thirddone_dirs:
            continue
        for ln in open(MOUNT + '/' + f):
            if ln.startswith('third,'):
                per[int(m.group(3))][m.group(2)] = ln.rstrip('\n').split(',')
    out = {}
    for cap, ab in per.items():
        if 'A' in ab and 'B' in ab:
            a, b = ab['A'], ab['B']
            ident = a[:8] == b[:8] and a[9:] == b[9:]
            out[cap] = (True, ident, int(a[5]), a[11])
        else:
            a = ab.get('A')
            out[cap] = (False, False, int(a[5]) if a else None, a[11] if a else None)
    return out

# ---------- classification ----------
qual, excluded = [], []
for g in open_groups:
    pid = g['partner']
    gate = read_gate(pid)
    thi = read_third(pid)
    res_gates = {c: v for c, v in gate.items() if v[0] and v[1] != 0}
    clean_pairs = {c: v for c, v in thi.items() if v[0] and v[1] and v[2] != 0}
    g['gates'] = {c: (v[1], v[2]) for c, v in res_gates.items()}
    g['thirds'] = {c: (v[2], v[3]) for c, v in clean_pairs.items()}
    g['third_indef'] = sorted(c for c, v in thi.items() if not (v[0] and v[1]))
    if not thi:
        g['cls'] = 'gate-only'; excluded.append(g); continue
    if not clean_pairs:
        g['cls'] = 'indef-third'; excluded.append(g); continue
    matched = [(c, res_gates[c]) for c in clean_pairs if c in res_gates]
    if not matched:
        g['cls'] = 'cross-cap'; excluded.append(g); continue
    assert len(matched) == 1, (pid, matched)
    cap = matched[0][0]
    g['cls'] = 'qual'; g['cap'] = cap
    g['gate_result'] = res_gates[cap][1]; g['gate_nodes'] = res_gates[cap][2]
    g['third_result'] = clean_pairs[cap][2]
    qual.append(g)

q15 = [g for g in qual if g['cap'] == 15000000]
q30 = [g for g in qual if g['cap'] == 30000000]
ck('X5: qualifying groups==0 (FULLY DISCHARGED)', len(qual) == 0, 'got %d' % len(qual))
ck('X5: 15M qualifying==0', len(q15) == 0)
ck('X5: 30M qualifying==0', len(q30) == 0)
ck('X5: exclusions==10', len(excluded) == 10, 'got %d' % len(excluded))
exc_cross = sorted(g['partner'] for g in excluded if g['cls'] == 'cross-cap')
ck('X5: cross-cap partners=={740,1020,1033,1632,1749,1768,2037,2055}',
   exc_cross == [740, 1020, 1033, 1632, 1749, 1768, 2037, 2055], 'got %s' % exc_cross)
ck('X5: gate-only==r634 indef-third==r2026',
   [g['partner'] for g in excluded if g['cls'] == 'gate-only'] == [634] and
   [g['partner'] for g in excluded if g['cls'] == 'indef-third'] == [2026])

# ---------- details of the 13 remaining far rows ----------
print()
print('== remaining open far rows (10 excluded groups, 13 far rows) ==')
for g in sorted(excluded, key=lambda x: x['partner']):
    pid = g['partner']
    print('partner r%-5d cls=%-11s grp_size=%d far=%s' % (pid, g['cls'], g['size'],
          ','.join('r%d' % fr for fr in sorted(g['far']))))
    print('  gate caps: %s' % {c // 1000000: 'res=%d nodes=%d' % v for c, v in sorted(g['gates'].items())})
    print('  third caps: %s%s' % ({c // 1000000: 'res=%d %s' % v for c, v in sorted(g['thirds'].items())},
          (' indef=%s' % [c // 1000000 for c in g['third_indef']]) if g['third_indef'] else ''))
    for fr in sorted(g['far']):
        w = rows[fr]
        sc = w['serving_class']
        staged = [d for d in os.listdir(MOUNT) if ('class%s' % sc) in d]
        print('  far r%-6d key=%s legal=%s s5=%s class=%s staged=%s' % (
            fr, g['key'], w['legal'], w['s5_index'], sc, 'YES' if staged else 'no'))

n_pass = sum(1 for c in checks if c[1])
print()
print('X5R36_OK checks=%d BAD=%d' % (n_pass, len(checks) - n_pass)) if n_pass == len(checks) else \
    print('X5R36_BAD checks=%d BAD=%d' % (len(checks), len(checks) - n_pass))
sys.exit(0 if n_pass == len(checks) else 1)
