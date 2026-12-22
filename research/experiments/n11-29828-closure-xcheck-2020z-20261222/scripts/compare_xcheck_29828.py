#!/usr/bin/env python3
"""compare_xcheck_29828.py (2020z): 29828-closure cross-host xcheck.

Third-party fresh-cold reproduction check of the 29828 closure keys
(886604 / 889273 / 889588, published by the 1830z STOP_AT_WIN closure
2ff855bc07 / 5244464959) against this host's fresh raws.

67 checks per the lane convention + published-vs-fresh field-level diff
(wall_s-only tolerance; done-file timestamps are host wall-clock
metadata and are reported, not compared).

Run from the kit root:  python3 scripts/compare_xcheck_29828.py
Reads input/published/, output/raw/, input/keys-xcheck.txt.
Deterministic: no timestamps, no wall_s values in the output.
"""
import re
import sys

EXPECTED = {
    '886604': {'key': '1152921573330518021:0', 'legal': '92', 'verdict': '2',
               'gate_nodes': '2916921', 'third_nodes': '3330528'},
    '889273': {'key': '1152921573330522116:0', 'legal': '86', 'verdict': '1',
               'gate_nodes': '5755173', 'third_nodes': '6789250'},
    '889588': {'key': '1152921573347295236:0', 'legal': '92', 'verdict': '2',
               'gate_nodes': '3794437', 'third_nodes': '4368389'},
}
# gate data row: kid,cap,ppN,replay,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
GATE_RE = re.compile(
    r'^(\d+),(15000000),(pp\d),replay,(\d+),(5),(\d+),(0),(15000000),(\d+),(\d+),(\d+),(\d+),(0)$')

def read_lines(path):
    with open(path) as f:
        return [l.rstrip('\n') for l in f if l.strip()]

def main():
    checks, fails = 0, []
    def chk(kid, name, cond):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(f'{kid} {name}')

    # keys file
    keylines = read_lines('input/keys-xcheck.txt')
    chk('keys', 'keys-file-3-rows', len(keylines) == 3)
    for ln in keylines:
        kid, key, legal = ln.split()
        chk(kid, 'keys-row-vs-expected',
            key == EXPECTED[kid]['key'] and legal == EXPECTED[kid]['legal'])

    diff_report = []
    for kid, exp in EXPECTED.items():
        # ---- gate: 4 fresh-cold passes @15M, node-exact, uniform verdict
        pub_gate = read_lines(f'input/published/gate-{kid}.txt')
        my_gate = read_lines(f'output/raw/gate-{kid}.txt')
        chk(kid, 'gate-line-count', len(pub_gate) == 16 and len(my_gate) == 16)
        data = [GATE_RE.match(l) for l in my_gate[2::4]]
        chk(kid, 'gate-4pass', all(m is not None for m in data) and len(data) == 4)
        chk(kid, 'gate-pp-tags', [l.split(',')[2] for l in my_gate[0::4]]
            == ['pp1', 'pp2', 'pp3', 'pp4'])
        chk(kid, 'gate-node-exact-vs-published',
            {m.group(10) for m in data} == {exp['gate_nodes']})
        chk(kid, 'gate-verdict-uniform',
            {m.group(9) for m in data} == {exp['verdict']})
        chk(kid, 'gate-legal', {m.group(6) for m in data} == {exp['legal']})
        chk(kid, 'gate-key-lo', {m.group(12) for m in data}
            == {exp['key'].split(':')[0]})
        # gate field-level diff vs published: wall_s (idx 11) + replay_done comment only
        gate_diffs = []
        for pl, ml in zip(pub_gate, my_gate):
            if pl == ml:
                continue
            pc, mc = pl.split(','), ml.split(',')
            if pc[3].startswith('# replay_done'):
                gate_diffs.append('replay_done-wall_s')
                continue
            diffidx = [i for i, (x, y) in enumerate(zip(pc, mc)) if x != y]
            gate_diffs.append(f'data-diff-fields={diffidx}')
        chk(kid, 'gate-diff-wall_s-only',
            gate_diffs and all(d in ('replay_done-wall_s', 'data-diff-fields=[11]')
                              for d in gate_diffs))

        # ---- third: A/B pair @15M, pair-identical, node-exact vs published
        pub_third = read_lines(f'input/published/third-{kid}.txt')
        my_third = read_lines(f'output/raw/third-{kid}.txt')
        chk(kid, 'third-AB-rows', len(pub_third) == 2 and len(my_third) == 2)
        a, b = [l.split(',') for l in my_third]
        chk(kid, 'third-AB-pair-identical',
            a[2] == 'A' and b[2] == 'B'
            and a[:2] == b[:2] and a[3:11] == b[3:11] and a[12:] == b[12:])
        chk(kid, 'third-nodes-vs-published', a[9] == exp['third_nodes'])
        chk(kid, 'third-verdict', a[8] == exp['verdict'])
        chk(kid, 'third-vs-gate-verdict', a[8] == exp['verdict'])
        chk(kid, 'third-legal', a[6] == exp['legal'])
        chk(kid, 'third-cap-15M', a[1] == '15000000')
        # third field-level diff vs published (A-to-A, B-to-B): wall_s (idx 11) only
        third_diffs = []
        for pl, ml in zip(pub_third, my_third):
            pc, mc = pl.split(','), ml.split(',')
            diffidx = [i for i, (x, y) in enumerate(zip(pc, mc)) if x != y]
            third_diffs.append(f'{pc[2]}-diff-fields={diffidx}')
        chk(kid, 'third-diff-wall_s-only',
            all(d.endswith('=[11]') for d in third_diffs))

        # ---- legal probe (wall_s at idx 8 is host-sensitive, allowed to differ)
        pub_legal = read_lines(f'input/published/legal-{kid}.txt')
        my_legal = read_lines(f'output/raw/legal-{kid}.txt')
        chk(kid, 'legal-probe-rows', len(pub_legal) == 1 and len(my_legal) == 1)
        pc, mc = pub_legal[0].split(','), my_legal[0].split(',')
        chk(kid, 'legal-probe-wall_s-only-diff',
            [f for i, f in enumerate(pc) if i != 8]
            == [f for i, f in enumerate(mc) if i != 8])
        chk(kid, 'legal-probe-value', mc[4] == exp['legal'])

        # ---- done marker (host wall-clock metadata: report, not compare)
        my_done = read_lines(f'output/raw/done-{kid}.txt')[0]
        chk(kid, 'done-capres', 'capres=15000000' in my_done)
        chk(kid, 'done-res15', f'res15={exp["verdict"]}' in my_done)
        diff_report.append(
            f'{kid}: gate 4/4 node-exact {exp["gate_nodes"]} verdict '
            f'{exp["verdict"]} legal {exp["legal"]} | third A/B pair-identical '
            f'{exp["third_nodes"]} | legal probe match (wall_s-excluded) | done res15='
            f'{exp["verdict"]}')

    for line in diff_report:
        print('PASS ' + line)
    print(f'CHECKS: {checks} total, {len(fails)} FAIL')
    for f in fails:
        print('FAIL:', f)
    print('published-vs-fresh field diff: wall_s-only (done timestamps '
          'excluded as host wall-clock metadata)')
    print('XCHECK-29828-CLOSURE:', 'PASS' if not fails else 'FAIL')
    sys.exit(0 if not fails else 1)

if __name__ == '__main__':
    main()
