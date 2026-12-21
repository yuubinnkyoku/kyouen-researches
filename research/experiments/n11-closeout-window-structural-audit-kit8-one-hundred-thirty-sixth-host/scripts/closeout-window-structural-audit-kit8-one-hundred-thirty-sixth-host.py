#!/usr/bin/env python3
# closeout window structural audit kit 8 - one hundred thirty-sixth host
# window (c5a256d9704977e43f2c992b9e3d8a075e66205e, a65fe80883cb270304b9c05ca713def248f5cbf8]
# commits: 09be8ccf (kit 5), b9f3046f (kit 6), a65fe808 (kit 7) - all self-session kits.
# Epistemic statement: the standard 11x11 empty board is UNKNOWN; 19 roots; two-stone root
# {60,27}; third move {100,108}; every closure class (12643, 13758, 14103, 16513 included)
# is UNKNOWN at all times; no verdict is consumed; all rows are adoption-pending scratch;
# WIN/LOSS rulings await the chain owner; nodes/wall_s are df-pn bookkeeping. This kit
# audits publication-path arithmetic and structural integrity only; it performs no
# measurement and makes no game-theoretic claim.
import json
import sys

WINDOW_LOW = 'c5a256d9704977e43f2c992b9e3d8a075e66205e'
WINDOW_HIGH = 'a65fe80883cb270304b9c05ca713def248f5cbf8'

RECOL = [
 {
  "sha": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "date": "2026-12-05T18:48:42Z",
  "msg": "n11 136th host kit 5: closeout window structural audit of the window (89d586db, c5a256d9]",
  "stats": {
   "additions": 587,
   "total": 587
  },
  "files": [
   {
    "fn": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/MANIFEST-sha256",
    "status": "added",
    "adds": 4,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/README.md",
    "status": "added",
    "adds": 97,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/output/structural-audit.txt",
    "status": "added",
    "adds": 20,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py",
    "status": "added",
    "adds": 397,
    "dels": 0
   },
   {
    "fn": "research/log/2026-12-05-n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.md",
    "status": "added",
    "adds": 69,
    "dels": 0
   }
  ]
 },
 {
  "sha": "b9f3046f14d9510d163a865094d683000c394380",
  "date": "2026-12-05T18:52:48Z",
  "msg": "n11 136th host kit 6: second-host content verification of four-row-q6-subwall-census-20261205",
  "stats": {
   "additions": 579,
   "total": 579
  },
  "files": [
   {
    "fn": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256",
    "status": "added",
    "adds": 4,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/README.md",
    "status": "added",
    "adds": 95,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/output/content-verification.txt",
    "status": "added",
    "adds": 24,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/scripts/verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py",
    "status": "added",
    "adds": 370,
    "dels": 0
   },
   {
    "fn": "research/log/2026-12-05-n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host.md",
    "status": "added",
    "adds": 86,
    "dels": 0
   }
  ]
 },
 {
  "sha": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "date": "2026-12-05T18:57:44Z",
  "msg": "n11 136th host kit 7: second-host re-execution of the 5 largest q6 subwall census artifacts",
  "stats": {
   "additions": 337,
   "total": 337
  },
  "files": [
   {
    "fn": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/MANIFEST-sha256",
    "status": "added",
    "adds": 4,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/README.md",
    "status": "added",
    "adds": 79,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/output/large-cell-rerun.txt",
    "status": "added",
    "adds": 14,
    "dels": 0
   },
   {
    "fn": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/scripts/verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py",
    "status": "added",
    "adds": 171,
    "dels": 0
   },
   {
    "fn": "research/log/2026-12-05-n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host.md",
    "status": "added",
    "adds": 69,
    "dels": 0
   }
  ]
 }
]

