#!/usr/bin/env python3
"""Second-host verification of the 160th-host n11 verdict-consolidation ledger
(kit: research/experiments/n11-verdict-consolidation-ledger-one-hundred-sixtieth-host,
push 83daece5).

Independently re-derives the published ledger from the sha-pinned sources:

 - the published merge algorithm is re-run against the lane logs truncated at
   the documented snapshot (2026-12-07T01:40Z), date-aware via the dated
   LANE*_START anchor lines (the logs cross midnight 2026-12-06 -> 12-07),
 - the four data files (measured-rows.csv, class-health.csv,
   per-root-ledger.csv, coverage-summary.json) are regenerated with the
   published build algorithm and byte-compared with the published kit fetched
   from main,
 - the published scripts/rebuild_merge.py itself is re-run unmodified (only
   the BASE/OUT path constants rewritten, diff asserted to be exactly those
   two lines) against the live logs to prove the published snapshot is a
   monotone subset of the live state: every published verdict unchanged, the
   extra rows confined to the in-flight lane ranges (31600 rows 753-756,
   25835 rows 986-1021, 30565 rows 1043-1074).

Usage: verify-160th-ledger-second-host-one-hundred-sixty-first-host.py <mirror_dir> [pinned_logs_dir]

The mirror dir holds the 9 published files fetched from main:
README.md, MANIFEST-sha256, class-health.csv, per-root-ledger.csv,
measured-rows.csv, coverage-summary.json, scripts/rebuild_merge.py,
scripts/build_kit.py, session-log.md.

No verdict is consumed by this driver; all rows are adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. Standard 11x11 empty board UNKNOWN.
"""
import csv, json, re, os, sys, hashlib, shutil, datetime, tempfile, subprocess

SNAPSHOT = datetime.datetime(2026, 12, 7, 1, 40, 0)

BASE = '/home/user/knowledge/kyouen-research'

# ---- embedded pins: published kit files (sha256, from MANIFEST-sha256 @83daece5)
PINS = {
    'README.md': '375c336e5f4062cbf6d0e555453eee933f6e887031a55b8f235b27158c7f42f9',
    'class-health.csv': 'a35c455a0147302a5bd2ca9655d40a35c1ef6f72c75191e68816664f74c7a737',
    'per-root-ledger.csv': '254bc0fbd840c3a4dc5f6b5c27f27836b97d234552fe49eefb70037a24cdab29',
    'measured-rows.csv': '938e42a731a52cb0e1e4340a3b69dbf1889f0108aaf8eb3d5fb1bae7e836a135',
    'coverage-summary.json': '4063e5e924a468c4d0274d48ff548f91c34c3668ec271476e956a3e1fbe18ceb',
    'scripts/rebuild_merge.py': '4347b996e0b2ab5032a5eb3925de0d0e21529618797c6ac798ffd4e54c3590b9',
    'scripts/build_kit.py': 'cd0db8f9c075c9dc96d55c3cb08193e1aebe1126d6ffac49755556752c33fc8a',
}
# git blob sha1 of the fetched files (from the get_file_contents download banners)
BLOB_PINS = {
    'README.md': 'b011050191e8d5c92a545dbf3513cdb9a1842112',
    'MANIFEST-sha256': '9060fc08af86106a4ae713f9a9324bcedd4f0867',
    'class-health.csv': '79083088bc0a7375ccf4990a8c7f202f118fd43d',
    'per-root-ledger.csv': 'c1d2e39ca567d900d787fd7791daecccefa04bf3',
    'measured-rows.csv': 'c73854cf8c4ebbe3603642639ae646ba6f888ea1',
    'coverage-summary.json': '873fbcf182d99c26b0d2c5eedbc95d1e96b41ba2',
    'scripts/rebuild_merge.py': '170b62200da9ebbfd5cb0cef74e560add801d4bf',
    'scripts/build_kit.py': 'b35386d52b65c446fe89c3ec688734c38872ab23',
    'session-log.md': '16e745c948a8e0bfff1c4a9752551c14ae002f88',
}
# ---- embedded pins: verdict sources (sha256, from the published README)
SRC_PINS = [
    ('_n11-166th-class34912-lane/input/probe-worklist.csv',
     '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa'),
    ('_n97-lane-kit/extkit544/state/r544end.cache',
     '21f6bf7f05966a8016666154d88e76e0457aed611bf38006a237b585247a66f3'),
    ('_n11-143rd-gate-lane/asm/results-gate-13758.csv',
     'fb98dfdbbf59b5afb2f46b3d298e3beeec2454febe6e9aba7892ef052a601ec7'),
    ('_n11-143rd-gate-lane/asm/results-gate-14103.csv',
     'c9195a0914341b8a61e09aa2f2fba513d2e09f72675316f8008631f7251cdb05'),
    ('_n11-143rd-gate-lane/asm/results-gate-16513.csv',
     'ced7fd4857b0c1e7bfb64ba22c37b1573f1e59220c3def9291fbac6ff4ab444c'),
    ('_n11-153rd-class10968-lane/output/results-gate-10968.csv',
     'f581e24eb9d861a89b799dfd566f6a6a82d8bae9ae4701a71924fa27fa9d0249'),
    ('_n11-153rd-class16901-lane/output/results-gate-16901.csv',
     '5ef3e46e38637a9bc066e037924c8a87274f0145a90d5d74504b749aed270a86'),
    ('_n11-153rd-class19749-lane/output/results-gate-19749.csv',
     '47e75f833b12e17328a026dd32355d36f9c129a15cc370abab68d2c73515bf20'),
    ('_n11-154th-class23482-lane/output/results-gate-23482.csv',
     '32f131a42ac541748dae2944a9a6094fad35da371769d5b328b205d3a04f59ae'),
]
LANE_LOGS = [
    ('lane31600-log', '_n11-150th-class31600-lane/output/lane150.log'),
    ('lane25835-log', '_n11-156th-class25835-lane/output/lane25835.log'),
    ('lane30565-log', '_n11-160th-class30565-lane/output/lane30565.log'),
]
INFLIGHT = set(range(753, 757)) | set(range(986, 1022)) | set(range(1043, 1075))

