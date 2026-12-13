#!/usr/bin/env python3
# verdict_cmp_stream.py — memory-light streaming comparison of two scanner
# mode=all JSONL outputs. Both scanners emit records in increasing k order,
# so we compare line by line (with an order-tolerant small lookahead buffer
# in case one side skips a key). Compares verdict (+why for kills) and, for
# survivors, the (S, sumsq) lists.
import sys, json

def gen(p):
    with open(p) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                yield json.loads(line)

ga, gb = gen(sys.argv[1]), gen(sys.argv[2])
dis = 0; n = 0; reasondiff = 0
pend_a, pend_b = {}, {}
def nxt(g, pend):
    if pend:
        return pend.popitem()[1]
    return next(g, None)
ra, rb = nxt(ga, pend_a), nxt(gb, pend_b)
while ra is not None or rb is not None:
    if ra is None or rb is None:
        dis += 1
        print(f"LENGTH-DIS: one side exhausted (ra={'?' if ra is None else ra['k']}, rb={'?' if rb is None else rb['k']})")
        break
    ka, kb = ra['k'], rb['k']
    if ka < kb:
        dis += 1; print(f"KEY-DIS: only A has k={ka}"); ra = next(ga, None); continue
    if kb < ka:
        dis += 1; print(f"KEY-DIS: only B has k={kb}"); rb = next(gb, None); continue
    n += 1
    if ra['verdict'] != rb['verdict']:
        dis += 1
        if dis <= 20: print(f"VERDICT-DIS k={ka}: {ra['verdict']}/{ra.get('why')} vs {rb['verdict']}/{rb.get('why')}")
    elif ra['verdict'] == 'kill':
        if ra.get('why') != rb.get('why'):
            reasondiff += 1
            if reasondiff <= 10: print(f"REASON-DIFF k={ka}: {ra.get('why')} vs {rb.get('why')}")
    else:
        sa = [(s['S'], s['sumsq']) for s in ra.get('survivors', [])]
        sb = [(s['S'], s['sumsq']) for s in rb.get('survivors', [])]
        if sa != sb:
            dis += 1; print(f"SURV-DIS k={ka}: {sa} vs {sb}")
    ra, rb = next(ga, None), next(gb, None)
print(f"# compared boards: {n}  verdict/surv disagreements: {dis}  reason-label diffs: {reasondiff}")
sys.exit(0 if dis == 0 else 1)