PINS = [
 {
  "cs": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "path": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/MANIFEST-sha256",
  "sha": "be34795756b5b415f18b5241a2db53a7124e8b5c",
  "lines": 4
 },
 {
  "cs": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "path": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/README.md",
  "sha": "2957a0146e04ef81bc198f327b874199ad1d71ce",
  "lines": 97
 },
 {
  "cs": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "path": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/output/structural-audit.txt",
  "sha": "d8a4d2ae3ab20d677072c7895e772e604d2428e9",
  "lines": 20
 },
 {
  "cs": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "path": "research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py",
  "sha": "e88a2f374ebbffae3c8cba7734ef8cbb5b79d784",
  "lines": 397
 },
 {
  "cs": "09be8ccf6d596e5985eb26824f1ac5a2664cdf71",
  "path": "research/log/2026-12-05-n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.md",
  "sha": "2696e0797db0228520e9d6fa0d24fede8d91b7da",
  "lines": 69
 },
 {
  "cs": "b9f3046f14d9510d163a865094d683000c394380",
  "path": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/MANIFEST-sha256",
  "sha": "6b39890438916242e50a9796666f213715ce12ed",
  "lines": 4
 },
 {
  "cs": "b9f3046f14d9510d163a865094d683000c394380",
  "path": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/README.md",
  "sha": "3a0a0442bc2bb99e51f6bf46304e8217c6887597",
  "lines": 95
 },
 {
  "cs": "b9f3046f14d9510d163a865094d683000c394380",
  "path": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/output/content-verification.txt",
  "sha": "cc4409ec2014e5bc6f68823f7c55ed1ae08221b8",
  "lines": 24
 },
 {
  "cs": "b9f3046f14d9510d163a865094d683000c394380",
  "path": "research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/scripts/verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py",
  "sha": "80d4081a5aa65553f37b68151389d5cf2b5ea16a",
  "lines": 370
 },
 {
  "cs": "b9f3046f14d9510d163a865094d683000c394380",
  "path": "research/log/2026-12-05-n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host.md",
  "sha": "386c83bb4b4224fa07e724051329a99af2abe046",
  "lines": 86
 },
 {
  "cs": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "path": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/MANIFEST-sha256",
  "sha": "77a7c6a8fc29cea70e95c65f512b8b997aee3b53",
  "lines": 4
 },
 {
  "cs": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "path": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/README.md",
  "sha": "f58c86a14008cc37f3de8daba46ee8c0475a6aee",
  "lines": 79
 },
 {
  "cs": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "path": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/output/large-cell-rerun.txt",
  "sha": "feb5d3b5540c513296b3f1121949b8bf89aaa639",
  "lines": 14
 },
 {
  "cs": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "path": "research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/scripts/verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py",
  "sha": "923132c83eab2be1ac14768b061dc5d405e2da08",
  "lines": 171
 },
 {
  "cs": "a65fe80883cb270304b9c05ca713def248f5cbf8",
  "path": "research/log/2026-12-05-n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host.md",
  "sha": "646352ceee304413d7fe49fa678a1b23c157fa2f",
  "lines": 69
 }
]

MANIFESTS = {
 "K5": [
  "68a16ed8ac9c031eb6f23357c54a6f2da2b8dde5c64292d6628742df6fbefb79 research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/README.md",
  "e96ce3d371476168fb21789c4ec7226f15c17d5076070bbec51d56e584383fa9 research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/output/structural-audit.txt",
  "14464b25440accd17af55eba3453853358309fabe7298466048268cc4e24f5b6 research/experiments/n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host/scripts/closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.py",
  "3aa7edabc9d40517731739c8f761da8445699ecf0d57a577218c1ac293d69f0a research/log/2026-12-05-n11-closeout-window-structural-audit-kit5-one-hundred-thirty-sixth-host.md"
 ],
 "K6": [
  "8fe77a290d1e88609d9029e35b32d0c2fa592987d56ece82bdf8ab17fe0f938d research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/README.md",
  "0f4b9bff57704234bdacef665ee4fd5c543a76baffa0449e967352007d0c12f9 research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/output/content-verification.txt",
  "d15452824c9d018d781352c571459db6b9a810f340afe18e27602a1aa1bd9fab research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/scripts/verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py",
  "b4fff565062b7abbb6432a5d289541404e4a71e40477ffba4fd2a25a8d85c5d1 research/log/2026-12-05-n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host.md"
 ],
 "K7": [
  "600f474b15893c1fbbee4b2cdb83bddafc969c2b84ff7fd70ac0a27042cf4f59 research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/README.md",
  "d5edfd7c7dda4473779fcc836b1d70959316e50c4f7bece8ed5ad02dadc6ac71 research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/output/large-cell-rerun.txt",
  "aecacfb5b090ed41467b43dd69450a63627602b5450a4dbbf8886ec7c7fb708c research/experiments/n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host/scripts/verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py",
  "db780195e3f0c03007f0d4c41d00d19a49acfff1145c91787e8ead02928b03b5 research/log/2026-12-05-n11-q6-subwall-large-cell-second-host-rerun-one-hundred-thirty-sixth-host.md"
 ]
}


