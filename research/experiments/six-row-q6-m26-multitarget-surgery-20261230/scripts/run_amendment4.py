#!/usr/bin/env python3
"""Amendment 4 driver: (a) self-board two-edit scans of the 11 new witnesses
(2-hop census); (b) all-placement (minx) two-edit transplant scans on 6x26 of
all 15 known (6,6) witnesses, excluding the already-published placement
(published coordinates). Mirrors (H/V/HV) are redundant by board symmetry
(witness-ness is symmetry-invariant and the symmetry maps placement to
placement), so minx placements per witness are complete up to symmetry.
"""
import json, subprocess, sys, time, os
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else 'prelim'
os.makedirs(OUTDIR, exist_ok=True)

BX26 = 26
BY = 6

def load_known():
    known = {}
    known['anchor'] = ('../seeds/w6x23_pub.json', 23)
    for i in range(6):
        known[f'w23b23_{i}'] = (f'../newwit/w_w23b23_{i}.json', 23)
    for i in range(4):
        known[f'c1b24_{i}'] = (f'../newwit/w_c1b24_{i}.json', 24)
    known['c2b24_0'] = ('../newwit/w_c2b24_0.json', 24)
    known['m25'] = ('../seeds/w6x25_class2.json', 25)
    out = {}
    for k, (p, bm) in known.items():
        cells = json.load(open(p))
        if isinstance(cells, dict):
            cells = cells['stones']
        out[k] = {'cells': cells, 'home_board': bm}
    return out

def run_scan(bx, seed_cells, label, outpath):
    seedfile = outpath + '.seed.json'
    json.dump(seed_cells, open(seedfile, 'w'))
    r = subprocess.run(['python3', 'surgery_multi.py', '--bx', str(bx), '--by', '6',
                        '--seed', seedfile, '--out', outpath, '--label', label],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        print('FAIL', label, r.stderr[-500:])
        sys.exit(1)
    d = json.load(open(outpath))
    return {'label': label, 'candidates': d['candidates'], 'safe': d['safe'],
            'witnesses': len(d['witnesses']), 'uncovered': d['uncovered'],
            'witness_stones': [w['stones'] for w in d['witnesses']]}

def main():
    known = load_known()
    results = {}
    t0 = time.time()
    import os.path
    def run_scan_cached(bx, cells, label, outpath):
        if os.path.exists(outpath):
            d = json.load(open(outpath))
            return {'label': label, 'candidates': d['candidates'], 'safe': d['safe'],
                    'witnesses': len(d['witnesses']), 'uncovered': d['uncovered'],
                    'witness_stones': [w['stones'] for w in d['witnesses']]}
        return run_scan(bx, cells, label, outpath)
    # (a) self-board scans of the 11 new witnesses
    print('=== (a) self-board scans of the 11 new witnesses ===')
    for name in [f'w23b23_{i}' for i in range(6)] + [f'c1b24_{i}' for i in range(4)] + ['c2b24_0']:
        info = known[name]
        r = run_scan_cached(info['home_board'], info['cells'], f'self-{name}', f'{OUTDIR}/self-{name}.json')
        results[f'self-{name}'] = r
        print(f"self-{name}: cand={r['candidates']} safe={r['safe']} wit={r['witnesses']} [{time.time()-t0:.0f}s]")
    # (b) 6x26 all-placement transplant scans
    print('=== (b) 6x26 all-placement scans ===')
    n = 0
    for name, info in known.items():
        cells = info['cells']
        xs = [c[0] for c in cells]
        wspan = max(xs) - min(xs)
        width = wspan + 1
        pub_minx = min(xs)
        for minx in range(0, BX26 - width + 1):
            if minx == pub_minx:
                continue  # already published (shift-0 = published coordinates)
            dx = minx - pub_minx
            shifted = [[x + dx, y] for (x, y) in cells]
            label = f'm26-{name}-minx{minx}'
            r = run_scan_cached(BX26, shifted, label, f'{OUTDIR}/{label}.json')
            results[label] = r
            n += 1
            print(f"{label}: cand={r['candidates']} safe={r['safe']} wit={r['witnesses']} U={len(r['uncovered'])} [{time.time()-t0:.0f}s]")
    json.dump(results, open(f'{OUTDIR}/summary.json', 'w'), indent=1)
    total_wit = sum(r['witnesses'] for r in results.values())
    print(f'=== done: {len(results)} scans, total witnesses found: {total_wit} ===')

if __name__ == '__main__':
    main()
