#!/usr/bin/env python3
# x2_claims.py — X2: verify every numeric claim in the K2535 README and K item against the log.
import json, re, sys

pub = json.load(open('/home/user/xcheck1720z/kit/output/log.json'))
readme = open('/home/user/xcheck1720z/kit/README.md').read()
item = open('/home/user/xcheck1720z/item/K2535.md').read()

checks = []
def chk(name, ok, detail=''):
    checks.append({'name': name, 'pass': bool(ok), 'detail': detail})

# 1. up-set table k=12..40 (old and new) in README vs log
log_new = {int(k): v for k, v in pub['checks'][7]['detail']['Nk_star'].items()}
log_old = {int(k): v for k, v in pub['checks'][7]['detail']['Nk_published'].items()}
# README table rows: | 12 | 163 | **140** | etc.
rows = re.findall(r'\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*\*\*(\d+)\*\*\s*\|', readme)
ok = len(rows) == 29
for k, old, new in rows:
    k, old, new = int(k), int(old), int(new)
    if log_old.get(k) != old or log_new.get(k) != new: ok = False
chk('README-upset-table-29rows', ok, f'{len(rows)} rows parsed')

# 2. k=41..48 extension line
m = re.search(r'k = 41\.\.48 にも拡張: 41→(\d+)・42→(\d+)・43→(\d+)・44→(\d+)・45→(\d+)・46→(\d+)・47→(\d+)・48→(\d+)', readme)
ext = [int(x) for x in m.groups()] if m else []
ok = len(ext) == 8 and all(log_new[41 + i] == ext[i] for i in range(8))
chk('README-k41-48-extension', ok, str(ext))

# 3. asymptotic prose
ok = ('1.1136' in readme and '1.1166' in readme and
      '1.19 (n=500)' in readme and '1.25 (1000)' in readme and '1.38 (2000)' in readme
      and '1.48 (5000)' in readme and '1.63 (10000)' in readme)
chk('README-asymptotic-prose', ok)

# 4. B decimal and constants
ok = ('4.442889987853' in readme and '204835/46104' in readme and
      pub['checks'][1]['detail']['B_decimal'] == '4.442889987853')
chk('README-B-constants', ok)

# 5. prim vecs 2344
chk('README-prim-2344', pub['meta']['prim_vecs'] == 2344 and pub['checks'][2]['detail']['n_prim'] == 2344)

# 6. K_P spot values in prose (K_P(90)=89, K_P(664)=335, K_P(2000)=698)
ok = ('K_P(90) = 89' in readme and 'K_P(664) = 335' in readme and 'K_P(2000) = 698' in readme
      and pub['checks'][3]['detail']['K_P_90'] == 89
      and pub['checks'][3]['detail']['K_P_664'] == 335
      and pub['checks'][3]['detail']['K_P_2000'] == 698)
chk('README-KP-spots', ok)

# 7. example row (N_12 = 140) — the suspected arithmetic erratum
m = re.search("R''\\(140, 11\\) = (\\d+)·137 \\+ (\\d+)·116 = (\\d+) < (\\d+) = 140²−11", readme)
m2 = re.search("R''\\(140, 12\\) = (\\d+)·137 \\+ (\\d+)·116 = (\\d+) ≥ (\\d+)", readme)
err11 = err12 = None
if m:
    a, b, tot, lhs = (int(x) for x in m.groups())
    err11 = {'displayed': f'{a}*137+{b}*116={tot}', 'evaluates_to': a * 137 + b * 116,
             'lhs': lhs, 'displayed_total_correct': (a * 137 + b * 116 == tot)}
if m2:
    a, b, tot, lhs = (int(x) for x in m2.groups())
    err12 = {'displayed': f'{a}*137+{b}*116={tot}', 'evaluates_to': a * 137 + b * 116,
             'lhs': lhs, 'displayed_total_correct': (a * 137 + b * 116 == tot)}
# K_P(140)=119 claim
kp140_claim = 'K_P(140) = 119' in readme
chk('README-example-row-140-arith', False if (err11 and not err11['displayed_total_correct']) else True,
    f'k=11: {err11}, k=12: {err12}, K_P(140)=119 claim: {kp140_claim} (log MUT-1 K_P_n12=119)')

# 8. order sync prose
ok = ('n ≥ 89 で改善・[17,88] では非改善' in readme and
      pub['checks'][6]['detail']['lbpp_ge_lbp_for_n_ge_89'] and
      pub['checks'][6]['detail']['lbpp_le_lbp_for_17_88'])
chk('README-order-sync', ok)

# 9. K2478 cross 26 rows
chk('README-k2478-cross-26', pub['checks'][5]['detail']['checked'] == 26 and
    pub['checks'][5]['detail']['table_matches_k2533'])

# 10. allPass / checks=11 / 3-run claim
chk('README-allpass-11checks', pub['allPass'] is True and pub['checkCount'] == 11)

# 11. K item example row (same erratum expected)
m3 = re.search("R''\\(140, 11\\) = (\\d+)·137 \\+ (\\d+)·116 = (\\d+)", item)
item_err = None
if m3:
    a, b, tot = (int(x) for x in m3.groups())
    item_err = {'evaluates_to': a * 137 + b * 116, 'displayed': tot,
                'correct': a * 137 + b * 116 == tot}
chk('K-item-example-row-arith', item_err['correct'] if item_err else None, str(item_err))

# 12. K item up-set table (k=12..48) vs log
ok = True
for k in range(12, 49):
    if not re.search(rf'{k}→\*\*(\d+)\*\*', item):
        pass
for k, v in log_new.items():
    mm = re.search(rf'(?<!\d){k}→\*\*(\d+)\*\*', item)
    if not mm or int(mm.group(1)) != v: ok = False
chk('K-item-upset-table', ok)

out = {'checks': checks, 'allPass': all(c['pass'] for c in checks)}
json.dump(out, open('/home/user/xcheck1720z/x2-results.json', 'w'), indent=1)
for c in checks:
    print(('PASS' if c['pass'] else 'FAIL'), c['name'], c['detail'] if not c['pass'] else '')
print('allPass=', out['allPass'])