def ns_of(fn):
    if fn.startswith('research/experiments/'):
        return 'research/experiments/' + fn[len('research/experiments/'):].split('/')[0]
    return None


def run(recol, pins, manifests, tag=''):
    p = lambda s: print(('%s ' % tag) + s if tag else s)
    failures = []

    def check(label, ok, detail=''):
        line = ('PASS ' if ok else 'FAIL ') + label + ((' :: ' + detail) if detail else '')
        print(line if not tag else tag + ' ' + line)
        if not ok:
            failures.append(label)

    # [0] pin closure: PINS (cs, path) set == RECOL (sha, fn) set
    recol_pairs = set()
    for c in recol:
        for f in c['files']:
            recol_pairs.add((c['sha'], f['fn']))
    pin_pairs = set((q['cs'], q['path']) for q in pins)
    check('[0] pin closure 15/15', len(pins) == 15 and pin_pairs == recol_pairs,
          'recol_pairs=%d pin_pairs=%d' % (len(recol_pairs), len(pin_pairs)))
    bad_hex = [q for q in pins if len(q['sha']) != 40 or any(ch not in '0123456789abcdef' for ch in q['sha'])]
    check('[0] pin sha format 40-hex', len(bad_hex) == 0)

    # [1] recount: per-commit addsSum == stats.additions; all added; deletions 0
    all_added = all(f['status'] == 'added' for c in recol for f in c['files'])
    check('[1] all status added (15 paths)', all_added and sum(len(c['files']) for c in recol) == 15)
    dels0 = all((f.get('dels') or 0) == 0 for c in recol for f in c['files'])
    check('[1] deletions 0 (connector stats deletions absent -> 0 normalization disclosed)', dels0)
    adds_ok = 0
    for c in recol:
        s = sum(f['adds'] for f in c['files'])
        st = c['stats'].get('additions')
        if s == st:
            adds_ok += 1
    check('[1] addsSum == stats.additions 3/3', adds_ok == 3,
          'sums=%s' % ','.join(str(sum(f['adds'] for f in c['files'])) for c in recol))
    win_sum = sum(f['adds'] for c in recol for f in c['files'])
    check('[1] window addsSum 1503', win_sum == 1503, 'got %d' % win_sum)

    # [2] line identity: fetched-content line count == stats additions per file
    adds_by = {}
    for c in recol:
        for f in c['files']:
            adds_by[(c['sha'], f['fn'])] = f['adds']
    li = sum(1 for q in pins if q['lines'] == adds_by.get((q['cs'], q['path'])))
    check('[2] fetched lines == stats additions 15/15', li == 15, 'matched=%d' % li)

    # [3] timestamps strictly increasing in first-parent order
    dates = [c['date'] for c in recol]
    mono = all(dates[i] < dates[i + 1] for i in range(len(dates) - 1))
    check('[3] timestamps strictly increasing', mono, '<'.join(dates))

    # [4] namespace isolation: each commit = own namespace 4 + own log 1
    ns_ok = True
    ns_detail = []
    for c in recol:
        nss = set()
        logs = []
        for f in c['files']:
            fn = f['fn']
            if not fn.startswith('research/'):
                ns_ok = False
            if ns_of(fn):
                nss.add(ns_of(fn))
            elif fn.startswith('research/log/'):
                logs.append(fn)
            else:
                ns_ok = False
        if len(nss) != 1 or len(c['files']) != 5 or len(logs) != 1:
            ns_ok = False
        ns_detail.append('%s:ns=%d,log=%d' % (c['sha'][:8], len(nss), len(logs)))
    check('[4] per-commit isolation (1 ns x 4 files + 1 own log)', ns_ok, '; '.join(ns_detail))
    nss_all = []
    for c in recol:
        for f in c['files']:
            if ns_of(f['fn']):
                nss_all.append(ns_of(f['fn']))
    check('[4] three pairwise-disjoint namespaces (12 ns files)', len(set(nss_all)) == 3 and len(nss_all) == 12)
    log_names = [f['fn'] for c in recol for f in c['files'] if f['fn'].startswith('research/log/')]
    check('[4] session logs 3 (one per kit commit)', len(set(log_names)) == 3)

    # [5] embedded MANIFEST recheck: 4 lines each, path set == kit's 4 published non-MANIFEST paths
    man_ok = True
    man_detail = []
    for c in recol:
        cs8 = c['sha'][:8]
        key = {'09be8ccf': 'K5', 'b9f3046f': 'K6', 'a65fe808': 'K7'}[cs8]
        lines = manifests.get(key, [])
        pub_paths = set(f['fn'] for f in c['files'] if not f['fn'].endswith('/MANIFEST-sha256'))
        man_paths = set()
        for ln in lines:
            parts = ln.split(None, 1)
            if len(parts) != 2 or len(parts[0]) != 64 or any(ch not in '0123456789abcdef' for ch in parts[0]):
                man_ok = False
            man_paths.add(parts[1].strip() if len(parts) == 2 else '')
        if len(lines) != 4 or man_paths != pub_paths:
            man_ok = False
        man_detail.append('%s:%d' % (key, len(lines)))
    check('[5] embedded MANIFESTs 4 lines x 3 kits, path sets == published non-MANIFEST paths',
          man_ok, ','.join(man_detail))

    # [6] window boundary constants
    shas = [c['sha'] for c in recol]
    check('[6] window (c5a256d9, a65fe808] bounds respected',
          WINDOW_HIGH in shas and WINDOW_LOW not in shas and len(shas) == 3,
          'commits=%s' % ','.join(s[:8] for s in shas))

    return failures


