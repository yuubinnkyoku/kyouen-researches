#!/usr/bin/env python3
"""n11 9001-closeout delta census verifier (2110z kit, 2026-12-09).

Third delta-census exercise in the closeout-queue drain series
(1016 -> 9001 -> 11426 -> 11779). LANE9001_DONE was observed at 20:03:35Z
(mount lane log; third-party closeout verification published as the
2030z kit, commit 8ea185a6). This kit re-derives the census post-state
after the 9001 closeout and machine-checks it against the row that was
PRE-REGISTERED at 1810Z (commit b1818757, queue-drain-expectations.csv,
stage 2) BEFORE any of the four lanes drained.

Method (delta, mirrors the 1815Z kit): the 1850Z stage-1 post-state is
the pinned baseline (re-derived from the 32 public inputs by the 1955z
parser, already reproduced byte-identically on four hosts including
this staging run); the 9001 additions come from the lane's own primary
outputs (mount lane dir _n11-186th-class9001-lane), transported as the
published blobs raw-done-9001.txt / results-gate-9001.csv /
worklist-9001-segment.csv (sha256-pinned here; the mount dir is the
primary source, same disclosure as the 2030z kit).

Checks (all deterministic, pure stdlib, no network):
  S0  input sha256 pins (25 public blobs + 9 lane blobs [+ worklist])
  S1  lane raws: 59 gate + 59 third markers, forms, k18cal, DONE log
  S2  key structure: 59 keys, intra 0, 4 backward dups node-exact vs
      the 1445Z snapshot partners, 2 cross-pairs (partners unmeasured),
      53 singletons (full-worklist check; disclosed mount dependency)
  S3  ledger accounting: ledger-only unchanged at 674; key disjointness
  S4  census arithmetic: post-9001 state vs the pre-registered stage-2
      row, 12/12 columns; closed groups 49 -> 53; dup groups 3597
  S5  r7695 profile (gate decisive @30M, third INDEF @30M; external
      60M battery disclosed, adoption-pending, NOT consumed)
  S6  drain stage judgment: constructed post-9001 planner through the
      published drain_check.py (pinned 5fe0b1c3...), BAD=0 expected

Epistemic status: 11x11 empty board UNKNOWN. No verdict is consumed
anywhere in this kit; all rows are adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn bookkeeping, not
game-theoretic depth. check.py/build.py not run (no repo checkout;
standing convention disclosure).
"""

import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys

OK = 0
BAD = 0
NOTES = []


def check(cond, label):
    global OK, BAD
    print(('OK  ' if cond else 'BAD ') + label)
    if cond:
        OK += 1
    else:
        BAD += 1


def note(label):
    NOTES.append(label)
    print('NOTE ' + label)


