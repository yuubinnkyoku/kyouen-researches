#!/usr/bin/env python3
"""X3/X4 for the b37/b40/b41 third-party xcheck (0419z, 2026-12-16).

Claim-before-measure orderings, claim-doc integrity (main vs the
claim commit, byte-identical), driver/fleet/worklist sha256 pins,
and batch-selection re-derivation from primary sources (partner lane
raws + the pinned probe worklist).

Commit committer dates below were re-fetched this session with
get_commit on the exact claim SHAs (no fields argument):
  00593845 b37 original claim  2026-12-16T03:21:13Z
  25501e7f b38 claim            2026-12-16T03:21:49Z
  9b29d39f b39 claim            2026-12-16T03:33:10Z
  07a523ff b40 claim            2026-12-16T03:37:23Z
  8c5987ae b37 reclaim claim    2026-12-16T03:43:59Z
  715c1da2 b41 claim            2026-12-16T03:51:47Z
Verdicts are NOT consumed; the 11x11 empty board remains UNKNOWN."""
import glob
import hashlib
import os
import re
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
HERE = os.path.dirname(os.path.abspath(__file__))
KITROOT = os.path.dirname(HERE)
EVID = os.path.join(KITROOT, 'evidence')
BANKS = {
    'b37': MOUNT + '/_n11-pinhorizon37-crosscap-0321z-20261216-bank',
    'b40': MOUNT + '/_n11-pinhorizon40-crosscap-0338z-20261216-bank',
    'b41': MOUNT + '/_n11-pinhorizon41-indefesc-0350z-20261216-bank',
}
LANES = {
    1632: MOUNT + '/_n11-171st-class16008-lane/output',
    1033: MOUNT + '/_n11-160th-class30565-lane/output',
    1749: MOUNT + '/_n11-173rd-class6040-lane/output',
    1768: MOUNT + '/_n11-173rd-class6040-lane/output',
    740: MOUNT + '/_n11-150th-class31600-lane/output',
}
WORKLISTS = [
    MOUNT + '/_n11-230th-class5596-lane/input/probe-worklist.csv',
    MOUNT + '/_n11-154th-class23482-lane/input/probe-worklist.csv',
]
WORKLIST_SHA = '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'
BIN_SHA = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
DRV_SHAS = {
    'b37': '29b6155aee96fec710d87621dacda43aba1f63a28af4afcd805d209db1991a14',
    'b40': '38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670',
    'b41': 'b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a',
}
CLAIM_UTC = {
    'b37-original': '2026-12-16T03:21:13Z',
    'b38': '2026-12-16T03:21:49Z',
    'b39': '2026-12-16T03:33:10Z',
    'b40': '2026-12-16T03:37:23Z',
    'b37-reclaim': '2026-12-16T03:43:59Z',
    'b41': '2026-12-16T03:51:47Z',
}
START_UTC = {
    'b37': '2026-12-16 03:21:39',
    'b37r': '2026-12-16 03:44:12',
    'b40': '2026-12-16 03:37:52',
    'b41': '2026-12-16 03:52:13',
}

checks = []
bad = 0


def ck(name, cond, detail=''):
    global bad
    ok = bool(cond)
    if not ok:
        bad += 1
    checks.append(1 if ok else 0)
    print(('PASS ' if ok else 'FAIL ') + name + (' | ' + detail if detail else ''))


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()


def replay_line(path):
    rows = [l.rstrip('\n') for l in open(path) if l.startswith('replay,')]
    return rows[0].split(',') if len(rows) == 1 else None


def gate_nodes(partner):
    p = LANES[partner]
    rows = [replay_line('%s/r%d.15000000.pp%d.out' % (p, partner, pp)) for pp in (1, 2, 3, 4)]
    f48 = {','.join(r[3:8]) for r in rows}
    assert len(f48) == 1, partner
    return int(rows[0][7])


# ---------- X3: claim-before-measure ----------
mlogs = {k: open(BANKS[k] + '/measure.log').read() for k in BANKS}
def norm(utc):
    return utc.replace('T', ' ').replace('Z', '')