def main():
    print('# closeout window structural audit kit 8 - one hundred thirty-sixth host')
    print('# window (%s, %s]' % (WINDOW_LOW[:8], WINDOW_HIGH[:8]))
    print('# commits: 09be8ccf (kit 5) / b9f3046f (kit 6) / a65fe808 (kit 7), all self-session')
    failures = run(RECOL, PINS, MANIFESTS)
    print('FAILURES: %d' % len(failures))
    if failures:
        for f in failures:
            print('  failed: ' + f)
    # controls
    print('# controls')
    import copy
    # A: tampered pin sha -> exactly one bad pin
    pins_a = copy.deepcopy(PINS)
    pins_a[3]['sha'] = pins_a[3]['sha'][:-1]  # drop one hex char -> 39 chars, format broken
    bad_a = [q for q in pins_a if len(q['sha']) != 40 or any(ch not in '0123456789abcdef' for ch in q['sha'])]
    print('control A tampered-pin bad==1: %s' % ('PASS' if len(bad_a) == 1 else 'FAIL'))
    # B: missing pin -> closure mismatch
    pins_b = copy.deepcopy(PINS)
    del pins_b[7]
    recol_pairs = set((c['sha'], f['fn']) for c in RECOL for f in c['files'])
    pin_pairs_b = set((q['cs'], q['path']) for q in pins_b)
    print('control B missing-pin detected: %s' % ('PASS' if pin_pairs_b != recol_pairs else 'FAIL'))
    # C: tampered RECOL adds -> per-commit addsSum mismatch
    recol_c = copy.deepcopy(RECOL)
    recol_c[1]['files'][2]['adds'] += 1
    adds_ok_c = sum(1 for c in recol_c if sum(f['adds'] for f in c['files']) == c['stats'].get('additions'))
    print('control C tampered-RECOL addsSum mismatch detected: %s' % ('PASS' if adds_ok_c == 2 else 'FAIL'))
    # D: non-monotonic dates
    recol_d = copy.deepcopy(RECOL)
    recol_d[0]['date'], recol_d[1]['date'] = recol_d[1]['date'], recol_d[0]['date']
    dates_d = [c['date'] for c in recol_d]
    mono_d = all(dates_d[i] < dates_d[i + 1] for i in range(len(dates_d) - 1))
    print('control D non-monotonic dates detected: %s' % ('PASS' if not mono_d else 'FAIL'))
    # E: cross-namespace swap
    recol_e = copy.deepcopy(RECOL)
    recol_e[0]['files'][0]['fn'] = recol_e[1]['files'][0]['fn']
    nss_e = set()
    for f in recol_e[0]['files']:
        if ns_of(f['fn']):
            nss_e.add(ns_of(f['fn']))
    print('control E cross-namespace swap detected: %s' % ('PASS' if len(nss_e) == 2 else 'FAIL'))
    # F: no-op restore -> identical failures
    failures_f = run(copy.deepcopy(RECOL), copy.deepcopy(PINS), copy.deepcopy(MANIFESTS), tag='')
    print('control F no-op restore FAILURES==0: %s' % ('PASS' if len(failures_f) == 0 else 'FAIL'))
    print('DONE')


if __name__ == '__main__':
    main()