lane_re = re.compile(r'^\d\d:\d\d:\d\d r(\d+) (\d+)M 4/4 node-exact result=(\d) nodes=(\d+)')
indef_re = re.compile(r'^\d\d:\d\d:\d\d r(\d+) (\d+)M 4/4 node-exact INDET \(gate-indef-(\d+)m\)')
anchor_re = re.compile(r'^(2026-\d\d-\d\d) (\d\d:\d\d:\d\d) ')

GATES = []
def gate(name, ok, detail=''):
    GATES.append((name, ok, detail))
    print(('PASS' if ok else 'FAIL') + ' ' + name + (' ' + detail if detail else ''))
    return ok

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def git_blob_sha1(path):
    size = os.path.getsize(path)
    h = hashlib.sha1()
    h.update(b'blob %d\0' % size)
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

# ============================================================
# published merge algorithm (scripts/rebuild_merge.py @83daece5),
# BASE/OUT parameterized; everything else identical.
# ============================================================
def run_merge(base, out_path):
    import collections
    WL = f'{base}/_n11-166th-class34912-lane/input/probe-worklist.csv'
    rows = {}
    keyidx = collections.defaultdict(list)
    for r in csv.DictReader(open(WL)):
        p = int(r['probe_order']); lo = int(r['lo']); hi = int(r['hi'])
        rows[p] = dict(lo=lo, hi=hi, legal=int(r['legal']), cls=int(r['serving_class']),
                       cf=int(r['closure_first']), ct=int(r['closure_third']),
                       cun=int(r['class_unknown_now']), mcc=int(r['membership_class_count']),
                       s5=int(r['s5_index']))
        keyidx[(lo, hi)].append(p)

    srcs = []
    def keysrc(tag, priority, keymap): srcs.append((tag, priority, keymap, {}))
    def possrc(tag, priority, posmap): srcs.append((tag, priority, {}, posmap))

    km = {}
    for line in open(f'{base}/_n97-lane-kit/extkit544/state/r544end.cache'):
        if line.startswith('#'): continue
        q = line.strip().split(',')
        if q[0] != 's5verdict': continue
        km[(int(q[1]), int(q[2]))] = int(q[4])
    keysrc('r544end.cache', 1, km)

    for cls in (13758, 14103, 16513):
        km = {}
        for r in csv.DictReader(open(f'{base}/_n11-143rd-gate-lane/asm/results-gate-{cls}.csv')):
            lo, hi = r['key'].split(':')
            km[(int(lo), int(hi))] = int(r['verdict'])
        keysrc(f'143rd-asm-{cls}', 2, km)

    for cls, d in ((10968,'_n11-153rd-class10968-lane'),(16901,'_n11-153rd-class16901-lane'),
                   (19749,'_n11-153rd-class19749-lane'),(23482,'_n11-154th-class23482-lane')):
        km = {}
        for r in csv.DictReader(open(f'{base}/{d}/output/results-gate-{cls}.csv')):
            lo, hi = r['key'].split(':')
            km[(int(lo), int(hi))] = int(r['verdict'])
        keysrc(f'gate-{cls}', 3, km)

    for tag, path in (('lane31600-log','_n11-150th-class31600-lane/output/lane150.log'),
                     ('lane25835-log','_n11-156th-class25835-lane/output/lane25835.log'),
                     ('lane30565-log','_n11-160th-class30565-lane/output/lane30565.log')):
        pm = {}
        for line in open(f'{base}/{path}'):
            m = lane_re.match(line)
            if m: pm[int(m.group(1))] = int(m.group(3)); continue
            m = indef_re.match(line)
            if m: pm[int(m.group(1))] = 0
        possrc(tag, 4, pm)

    possrc('158th-100m', 5, {818: 2, 847: 1})

    prov = collections.defaultdict(dict)
    for tag, pri, km, pm in srcs:
        for k, v in km.items():
            for p in keyidx.get(k, []):
                prov[p][tag] = (v, pri)
        for p, v in pm.items():
            prov[p][tag] = (v, pri)

    merged = {}
    conflicts = []
    for p, tags in prov.items():
        vs = set(v for v, _ in tags.values())
        if len(vs) == 1:
            merged[p] = vs.pop()
        else:
            best = max(tags.items(), key=lambda x: x[1][1])
            merged[p] = best[1][0]
            conflicts.append({'pos': p, 'verdicts': {t: v for t, (v, _) in tags.items()},
                              'resolved_to': best[1][0], 'by': best[0]})

    covkeys = set((rows[p]['lo'], rows[p]['hi']) for p in merged)
    cls = collections.defaultdict(lambda: dict(n=0, cov=0, w=0, l=0, i=0, pmin=None, pmax=None))
    for p, r in rows.items():
        c = cls[r['cls']]; c['n'] += 1
        c['pmin'] = p if c['pmin'] is None else min(c['pmin'], p)
        c['pmax'] = p if c['pmax'] is None else max(c['pmax'], p)
    for p, v in merged.items():
        c = cls[rows[p]['cls']]; c['cov'] += 1
        if v == 1: c['w'] += 1
        elif v == 2: c['l'] += 1
        else: c['i'] += 1
    for cid, c in cls.items():
        if c['cov'] == 0: c['status'] = 'unmeasured'
        elif c['w'] > 0: c['status'] = 'win_hit'
        elif c['cov'] == c['n'] and c['i'] == 0: c['status'] = 'all_loss_full'
        else: c['status'] = 'all_loss_partial'
        c['first'] = rows[c['pmin']]['cf']; c['third'] = rows[c['pmin']]['ct']

    state = {'merged': {str(k): v for k, v in merged.items()},
             'prov': {str(k): {t: v for t, (v, _) in d.items()} for k, d in prov.items()},
             'conflicts': conflicts,
             'cls': cls, 'covkeys': len(covkeys)}
    if out_path:
        json.dump(state, open(out_path, 'w'))
    return state

