#!/usr/bin/env python3
"""Gate-vs-third verdict agreement check across every lane row that has
both rNNN.done (gate df-pn binary) and rNNN.third.done (third_impl.js pair).

Two independent implementations measuring the same row must agree on the
verdict at their final caps. Verdict codes: 1=WIN, 2=LOSS, 0=INDET.
Node counts are NOT compared (they differ by design between impls).

Discrepancies (gate decisive, third INDET at the same cap) are then
resolved against raw higher-cap third records:
  - rNNN.thirdx.<cap>.A/.B in any lane output dir (exploratory escalation)
  - the 180th third-60M kit raws for r724/r730
A discrepancy is RESOLVED iff a higher-cap third A/B pair exists, is
node-identical, and its verdict equals the gate verdict.

Verdicts are NOT consumed; this is a measurement-consistency check only.
"""
import glob, os, re

ROOT = '/home/user/knowledge/kyouen-research'
lanes = sorted(glob.glob(f'{ROOT}/_n11-*-lane')) + [
    f'{ROOT}/_n11-211th-r1690-indef100m-battery',
    f'{ROOT}/_n11-188th-r1254-indef100m-battery',
    f'{ROOT}/_n11-189th-r818r847-indef100m-battery',
]
pat = re.compile(r'^r(\d+)\.done$')

def third_verdict(path):
    """parse a third CSV line: field 6 is the verdict (1/2), 0=INDET."""
    for line in open(path, errors='replace'):
        if line.startswith('third,'):
            f = line.strip().split(',')
            try:
                return int(f[5]), int(f[6])
            except (ValueError, IndexError):
                return None, None
    return None, None

both = agree = 0
discrep = []
for lane in lanes:
    for p in glob.glob(os.path.join(lane, 'output', 'r*.done')):
        b = os.path.basename(p)
        m = pat.match(b)
        if not m:
            continue
        row = m.group(1)
        tp = p[:-5] + '.third.done'
        if not os.path.exists(tp):
            continue
        g = open(p).read().split()
        t = open(tp).read().split()
        if not g or not t:
            continue
        both += 1
        if g[0] == t[0]:
            agree += 1
        else:
            discrep.append((os.path.basename(lane), row, g[0], t[0]))

print(f"rows with both gate and third records: {both}")
print(f"direct verdict agreement: {agree}  discrepancies: {len(discrep)}")

# resolution pass
T60 = f'{ROOT}/_n11-180th-third60m-r724-r730/output'
unresolved = []
resolved = []
for lane, row, gv, tv in discrep:
    # gate must be decisive, third INDET at same cap (budget boundary)
    ok = False
    srcs = []
    # 1) thirdx pairs in any lane output
    for A in glob.glob(f'{ROOT}/_n11-*-lane/output/r{row}.thirdx.*.A') + \
             glob.glob(f'{ROOT}/_n11-1*-battery/output/r{row}.thirdx.*.A'):
        B = A[:-2] + '.B'
        if not os.path.exists(B):
            continue
        va, na = third_verdict(A)
        vb, nb = third_verdict(B)
        if va is not None and (va, na) == (vb, nb):
            srcs.append((A, va, na))
    # 2) 180th third-60M raws
    for A in glob.glob(f'{T60}/r{row}.third.A.*'):
        B = A.replace('.third.A.', '.third.B.')
        if not os.path.exists(B):
            continue
        va, na = third_verdict(A)
        vb, nb = third_verdict(B)
        if va is not None and (va, na) == (vb, nb):
            srcs.append((A, va, na))
    for A, va, na in srcs:
        if str(va) == gv:
            ok = True
            resolved.append((lane, row, gv, tv, os.path.basename(A), va, na))
            break
    if not ok:
        unresolved.append((lane, row, gv, tv, len(srcs)))

print(f"discrepancies resolved by higher-cap node-identical third pairs "
      f"(verdict == gate): {len(resolved)}")
for r in resolved:
    print("  RESOLVED", r)
print(f"UNRESOLVED discrepancies: {len(unresolved)}")
for u in unresolved:
    print("  UNRESOLVED", u)

pending = 0
for lane in lanes:
    for p in glob.glob(os.path.join(lane, 'output', 'r*.done')):
        b = os.path.basename(p)
        if pat.match(b) and not os.path.exists(p[:-5] + '.third.done'):
            pending += 1
print(f"gate-done rows still without a third record (in flight/stopped): {pending}")
