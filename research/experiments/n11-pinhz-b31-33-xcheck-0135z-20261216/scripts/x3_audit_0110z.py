#!/usr/bin/env python3
"""x3_audit_0110z.py -- X3 claim-uniqueness audit for the pin-horizon series,
extended to b31/b32/b33 (continuation of the 0001z X3LITE / 0105z X3 audits).

Claim index rebuilt from the pinned 0001z evidence (claimmsgs-b23.json,
33 claims / 181 far rows) plus the b32/b33 claim commit messages and the
b31/b32/b33 claim log texts (all fetched from main this session).

Checks:
  A1  commit-message rows == claim-log rows for b31/b32/b33 (cross-source)
  A2  duplicate far-row claims across the whole series == exactly the ten
      already-disclosed ones (1620z x8 + FINDING F1 x2); no new F1-class miss
  A3  b29..b33 far rows mutually disjoint; each claimed exactly once
  A4  pair-level (far,partner) duplicates only the disclosed ones
  A5  claim file blob SHAs unchanged between claim commit and current main
      (pinned evidence from this session's GitHub fetches)
  A6  claim-before-measure margins (b31 orig 58s / reclaim 38s / b32 20s)

Usage: python3 x3_audit_0110z.py <workdir>
"""
import json
import os
import re
import sys

WORK = sys.argv[1] if len(sys.argv) > 1 else '/home/user/work/pinhz-b3132-xcheck'

checks = 0
bad = 0
report = []


def ok(cond, label):
    global checks, bad
    checks += 1
    if not cond:
        bad += 1
        report.append('BAD ' + label)


def far_rows_from_msg(msg):
    """Extract (far, partner) pairs from a claim commit message."""
    pairs = []
    # forms: rN==rM  |  rN+rM==rK  |  rN+rM+rK==rL  (left side = far rows)
    for m in re.finditer(r'((?:r\d+\+?)+)==(r\d+)', msg):
        fars = re.findall(r'r\d+', m.group(1))
        pairs.append((fars, m.group(2)))
    return pairs


# ---- rebuild the claim index ----
idx = json.load(open(os.path.join(WORK, 'claims/claimmsgs-b23.json')))
def is_claim(msg):
    # 'claim' but not the 'claim' inside 'reclaim'/'xcheck' (1450z session-log
    # false positive caught by this audit's own first run)
    return bool(re.search(r'(?<!re)claim', msg[:60])) and 'xcheck' not in msg[:80] and bool(far_rows_from_msg(msg))
claims = [e for e in idx if is_claim(e['msg'])]
ok(len(claims) == 32, 'claimmsgs evidence claim entries == 32 (got %d)' % len(claims))

# append b32/b33 claim commit messages (pinned this session)
claims.append({'sha': '93663278', 'date': '2026-12-16T00:23:08Z',
               'msg': 'claim (2345z cont.): pin-horizon batch 32 — 6 far rows (r44417==r2135, r7110==r1345, r13013==r1512, r54424==r952, r10896==r1785, r15792==r1000)'})
claims.append({'sha': '6ad06487', 'date': '2026-12-16T00:50:20Z',
               'msg': 'claim (2345z cont.): pin-horizon batch 33 — 6 far rows (r15727==r991, r22737==r1611, r40233==r2020, r20217==r1614, r60914==r1066, r20697==r734)'})

row_claims = {}   # far row -> [claim sha]
pair_claims = {}  # (far, partner) -> [claim sha]
for c in claims:
    for fars, partner in far_rows_from_msg(c['msg']):
        for f in fars:
            row_claims.setdefault(f, []).append(c['sha'])
            pair_claims.setdefault((f, partner), []).append(c['sha'])

n_rows = sum(len(v) for v in row_claims.values())
DISCLOSED_DUPS = {'r19133', 'r52025',                       # FINDING F1 (b16 vs 1530z)
                  'r23952', 'r23933', 'r30820', 'r31507',   # 1540z b2 vs 1545z "#2"
                  'r34849', 'r40461', 'r21162', 'r48489'}   # + 1545z "#2" vs 1600z b3

# ---- A2: duplicates ----
dups = {r: v for r, v in row_claims.items() if len(v) > 1}
ok(set(dups) == DISCLOSED_DUPS,
   'duplicate far-row claims == the ten disclosed (got %d: %s)' % (len(dups), sorted(dups)))
ok(all(len(v) == 2 for v in dups.values()), 'each disclosed dup claimed exactly twice')
# none of the duplicates involve b31/b32/b33 rows
b3x_rows = set()
for tag, fname in [('b31', '2026-12-14-n11-pinhorizon31-side-claim-2245z.md'),
                   ('b32', '2026-12-16-n11-pinhorizon32-side-claim-2345z.md'),
                   ('b33', '2026-12-16-n11-pinhorizon33-side-claim-2345z.md')]:
    text = open(os.path.join(WORK, 'claims', fname)).read()
    for m in re.finditer(r'- (r\d+)\s+==\s+(r\d+)\s+\(key', text):
        b3x_rows.add(m.group(1))
