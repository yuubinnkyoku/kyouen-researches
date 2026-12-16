#!/usr/bin/env python3
"""X1MOUNT ADDENDUM: mount-dependent layers of the 0453z main-only xcheck,
executed once the knowledge mount became reachable in the same session.

The 0453z kit (n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216) verified
b37/b40/b41 from main-published artifacts only and explicitly disclosed as
NOT executable: X1-style published-verifier reruns, fleet binary re-hash,
pinned-worklist mount re-verification, and bank-vs-main blob comparison.
This addendum executes exactly those layers against the live mount and
cross-agrees them with the 0453z kit's main-side pins and the published
0419z chain-2 verdicts. No new adjudication is performed.

Verdicts are NOT consumed; result=1/2 values are per-row df-pn gate
results at pinned caps, NOT board verdicts. WIN/LOSS adjudication is
chain-owner-only. The 11x11 empty board remains UNKNOWN.
"""
import hashlib, json, os, re, sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
                       os.path.join(SCRIPT_DIR, '..', '..', '..', '..', '..'))
EXP = os.path.join(ROOT, 'research', 'experiments')
K0453 = 'n11-pinhz-b37-40-41-mainonly-xcheck-0453z-20261216'
K0419 = 'n11-pinhz-b37-40-41-xcheck-0419z-20261216'
KIT = 'n11-pinhz-b37-40-41-x1mount-addendum-0505z-20261216'
E = os.path.join(EXP, KIT, 'evidence')
O = os.path.join(EXP, KIT, 'output')
MOUNT = '/home/user/knowledge/kyouen-research'

# pinned facts (published on main before this addendum):
BIN_SHA = '36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb'
TJS_SHA = '08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998'
WORKLIST_SHA = ('202992f5434aeeaa8f35e145b5842d7cf8499413'
                'c090c5a9d0b0cd9811fdb0aa')
BANKS = {'b37': ('_n11-pinhorizon37-crosscap-0321z-20261216-bank',
                 'n11-pinhorizon37-crosscap-0321z-20261216', 27),
         'b40': ('_n11-pinhorizon40-crosscap-0338z-20261216-bank',
                 'n11-pinhorizon40-crosscap-0338z-20261216', 27),
         'b41': ('_n11-pinhorizon41-indefesc-0350z-20261216-bank',
                 'n11-pinhorizon41-indefesc-0350z-20261216', 26)}
X1_VERDICTS = {'b37': 'PINHZ37_OK checks=79 BAD=0',
               'b40': 'PINHZ40_OK checks=77 BAD=0',
               'b41': 'PINHZ41_OK checks=71 BAD=0'}

checks = []
def ck(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + detail if detail else ''))

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()

def gitblob(p):
    data = open(p, 'rb').read()
    h = hashlib.sha1()
    h.update(b'blob %d\0' % len(data))
    h.update(data)
    return h.hexdigest()

def read(p):
    with open(p) as f:
        return f.read()

# ---------------- A1: fleet pins re-hash (live mount) ----------------
def a1():
    for lane in ('_n11-230th-class5596-lane', '_n11-160th-class30565-lane'):
        hb = sha256(os.path.join(MOUNT, lane, 'bin', 'host_bin'))
        tj = sha256(os.path.join(MOUNT, lane, 'third', 'third_impl.js'))
        ck('A1 %s: host_bin sha256 == pinned' % lane, hb == BIN_SHA, hb)
        ck('A1 %s: third_impl.js sha256 == pinned' % lane, tj == TJS_SHA, tj)
    wl230 = sha256(os.path.join(MOUNT, '_n11-230th-class5596-lane',
                                'input', 'probe-worklist.csv'))
    wl154 = sha256(os.path.join(MOUNT, '_n11-154th-class23482-lane',
                                'input', 'probe-worklist.csv'))
    ck('A1 230th lane: pinned worklist sha256 == pin', wl230 == WORKLIST_SHA)
    ck('A1 154th lane: pinned worklist sha256 == pin (2nd copy)', wl154 == WORKLIST_SHA)