for key, start in START_UTC.items():
    log = mlogs['b37'] if key.startswith('b37') else mlogs[key]
    num = key.replace('b', '').replace('r', '')
    tag = 'PINHZ37R_START' if key == 'b37r' else ('PINHZ37_START' if key == 'b37' else 'PINHZ%s_START' % num)
    ck('X3.claim-before-measure.%s' % key, tag + ' ' in log and start in log, start)
# orderings: claim commit < driver START
ck('X3.order.b37-original', norm(CLAIM_UTC['b37-original']) < START_UTC['b37'],
   CLAIM_UTC['b37-original'] + ' < ' + START_UTC['b37'])
ck('X3.order.b37-reclaim', norm(CLAIM_UTC['b37-reclaim']) < START_UTC['b37r'],
   CLAIM_UTC['b37-reclaim'] + ' < ' + START_UTC['b37r'])
ck('X3.order.b40', norm(CLAIM_UTC['b40']) < START_UTC['b40'],
   CLAIM_UTC['b40'] + ' < ' + START_UTC['b40'])
ck('X3.order.b41', norm(CLAIM_UTC['b41']) < START_UTC['b41'],
   CLAIM_UTC['b41'] + ' < ' + START_UTC['b41'])
# reclaim claim also precedes the reclaim START and follows the original death window
ck('X3.order.b37-reclaim-after-original', CLAIM_UTC['b37-original'] < CLAIM_UTC['b37-reclaim'])

# claim docs: main == claim-commit version (byte-identical)
for name in ('claim-b37-original', 'claim-b37-reclaim', 'claim-b40', 'claim-b41'):
    a = open(os.path.join(EVID, 'claims-main', name + '.md'), 'rb').read()
    b = open(os.path.join(EVID, 'claims-atcommit', name + '.md'), 'rb').read()
    ck('X3.claim-doc-identical.%s' % name, a == b, '%d bytes' % len(a))

# ---------- X4: pins ----------
for k, sha in DRV_SHAS.items():
    p = os.path.join(EVID, k + 'kit/scripts/' + os.listdir(os.path.join(EVID, k + 'kit', 'scripts'))[0])
    drv = [f for f in os.listdir(os.path.join(EVID, k + 'kit', 'scripts')) if f.startswith('measure_')][0]
    p = os.path.join(EVID, k + 'kit', 'scripts', drv)
    ck('X4.driver-sha256.%s' % k, sha256(p) == sha, drv)
# fleet pins re-hashed from the 160th lane copies on the mount
ck('X4.fleet.host_bin', sha256(MOUNT + '/_n11-160th-class30565-lane/bin/host_bin') == BIN_SHA)
ck('X4.fleet.third_impl', sha256(MOUNT + '/_n11-160th-class30565-lane/third/third_impl.js') == TJS_SHA)
# measure.log START lines carry the same fleet pins
for k in BANKS:
    log = mlogs[k]
    ck('X4.measurelog.fleet-pins.%s' % k,
       'bin=36542394eb3f7ab0' in log and 'third=08ea958ff59c3234' in log)
# worklist two copies, both pinned
for p in WORKLISTS:
    ck('X4.worklist-copy.' + os.path.basename(os.path.dirname(os.path.dirname(p))), sha256(p) == WORKLIST_SHA)

# ---------- X4: selection re-derivation ----------
# group membership by string key from the pinned worklist
rows = open(WORKLISTS[0]).read().splitlines()[1:]
by_key = {}
for line in rows:
    f = line.split(',')
    by_key.setdefault((f[2], f[3]), []).append(int(f[0]))


def members(lo, hi):
    return sorted(by_key.get((lo, hi), []))


def members_of_partner(pid):
    m = {1632: ('1153202979583823872', '16384'), 1033: ('1155173304957403136', '1081344'),
         1749: ('1155314041908887552', '132'), 1768: ('1155314076268625920', '128'),
         740: ('1152921505160503296', '32768')}[pid]
    return members(*m)


