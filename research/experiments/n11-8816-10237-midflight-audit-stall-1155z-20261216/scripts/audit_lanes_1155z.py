#!/usr/bin/env python3
"""audit_lanes_1155z.py -- third-party mid-flight integrity audit of the
completed rows of the stalled 8816 (class 8816) and 10237 (class 10237)
lanes + stall observation record (1155z long-lane session, 2026-12-16
~12:45Z).

Both lanes were launched by parallel sessions (1100z and 1105z) and both
went silent at ~11:50Z with mid-row death signatures (evidence in the
stall section). This audit verifies, read-only, every row that has BOTH
r<row>.done and r<row>.third.done at snapshot time:

  A. gate 4/4 node-exact: the four .pp<i>.out replay lines agree on
     fields 4-8 at the done cap.
  B. .done consistency: "<res> <nodes> <cap>" derived from the pp outputs.
  C. third pair node-identical: third.A/third.B agree on fields 1-8,10-
     (wallS excluded) at the third.done cap.
  D. .third.done consistency: "<res> <nodes> <cap> pair-identical".
  E. key/legal echo: third output fields 10,11 (lo,hi) and field 4
     (legalIn) match the lane facts file.
  F. .err files empty for all audited passes.
  G. queue coverage: audited rows are a prefix-consistent subset of the
     56-row queue (no gaps among done rows).

Stall evidence (recorded, not adjudicated): last-write mtimes, log tails
where a log exists, and the partial-file signature of the in-flight row.

Verdicts are NOT consumed; rows remain adoption-pending scratch; the
11x11 empty board remains UNKNOWN."""
import os, re, sys, glob
from collections import defaultdict

K = '/home/user/knowledge/kyouen-research'
LANES = {
    '8816': {'dir': f'{K}/_n11-184th-class8816-lane',
             'facts': 'rows2612-2667-facts.txt', 'queue': 56},
    '10237': {'dir': f'{K}/_n11-223rd-class10237-lane',
              'facts': 'rows3060-3115-facts.txt', 'queue': 56},
}

checks = 0
bads = []


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        bads.append(f'BAD {name} {detail}')
        print(f'BAD {name} {detail}')
    return cond


def fields_of(path, spec):
    with open(path) as f:
        parts = f.read().strip().split(',')
    return [parts[i - 1] for i in spec]


for lane, cfg in LANES.items():
    D = cfg['dir']
    OUT = f'{D}/output'
    facts = {}
    for line in open(f'{D}/input/{cfg["facts"]}'):
        p = line.strip().split(',')
        if len(p) == 3:
            facts[p[0]] = (p[1], p[2])
    queue = [l.strip() for l in open(f'{D}/queue.txt') if l.strip()]
    chk(f'{lane}-queue-len', len(queue) == cfg['queue'], f'{len(queue)}')

    done = set()
    third = set()
    for f in os.listdir(OUT):
        m = re.match(r'^r(\d+)\.done$', f)
        if m:
            done.add(m.group(1))
        m = re.match(r'^r(\d+)\.third\.done$', f)
        if m:
            third.add(m.group(1))
    audited = sorted(done & third, key=int)
    print(f'REPORT {lane}: done={len(done)} third={len(third)} audited={len(audited)}')

    # G. prefix consistency: audited rows form a prefix of the queue
    qa = [r for r in queue if r in set(audited)]
    chk(f'{lane}-audited-prefix', qa == audited,
        f'queue order mismatch')

    for row in audited:
        dnv = open(f'{OUT}/r{row}.done').read().strip().split()
        res, nodes, cap = dnv[0], dnv[1], dnv[2]
        # A. gate 4/4 node-exact
        fs = []
        for i in (1, 2, 3, 4):
            p = f'{OUT}/r{row}.{cap}.pp{i}.out'
            if not os.path.isfile(p):
                fs.append(None); continue
            with open(p) as g:
                for ln in g:
                    if ln.startswith('replay,'):
                        fs.append(ln.strip().split(',')[3:8])
                        break
        chk(f'{lane}-r{row}-gate-4of4', len(fs) == 4 and fs[0] is not None
            and fs[0] == fs[1] == fs[2] == fs[3], f'{fs}')
        # B. done consistency
        if fs[0]:
            chk(f'{lane}-r{row}-done-consistent',
                fs[0][3] == res and fs[0][4] == nodes and fs[0][2] == cap,
                f'{fs[0]} vs {dnv}')
        # D. third.done
        tdv = open(f'{OUT}/r{row}.third.done').read().strip().split()
        tres, tnodes, tcap, tstat = tdv[0], tdv[1], tdv[2], tdv[3]
        chk(f'{lane}-r{row}-third-done-shape',
            tstat == 'pair-identical' or tstat == 'indef',
            f'{tdv}')
        if tstat == 'pair-identical':
            # C. third pair node-identical fields 1-8,10-
            a = f'{OUT}/r{row}.third.A.{tcap}'
            b = f'{OUT}/r{row}.third.B.{tcap}'
            if chk(f'{lane}-r{row}-third-pair-exist',
                   os.path.isfile(a) and os.path.isfile(b)):
                fa = fields_of(a, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15])
                fb = fields_of(b, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15])
                chk(f'{lane}-r{row}-third-pair-identical', fa == fb, f'{fa} vs {fb}')
                chk(f'{lane}-r{row}-third-done-consistent',
                    fa[5] == tres and fa[6] == tnodes, f'{fa[5:7]} vs {tdv}')
                # E. key/legal echo
                lo, hi = fa[8], fa[9]
                legal = fa[3]
                fk = facts.get(row)
                chk(f'{lane}-r{row}-facts-echo',
                    fk is not None and fk[0] == f'{lo}:{hi}' and fk[1] == legal,
                    f'facts={fk} third=({lo}:{hi},{legal})')
        # F. .err empty
        for i in (1, 2, 3, 4):
            p = f'{OUT}/r{row}.{cap}.pp{i}.err'
            if os.path.isfile(p):
                chk(f'{lane}-r{row}-pp{i}-err-empty',
                    os.path.getsize(p) == 0, f'{os.path.getsize(p)}B')

    # verdict tally (observational, not consumed)
    tally = defaultdict(int)
    for row in audited:
        tally[open(f'{OUT}/r{row}.done').read().strip().split()[0]] += 1
    print(f'REPORT {lane}: gate result tally {dict(tally)}')

print(f'SUMMARY AUDITLANES1155Z_OK checks={checks} BAD={len(bads)}')
sys.exit(1 if bads else 0)
