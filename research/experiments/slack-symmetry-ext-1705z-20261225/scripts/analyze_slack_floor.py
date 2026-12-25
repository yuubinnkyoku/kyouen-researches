#!/usr/bin/env python3
# analyze_slack_floor.py — slack 下界構造の機械検証（2026-12-25 1705z 第2成果）
#
# 検証対象の補題・定理（詳細は K3271）:
#   Lemma F  (床):  ndiagMin <= nd(S*) <= W(S*)+H(S*) <= 2*span*  ⟹  slack >= -2（普遍）
#   Lemma AR (縦横比): 全 span-argmin 5-部分集合 S* で min(W,H) >= span* - 2 - slack
#   Lemma SQ:  slack = -2  ⟹  全 span-argmin S* は正方形 (W=H=span*) かつ
#              対角コーナー対 (SW&NE = v 飽和) または反対角コーナー対 (NW&SE = u 飽和)
#   Thm OM:   奇数 M ⟹ slack >= -1（全 q0。K2606 定理A と SQ の合成）
#
# 入力: outputs/census-details.jsonl（奇数 632 類・slack<=8）
#       outputs/census-even-details.jsonl（偶数 200 類・slack<=8）
# 出力: outputs/floor-analysis.json（集計）+ 標準出力（PASS/FAIL）
#
# エピステミック開示: 11x11 空盤は UNKNOWN 不変・verdicts 不消費・
# check.py/build.py 未実施（repo checkout なし・慣例開示）。

import json, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'outputs')

def load(fn):
    recs = []
    with open(os.path.join(OUT, fn), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs

def bbox(sub):
    xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
    return min(xs), max(xs), min(ys), max(ys)

def analyze(recs, label):
    res = {'label': label, 'n_records': len(recs), 'checks': {}, 'slack0': {}, 'neg2': []}
    fails = []
    # per-record structural recomputation
    for r in recs:
        s = r['s']; n = r['n']; nd = r['nd']
        sa = r['spanArgmin']
        sub = sa['sub']
        x0, x1, y0, y1 = bbox(sub)
        W = x1 - x0; H = y1 - y0; span = max(W, H)
        # stored fields must match recomputation
        if W != sa['W'] or H != sa['H'] or span != sa['span']:
            fails.append(('field-mismatch', r['q0'], r['M'], r['w0']))
        if span != n - 1:
            fails.append(('span!=n-1', r['q0'], r['M'], r['w0']))
        if s != 2 * n - 4 - nd:
            fails.append(('slack-identity', r['q0'], r['M'], r['w0']))
        # corner-pair presence in the span-argmin subset (list membership!)
        def has(x, y): return any(q[0] == x and q[1] == y for q in sub)
        vsat = has(x0, y0) and has(x1, y1)   # SW & NE  (v-range = W+H)
        usat = has(x0, y1) and has(x1, y0)   # NW & SE  (u-range = W+H)
        # Lemma AR: min(W,H) >= span - 2 - s
        if min(W, H) < span - 2 - s:
            fails.append(('AR-violation', r['q0'], r['M'], r['w0'], s, W, H, span))
        # Lemma SQ: s == -2 forces square + saturation
        if s == -2:
            if W != H or W != span:
                fails.append(('SQ-square', r['q0'], r['M'], r['w0'], W, H, span))
            if not (vsat or usat):
                fails.append(('SQ-saturation', r['q0'], r['M'], r['w0']))
            res['neg2'].append({'q0': r['q0'], 'M': r['M'], 'w0': r['w0'],
                                'sym': r['sym'], 'n': n, 'nd': nd,
                                'M_even': (r['M'] % 2 == 0),
                                'v2': (r['M'] & -r['M']).bit_length() - 1,
                                'sat': 'v' if vsat else ('u' if usat else 'NONE'),
                                'fac': r.get('fac')})
        ndsub = max(max(us) - min(us), max(vs) - min(vs)) if (us := [q[0] - q[1] for q in sub]) and (vs := [q[0] + q[1] for q in sub]) else 0
        if s == 0:
            key = f'|W-H|={abs(W-H)}'
            res['slack0'][key] = res['slack0'].get(key, 0) + 1
            res['slack0'].setdefault('sat', {})
            sk = ('v' if vsat else 'u' if usat else 'none') + ('/eq' if min(W, H) == span - 2 else '/strict')
            res['slack0']['sat'][sk] = res['slack0']['sat'].get(sk, 0) + 1
    res['checks']['fails'] = fails
    res['checks']['n_fail'] = len(fails)
    res['checks']['neg2_count'] = len(res['neg2'])
    res['checks']['neg2_all_even_M'] = all(e['M_even'] for e in res['neg2'])
    res['checks']['neg2_all_v2_ge1'] = all(e['v2'] >= 1 for e in res['neg2'])
    return res

def main():
    odd = analyze(load('census-details.jsonl'), 'odd')
    even = analyze(load('census-even-details.jsonl'), 'even')
    out = {'odd': odd, 'even': even}
    with open(os.path.join(OUT, 'floor-analysis.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    for r in (odd, even):
        print(f"[{r['label']}] records={r['n_records']} fails={r['checks']['n_fail']}")
        print(f"  neg2={r['checks']['neg2_count']} all_even_M={r['checks']['neg2_all_even_M']} all_v2>=1={r['checks']['neg2_all_v2_ge1']}")
        for e in r['neg2']:
            print(f"    s=-2: q0={e['q0']} M={e['M']} w0={e['w0']} sym={e['sym']} n={e['n']} nd={e['nd']} v2(M)={e['v2']} sat={e['sat']}")
        print(f"  slack0 dist: {r['slack0']}")
        if r['checks']['fails']:
            for x in r['checks']['fails'][:10]:
                print('    FAIL:', x)
    total = odd['n_records'] + even['n_records']
    nfail = odd['checks']['n_fail'] + even['checks']['n_fail']
    print(f"TOTAL records={total} fails={nfail} -> {'ALL PASS' if nfail == 0 else 'FAIL'}")
    return 0 if nfail == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