# ============================================================
# published build algorithm (scripts/build_kit.py @83daece5),
# paths parameterized; everything else identical.
# ============================================================
def run_build(base, state, kit_dir):
    import collections
    merged = {int(k): v for k, v in state['merged'].items()}
    prov = {int(k): v for k, v in state['prov'].items()}
    cls = {int(k): v for k, v in state['cls'].items()}
    conflicts = state['conflicts']
    WL = f'{base}/_n11-166th-class34912-lane/input/probe-worklist.csv'
    rows = {}
    for r in csv.DictReader(open(WL)):
        p = int(r['probe_order'])
        rows[p] = dict(lo=int(r['lo']), hi=int(r['hi']), legal=int(r['legal']),
                       cls=int(r['serving_class']), cf=int(r['closure_first']),
                       ct=int(r['closure_third']), s5=int(r['s5_index']))
    nonconst = 0
    bycls = collections.defaultdict(list)
    for p, r in rows.items(): bycls[r['cls']].append(p)
    for cid, ps in bycls.items():
        cfs = set(rows[p]['cf'] for p in ps); cts = set(rows[p]['ct'] for p in ps)
        if len(cfs) > 1 or len(cts) > 1: nonconst += 1
    VL = {1: 'WIN', 2: 'LOSS', 0: 'INDET'}
    with open(f'{kit_dir}/measured-rows.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['probe_order','s5_index','lo','hi','legal','serving_class',
                    'closure_first','closure_third','verdict','verdict_label','sources'])
        for p in sorted(merged):
            r = rows[p]
            w.writerow([p, r['s5'], r['lo'], r['hi'], r['legal'], r['cls'],
                        r['cf'], r['ct'], merged[p], VL[merged[p]],
                        ';'.join(sorted(prov[p].keys()))])
    with open(f'{kit_dir}/class-health.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['class_id','root','group_third','rows_total','rows_measured',
                    'win','loss','indef','status','probe_min','probe_max'])
        for cid in sorted(cls):
            c = cls[cid]
            w.writerow([cid, c['first'], c['third'], c['n'], c['cov'],
                        c['w'], c['l'], c['i'], c['status'], c['pmin'], c['pmax']])
    byroot = collections.defaultdict(list)
    for cid, c in cls.items(): byroot[c['first']].append((cid, c))
    with open(f'{kit_dir}/per-root-ledger.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['root','classes_total','classes_win_hit','classes_all_loss_full',
                    'classes_all_loss_partial','classes_unmeasured','active_remaining',
                    'rows_total','rows_measured','rows_remaining',
                    'free_now_classes','closing_groups'])
        for root in sorted(byroot):
            entries = byroot[root]
            wh = [cid for cid, c in entries if c['status'] == 'win_hit']
            alf = [cid for cid, c in entries if c['status'] == 'all_loss_full']
            alp = [cid for cid, c in entries if c['status'] == 'all_loss_partial']
            um = [cid for cid, c in entries if c['status'] == 'unmeasured']
            rt = sum(c['n'] for _, c in entries); rm = sum(c['cov'] for _, c in entries)
            groups = ' '.join(f'({root},{c["third"]})' for cid, c in entries if c['status'] == 'all_loss_full')
            w.writerow([root, len(entries), len(wh), len(alf), len(alp), len(um),
                        len(alp) + len(um), rt, rm, rt - rm,
                        ' '.join(str(x) for x in sorted(alf)), groups])
    covkeys = set((rows[p]['lo'], rows[p]['hi']) for p in merged)
    vc = collections.Counter(merged.values())
    front = [p for p in range(1, 1075) if p not in merged]
    beyond = sorted(p for p in merged if p > 1074)
    summary = {
        'kit': 'n11-verdict-consolidation-ledger',
        'worklist_sha256_pin': '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
        'worklist_rows': len(rows), 'worklist_distinct_keys': 59962,
        'measured_rows': len(merged),
        'verdict_counts': {'WIN': vc[1], 'LOSS': vc[2], 'INDET': vc[0]},
        'distinct_keys_covered': len(covkeys),
        'class_health': dict(collections.Counter(c['status'] for c in cls.values())),
        'roots': len(byroot),
        'front_rows_1_1074_unmeasured': front,
        'beyond_front_measured_positions': {'count': len(beyond), 'positions': beyond},
        'cap_escalation_resolutions': conflicts,
        'indef_rows': sorted(p for p, v in merged.items() if v == 0),
        'notes': {
            'verdict_semantics': '1=WIN (S4-side mover wins: the fourth-move candidate dies), 2=LOSS (S4-side mover loses at every reply: the fourth-move candidate stands, group-closing), 0=INDET at gate cap',
            'class_status': 'win_hit=at least one measured row WIN; all_loss_full=all rows measured, all LOSS (free_now candidate); all_loss_partial=measured rows all LOSS, class incomplete; unmeasured=no row measured',
            'adoption': 'all verdicts adoption-pending scratch; WIN/LOSS adjudication is chain-owner only',
            'epistemic': 'standard 11x11 empty board UNKNOWN; no verdict consumed by this kit',
        },
    }
    json.dump(summary, open(f'{kit_dir}/coverage-summary.json', 'w'), indent=1)
    return nonconst

