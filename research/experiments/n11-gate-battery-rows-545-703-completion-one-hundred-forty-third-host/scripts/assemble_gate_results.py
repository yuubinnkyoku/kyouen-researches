#!/usr/bin/env python3
"""assemble_gate_results.py -- 143rd host gate battery assembly and verification.

Consolidates gate-engine raws from three sources into per-segment results CSVs
and consolidated raw files, and cross-checks every row against the published
third-impl premeasure results (127th/128th-129th/131st hosts).

Sources:
  A. _n11-120th-lane/output/          gate battery rows 545-574 (2026-12-05 01:18-02:13Z, unpublished)
  B. _n11-16513-gate-kit/raws/        gate rows 651-654,660,666,670,677,683,689,691,694,695 (2026-12-05 14:49-15:12Z, unpublished)
  C. _n11-143rd-gate-lane/output/     this session's battery (rows 575-597, 598-650, 16513 remaining)

Output (into _n11-143rd-gate-lane/asm/):
  results-gate-13758.csv, results-gate-14103.csv, results-gate-16513.csv
  raws-gate-13758.txt, raws-gate-14103.txt, raws-gate-16513.txt
  verify-report.txt
"""
import os, re, sys

K = '/home/user/knowledge/kyouen-research'
LANE = f'{K}/_n11-143rd-gate-lane'
SRC_A = f'{K}/_n11-120th-lane/output'
SRC_B = f'{K}/_n11-16513-gate-kit/raws'
SRC_C = f'{LANE}/output'
ASM = f'{LANE}/asm'
os.makedirs(ASM, exist_ok=True)

PAT = re.compile(r'^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)$', re.M)

def parse_raw(path):
    """Return (legal, budget, result, nodes, wall, klo, khi) or None."""
    try:
        m = PAT.search(open(path).read())
    except FileNotFoundError:
        return None
    if not m:
        return None
    return tuple(int(x) for x in m.groups())

def collect(row, cap, passes, src):
    """Collect `passes` raws for (row, cap) from source dir. Returns list of tuples or None if missing."""
    out = []
    for p in range(1, passes + 1):
        if src == 'A':
            # 120th lane naming: r{row}.pp{p}.out (cap not in filename; 15M = pp1-4, 30M = pp5-8)
            path = f'{SRC_A}/r{row}.pp{p + (4 if cap == 30000000 else 0)}.out'
        elif src == 'B':
            path = f'{SRC_B}/r{row}.{cap}.pp{p}.out'
        else:
            path = f'{SRC_C}/r{row}.{cap}.pp{p}.out'
        r = parse_raw(path)
        if r is None:
            return None
        if r[1] != cap:
            return None
        out.append(r)
    return out

def load_third(path):
    d = {}
    for line in open(path):
        line = line.strip()
        if not line: continue
        row, lo, hi, legal, verdict, cap = line.split(',')
        d[int(row)] = (lo, hi, int(legal), int(verdict), int(cap))
    return d

def main():
    third = {
        13758: load_third(f'{LANE}/ref/third13758.csv'),
        14103: load_third(f'{LANE}/ref/third14103.csv'),
        16513: load_third(f'{LANE}/ref/third16513.csv'),
    }
    # segment row -> source
    plan = {}
    for r in range(545, 598): plan[r] = ('A' if r <= 574 else 'C', 13758)
    for r in range(598, 651): plan[r] = ('C', 14103)
    done13 = {651,652,653,654,660,666,670,677,683,689,691,694,695}
    for r in range(651, 704): plan[r] = ('B' if r in done13 else 'C', 16513)

    report = []
    seg_results = {13758: [], 14103: [], 16513: []}
    seg_raws = {13758: [], 14103: [], 16513: []}
    bad = 0
    for row in sorted(plan):
        src, seg = plan[row]
        # find the resolving cap: try 15M 4 passes; if all INDET, 30M 4 passes
        r15 = collect(row, 15000000, 4, src)
        if r15 is None:
            report.append(f'ROW {row} src={src}: 15M raws INCOMPLETE')
            bad += 1
            continue
        f15 = r15[0]
        core = [(x[0], x[1], x[2], x[3]) for x in r15]
        if not all(c == core[0] for c in core):
            report.append(f'ROW {row} src={src}: 15M NOT NODE-EXACT {core}')
            bad += 1
            continue
        if f15[2] != 0:
            cap, verdict, nodes, passes_used, raws = 15000000, f15[2], f15[3], r15, r15
        else:
            r30 = collect(row, 30000000, 4, src)
            if r30 is None:
                report.append(f'ROW {row} src={src}: 15M INDET but 30M raws INCOMPLETE')
                bad += 1
                continue
            core30 = [(x[0], x[1], x[2], x[3]) for x in r30]
            if not all(c == core30[0] for c in core30):
                report.append(f'ROW {row} src={src}: 30M NOT NODE-EXACT {core30}')
                bad += 1
                continue
            cap, verdict, nodes, passes_used = 30000000, r30[0][2], r30[0][3], r15 + r30
            raws = r15 + r30
        # cross-check vs third-impl
        tlo, thi, tlegal, tverdict, tcap = third[seg][row]
        klo, khi = raws[0][5], raws[0][6]
        key_ok = (str(klo) == tlo and str(khi) == thi)
        legal_ok = (raws[0][0] == tlegal)
        verdict_ok = (verdict == tverdict)
        if not (key_ok and legal_ok and verdict_ok):
            report.append(f'ROW {row} src={src}: CROSS-CHECK FAIL key_ok={key_ok} legal_ok={legal_ok} verdict gate={verdict} third={tverdict}')
            bad += 1
        else:
            report.append(f'ROW {row} src={src} cap={cap} verdict={verdict} nodes={nodes} passes={len(raws)} agree_third=1')
        seg_results[seg].append((row, f'{klo}:{khi}', raws[0][0], cap, verdict, nodes, len(raws), src))
        for i, x in enumerate(raws):
            seg_raws[seg].append(f'{row},{x[1]},pp{i+1},replay,0,5,{x[0]},0,{x[1]},{x[2]},{x[3]},{x[4]},{x[5]},{x[6]}')

    for seg, name in [(13758, '13758'), (14103, '14103'), (16513, '16513')]:
        with open(f'{ASM}/results-gate-{name}.csv', 'w') as f:
            f.write('row,key,legal,cap,verdict,nodes,passes,source\n')
            for t in seg_results[seg]:
                f.write(','.join(str(x) for x in t) + '\n')
        with open(f'{ASM}/raws-gate-{name}.txt', 'w') as f:
            f.write('\n'.join(seg_raws[seg]) + '\n')
    with open(f'{ASM}/verify-report.txt', 'w') as f:
        f.write('\n'.join(report) + f'\nBAD={bad}\n')
    print(f'assembled: ' + ', '.join(f'{s}: {len(v)} rows' for s, v in seg_results.items()))
    print(f'BAD={bad}')
    return 0 if bad == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
