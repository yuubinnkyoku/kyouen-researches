#!/usr/bin/env python3
"""Cross-check the three independent implementations (JS full-DP,
C full-DP via zig cc, Python full-DP + DFS-enumeration DP) and the
published calibration anchors. Fail-closed: exits non-zero on any
mismatch."""
import json
import sys

BOARDS = [
    ('PG(2,3)', 'pg23', 2),
    ('AG(2,3)', 'ag23', 2),
    ('AG(2,4)', 'ag24', 2),
    ('PG(2,4)', 'pg24', 2),
    ('PG(2,4)', 'pg24', 3),
    ('AG(2,5)', 'ag25', 2),
]

# Published calibration anchors (independent of this kit's code):
#  - PG(2,3) s=2 maximal safe 4:234 (K1300/K1370/K1371 census)
#  - AG(2,3) s=2 maximal safe 4:54 (K1370)
#  - AG(2,4) s=2 maximal safe 4:120, 6:48 (K1370)
#  - PG(2,4) s=3 maximal safe 7:360, 9:11480 (K1372 census)
#  - PG(2,4) s=2 maximal caps = hyperovals 6:168 (classical count)
ANCHORS = {
    ('pg23', 2): {4: 234},
    ('ag23', 2): {4: 54},
    ('ag24', 2): {4: 120, 6: 48},
    ('pg24', 2): {6: 168},
    ('pg24', 3): {7: 360, 9: 11480},
}

# K1298 predictions: uniform maximal parity => all G in {0,1}
K1298_PRED = {
    ('pg23', 2): True,   # terminals all size 4 (even)
    ('ag23', 2): True,   # 4 (even)
    ('ag24', 2): True,   # 4, 6 (even)
    ('pg24', 2): True,   # 6 (even)
    ('pg24', 3): True,   # 7, 9 (odd)
    ('ag25', 2): False,  # 5, 6 mixed => maxG >= 2
}


def norm_term(terminals):
    return {int(s): int(c) for s, c in terminals}


def norm_sizeg(sizeg):
    return {int(e['size']): {int(k): int(v) for k, v in e['g'].items()} for e in sizeg}


def main():
    js = json.load(open('js_results.json'))['results']
    py = json.load(open('py_results.json'))['results']
    py_by = {}
    for r in py:
        py_by[(r['board'], r['s'])] = r
    c_by = {}
    for name, tag, s in BOARDS:
        c_by[(tag, s)] = json.load(open(f'c_{tag}_s{s}.json'))

    fails = []
    report = []
    js_by = {(r['board'], r['s']): r for r in js}
    for name, tag, s in BOARDS:
        j = js_by[(name, s)]
        c = c_by[(tag, s)]
        p = py_by[(name, s)]
        cells = []
        for key in ('totalSafe', 'gEmpty', 'maxG'):
            vals = {'js': j[key], 'c': c[key], 'py': p[key]}
            if len({str(v) for v in vals.values()}) != 1:
                fails.append(f'{name} s={s} {key}: {vals}')
            cells.append(f'{key}={j[key]}')
        for key in ('gHistogram',):
            vj, vc, vp = j[key], c[key], p[key]
            if not (vj == vc == vp):
                fails.append(f'{name} s={s} {key}: js={vj} c={vc} py={vp}')
        tj = norm_term(j['terminalsBySize'])
        tc = norm_term(c['terminalsBySize'])
        tp = norm_term(p['terminalsBySize'])
        if not (tj == tc == tp):
            fails.append(f'{name} s={s} terminals: {tj} {tc} {tp}')
        sj, sc, sp = norm_sizeg(j['sizeGTable']), norm_sizeg(c['sizeGTable']), norm_sizeg(p['sizeGTable'])
        if not (sj == sc == sp):
            fails.append(f'{name} s={s} sizeG mismatch')
        # calibration anchor
        if (tag, s) in ANCHORS:
            if tj != ANCHORS[(tag, s)]:
                fails.append(f'{name} s={s} anchor mismatch: {tj} != {ANCHORS[(tag,s)]}')
            else:
                cells.append(f'ANCHOR-PASS {ANCHORS[(tag,s)]}')
        # K1298 prediction
        if K1298_PRED[(tag, s)]:
            if j['maxG'] > 1:
                fails.append(f'{name} s={s} K1298 violation maxG={j["maxG"]} (expected <=1)')
            else:
                cells.append('K1298-PASS (G in {0,1})')
        else:
            if j['maxG'] < 2:
                fails.append(f'{name} s={s} expected maxG>=2, got {j["maxG"]}')
            else:
                cells.append(f'K1298-PASS (mixed parity, maxG={j["maxG"]}>=2)')
        # per-size sanity: every terminal has G=0 (G0 count >= terminal count)
        for sz, cnt in tj.items():
            if sj[sz].get(0, 0) < cnt:
                fails.append(f'{name} s={s} terminal size {sz}: G0 count {sj[sz].get(0,0)} < terminal count {cnt}')
        # grundy histogram sums to totalSafe
        if sum(j['gHistogram'].values()) != j['totalSafe']:
            fails.append(f'{name} s={s} gHistogram sum != totalSafe')
        # python board file cross-construction
        if p.get('boardFileMatch') is not True:
            fails.append(f'{name} s={s} python boardFileMatch={p.get("boardFileMatch")}')
        report.append(f'{name} s={s}: ' + ', '.join(cells) +
                      f', terms={sorted(tj.items())}, gHist={j["gHistogram"]}')
    print('\n'.join(report))
    if fails:
        print('\nFAILS:\n' + '\n'.join(fails))
        sys.exit(1)
    print('\nCROSS-CHECK ALL PASS (3 implementations, anchors, K1298 predictions)')


if __name__ == '__main__':
    main()