# ============================================================
# snapshot truncation (date-aware via dated anchors)
# ============================================================
def truncate_log(src, dst, cutoff):
    kept = dropped = 0
    cur_date = None
    last_in_final = None   # (dt, line) of last included final-format line
    first_ex_final = None  # (dt, line) of first excluded final-format line
    with open(src) as f, open(dst, 'w') as g:
        for line in f:
            m = anchor_re.match(line)
            if m:
                cur_date = m.group(1)
                dt = datetime.datetime.strptime(m.group(1) + ' ' + m.group(2), '%Y-%m-%d %H:%M:%S')
            else:
                if cur_date is None:
                    raise AssertionError(f'undated line before any anchor in {src}: {line!r}')
                m2 = re.match(r'^(\d\d:\d\d:\d\d) ', line)
                if not m2:
                    raise AssertionError(f'line without timestamp in {src}: {line!r}')
                dt = datetime.datetime.strptime(cur_date + ' ' + m2.group(1), '%Y-%m-%d %H:%M:%S')
            is_final = bool(lane_re.match(line) or indef_re.match(line))
            if dt <= cutoff:
                g.write(line); kept += 1
                if is_final: last_in_final = (dt, line.strip())
            else:
                dropped += 1
                if is_final and first_ex_final is None: first_ex_final = (dt, line.strip())
    return kept, dropped, last_in_final, first_ex_final

