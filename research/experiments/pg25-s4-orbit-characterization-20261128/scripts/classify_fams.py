#!/usr/bin/env python3
"""Classify the C-enumerated pencil families A (14-candidate) and B (15-2-candidate)."""
import json
from explore import build_group, perm_apply_mask

def main():
    G = build_group()
    data = json.load(open('ref/orbits25s4.json'))
    orbit_of = {}
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            oid = f"{size}-{o['id']}"
            for g in G:
                mm = perm_apply_mask(g, m)
                if mm not in orbit_of:
                    orbit_of[mm] = oid
    for fn in ('famA.txt', 'famB.txt'):
        counts = {}
        distinct = {}
        nonmax_or_unknown = 0
        for line in open(fn):
            tok = line.split()
            m = int(tok[0], 16)
            oid = orbit_of.get(m)
            if oid is None:
                nonmax_or_unknown += 1
                continue
            counts[oid] = counts.get(oid, 0) + 1
            distinct[m] = oid
        dcount = {}
        for m, oid in distinct.items():
            dcount[oid] = dcount.get(oid, 0) + 1
        print(f"{fn}: configs {json.dumps(counts, sort_keys=True)} unknown={nonmax_or_unknown}")
        print(f"  distinct: {json.dumps(dcount, sort_keys=True)}")

if __name__ == '__main__':
    main()
