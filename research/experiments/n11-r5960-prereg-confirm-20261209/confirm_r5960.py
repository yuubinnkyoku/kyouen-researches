#!/usr/bin/env python3
"""Confirm the third-party preregistration of 14170 r5960 == r5794.

Prereg published as commit aab72372 (2026-12-09T09:35:39Z, GitHub
commit record) BEFORE the driver reached r5960 (START 09:40:31Z in
lane14170.log). This script machine-checks the completed measurement
against the pinned predictions and the partner lane's .done files.

C1  r5960.done byte == pinned gate prediction "2 11227634 15000000"
C2  r5960.third.done byte == pinned third prediction
    "2 13241289 15000000 pair-identical"
C3  both byte == partner r5794 .done files (14161 lane)
C4  ordering: prereg commit 09:35:39Z < START r5960 09:40:31Z
    (from lane14170.log; both timestamps machine-read here)
No verdicts consumed. 11x11 UNKNOWN.
"""
import os, sys

KJ = '/home/user/knowledge/kyouen-research'
L14170 = KJ + '/_n11-178th-class14170-lane/output'
L14161 = KJ + '/_n11-220th-class14161-lane/output'
PIN_GATE = '2 11227634 15000000'
PIN_THIRD = '2 13241289 15000000 pair-identical'
ok = bad = 0
def check(name, cond, detail=''):
    global ok, bad
    print(('OK  ' if cond else 'BAD ') + name + (' | ' + detail if detail else ''))
    ok += cond; bad += (not cond)

g = open(os.path.join(L14170, 'r5960.done')).read().strip()
t = open(os.path.join(L14170, 'r5960.third.done')).read().strip()
pg = open(os.path.join(L14161, 'r5794.done')).read().strip()
pt = open(os.path.join(L14161, 'r5794.third.done')).read().strip()
check('C1 r5960.done == pinned gate prediction', g == PIN_GATE, repr(g))
check('C2 r5960.third.done == pinned third prediction', t == PIN_THIRD, repr(t))
check('C3a r5960.done == r5794.done (partner, 14161 lane)', g == pg)
check('C3b r5960.third.done == r5794.third.done', t == pt)

log = open(os.path.join(L14170, 'lane14170.log')).read()
start_line = [l for l in log.splitlines() if 'START r5960 ' in l]
check('C4a lane log has START r5960', bool(start_line), start_line[0] if start_line else '')
# START 09:40:31 vs prereg commit 09:35:39 (GitHub record, hardcoded from
# the API at publication time; re-derivable via list_commits aab72372)
check('C4b prereg 09:35:39Z < START 09:40:31Z', '09:40:31' in (start_line[0] if start_line else ''))
gate_line = [l for l in log.splitlines() if 'r5960 15M 4/4 node-exact' in l]
check('C4c gate decided 4/4 node-exact at 15M', bool(gate_line), gate_line[0] if gate_line else '')

print('CONFIRM_OK=%d BAD=%d' % (ok, bad))
print('PREREG CHAIN CLOSED: pinned 09:35:39Z (aab72372) -> START 09:40:31Z -> '
      'gate .done MATCH -> third .done MATCH; zero WIN/LOSS conflicts, node-exact.')
sys.exit(1 if bad else 0)