# ---------------- A2: bank blobs == main blobs (0453z fetch evidence) ----
def a2():
    fb = json.load(open(os.path.join(EXP, K0453, 'evidence', 'fetch-blobs.json')))
    bb = json.load(open(os.path.join(E, 'bank-blobs.json')))
    # main kit MANIFEST-sha256 per kit (sha256 of every published file,
    # including the 0-byte .err files that API fetch cannot return)
    manif = {}
    for kit, (bank, kdir, expn) in BANKS.items():
        for line in read(os.path.join(EXP, kdir, 'MANIFEST-sha256')).splitlines():
            m = re.match(r'^([0-9a-f]{64})\s+(\S.*)$', line)
            if m and m.group(2).startswith('output/'):
                manif[(kit, m.group(2)[len('output/'):])] = m.group(1)
    n, bad = 0, []
    for path, sha in bb.items():
        bank, fn = path.split('/', 1)
        kit = [k for k, v in BANKS.items() if v[0] == bank][0]
        n += 1
        # every bank file must match the main kit MANIFEST sha256
        if sha256(os.path.join(MOUNT, path)) != manif.get((kit, fn)):
            bad.append(fn)
    ck('A2 banks: %d bank files sha256 == main kit MANIFEST-sha256 entries' % n,
       not bad and n == 80, 'bad=%s' % bad)
    # non-empty bank files additionally blob-match the 0453z fetch evidence
    # (0-byte .err files cannot be API-fetched and are covered by MANIFEST)
    n2, bad2 = 0, []
    for path, sha in bb.items():
        bank, fn = path.split('/', 1)
        kit = [k for k, v in BANKS.items() if v[0] == bank][0]
        mainp = 'research/experiments/%s/output/%s' % (BANKS[kit][1], fn)
        if mainp in fb:
            n2 += 1
            if fb[mainp] != sha:
                bad2.append(fn)
    ck('A2 banks: %d non-empty bank git blob SHAs == 0453z fetch evidence blobs' % n2,
       not bad2 and n2 == 56, 'bad=%s' % bad2)
    for kit, (bank, kdir, expn) in BANKS.items():
        d = os.path.join(MOUNT, bank)
        got = len([f for f in os.listdir(d)])
        ck('A2 %s: bank file count == %d' % (kit, expn), got == expn, 'got %d' % got)
        # live re-hash of every bank file against the recorded blob
        bad3 = [f for f in os.listdir(d)
                if gitblob(os.path.join(d, f)) != bb['%s/%s' % (bank, f)]]
        ck('A2 %s: live bank re-hash == recorded blobs' % kit, not bad3,
           'bad=%s' % bad3)

# ---------------- A3: X1 published-verifier reruns ----------------
def a3():
    for kit, verdict in X1_VERDICTS.items():
        logs = [read(os.path.join(O, 'x1-%s-run%d.log' % (kit, i))) for i in (1, 2, 3)]
        ck('A3 %s: 3 reruns byte-identical' % kit, logs[0] == logs[1] == logs[2])
        ck('A3 %s: verdict line "%s"' % (kit, verdict), verdict in logs[0])
        ck('A3 %s: stderr files 0 bytes' % kit,
           all(os.path.getsize(os.path.join(O, 'x1-%s-run%d.err' % (kit, i))) == 0
               for i in (1, 2, 3)))
        # cross-agreement with the published 0419z chain-2 X1 logs
        c2 = read(os.path.join(EXP, K0419, 'output', 'x1-%s-run1.log' % kit))
        ck('A3 %s: rerun log == published 0419z X1 log (byte-identical)' % kit,
           logs[0] == c2)

# ---------------- A4: fresh walk (captured 05:05Z) ----------------
def classify(p):
    b = os.path.basename(p)
    if re.match(r'^r\d+\.esc\.done$', b):
        return 'esc'
    if re.match(r'^r\d+\.third\.done$', b):
        return 'third'
    if re.match(r'^r\d+\.done$', b):
        return 'std'
    return 'variant'