def main():
    if len(sys.argv) not in (2, 3):
        print('usage: verify-160th-ledger-second-host-one-hundred-sixty-first-host.py <mirror_dir> [pinned_logs_dir]')
        return 2
    mirror = sys.argv[1]
    # optional pinned lane-log tree (same relative layout as BASE): pins the
    # time-dependent live-log component so captures are byte-reproducible;
    # when omitted the live logs are read fresh from BASE.
    LOGS_BASE = sys.argv[2] if len(sys.argv) == 3 else BASE
    expected_layout = ['README.md', 'MANIFEST-sha256', 'class-health.csv',
                       'per-root-ledger.csv', 'measured-rows.csv', 'coverage-summary.json',
                       'scripts/rebuild_merge.py', 'scripts/build_kit.py', 'session-log.md']

    # ---- gate 0.1 mirror layout
    missing = [n for n in expected_layout if not os.path.isfile(f'{mirror}/{n}')]
    gate('0.1', not missing, ('mirror layout 9/9' if not missing else 'missing: ' + ','.join(missing)))

    # ---- gate 0.2 MANIFEST recompute
    man_ok, man_n = True, 0
    for line in open(f'{mirror}/MANIFEST-sha256'):
        line = line.strip()
        if not line: continue
        sha, name = line.split()
        man_n += 1
        if not os.path.isfile(f'{mirror}/{name}') or sha256(f'{mirror}/{name}') != sha:
            man_ok = False
    gate('0.2', man_ok and man_n == 7, f'MANIFEST entries {man_n}/7 recomputed')

    # ---- gate 0.3 embedded sha pins of the 7 kit files
    pin_ok = True
    for name, pin in PINS.items():
        if not os.path.isfile(f'{mirror}/{name}') or sha256(f'{mirror}/{name}') != pin:
            pin_ok = False
    gate('0.3', pin_ok, 'embedded sha256 pins 7/7')

    # ---- gate 0.4 git blob pins of the 9 fetched files (fetch-banner provenance)
    blob_ok = True
    for name, pin in BLOB_PINS.items():
        if not os.path.isfile(f'{mirror}/{name}') or git_blob_sha1(f'{mirror}/{name}') != pin:
            blob_ok = False
    gate('0.4', blob_ok, 'git blob sha1 pins 9/9')

    # ---- gate 0.5 source pins (live knowledge mount)
    src_ok, src_bad = True, []
    for rel, pin in SRC_PINS:
        if sha256(f'{BASE}/{rel}') != pin:
            src_ok = False; src_bad.append(rel)
    gate('0.5', src_ok, 'verdict-source sha256 pins 9/9'
         + ('' if src_ok else ' mismatched: ' + ','.join(src_bad)))

    # ---- staging
    staging = tempfile.mkdtemp(prefix='ledger160shv-')
    for rel, _ in SRC_PINS:
        dst = f'{staging}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{BASE}/{rel}', dst)
        if sha256(dst) != sha256(f'{BASE}/{rel}'):
            gate('0.6', False, f'staging copy mismatch {rel}')
            print('FAILURES: 1'); return 1
    gate('0.6', True, 'sources staged byte-exact (9 files)')
    for _, rel in LANE_LOGS:
        dst = f'{staging}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{LOGS_BASE}/{rel}', dst)

    # ---- gate 1.1 snapshot truncation of the lane logs
    trunc_ok, details = True, []
    for tag, rel in LANE_LOGS:
        src = f'{staging}/{rel}'
        snap = f'{staging}/snapshot/{rel}'
        os.makedirs(os.path.dirname(snap), exist_ok=True)
        kept, dropped, last_in, first_ex = truncate_log(src, snap, SNAPSHOT)
        details.append(f'{tag}: kept {kept} dropped {dropped} last-in-final {last_in[0].time() if last_in else None} first-ex-final {first_ex[0].time() if first_ex else None}')
        if last_in is None or first_ex is None: trunc_ok = False
        elif not (last_in[0] <= SNAPSHOT < first_ex[0]): trunc_ok = False
        # swap the staged log for its snapshot version for the snapshot merge
        shutil.copy2(snap, src)
    gate('1.1', trunc_ok, '; '.join(details))

    # ---- gate 1.2 snapshot merge re-derivation
    state2 = run_merge(staging, f'{staging}/state_snapshot.json')
    n_rows = len(state2['merged'])
    vc = {}
    for v in state2['merged'].values(): vc[v] = vc.get(v, 0) + 1
    gate('1.2', True, f're-derived merged rows {n_rows} verdicts {dict(sorted(vc.items()))} covkeys {state2["covkeys"]}')

    # ---- gates 2.x regenerate + byte-compare
    gen = tempfile.mkdtemp(prefix='ledger160gen-')
    nonconst = run_build(staging, state2, gen)
    for name, gname in (('measured-rows.csv', '2.1'), ('class-health.csv', '2.2'),
                       ('per-root-ledger.csv', '2.3'), ('coverage-summary.json', '2.4')):
        a = open(f'{gen}/{name}', 'rb').read()
        b = open(f'{mirror}/{name}', 'rb').read()
        gate(gname, a == b, f'{name} byte-identical ({len(a)} bytes)' if a == b
             else f'{name} DIFFERS regenerated {len(a)}B published {len(b)}B')

    # ---- gate 3.1 headline numbers
    pub = json.load(open(f'{mirror}/coverage-summary.json'))
    ok = (pub['measured_rows'] == 1143 and pub['verdict_counts'] == {'WIN': 292, 'LOSS': 848, 'INDET': 3}
          and pub['distinct_keys_covered'] == 992 and pub['roots'] == 19
          and pub['class_health'] == {'win_hit': 44, 'all_loss_partial': 62, 'all_loss_full': 2, 'unmeasured': 681}
          and pub['indef_rows'] == [735, 750, 985])
    gate('3.1', ok, 'headline 1143=848L/292W/3I, 992 keys, 44/62/2/681, 19 roots, indef [735,750,985]')

    # ---- gate 3.2 cap-escalation conflicts
    conf = pub['cap_escalation_resolutions']
    ok = (len(conf) == 2 and conf[0]['pos'] == 818 and conf[0]['resolved_to'] == 2
          and conf[0]['by'] == '158th-100m' and conf[1]['pos'] == 847
          and conf[1]['resolved_to'] == 1 and conf[1]['by'] == '158th-100m')
    gate('3.2', ok, 'conflicts exactly r818->LOSS(2) r847->WIN(1) by 158th-100m')

    # ---- gate 3.3 closure constancy
    gate('3.3', nonconst == 0, 'closure_first/third constant within all classes (nonconst=0)')

    # ---- gate 3.4 README headline strings
    readme = open(f'{mirror}/README.md').read()
    ok = ('1,143 measured rows: 848 LOSS(2), 292 WIN(1), 3 INDET(0)' in readme
          and '992 / 59,962 distinct keys covered' in readme
          and '44 win_hit, 62 all_loss_partial,' in readme
          and '2 all_loss_full, 681 unmeasured' in readme)
    gate('3.4', ok, 'published README headline claims match re-derived numbers')

    # ---- gate 4.1 published script path-rewrite diff (exactly 2 lines)
    live_base = tempfile.mkdtemp(prefix='ledger160live-')
    for rel, _ in SRC_PINS:
        dst = f'{live_base}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{BASE}/{rel}', dst)
    for _, rel in LANE_LOGS:
        dst = f'{live_base}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{LOGS_BASE}/{rel}', dst)   # live logs, no truncation
    pub_script = open(f'{mirror}/scripts/rebuild_merge.py').read()
    rw = pub_script.replace("BASE = '/home/user/knowledge/kyouen-research'",
                            f"BASE = '{live_base}'")
    rw = rw.replace("OUT = f'{BASE}/_n11-verdict-ledger-work/state.json'",
                    f"OUT = f'{live_base}/state_live.json'")
    open(f'{live_base}/rebuild_live.py', 'w').write(rw)
    import difflib
    diff = [l for l in difflib.unified_diff(pub_script.splitlines(), rw.splitlines(), lineterm='', n=0)
            if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
    minus = [l for l in diff if l.startswith('-')]
    plus = [l for l in diff if l.startswith('+')]
    gate('4.1', len(minus) == 2 and len(plus) == 2
         and any("BASE = '/home/user/knowledge/kyouen-research'" in l for l in minus)
         and any("OUT = f'{BASE}/_n11-verdict-ledger-work/state.json'" in l for l in minus)
         and all('knowledge' not in l and '_n11-verdict-ledger-work' not in l for l in plus),
         'published rebuild_merge.py rewrite diff = exactly the BASE/OUT constant lines (2 changed lines)')

    # ---- gate 4.2 live rerun of the published script: monotone superset
    r = subprocess.run([sys.executable, f'{live_base}/rebuild_live.py'],
                       capture_output=True, text=True, timeout=600)
    live_state = json.load(open(f'{live_base}/state_live.json'))
    live = {int(k): v for k, v in live_state['merged'].items()}
    pub_rows = {int(r['probe_order']): int(r['verdict'])
                for r in csv.DictReader(open(f'{mirror}/measured-rows.csv'))}
    flips = [p for p, v in pub_rows.items() if p in live and live[p] != v]
    lost = [p for p in pub_rows if p not in live]
    extras = sorted(p for p in live if p not in pub_rows)
    bad_extras = [p for p in extras if p not in INFLIGHT]
    ok = (r.returncode == 0 and not flips and not lost and not bad_extras)
    gate('4.2', ok, f'live rerun rc=0: published {len(pub_rows)} rows all present, '
         f'0 flips, extras {len(extras)} all in in-flight ranges {extras[:12]}'
         + (f'... max {max(extras)}' if len(extras) > 12 else '')
         + (f' FLIPS={flips[:5]} LOST={lost[:5]} BADEXTRAS={bad_extras[:5]}' if not ok else ''))

    # ============================================================
    # embedded negative controls (in-process, on temp copies)
    # ============================================================
    # 9.N1 mirror README tamper -> embedded pin gate detects
    t = tempfile.mkdtemp(prefix='n1-')
    shutil.copytree(mirror, f'{t}/mirror')
    with open(f'{t}/mirror/README.md', 'a') as f: f.write('X')
    detected = sha256(f'{t}/mirror/README.md') != PINS['README.md']
    gate('9.N1', detected, 'mirror README 1-byte tamper detected by sha pin')

    # 9.N2 source CSV tamper -> regenerated measured-rows.csv differs
    t = tempfile.mkdtemp(prefix='n2-')
    for rel, _ in SRC_PINS:
        dst = f'{t}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{BASE}/{rel}', dst)
    for _, rel in LANE_LOGS:
        dst = f'{t}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{staging}/snapshot/{rel}', dst)
    csv_path = f'{t}/_n11-153rd-class10968-lane/output/results-gate-10968.csv'
    lines = open(csv_path).read().splitlines(True)
    hdr = lines[0].strip().split(',')
    vcol = hdr.index('verdict')
    flds = lines[1].rstrip('\n').split(',')
    flds[vcol] = '1' if flds[vcol] != '1' else '2'
    lines[1] = ','.join(flds) + '\n'
    open(csv_path, 'w').writelines(lines)
    st = run_merge(t, None)
    gen2 = tempfile.mkdtemp(prefix='n2gen-')
    run_build(t, st, gen2)
    differs = open(f'{gen2}/measured-rows.csv', 'rb').read() != open(f'{mirror}/measured-rows.csv', 'rb').read()
    gate('9.N2', differs, '10968 source verdict tamper -> regenerated measured-rows.csv differs')

    # 9.N3 published measured-rows.csv tamper -> MANIFEST recompute detects
    t = tempfile.mkdtemp(prefix='n3-')
    shutil.copytree(mirror, f'{t}/mirror')
    p = f'{t}/mirror/measured-rows.csv'
    s = open(p).read()
    open(p, 'w').write(s.replace('848', '849', 1) if '848' in s else s + 'X')
    man_ok = True
    for line in open(f'{t}/mirror/MANIFEST-sha256'):
        line = line.strip()
        if not line: continue
        sha, name = line.split()
        if sha256(f'{t}/mirror/{name}') != sha: man_ok = False
    gate('9.N3', not man_ok, 'published measured-rows.csv tamper detected by MANIFEST recompute')

    # 9.N4 injected lane final line -> row set differs from published
    t = tempfile.mkdtemp(prefix='n4-')
    for rel, _ in SRC_PINS:
        dst = f'{t}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{BASE}/{rel}', dst)
    for _, rel in LANE_LOGS:
        dst = f'{t}/{rel}'
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(f'{staging}/snapshot/{rel}', dst)
    lp = f'{t}/_n11-156th-class25835-lane/output/lane25835.log'
    with open(lp, 'a') as f: f.write('01:35:00 r990 15M 4/4 node-exact result=1 nodes=12345\n')
    st = run_merge(t, None)
    pub_set = set(pub_rows)
    new_set = set(int(k) for k in st['merged'])
    gate('9.N4', new_set != pub_set and 990 in new_set,
         'injected fake final line for unmeasured r990 changes the row set')

    # 9.N5 fail-closed wrong pin
    wrong = dict(PINS); wrong['README.md'] = '0' * 64
    detected = sha256(f'{mirror}/README.md') != wrong['README.md']
    gate('9.N5', detected, 'wrong embedded pin fails closed')

    # ---- summary
    fails = [t for t in GATES if not t[1]]
    print(f'gates: {len(GATES)} pass {len(GATES) - len(fails)} fail {len(fails)}')
    if fails:
        print('FAILURES: ' + str(len(fails)))
        print('failed gates: ' + ', '.join(t[0] for t in fails))
        return 1
    print('ALL PASS (' + str(len(GATES)) + ' gates)')
    return 0

if __name__ == '__main__':
    sys.exit(main())
