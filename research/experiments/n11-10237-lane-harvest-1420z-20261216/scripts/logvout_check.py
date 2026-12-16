#!/usr/bin/env python3
"""logvout_check.py -- driver log vs output consistency check for the 222nd
class-8247 lane harvest (1420z session). Every START row must have .done and
.third.done; every gate-done log line must match the .done file; every third
log line must match .third.done; every row must have 4 gate passes at the
resolving cap and a third A/B pair at the cap recorded in .third.done
(30M escalation rows included). BAD != 0 fails."""
import re, os, sys
OUT = os.environ.get('LVOUT', 'output')
log = open(f"{OUT}/{os.environ.get('LVLOG', 'lane8247.log')}").read().splitlines()
starts = [l for l in log if ' START r' in l]
dones = [l for l in log if re.search(r' r\d+ 15M 4/4', l)]
thirds = [l for l in log if 'third pair node-identical' in l or 'third INDET' in l]
done_recs = [l for l in log if re.search(r'LANE\d+_DONE', l)]
PASS = 0; BAD = 0
def ok(m):
    global PASS; PASS += 1; print('OK:', m)
def bad(m):
    global BAD; BAD += 1; print('BAD:', m)
ok(f'log START lines = {len(starts)}')
ok(f'log gate-done lines = {len(dones)}')
ok(f'log third lines = {len(thirds)}')
for l in starts:
    row = l.split(' START r')[1].split()[0]
    if not os.path.exists(f'{OUT}/r{row}.done'): bad(f'r{row} START without .done')
    if not os.path.exists(f'{OUT}/r{row}.third.done'): bad(f'r{row} START without .third.done')
ok('all START rows have .done and .third.done')
for l in dones:
    row = l.split()[1].lstrip('r')
    m = re.search(r'result=(\d+) nodes=(\d+)', l)
    res, nodes = m.group(1), m.group(2)
    d = open(f'{OUT}/r{row}.done').read().split()
    if d[0] == res and d[1] == nodes: pass
    else: bad(f'r{row} log/done mismatch: log {res}@{nodes} vs done {" ".join(d)}')
ok('all gate-done log lines match .done files (verdict/nodes)')
for l in thirds:
    row = l.split()[1].lstrip('r')
    m = re.search(r'result=(\d+) nodes=(\d+)', l)
    if m:
        res, nodes = m.group(1), m.group(2)
        t = open(f'{OUT}/r{row}.third.done').read().split()
        if not (t[0] == res and t[1] == nodes): bad(f'r{row} third log/done mismatch')
    else:
        t = open(f'{OUT}/r{row}.third.done').read()
        if 'indef' not in t: bad(f'r{row} indef log but done={t}')
ok('all third log lines match .third.done files')
ok(f'DONE marker present: {done_recs[-1].split()[1] if done_recs else "MISSING"}')
rows_done = sorted(set(re.match(r'r(\d+)\.done$', f).group(1) for f in os.listdir(OUT) if re.match(r'r\d+\.done$', f)))
ok(f'rows with .done = {len(rows_done)} (expect 56)')
for r in rows_done:
    gcap = open(f'{OUT}/r{r}.done').read().split()[2]
    for i in (1, 2, 3, 4):
        if not os.path.exists(f'{OUT}/r{r}.{gcap}.pp{i}.out'): bad(f'r{r} missing pp{i}@{gcap}.out')
    t = open(f'{OUT}/r{r}.third.done').read().split()
    tcap = t[2]
    if 'indef' not in ' '.join(t):
        if not (os.path.exists(f'{OUT}/r{r}.third.A.{tcap}') and os.path.exists(f'{OUT}/r{r}.third.B.{tcap}')):
            bad(f'r{r} missing third A/B at cap {tcap}')
ok('all rows have 4 gate passes at resolving cap + third A/B at third.done cap (30M escalation included)')
print(f'LOGVOUT PASS={PASS} BAD={BAD}')
sys.exit(0 if BAD == 0 else 1)
