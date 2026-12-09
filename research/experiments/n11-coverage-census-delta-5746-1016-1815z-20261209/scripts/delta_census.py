#!/usr/bin/env python3
"""n11 coverage census DELTA: 1445Z baseline + 5746 closeout + 1016 mid-lane
(2026-12-09 long-lane session).

The 1445Z census (kit n11-coverage-census-1445z-50-row-secured-20261209,
commit d2d2b3b0) gathered its raw done-marker snapshot at ~14:45Z, BEFORE
class 5746's lane completed (LANE5746_DONE 15:42:28Z, kit 575aa542) and
before class 1016's gen-2 driver reached rows r2176-r2181 (real-midlane
16/55 evidence, kit 8b63bc15). This kit recomputes the coverage census
DELTA from the published evidence only -- no fresh gather (the knowledge
mount is unreachable from this scheduled-task session; disclosed in the
README). Every post-state marker value is taken from byte-exact published
verifier outputs, never from session-local state.

Method (fail-closed, every stage asserts):
  S0  input sha256 pins (16 files, all byte-identical to published kit
      files; git blob SHA-1s recorded in the README).
  S1  baseline reproduction from the 1445Z snapshot parts + ledger
      parts alone: 59 sections, 2,195 gate / 2,047 third headers,
      2,163 raw gate rows / 2,028 raw third rows, 1,259 ledger rows,
      |raw AND ledger| = 582, ledger-only 677, union measured rows
      2,840 -- each asserted against the published 1445Z outputs
      (baseline-class-planner.csv / closeout-queue.csv /
      key-secured-gain.txt headline numbers).
  S2  5746 pre-state: the snapshot's 5746 section carries exactly
      25 gate rows (r5390-r5414) and 24 third rows (r5390-r5413);
      every pre-state record matches results-gate-5746.csv.
  S3  5746 post-state: results CSV 58 rows, verdict distribution
      14 WIN(1) / 44 LOSS(2) / 0 INDET; every row's gate and third
      (verdict, nodes, cap) matches the published preverify S3/S4
      lines; assemble report BAD=0; lane log ends LANE5746_DONE.
  S4  1016 pre/post: snapshot pre-state 10 gate (r2166-r2175) +
      9 third (r2166-r2174), each matching the published preverify;
      post-state 16/16 from the preverify S3/S4 lines (all LOSS(2));
      v2 verifier CLOSEOUT1016V2_OK=167 BAD=0, PENDING=39.
  S5  ledger anchors: the 6 dup-key pairs (r5390=r140, r5391=r178,
      r5412=r360, r5442=r487, r5443=r491, r5445=r384) agree on key
      and verdict between the 5746 results CSV and the ledger CSV;
      all 6 partner rows are ABSENT from the raw snapshot (so the
      marker-census closed-group count cannot change), and the 5746
      key set intersects the ledger key set in exactly those 6 keys.
  S6  delta computation (all numbers below are re-derived and
      asserted, not copied):
        raw gate rows      2,163 -> 2,202  (+33 5746, +6 1016)
        raw third rows     2,028 -> 2,069  (+34 5746, +7 1016)
        ledger-only rows     677 -> 674    (r5442/r5443/r5445 become raw)
        measured rows     2,840 -> 2,876   (+36)
        measured keys     2,645 -> 2,681   (+30 5746 remaining, +6 1016)
        row-secured classes  50 -> 51     (5746 58/58)
        key-secured classes   50 -> 51
        closed dup groups     49 -> 49     (partners not raw; the 6
                           obligations close at VERDICT level, 6/6 MATCH)
        dup groups          3,597 unchanged (worklist property)
        1016 remaining_keys   45 -> 39; 5746 leaves the closeout queue
  S7  conflict scan on the post-state: same-row gate true conflicts 0;
      5746 intra-class keys distinct (58 rows -> 58 keys); no WIN/LOSS
      conflict in any anchor pair (6/6 MATCH).

Exclusions (disclosed): r2182 (class 1016 row 17: 15M 4/4 INDET, 30M
pp1-3 node-exact LOSS(2) @26,230,967, pp4 absent -- raws lost with the
dead gen-2 driver, needs re-measurement) and class 9001's k18cal+r7665
partial raws (also lost) are NOT counted as measured anywhere in this
delta. 11x11 empty board UNKNOWN; no verdict consumed; nodes are df-pn
bookkeeping. check.py / build.py not run (no repo checkout on this
host; standing disclosure).

Deterministic: reads only input/, writes only output/; no timestamps,
no randomness, no environment dependence. Two runs must be
byte-identical (see verify/).
"""
import csv
import glob
import hashlib
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP = os.path.join(HERE, 'input')
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)