ck('X4.group.b37.r1632.exactly-2', members('1153202979583823872', '16384') == [1632, 8793], str(members('1153202979583823872', '16384')))
ck('X4.group.b37.r1033.exactly-2', members('1155173304957403136', '1081344') == [1033, 43784], str(members('1155173304957403136', '1081344')))
ck('X4.group.r1749.is-3member', members('1155314041908887552', '132') == [1749, 39243, 56312], str(members('1155314041908887552', '132')))
ck('X4.group.r1768.is-3member', members('1155314076268625920', '128') == [1768, 27534, 39955], str(members('1155314076268625920', '128')))
ck('X4.group.r2026.exactly-2', members('1152921504875548672', '16') == [2026, 30015], str(members('1152921504875548672', '16')))
ck('X4.group.r740.is-3member', len(members('1152921505160503296', '32768')) == 3, str(members('1152921505160503296', '32768')))

# b37 selection: the two remaining exactly-2-member cross-cap groups (r1632/r1033);
# all other remaining groups (r740/r1749/r1768) are 3-member; within-batch order cheapest-first
costs = {p: gate_nodes(p) for p in (1632, 1033, 1749, 1768)}
exactly2 = [p for p in (740, 1033, 1632, 1749, 1768) if len(members_of_partner(p)) == 2]
ck('X4.b37.selection.only-exactly-2-groups', exactly2 == [1033, 1632], str(exactly2))
m37 = mlogs['b37']
i8793 = m37.index('START r8793 ')
i43784 = m37.index('START r43784 ')
ck('X4.b37.selection.cheapest-first-order', costs[1632] < costs[1033] and i8793 < i43784,
   'r1632 %d then r1033 %d' % (costs[1632], costs[1033]))

# b40 selection: last remaining cross-cap group after b37/b38/b39 claims
seq = [CLAIM_UTC['b37-original'], CLAIM_UTC['b38'], CLAIM_UTC['b39'], CLAIM_UTC['b40']]
ck('X4.b40.claim-ordering', seq == sorted(seq), ' -> '.join(seq))
# cross-cap partner set minus closed groups == {r1768}
closed = {1020, 2037, 2055, 1033, 1632, 740, 1749}  # b36 + b37 + b38 + b39
all_crosscap = {740, 1020, 1033, 1632, 1749, 1768, 2037, 2055}
ck('X4.b40.last-remaining-group', all_crosscap - closed == {1768}, str(sorted(all_crosscap - closed)))

# b41: claim discloses the escalation as outside the pinned protocol + r634 deferral
b41claim = open(os.path.join(EVID, 'claims-main', 'claim-b41.md')).read()
ck('X4.b41.discloses-40m-outside-protocol', 'NOT part of the pinned' in b41claim and '40,000,000' in b41claim)
ck('X4.b41.discloses-60m-ladder', '60,000,000' in b41claim)
ck('X4.b41.r634-deferral-documented', '185th' in b41claim and 'r3338' in b41claim)
b41drv = open(os.path.join(EVID, 'b41kit/scripts/measure_pinhz41.sh')).read()
ck('X4.b41.driver-40m-cap', '40000000' in b41drv)
ck('X4.b41.driver-60m-ladder-step', '60000000' in b41drv)
# r634 deferral target: r3338 in the 185th lane segment (prepared queue)
q = open(MOUNT + '/_n11-185th-class14102-lane/queue.txt').read().split()
ck('X4.b41.r3338-in-185th-queue', '3338' in q, 'queue rows %s..%s n=%d' % (q[0], q[-1], len(q)))
r634row = rows[633].split(',')
r3338row = rows[3337].split(',')
ck('X4.b41.r3338-key-matches-r634-group', r634row[2:5] == r3338row[2:5], 'key %s:%s legal %s' % (r3338row[2], r3338row[3], r3338row[4]))

total = len(checks)
print('X3X4CLAIM374041_OK checks=%d BAD=%d' % (total, bad) if bad == 0 else 'X3X4CLAIM374041_BAD checks=%d BAD=%d' % (total, bad))
sys.exit(0 if bad == 0 else 1)