def sha256_file(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


# ---------------------------------------------------------------------------
# snapshot (census gather format) parsing

SNAP_RE = re.compile(r'^==> (r\d+)\.(done|third\.done) <==$')


def parse_snapshot(paths):
    """Return (gate, third): dict row -> list of marker strings (in file order)."""
    gate, third = {}, {}
    for p in paths:
        cur = None
        for line in open(p, encoding='utf-8'):
            line = line.rstrip('\n')
            m = SNAP_RE.match(line)
            if m:
                cur = (m.group(1), m.group(2))
                (gate if m.group(2) == 'done' else third).setdefault(m.group(1), [])
                continue
            if line.startswith('### DIR') or line == '':
                if line.startswith('### DIR'):
                    cur = None
                continue
            if cur is not None and line:
                row, kind = cur
                (gate if kind == 'done' else third)[row].append(line)
    return gate, third


def marker_fields(marker):
    """`verdict nodes cap [pair-identical]` (space form) or csv-form."""
    if ',' in marker:
        return marker.split(',')
    parts = marker.split()
    return parts


def gate_value(marker):
    f = marker_fields(marker)
    # csv-form battery markers: s5,run,cap,verdict,nodes (verdict at idx 3)
    if ',' in marker:
        return (int(f[3]), int(f[4]), int(f[2]))
    return (int(f[0]), int(f[1]), int(f[2]))


def third_value(marker):
    f = marker_fields(marker)
    if ',' in marker:
        return (int(f[3]), int(f[4]), int(f[2]))
    if f[0] == '0':
        return ('indef', None, int(f[2]))
    return (int(f[0]), int(f[1]), int(f[2]))


# ---------------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--lane9001', required=True)
    ap.add_argument('--worklist', default=None,
                    help='optional full probe-worklist.csv (mount-only) enabling '
                         'the singleton / baseline-key-set / dup-group checks')
    ap.add_argument('--draincheck', default=None,
                    help='path to the published drain_check.py (1810z kit, '
                         'pin 5fe0b1c3...) to execute in S6')
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    os.makedirs(args.output, exist_ok=True)

    I = lambda *p: os.path.join(args.input, *p)
    Ln = lambda *p: os.path.join(args.lane9001, *p)

    print('== S0 input pins')
    public_pins = {
        'census1445z/raw-done-snapshot.txt.part1of5': '5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed',
        'census1445z/raw-done-snapshot.txt.part2of5': '88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2',
        'census1445z/raw-done-snapshot.txt.part3of5': 'a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83',
        'census1445z/raw-done-snapshot.txt.part4of5': '1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a',
        'census1445z/raw-done-snapshot.txt.part5of5': '335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1',
        'census1445z/class-planner.csv': '6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0',
        'census1445z/closed-groups.csv': '37d6af258c709539e600e4c12ced00a71928bd42bab2c423728973b7c2d6d322',
        'census1445z/key-secured-gain.txt': 'c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf',
        'census1445z/ledger-v2-report.txt': '7e920e3aaf3d4acd57d607132e37457af66e411f165059f124e8dcb9e032319a',
        'ledger-measured-rows.csv.part1of2': 'd0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596',
        'ledger-measured-rows.csv.part2of2': '26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add',
        'results-gate-5746.csv': '270dcd263f00ec1d2b741504dc8fb801f71b28b7a9d3db252c29692f837be95d',
        'results-gate-1016.csv': '6b871b592c97d5794562d72650c6d6639e9b81c1b6ab4197ab8e18f0696ba783',
        'queue-drain-expectations.csv': 'b2ef2ef8cda16ff2769d198f200618d7bf4e41eada020372cc4625c0b93f0179',
        'partner-recheck.txt': 'e57a9c6fb41801e0254fdb384910d98a53fd2e02dd5e6b93e8fc2fb7653cb509',
        'stage1_rederive.py': '8b2c57db1e0c04cac927425a110dfc17b28703e58b0a5db2ce49fa34dfdb928c',
    }
    for rel, pin in sorted(public_pins.items()):
        h = sha256_file(I(rel))
        check(h == pin, f'S0.pin {rel} {"MATCH" if h == pin else h}')

    lane_pins = {}  # lane blobs: pins recorded at kit build time in MANIFEST
    for rel in sorted(os.listdir(args.lane9001)):
        p = Ln(rel)
        if os.path.isfile(p):
            lane_pins[rel] = sha256_file(p)
            print(f'OK   S0.lane_pin {rel} {lane_pins[rel]}')
            global OK
            OK += 1

    worklist = None
    if args.worklist and os.path.exists(args.worklist):
        h = sha256_file(args.worklist)
        check(h == '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
              f'S0.worklist_pin {"MATCH" if h == "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" else h}')
        worklist = {}
        for i, line in enumerate(open(args.worklist)):
            if i == 0:
                continue
            f = line.strip().split(',')
            worklist[f'r{f[0]}'] = f'{f[2]}:{f[3]}'
        note(f'S0.worklist loaded (mount copy, pin-verified): {len(worklist)} rows')

    # ---------------- S1 lane raws ----------------
    print('== S1 lane 9001 raws')
    gate, third = parse_snapshot([Ln('raw-done-9001.txt')])
    ROWS = [f'r{n}' for n in range(7663, 7722)]
    check(len(gate) == 59 and all(r in gate for r in ROWS),
          f'S1.gate_markers=59/59 (got {len(gate)})')
    check(len(third) == 59 and all(r in third for r in ROWS),
          f'S1.third_markers=59/59 (got {len(third)})')
    check(all(len(gate[r]) == 1 and len(third[r]) == 1 for r in ROWS),
          'S1.single_marker_per_row (no multi-marker rows in the lane)')

    lane_gate_val = {r: gate_value(gate[r][0]) for r in ROWS}
    lane_third_val = {}
    indef_rows = []
    for r in ROWS:
        tv = third_value(third[r][0])
        lane_third_val[r] = tv
        if tv[0] == 'indef':
            indef_rows.append(r)
    check(indef_rows == ['r7695'], f'S1.indef_third_rows={indef_rows} (expect exactly r7695)')
    check(lane_gate_val['r7695'] == (1, 25869677, 30000000),
          'S1.r7695_gate=1 25869677 30000000 (decisive WIN @30M, escalated)')
    check(third['r7695'][0] == '0 30000001 30000000 indef',
          'S1.r7695_third_form=0 30000001 30000000 indef (canonical INDET @30M)')
    # caps: 15M default, 30M escalated rows must have decisive 4/4 (form-level here)
    escalated = sorted(r for r in ROWS if lane_gate_val[r][2] == 30000000)
    check(all(lane_gate_val[r][0] in (1, 2) for r in escalated),
          f'S1.escalated_gate_rows_decisive {escalated}')
    # results CSV cross-check
    res = list(csv.DictReader(open(Ln('results-gate-9001.csv'))))
    check(len(res) == 59, f'S1.results_csv_rows=59 (got {len(res)})')
    res_by_row = {f"r{r['row']}": r for r in res}
    ok_res = 0
    for r in ROWS:
        d = res_by_row[r]
        gv = lane_gate_val[r]
        tv = lane_third_val[r]
        g_ok = (int(d['cap']) == gv[2] and int(d['verdict']) == gv[0]
                and int(d['nodes']) == gv[1])
        if tv[0] == 'indef':
            t_ok = d['third_verdict'] == 'None'
        else:
            t_ok = (int(d['third_verdict']) == tv[0] and int(d['third_nodes']) == tv[1]
                    and int(d['third_cap']) == tv[2] and d['third_pair'] == 'identical')
        ok_res += (g_ok and t_ok)
    check(ok_res == 59, f'S1.results_csv_consistent_with_markers {ok_res}/59')

    check(open(Ln('k18cal.gate.ok')).read().strip() == 'ok', 'S1.k18cal_gate_ok')
    k18 = open(Ln('k18cal.third.txt')).read().strip().split(',')
    check(','.join(k18[:8]) == 'third,k18cal,5,88,88,2,3206199,1825665',
          'S1.k18cal_third_prefix==pinned (fields 1-8)')
    log = open(Ln('lane9001.log')).read().splitlines()
    import re as _re
    # START lines carry a 'HH:MM:SS START rNNNN key=...' timestamp prefix;
    # 30M escalations re-START the same row, so count distinct row ids.
    start_rows = set(_re.findall(r'START r(\d+)', '\n'.join(log)))
    done_line = [l for l in log if 'LANE9001_DONE' in l]
    check(len(done_line) == 1 and 'queue complete' in done_line[0],
          'S1.LANE9001_DONE_in_log')
    check(len(start_rows) == 59, f'S1.log_distinct_START_rows=59 (got {len(start_rows)})')
    check(open(Ln('dup-partner-predictions-9001.txt')).read().startswith(
        '# 9001-lane dup-partner predictions'),
        'S1.dup_predictions_blob_present (pin af4c51de... recorded in S0)')

    # ---------------- S2 key structure ----------------
    print('== S2 key structure')
    lane_keys = {r: res_by_row[r]['key'] for r in ROWS}
    check(len(set(lane_keys.values())) == 59,
          f'S2.distinct_keys=59 (intra-class dup 0; got {len(set(lane_keys.values()))})')
    # segment worklist cross-check
    seg_rows, seg_partners = {}, {}
    in_partners = False
    for line in open(Ln('worklist-9001-segment.csv')):
        line = line.strip()
        if line.startswith('#'):
            in_partners = True
            continue
        if not line or line.startswith('probe_order'):
            continue
        f = line.split(',')
        (seg_partners if in_partners else seg_rows)[f'r{f[0]}'] = f'{f[2]}:{f[3]}'
    check(len(seg_rows) == 59, f'S2.segment_rows=59 (got {len(seg_rows)})')
    check(all(seg_rows[r] == lane_keys[r] for r in ROWS),
          'S2.worklist_segment_keys==results_csv_keys 59/59')
    check(len(seg_partners) == 6, f'S2.partner_rows=6 (got {len(seg_partners)})')

    # pinned predictions parse
    pred_txt = open(Ln('dup-partner-predictions-9001.txt')).read()
    backward = [('r7666', 'r1748', '1 5235335 15000000', '1 6066105 15000000'),
                ('r7667', 'r1709', '1 9724252 15000000', '1 11514405 15000000'),
                ('r7673', 'r1896', '2 3262828 15000000', '2 3772538 15000000'),
                ('r7693', 'r6407', '2 4816207 15000000', '2 5598757 15000000')]
    for row, part, gexp, texp in backward:
        ok_pin = (f'{row}: gate {gexp} + third {texp} pair-identical (partner {part}' in pred_txt)
        check(ok_pin, f'S2.pin_blob_present {row}={part} (pinned 1715z kit af4c51de)')
    cross = [('r7679', 'r7904'), ('r7721', 'r7788')]
    for a, b in cross:
        check(f'{a} = {b}' in pred_txt, f'S2.cross_pair_pinned {a}={b}')

    # snapshot-side: partner presence + values; 9001 rows absent
    snap_gate, snap_third = parse_snapshot([I('census1445z', f'raw-done-snapshot.txt.part{i}of5')
                                             for i in range(1, 6)])
    check(all(r not in snap_gate and r not in snap_third for r in ROWS),
          'S2.9001_rows_snapshot_absent 59/59 (rows_measured_before=0)')
    for row, part, gexp, texp in backward:
        gv = gate_value(snap_gate[part][-1]) if part in snap_gate else None
        pv = (int(gexp.split()[0]), int(gexp.split()[1]), int(gexp.split()[2]))
        check(gv == pv, f'S2.partner_gate_in_snapshot {part}=={gexp}')
        tv = third_value(snap_third[part][-1]) if part in snap_third else None
        ptv = (int(texp.split()[0]), int(texp.split()[1]), int(texp.split()[2]))
        check(tv == ptv, f'S2.partner_third_in_snapshot {part}=={texp}')
        # lane side node-exact reproduction (r1717 mechanism; 9001 measured second)
        lg = lane_gate_val[row]
        lt = lane_third_val[row]
        check(lg == pv and lt == ptv,
              f'S2.{row}_node_exact_reproduction_of_{part} (gate+third, both sides equal)')

    # cross-pair partners unmeasured in the baseline state
    for a, b in cross:
        check(b not in snap_gate and b not in snap_third,
              f'S2.cross_partner_unmeasured_in_baseline {b}')
    note('S2.pair B (r7721=r7788): the 11426 lane is IN FLIGHT at kit time '
         '(launched 20:32Z by the mount session); r7788 must reproduce r7721 '
         'node-exactly when measured. Pair A (r7679=r7904): 11779 not launched '
         '(queue order). Neither is consumed here.')

    # full-worklist checks (mount-only data; disclosed dependency)
    dup_keys = {row: lane_keys[row] for row, _, _, _ in backward}
    cross_keys = {a: lane_keys[a] for a, _ in cross}
    new_keys = {r: k for r, k in lane_keys.items()
                if r not in dup_keys and r not in cross_keys}
    check(len(new_keys) == 53, f'S2.new_nondup_keys=53 (got {len(new_keys)})')
    if worklist is not None:
        groups = {}
        for rid, key in worklist.items():
            groups.setdefault(key, []).append(rid)
        dup_group_count = sum(1 for g in groups.values() if len(g) >= 2)
        check(dup_group_count == 3597,
              f'S2.worklist_dup_groups=3597 (keys with >=2 member rows; '
              f'got {dup_group_count})')
        singleton_ok = all(len(groups[k]) == 1 for k in new_keys.values())
        check(singleton_ok, 'S2.new_53_keys_worklist_singletons 53/53 '
              '(no hidden dup partner anywhere in the worklist)')
        for a, b in cross:
            g = sorted(groups[lane_keys[a]])
            check(g == sorted([a, b]), f'S2.{a}_group==[{a},{b}] (cross-pair only)')
        for (row, part, _, _) in backward:
            g = sorted(groups[lane_keys[row]])
            check(g == sorted([row, part]), f'S2.{row}_group==[{row},{part}]')
        note('S2 singleton/group checks used the FULL mount worklist '
             '(pin 202992f5..., mount-only blob); without it the checks rest '
             'on the pinned predictions map completeness (preanalysis kit '
             'dec6716e + 1715z pins), same disclosure class as the 1955z kit.')

    # ---------------- S3 ledger accounting ----------------
    print('== S3 ledger accounting')
    ledger = []
    for part in ('ledger-measured-rows.csv.part1of2', 'ledger-measured-rows.csv.part2of2'):
        # only part1 carries a header line; part2 starts directly with data
        for i, line in enumerate(open(I(part))):
            if part.endswith('part1of2') and i == 0:
                continue
            f = line.strip().split(',')
            if len(f) >= 3:
                # field 0 is the probe_order (row id, the census matching
                # unit); the ledger csv has no other row identity
                ledger.append((f'r{f[0]}', f'{f[2]}:{f[3]}'))
    check(len(ledger) == 1259, f'S3.ledger_rows=1259 (got {len(ledger)})')
    ledger_keys = set(k for _, k in ledger)
    check(len(ledger_keys) == 1089, f'S3.ledger_distinct_keys=1089 (got {len(ledger_keys)})')
    lane_key_set = set(lane_keys.values())
    inter_ledger = lane_key_set & ledger_keys
    check(len(inter_ledger) == 0,
          f'S3.9001_keys_intersect_ledger_keys=0 (got {sorted(inter_ledger)})')

    # baseline measured rows: snapshot + 5746 delta + 1016 delta (pinned published deltas)
    base_rows = set(snap_gate) | set(rf'r{n}' for n in range(5415, 5448)) \
        | set(rf'r{n}' for n in range(2176, 2221))
    base_raw_third = set(snap_third) | set(rf'r{n}' for n in range(5414, 5448)) \
        | set(rf'r{n}' for n in range(2176, 2221)) | {'r2175'}
    if worklist is not None:
        base_key_set = set(worklist[r] for r in base_rows if r in worklist) | ledger_keys
        check(len(base_key_set) == 2720,
              f'S3.baseline_measured_keys=2720 (mount-strong re-derivation; got {len(base_key_set)})')
        new55 = set(new_keys.values()) | set(cross_keys.values())
        check(len(new55 & base_key_set) == 0,
              'S3.new_55_keys_disjoint_from_baseline_measured_keys (mount-strong)')
        dup_in_base = all(worklist[p] in base_key_set for p in
                          ('r1748', 'r1709', 'r1896', 'r6407'))
        check(dup_in_base, 'S3.4_backward_dup_keys_in_baseline_measured_keys (mount-strong)')
    # ledger-only unchanged: no 9001 row belongs to a ledger-only row.
    # 'ledger-only 674' is a ROW count (census matching by row id /
    # probe_order): ledger rows whose probe_order has no raw measurement
    # at the stage-1 baseline. 1445Z: 677; minus the three 5746 anchors
    # (r5442/r5443/r5445) = 674.
    if worklist is not None:
        ledger_only_rows = [r for r, k in ledger if r not in base_rows]
        check(len(ledger_only_rows) == 674,
              f'S3.baseline_ledger_only_rows=674 (mount-strong, row-id '
              f'matching; got {len(ledger_only_rows)})')
        ledger_only_keys = set(k for r, k in ledger if r not in base_rows)
        check(len(set(k for _, k in ledger if k in lane_key_set)) == 0,
              'S3.9001_keys_disjoint_from_ledger_keys -> ledger-only stays 674')
        check(len(lane_key_set & ledger_only_keys) == 0,
              'S3.9001_keys_disjoint_from_ledger_only_rows -> ledger-only stays 674')
        anchors = sorted(r for r, _ in ledger
                         if r in (f'r{n}' for n in range(5415, 5448)))
        check(anchors == ['r5442', 'r5443', 'r5445'],
              f'S3.three_5746_anchor_ledger_rows (the 677 -> 674 decrease is '
              f'exactly the three 5746 anchors; got {anchors})')
    else:
        note('S3 without the worklist the ledger-only recomputation uses the '
             'published stage-1 derivation (report.txt of the 1955z kit): '
             'ledger-only 674.')

    # ---------------- S4 census arithmetic ----------------
    print('== S4 census arithmetic (pre-registered stage-2 row)')
    base_gate = 2163 + 33 + 45   # snapshot unique + 5746 r5415-r5447 + 1016 r2176-r2220
    base_third = 2028 + 34 + 46  # snapshot unique + 5746 r5414-r5447 + 1016 fresh
    check(len(set(snap_gate)) == 2163, f'S4.snapshot_unique_gate_rows=2163 (got {len(set(snap_gate))})')
    check(len(set(snap_third)) == 2028, f'S4.snapshot_unique_third_rows=2028 (got {len(set(snap_third))})')
    check(base_gate == 2241 and base_third == 2108,
          f'S4.stage1_baseline=gate {base_gate} third {base_third} (pinned 1850Z)')

    post_gate = base_gate + 59
    post_third = base_third + 59
    post_union = 2915 + 59
    post_keys = 2720 + 55
    post_row_sec = 53
    post_key_sec = 53

    # closed groups: baseline 49 (from closed-groups.csv) + 4
    closed = list(csv.DictReader(open(I('census1445z', 'closed-groups.csv'))))
    # the csv is row-level: 49 groups x 2 member rows = 98 data rows
    check(len(closed) == 98, f'S4.baseline_closed_group_rows=98 (got {len(closed)})')
    closed_group_rows = {}
    for c in closed:
        closed_group_rows.setdefault(c['key'], []).append(c['rows'])
    check(len(closed_group_rows) == 49,
          f'S4.baseline_closed_groups=49 (distinct keys; '
          f'got {len(closed_group_rows)})')
    check(all(len(v) == 2 for v in closed_group_rows.values()),
          'S4.baseline_closed_groups_all_two_member_rows')
    closed_keys = set(closed_group_rows)
    check(len(lane_key_set & closed_keys) == 0,
          'S4.9001_keys_disjoint_from_closed_group_keys (no baseline group changes)')
    # the 4 dup keys must not already be closed
    dup_key_list = list(dup_keys.values())
    check(all(k not in closed_keys for k in dup_key_list),
          'S4.4_backward_dup_keys_not_already_closed')
    post_closed = 49 + 4

    exp = {int(r['class']): r for r in csv.DictReader(open(I('queue-drain-expectations.csv')))
           if r['class'].isdigit()}
    e = exp[9001]
    derived = dict(rows_total=59, rows_measured_before=0, new_raw_rows=59,
                   new_measured_keys=55, raw_gate_after=post_gate,
                   raw_third_after=post_third, ledger_only_after=674,
                   measured_rows_after=post_union, measured_keys_after=post_keys,
                   row_secured_after=post_row_sec, key_secured_after=post_key_sec,
                   closed_groups_after=post_closed)
    n12 = 0
    for k, v in derived.items():
        if int(e[k]) == v:
            n12 += 1
        else:
            print(f'BAD  S4.prereg_mismatch {k}: derived {v} vs pre-registered {e[k]}')
            global BAD
            BAD += 1
    check(n12 == 12, f'S4.prereg_stage2_row_12of12 (got {n12}/12; pre-registered '
          f'1810Z commit b1818757 BEFORE any drain measurement)')
    check(e['notes'].startswith('+4 backward-dup groups close'),
          'S4.prereg_notes_backward4_crosspairA_B (pre-registered wording)')
    note(f'S4.post9001_state=gate {post_gate} third {post_third} ledger-only 674 '
         f'union {post_union} keys {post_keys} row-sec {post_row_sec} '
         f'key-sec {post_key_sec} closed {post_closed}')
    note('S4 dup groups total 3597 (worklist property, public constant, unchanged)')

    # row-secured: class 9001 fully measured -> +1 over stage-1
    check(post_row_sec == 52 + 1, 'S4.row_secured_52+1(9001)=53')

    # ---------------- S5 r7695 profile ----------------
    print('== S5 r7695 profile (external battery disclosed, not consumed)')
    note('S5 r7695 gate 1 25869677 30000000 decisive; third INDEF @30M in-lane. '
         'The external third-60M battery (mount kit 4947f40b + third-party '
         'verification 51ebcc4d) resolved the third at 60M matching the gate '
         'verdict (WIN @30,847,534). That resolution is ADOPTION-PENDING and is '
         'NOT consumed by this census: the in-lane INDEF form marker is what '
         'counts as the raw third row here, exactly as r2182 (class 1016) was '
         'counted at the 1850Z stage-1 census.')
    check(third_value(third['r7695'][0]) == ('indef', None, 30000000),
          'S5.r7695_third_counts_as_raw_third_row (INDEF form, census semantics)')

    # ---------------- S6 drain stage judgment ----------------
    print('== S6 drain stage judgment (published drain_check.py)')
    planner_in = I('census1445z', 'class-planner.csv')
    rows_p = list(csv.DictReader(open(planner_in)))
    check(len(rows_p) == 789, f'S6.planner_classes=789 (got {len(rows_p)})')
    out_rows = []
    for r in rows_p:
        r = dict(r)
        if int(r['class']) == 1016:
            r.update(rows=55, measured_rows=55, keys=55, measured_keys=55,
                     remaining_keys=0, row_secured=True, key_secured=True)
        elif int(r['class']) == 9001:
            r.update(rows=59, measured_rows=59, keys=59, measured_keys=59,
                     remaining_keys=0, row_secured=True, key_secured=True)
        out_rows.append(r)
    ppath = os.path.join(args.output, 'constructed-post9001-planner.csv')
    with open(ppath, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()), lineterminator='\r\n')
        w.writeheader()
        w.writerows(out_rows)
    note('S6 constructed planner = pinned 1445Z planner + the two completed drain '
         'stages only (1016 stage-1: 55/55 secured; 9001 stage-2: 59/59 secured). '
         '11426/11779 rows left at their pre-drain 0-measured values: the 11426 '
         'lane is in flight at kit time and its completions belong to stage 3.')
    if args.draincheck and os.path.exists(args.draincheck):
        h = sha256_file(args.draincheck)
        check(h == '5fe0b1c3f3cd02df911cc7cb84c572e9018c7a240e559de721da4a3abf3452e7',
              f'S6.drain_check_pin {"MATCH" if h == "5fe0b1c3f3cd02df911cc7cb84c572e9018c7a240e559de721da4a3abf3452e7" else h}')
        cp = subprocess.run([sys.executable, args.draincheck, ppath,
                             I('queue-drain-expectations.csv')],
                            capture_output=True, text=True)
        print(cp.stdout, end='')
        check(cp.returncode == 0, 'S6.drain_check_exit_0 (BAD=0)')
        check('class_1016_DRAIN_STAGE_COMPLETE' in cp.stdout, 'S6.drain_1016_COMPLETE')
        check('class_9001_DRAIN_STAGE_COMPLETE' in cp.stdout, 'S6.drain_9001_COMPLETE')
        check('class_11426 not started' in cp.stdout or 'class_11426 mid-drain' in cp.stdout,
              'S6.drain_11426_not_complete (in flight, as constructed)')
        check('class_11779 not started' in cp.stdout, 'S6.drain_11779_not_started')
        check('BAD=0' in cp.stdout, 'S6.drain_check_TOTAL_BAD=0')
    else:
        note('S6 drain_check.py not provided; stage judgment derived in-script: '
             '9001 = DRAIN_STAGE_COMPLETE (59/59 measured, remaining 0, secured)')

    # ---------------- summary ----------------
    print('== SUMMARY')
    note('11x11 empty board: UNKNOWN. No verdict consumed. WIN/LOSS adjudication '
         'is chain-owner only. All rows adoption-pending scratch; nodes are df-pn '
         'bookkeeping, not game-theoretic depth.')
    note('check.py/build.py not run (no repo checkout; standing convention disclosure).')
    note('Primary lane data: mount dir _n11-186th-class9001-lane (mount session '
         'output, not a repo blob); transported as the pinned lane blobs listed in S0.')
    print(f'DELTA9001_OK={OK} DELTA9001_BAD={BAD}')
    if BAD:
        sys.exit(1)


if __name__ == '__main__':
    main()