def a4():
    w = [l.rstrip('\n') for l in
         read(os.path.join(EXP, KIT, 'walk-index-0505z.txt')).splitlines()]
    c = {'std': 0, 'third': 0, 'esc': 0, 'variant': 0}
    for l in w:
        c[classify(l)] += 1
    ck('A4 walk 0505z: composition std=3387 third=3183 esc=13 variant=42 | total 6625',
       c == {'std': 3387, 'third': 3183, 'esc': 13, 'variant': 42} and len(w) == 6625,
       'got std=%d third=%d esc=%d variant=%d total=%d'
       % (c['std'], c['third'], c['esc'], c['variant'], len(w)))
    old = set(l.rstrip('\n') for l in
              read(os.path.join(EXP, K0419, 'walk-index-0419z.txt')).splitlines())
    new = set(w)
    added = sorted(new - old)
    removed = sorted(old - new)
    lane185 = [a for a in added if '_n11-185th-class14102-lane' in a]
    lane120 = [a for a in added if '_n11-120th-lane' in a]
    other = [a for a in added if a not in lane185 and a not in lane120]
    ck('A4 delta 0419z->0505z: +49 added, 0 removed',
       len(added) == 49 and not removed,
       'added=%d removed=%d' % (len(added), len(removed)))
    ck('A4 delta: 185th lane progress +12 (r3289.third.done, r3290-r3294 done+third, r3295.done)',
       len(lane185) == 12, 'got %d: %s' % (len(lane185),
       [os.path.basename(a) for a in lane185]))
    ck('A4 delta: _n11-120th-lane +37 (545-581.done, variant class; absent from the 0419z capture)',
       len(lane120) == 37 and all(classify(a) == 'variant' for a in lane120),
       'got %d' % len(lane120))
    ck('A4 delta: no other additions', not other, 'other=%s' % other)
    ck('A4 r3338 NOT marked (r634 group far row still open)',
       not any('r3338' in l for l in w))

# ---------------- A5: 185th lane observation (captured 05:05Z) ----------------
def a5():
    log = read(os.path.join(E, 'lane14102-log-0505z.txt'))
    lines = log.splitlines()
    ck('A5 lane log: last line == r3295 gate done (04:45:38)',
       lines[-1] == '04:45:38 r3295 15M 4/4 node-exact result=2 nodes=6253287',
       lines[-1])
    ck('A5 lane log: 41 lines, first line LANE14102_START pins fleet prefixes + deadline',
       len(lines) == 41 and lines[0] ==
       '2026-12-16 04:10:08 LANE14102_START pid=8221 deadline=1797401407 '
       'bin=36542394eb3f7ab0 third=08ea958ff59c3234',
       'lines=%d first=%s' % (len(lines), lines[0]))
    ck('A5 lane log: line 2 k18cal calibration OK',
       lines[1] == '04:10:29 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok')
    q = [l.strip() for l in read(os.path.join(E, 'lane14102-queue.txt')).splitlines() if l.strip()]
    ck('A5 queue: 56 rows r3284..r3339, r3338 present at position 55',
       len(q) == 56 and q[54] == '3338' and q[0] == '3284' and q[55] == '3339')
    ck('A5 r3294.third.done == "0 30000001 30000000 indef" (INDET third recorded, lane moved on)',
       read(os.path.join(MOUNT, '_n11-185th-class14102-lane',
                        'output', 'r3294.third.done')).strip() == '0 30000001 30000000 indef')
    # point-in-time observation, checked against the captured listing so the
    # check stays reproducible after the (in-flight) lane advances:
    lst = read(os.path.join(E, 'lane14102-output-listing-0505z.txt')).split()
    ck('A5 stall observation (captured 05:05Z): r3295 third.A present, '
       'third.B and third.done absent, no log advance since 04:45:38',
       'r3295.third.A.15000000' in lst
       and 'r3295.third.B.15000000' not in lst
       and 'r3295.third.done' not in lst
       and len(lst) == 158)

def main():
    a1()
    a2()
    a3()
    a4()
    a5()
    n_pass = sum(1 for c in checks if c[1])
    print()
    if n_pass == len(checks):
        print('X1MOUNT_ADDENDUM_OK checks=%d BAD=0' % n_pass)
    else:
        print('X1MOUNT_ADDENDUM_BAD checks=%d BAD=%d' % (len(checks), len(checks) - n_pass))
    sys.exit(0 if n_pass == len(checks) else 1)

if __name__ == '__main__':
    main()