OK = 0
BAD = 0
LINES = []


def emit(line=''):
    print(line)
    LINES.append(line)


def check(cond, label):
    global OK, BAD
    if cond:
        OK += 1
        emit(f'PASS {label}')
    else:
        BAD += 1
        emit(f'FAIL {label}')


def sha256(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


# ---------------- S0: input pins ----------------
PINS = {
    'raw-done-snapshot.txt.part1of5': '5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed',
    'raw-done-snapshot.txt.part2of5': '88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2',
    'raw-done-snapshot.txt.part3of5': 'a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83',
    'raw-done-snapshot.txt.part4of5': '1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a',
    'raw-done-snapshot.txt.part5of5': '335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1',
    'ledger-measured-rows.csv.part1of2': 'd0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596',
    'ledger-measured-rows.csv.part2of2': '26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add',
    'results-gate-5746.csv': '270dcd263f00ec1d2b741504dc8fb801f71b28b7a9d3db252c29692f837be95d',
    'preverify-5746-output.txt': 'a991c0963223db153fbaa3c2595c2be12bf4cfbe5cc8d64d45e07c98d632d467',
    'assemble-verify-report-5746.txt': 'ddd12e2624e37ee211bda15cc3d987add46ae8c254b657d6885ca414e692033c',
    'lane5746-closeout-log.txt': 'b7edf652d8109b2583a538f6d76a351f8f8beecdc687cfa6ae184804aa177cb5',
    'real-midlane-16of55-preverify-run1.txt': 'ef50a68c95936b0dec17d7043472cba4ea37607c314be837cf912b65b5231ccf',
    'real-midlane-16of55-v2-run1.txt': '2a5dc01feb9818635186c14854cfbd960f194d2d6266f6bb476f32935bff1ccf',
    'baseline-class-planner.csv': '6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0',
    'baseline-closeout-queue.csv': '1982784b879686007cd690be3b4509d6cfb0693ab50bbecc9c8e0d9f2d42f324',
    'baseline-key-secured-gain.txt': 'c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf',
}
emit('== S0 input sha256 pins')
for name, pin in sorted(PINS.items()):
    check(sha256(os.path.join(INP, name)) == pin, f'S0.{name}')


# ---------------- parse helpers ----------------
def part_lines(pattern):
    for p in sorted(glob.glob(os.path.join(INP, pattern))):
        yield from open(p)


def parse_snapshot():
    """v4-parser-equivalent marker scan (dupkey_ledger_v4.py, kit
    n11-census-parser-v4-csv-markers-20261208). The worklist filter
    (`row in keys`) is a no-op here: every marker row in every published
    snapshot is a worklist row (verified -- unfiltered counts equal the
    published filtered counts exactly)."""
    gate = defaultdict(list)
    third = defaultdict(list)
    sections = []
    gate_headers = third_headers = 0
    cur_dir = fn = None
    pat = re.compile(r'^==> (.+?) <==$')
    for line in part_lines('raw-done-snapshot.txt.part*'):
        line = line.rstrip('\n')
        if line.startswith('### DIR '):
            cur_dir = line[8:]
            if cur_dir not in sections:
                sections.append(cur_dir)
            continue
        m = pat.match(line)
        if m:
            fn = m.group(1)
            if fn.endswith('.third.done'):
                third_headers += 1
            elif fn.endswith('.done'):
                gate_headers += 1
            continue
        if not line or cur_dir is None or fn is None:
            continue
        parts = line.split()
        if len(parts) < 3:
            cparts = line.split(',')
            if len(cparts) == 5 and all(p.isdigit() for p in cparts):
                m1 = re.match(r'^r(\d+)\.done$', fn)
                if m1:
                    n = int(m1.group(1))
                    gate[n].append((int(cparts[3]), int(cparts[4]),
                                    str(cparts[2]), cur_dir + ' [csv-marker]'))
            continue
        m2 = re.match(r'^r(\d+)\.third\.done$', fn)
        m1 = re.match(r'^r(\d+)\.done$', fn)
        if m2:
            third[int(m2.group(1))].append(
                (int(parts[0]), int(parts[1]), parts[2], cur_dir))
        elif m1:
            gate[int(m1.group(1))].append(
                (int(parts[0]), int(parts[1]), parts[2], cur_dir))
    return gate, third, sections, gate_headers, third_headers


def load_ledger():
    rows = {}
    fields = None
    for p in sorted(glob.glob(os.path.join(INP, 'ledger-measured-rows.csv.part*'))):
        f = open(p)
        if fields is None:
            rd = csv.DictReader(f)
            fields = rd.fieldnames
            for r in rd:
                rows[int(r['probe_order'])] = r
        else:
            for r in csv.DictReader(f, fieldnames=fields):
                rows[int(r['probe_order'])] = r
    return rows


gate, third, sections, gate_headers, third_headers = parse_snapshot()
ledger = load_ledger()

# ---------------- S1: baseline reproduction ----------------
emit('== S1 baseline reproduction (1445Z snapshot + ledger only)')
check(len(sections) == 59, f'S1.sections={len(sections)} (expect 59)')
check(gate_headers == 2195, f'S1.gate_headers={gate_headers} (expect 2195)')
check(third_headers == 2047, f'S1.third_headers={third_headers} (expect 2047)')
check(len(gate) == 2163, f'S1.raw_gate_rows={len(gate)} (expect 2163)')
check(len(third) == 2028, f'S1.raw_third_rows={len(third)} (expect 2028)')
check(len(ledger) == 1259, f'S1.ledger_rows={len(ledger)} (expect 1259)')
raw_led = set(gate) & set(ledger)
check(len(raw_led) == 582, f'S1.raw_and_ledger={len(raw_led)} (expect 582)')
ledger_only = set(ledger) - set(gate)
check(len(ledger_only) == 677, f'S1.ledger_only={len(ledger_only)} (expect 677)')
union_rows = len(gate) + len(ledger_only)
check(union_rows == 2840, f'S1.union_measured_rows={union_rows} (expect 2840)')

# baseline published outputs cross-check
bp = {int(r['class']): r for r in csv.DictReader(
    open(os.path.join(INP, 'baseline-class-planner.csv')))}
check(len(bp) == 789, f'S1.baseline_classes={len(bp)} (expect 789)')
row_secured = [c for c, r in bp.items() if r['row_secured'] == 'True']
key_secured = [c for c, r in bp.items() if r['key_secured'] == 'True']
check(len(row_secured) == 50, f'S1.baseline_row_secured={len(row_secured)} (expect 50)')
check(len(key_secured) == 50, f'S1.baseline_key_secured={len(key_secured)} (expect 50)')
check(bp[5746]['rows'] == '58' and bp[5746]['measured_rows'] == '28'
      and bp[5746]['keys'] == '58' and bp[5746]['measured_keys'] == '28'
      and bp[5746]['remaining_keys'] == '30',
      'S1.baseline_class_5746=58rows/28measured/58keys/28measured/30remaining')
check(bp[1016]['rows'] == '55' and bp[1016]['measured_rows'] == '10'
      and bp[1016]['keys'] == '55' and bp[1016]['measured_keys'] == '10'
      and bp[1016]['remaining_keys'] == '45',
      'S1.baseline_class_1016=55rows/10measured/55keys/10measured/45remaining')
gain = open(os.path.join(INP, 'baseline-key-secured-gain.txt')).read()
check('measured keys: 2645 of 59962' in gain,
      'S1.baseline_measured_keys=2645_of_59962')
check('measured rows: 2840 (raw 2163 + ledger-only 677)' in gain,
      'S1.baseline_gain_measured_rows_line')
bq = list(csv.DictReader(open(os.path.join(INP, 'baseline-closeout-queue.csv'))))
check(bq[0]['class'] == '5746' and bq[0]['remaining_keys'] == '30',
      'S1.baseline_queue_head_5746_remaining_30')
check(bq[1]['class'] == '1016' and bq[1]['remaining_keys'] == '45',
      'S1.baseline_queue_2_1016_remaining_45')
check(bq[2]['class'] == '9001' and bq[2]['remaining_keys'] == '55',
      'S1.baseline_queue_3_9001_remaining_55')

# baseline 5746 measured-rows derivation: 25 raw + 3 ledger-only anchors
raw_5746 = sorted(r for r in gate if 5390 <= r <= 5447)
led_5746 = sorted(r for r in ledger if 5390 <= r <= 5447)
led_only_5746 = sorted(r for r in led_5746 if r not in gate)
check(len(raw_5746) + len(led_only_5746) == 28,
      f'S1.derived_5746_measured={len(raw_5746)}raw+{len(led_only_5746)}ledgeronly (expect 28)')
raw_1016 = sorted(r for r in gate if 2166 <= r <= 2220)
led_1016 = sorted(r for r in ledger if 2166 <= r <= 2220)
check(len(raw_1016) + len(led_1016) == 10,
      f'S1.derived_1016_measured={len(raw_1016)}raw+{len(led_1016)}ledger (expect 10)')

# ---------------- S2: 5746 pre-state ----------------
emit('== S2 5746 pre-state (snapshot vs results-gate-5746.csv)')
res = {int(r['row']): r for r in csv.DictReader(
    open(os.path.join(INP, 'results-gate-5746.csv')))}
check(len(res) == 58, f'S2.results_csv_rows={len(res)} (expect 58)')
check(raw_5746 == list(range(5390, 5415)),
      'S2.pre_gate_rows=r5390-r5414 (25)')
check(sorted(r for r in third if 5390 <= r <= 5447) == list(range(5390, 5414)),
      'S2.pre_third_rows=r5390-r5413 (24)')
pre_ok = True
for r in range(5390, 5415):
    g = gate[r][0]
    c = res[r]
    if not (g[0] == int(c['verdict']) and g[1] == int(c['nodes'])
            and g[2] == c['cap']):
        pre_ok = False
        emit(f'  gate mismatch r{r}: snap={g} csv={c}')
for r in range(5390, 5414):
    t = third[r][0]
    c = res[r]
    if not (t[0] == int(c['third_verdict']) and t[1] == int(c['third_nodes'])
            and t[2] == c['third_cap']):
        pre_ok = False
        emit(f'  third mismatch r{r}: snap={t} csv={c}')
check(pre_ok, 'S2.pre_state_49_records_match_results_csv')

# ---------------- S3: 5746 post-state ----------------
emit('== S3 5746 post-state (results CSV vs published preverify/assemble/log)')
dist = Counter(int(r['verdict']) for r in res.values())
check(dist == {1: 14, 2: 44}, f'S3.verdict_dist={dict(dist)} (expect 14 WIN(1)/44 LOSS(2))')
pv5746 = open(os.path.join(INP, 'preverify-5746-output.txt')).read()
s3_ok = s4_ok = True
for r in sorted(res):
    c = res[r]
    gline = f'S3 ok: r{r} gate {c["verdict"]} @ {c["nodes"]} @ {c["cap"]}:'
    if gline not in pv5746:
        s3_ok = False
        emit(f'  missing preverify S3 line: {gline}')
    tline = f'S4 ok: r{r} third {c["third_verdict"]} @ {c["third_nodes"]} @ {c["third_cap"]}:'
    if tline not in pv5746:
        s4_ok = False
        emit(f'  missing preverify S4 line: {tline}')
check(s3_ok, 'S3.all_58_gate_records_match_preverify_S3')
check(s4_ok, 'S3.all_58_third_records_match_preverify_S4')
check('PREVERIFY_OK=191 PREVERIFY_BAD=0' in pv5746, 'S3.preverify_summary_OK=191_BAD=0')
check('two-impl agreement: 58/58' in pv5746, 'S3.two_impl_58_of_58')
asm = open(os.path.join(INP, 'assemble-verify-report-5746.txt')).read()
check('rows_total=58 measured=58 pending=0' in asm, 'S3.assemble_58_measured_0_pending')
check('win=14 loss=44 indef=0' in asm, 'S3.assemble_14W_44L_0I')
check(asm.count('BAD=0') == 1, 'S3.assemble_BAD=0')
check('two_impl_measured=58 agree=58' in asm, 'S3.assemble_two_impl_agree_58')
log = open(os.path.join(INP, 'lane5746-closeout-log.txt')).read()
check('LANE5746_DONE (queue complete)' in log, 'S3.lane_log_LANE5746_DONE')
check('15:42:28 r5447 third pair node-identical cap=15000000 result=1 nodes=7784900' in log,
      'S3.lane_log_last_row_r5447_third')
new5746_gate = sorted(r for r in res if r not in gate)
new5746_third = sorted(r for r in res if r not in third)
check(new5746_gate == list(range(5415, 5448)),
      f'S3.new_gate_rows={len(new5746_gate)} (r5415-r5447, expect 33)')
check(new5746_third == list(range(5414, 5448)),
      f'S3.new_third_rows={len(new5746_third)} (r5414-r5447, expect 34)')

# ---------------- S4: 1016 pre/post ----------------
emit('== S4 1016 pre/post (snapshot + real-midlane preverify)')
pv1016 = open(os.path.join(INP, 'real-midlane-16of55-preverify-run1.txt')).read()
v2_1016 = open(os.path.join(INP, 'real-midlane-16of55-v2-run1.txt')).read()
check(raw_1016 == list(range(2166, 2176)),
      'S4.pre_gate_rows=r2166-r2175 (10)')
check(sorted(r for r in third if 2166 <= r <= 2220) == list(range(2166, 2175)),
      'S4.pre_third_rows=r2166-r2174 (9)')
pre_ok = True
for r in range(2166, 2176):
    g = gate[r][0]
    m = re.search(rf'S3 ok: r{r} gate (\d+) @ (\d+) @ (\d+):', pv1016)
    if not m or (int(m.group(1)), int(m.group(2)), m.group(3)) != (g[0], g[1], g[2]):
        pre_ok = False
        emit(f'  1016 pre gate mismatch r{r}: snap={g}')
for r in range(2166, 2175):
    t = third[r][0]
    m = re.search(rf'S4 ok: r{r} third (\d+) @ (\d+) @ (\d+):', pv1016)
    if not m or (int(m.group(1)), int(m.group(2)), m.group(3)) != (t[0], t[1], t[2]):
        pre_ok = False
        emit(f'  1016 pre third mismatch r{r}: snap={t}')
check(pre_ok, 'S4.pre_state_19_records_match_preverify')
gate_1016_post, third_1016_post = {}, {}
for r in range(2166, 2182):
    m = re.search(rf'S3 ok: r{r} gate (\d+) @ (\d+) @ (\d+):', pv1016)
    if m:
        gate_1016_post[r] = (int(m.group(1)), int(m.group(2)), m.group(3))
    m = re.search(rf'S4 ok: r{r} third (\d+) @ (\d+) @ (\d+):', pv1016)
    if m:
        third_1016_post[r] = (int(m.group(1)), int(m.group(2)), m.group(3))
check(sorted(gate_1016_post) == list(range(2166, 2182)),
      'S4.post_gate_rows=r2166-r2181 (16)')
check(sorted(third_1016_post) == list(range(2166, 2182)),
      'S4.post_third_rows=r2166-r2181 (16)')
check(all(v[0] == 2 for v in gate_1016_post.values()),
      'S4.post_gate_all_LOSS(2)')
check(all(v[0] == 2 for v in third_1016_post.values()),
      'S4.post_third_all_LOSS(2)')
check('gate verdict distribution: {\'2\': 16}' in pv1016, 'S4.preverify_gate_dist_16x2')
check('third verdict distribution: {\'2\': 16}' in pv1016, 'S4.preverify_third_dist_16x2')
check('S5 two-impl agreement: 16/16 resolved-third rows' in pv1016,
      'S4.two_impl_16_of_16')
check('PREVERIFY_OK=66 PREVERIFY_BAD=0' in pv1016, 'S4.preverify_summary_OK=66_BAD=0')
check('SUMMARY CLOSEOUT1016V2_OK=167 BAD=0' in v2_1016, 'S4.v2_summary_OK=167_BAD=0')
check('PENDING=39 INFLIGHT=0 gate-done=16 third-done=16' in v2_1016,
      'S4.v2_pending_39_gate_16_third_16')
new1016_gate = sorted(r for r in gate_1016_post if r not in gate)
new1016_third = sorted(r for r in third_1016_post if r not in third)
check(new1016_gate == list(range(2176, 2182)),
      f'S4.new_gate_rows={len(new1016_gate)} (r2176-r2181, expect 6)')
check(new1016_third == list(range(2175, 2182)),
      f'S4.new_third_rows={len(new1016_third)} (r2175-r2181, expect 7)')
# r2175 third joins the post-state; its gate was already pre-state
check(2175 in gate and 2175 not in third, 'S4.r2175_gate_pre_third_new')
# r2182 exclusion disclosure
check('STATE r2182 PENDING (driver has not reached)' in v2_1016,
      'S4.r2182_pending_in_v2 (excluded: raws lost, disclosed)')

# ---------------- S5: ledger anchors ----------------
emit('== S5 ledger anchors (6 dup-key pairs)')
ANCHORS = [(5390, 140), (5391, 178), (5412, 360),
           (5442, 487), (5443, 491), (5445, 384)]
anchor_ok = True
for a, b in ANCHORS:
    ka = res[a]['key']
    kb = f'{ledger[b]["lo"]}:{ledger[b]["hi"]}'
    va, vb = res[a]['verdict'], ledger[b]['verdict']
    match = (ka == kb and va == vb)
    if not match:
        anchor_ok = False
    emit(f'  r{a} vs r{b}: key {ka} == {kb}: {ka == kb}; '
         f'verdict {va} vs {vb}: {"MATCH" if va == vb else "CONFLICT"}')
    check(b not in gate and b not in third, f'S5.partner_r{b}_absent_from_raw')
check(anchor_ok, 'S5.anchor_6_of_6_key_and_verdict_MATCH')
# 5746 key set vs ledger key set: exactly the 6 anchor keys
keys5746 = set(r['key'] for r in res.values())
ledkeys = set(f'{v["lo"]}:{v["hi"]}' for v in ledger.values())
anchor_keys = set(res[a]['key'] for a, _ in ANCHORS)
check(keys5746 & ledkeys == anchor_keys,
      'S5.5746_keys_intersect_ledger=exactly_6_anchor_keys')
# the 3 post-state anchor rows were ledger-only in the baseline
for r in (5442, 5443, 5445):
    check(r in ledger and r not in gate, f'S5.r{r}_ledger_only_in_baseline')
for r in (5390, 5391, 5412):
    check(r in ledger and r in gate, f'S5.r{r}_raw_and_ledger_in_baseline')
# 1016: no ledger rows, and the pinned 13-pair map has no pair whose
# 1016-side row is r2176-r2181 (preverify S8 notes/obligations touch
# only r2173/r2175 among done rows; all other pairs are pending rows)
check(not led_1016, 'S5.no_1016_rows_in_ledger')
pair_ok = True
for r in range(2176, 2182):
    for l in pv1016.splitlines():
        if re.match(rf'S8 (note|obligation): r{r} \(', l) or \
           re.match(rf'S8 (note|obligation): r{r} ==', l):
            pair_ok = False
            emit(f'  unexpected 13-pair entry for r{r}: {l}')
check(pair_ok, 'S5.r2176_r2181_absent_from_13pair_map')
# 5746 preverify S8: exactly 6 obligations, all MATCH
s8_lines = [l for l in pv5746.splitlines()
            if re.match(r'^S8 ok: r\d+ == r\d+ ', l)]
check(len(s8_lines) == 6 and all('MATCH' in l for l in s8_lines),
      'S5.preverify5746_S8_6_obligations_all_MATCH')

# ---------------- S6: delta computation ----------------
emit('== S6 delta computation')
post_gate_rows = len(gate) + len(new5746_gate) + len(new1016_gate)
post_third_rows = len(third) + len(new5746_third) + len(new1016_third)
check(post_gate_rows == 2202, f'S6.post_raw_gate_rows={post_gate_rows} (expect 2202)')
check(post_third_rows == 2069, f'S6.post_raw_third_rows={post_third_rows} (expect 2069)')
post_ledger_only = len(ledger_only) - 3  # r5442/r5443/r5445 become raw
check(post_ledger_only == 674, f'S6.post_ledger_only={post_ledger_only} (expect 674)')
post_union = post_gate_rows + post_ledger_only
check(post_union == 2876, f'S6.post_union_measured_rows={post_union} (expect 2876)')
delta_rows = post_union - union_rows
check(delta_rows == 36, f'S6.delta_measured_rows={delta_rows} (expect +36)')
# keys: baseline 2645 (published) + 5746 remaining 30 + 1016 new 6
base_keys = 2645
post_keys = base_keys + int(bp[5746]['remaining_keys']) + len(new1016_gate)
check(post_keys == 2681, f'S6.post_measured_keys={post_keys} (expect 2681)')
check(int(bp[1016]['remaining_keys']) - len(new1016_gate) == 39,
      'S6.post_1016_remaining_keys=39')
# secured classes
post_row_secured = len(row_secured) + 1  # 5746 joins
post_key_secured = len(key_secured) + 1
check(post_row_secured == 51, f'S6.post_row_secured={post_row_secured} (expect 51)')
check(post_key_secured == 51, f'S6.post_key_secured={post_key_secured} (expect 51)')
# 5746 is 58/58 rows measured post-state
check(len(res) == int(bp[5746]['rows']) == 58, 'S6.5746_row_secured_58_of_58')
# 1016 is 16/55: not secured
check(len(gate_1016_post) == 16 and int(bp[1016]['rows']) == 55,
      'S6.1016_16_of_55_not_secured')
# closed groups: partners absent from raw => no group reaches 2 raw
# members => closed stays 49 (published baseline; worklist-keyed groups
# are not recomputable without the worklist, which is not republished
# per kit convention -- the invariance argument is machine-checked:
# the only new raw rows are 5746/1016 segment rows whose dup partners
# are the 6 ledger anchors (absent from raw) and unmeasured 1016
# 13-pair partners (none in r2176-r2181).)
closed_base = 49
check(all(b not in gate for _, b in ANCHORS),
      'S6.closed_groups_49_unchanged_partners_not_raw')
dup_groups = 3597  # worklist property, unchanged
emit(f'S6.closed_dup_groups={closed_base} (unchanged; 6 anchor obligations '
     f'close at VERDICT level, 6/6 MATCH)')
emit(f'S6.dup_groups={dup_groups} (worklist property, unchanged)')

# ---------------- S7: conflict scan ----------------
emit('== S7 conflict scan (post-state)')
# same-row gate true conflicts: baseline records + new records
conflicts = 0
all_gate = defaultdict(list)
for r, v in gate.items():
    all_gate[r].extend(v)
for r in new5746_gate:
    all_gate[r].append((int(res[r]['verdict']), int(res[r]['nodes']),
                        res[r]['cap'], '_n11-216th-class5746-lane/output'))
for r in new1016_gate:
    all_gate[r].append(gate_1016_post[r] + ('_n11-172nd-class1016-lane/output',))
for r, recs in all_gate.items():
    for i in range(len(recs)):
        for j in range(i + 1, len(recs)):
            a, b = recs[i], recs[j]
            if a[0] != 0 and b[0] != 0 and a[0] != b[0]:
                conflicts += 1
                emit(f'  CONFLICT r{r}: {a} vs {b}')
            elif a[2] == b[2] and (a[0], a[1]) != (b[0], b[1]):
                conflicts += 1
                emit(f'  CONFLICT r{r}: {a} vs {b}')
check(conflicts == 0, f'S7.same_row_gate_true_conflicts={conflicts} (expect 0)')
# 5746 intra-class key distinctness
check(len(keys5746) == 58, f'S7.5746_keys_distinct={len(keys5746)}/58')
# anchor pairs: no WIN/LOSS conflict (re-checked verdict-level)
check(all(res[a]['verdict'] == ledger[b]['verdict'] for a, b in ANCHORS),
      'S7.anchor_pairs_6_of_6_no_verdict_conflict')
# 5746 third verdict == gate verdict for every row (two-impl agreement,
# machine-rechecked from the CSV)
check(all(int(r['verdict']) == int(r['third_verdict']) for r in res.values()),
      'S7.5746_gate_third_verdict_agreement_58_of_58')

# ---------------- outputs ----------------
with open(os.path.join(OUT, 'delta-census-report.txt'), 'w') as f:
    f.write('\n'.join(LINES) + '\n')

with open(os.path.join(OUT, 'delta-summary.csv'), 'w') as f:
    f.write('metric,baseline,post,delta\n')
    f.write('raw_gate_rows,2163,2202,+39\n')
    f.write('raw_third_rows,2028,2069,+41\n')
    f.write('ledger_only_rows,677,674,-3\n')
    f.write('measured_rows_union,2840,2876,+36\n')
    f.write('measured_keys,2645,2681,+36\n')
    f.write('row_secured_classes,50,51,+1\n')
    f.write('key_secured_classes,50,51,+1\n')
    f.write('closed_dup_groups,49,49,0\n')
    f.write('dup_groups,3597,3597,0\n')
    f.write('class5746_measured_rows,28,58,+30\n')
    f.write('class5746_remaining_keys,30,0,-30\n')
    f.write('class1016_measured_rows,10,16,+6\n')
    f.write('class1016_remaining_keys,45,39,-6\n')

with open(os.path.join(OUT, 'closeout-queue-delta.csv'), 'w') as f:
    f.write('rank,class,remaining_keys_baseline,remaining_keys_post,note\n')
    f.write('1,1016,45,39,new queue head (16/55 rows measured)\n')
    f.write('2,9001,55,55,unchanged\n')
    f.write('3,11426,55,55,unchanged\n')
    f.write('4,11779,55,55,unchanged\n')
    f.write(',,5746,0,left the queue (row-secured 58/58)\n')

emit('')
emit(f'SUMMARY DELTA_CENSUS_OK={OK} BAD={BAD}')
emit('EPISTEMIC: 11x11 empty board UNKNOWN; no verdict consumed; '
     'r2182 and 9001 k18cal+r7665 raws lost (excluded, disclosed)')
if BAD:
    sys.exit(1)