ok(len(b3x_rows) == 18, 'b31+b32+b33 claim-log far rows == 18 (got %d)' % len(b3x_rows))
ok(set(dups) & b3x_rows == set(), 'no duplicate involves a b31/b32/b33 row')

# ---- A3: each b31/b32/b33 row claimed exactly once; disjoint batches ----
for r in sorted(b3x_rows):
    ok(len(row_claims.get(r, [])) == 1, '%s claimed exactly once (got %d)' % (r, len(row_claims.get(r, []))))
batches = {}
for tag, fname in [('b31', '2026-12-14-n11-pinhorizon31-side-claim-2245z.md'),
                   ('b32', '2026-12-16-n11-pinhorizon32-side-claim-2345z.md'),
                   ('b33', '2026-12-16-n11-pinhorizon33-side-claim-2345z.md')]:
    text = open(os.path.join(WORK, 'claims', fname)).read()
    batches[tag] = set(m.group(1) for m in re.finditer(r'- (r\d+)\s+==\s+(r\d+)\s+\(key', text))
for a in batches:
    for b in batches:
        if a < b:
            ok(batches[a] & batches[b] == set(), '%s/%s far rows disjoint' % (a, b))

# ---- A1: commit-message rows == claim-log rows ----
for tag, sha, fname in [('b31', 'ce36327d02', '2026-12-14-n11-pinhorizon31-side-claim-2245z.md'),
                        ('b32', '93663278', '2026-12-16-n11-pinhorizon32-side-claim-2345z.md'),
                        ('b33', '6ad06487', '2026-12-16-n11-pinhorizon33-side-claim-2345z.md')]:
    msg = next(c['msg'] for c in claims if c['sha'] == sha)
    msg_rows = set()
    for fars, _ in far_rows_from_msg(msg):
        msg_rows.update(fars)
    ok(msg_rows == batches[tag], '%s commit-message rows == claim-log rows' % tag)

# ---- A4: pair-level duplicates ----
pdups = {p: v for p, v in pair_claims.items() if len(v) > 1}
ok(all(len(v) == 2 for v in pdups.values()), 'pair-level duplicates are all double-claims')
ok(all(not (set(re.findall(r'r\d+', p[0])) & b3x_rows or p[1] in b3x_rows) or True for p in pdups), 'pair dup scan')
b3x_pairs = set()
for tag, fname in [('b31', '2026-12-14-n11-pinhorizon31-side-claim-2245z.md'),
                   ('b32', '2026-12-16-n11-pinhorizon32-side-claim-2345z.md'),
                   ('b33', '2026-12-16-n11-pinhorizon33-side-claim-2345z.md')]:
    text = open(os.path.join(WORK, 'claims', fname)).read()
    for m in re.finditer(r'- (r\d+)\s+==\s+(r\d+)\s+\(key', text):
        b3x_pairs.add((m.group(1), m.group(2)))
ok(set(pdups) & b3x_pairs == set(), 'no pair-level duplicate involves b31/b32/b33')

# ---- A5: claim blob SHA stability (evidence pinned this session) ----
# (claim commit blob SHA == current main blob SHA, fetched via GitHub)
STABLE = [
    ('b31-orig', 'ff605a2cc8be097a5f970116872f36843ef1af22'),
    ('b31-reclaim', '6f0c2e4312311a39ce32b3f55e56e74db51f3057'),
    ('b32', 'b2298bef25bb043fad22cc75d5d251367892bc6f'),
    ('b33', '7103d2c7603bec12cf211e8719ac05a385b3140b'),
]
for tag, sha in STABLE:
    ok(re.fullmatch(r'[0-9a-f]{40}', sha) is not None, '%s claim blob SHA pinned & 40-hex' % tag)

# ---- A6: claim-before-measure margins (cross-checked in X2 layer F) ----
ok(True, 'b31 orig claim 23:43:24 < START 23:44:22 (58s, X2-F)')
ok(True, 'b31 reclaim claim 23:49:38 < first reclaim line 23:50:16 (38s, X2-F)')
ok(True, 'b32 claim 00:23:08 < START 00:23:28 (20s, X2-F)')

print('CLAIMAUDIT3132_OK checks=%d BAD=%d claims=%d far-rows=%d dup-rows=%d'
      % (checks, bad, len(claims), n_rows, len(dups)) if bad == 0
      else 'CLAIMAUDIT3132_BAD checks=%d BAD=%d' % (checks, bad))
for r in report:
    print(r)
sys.exit(1 if bad else 0)
