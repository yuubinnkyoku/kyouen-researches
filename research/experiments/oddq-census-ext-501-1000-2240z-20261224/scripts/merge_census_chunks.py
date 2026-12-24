#!/usr/bin/env python3
"""Merge the per-chunk census outputs (501-1000) into one sorted array.

The chunk files are the primary data (published incrementally, reset-safe).
This script reproduces outputs/census_501_1000.json from them:

  python3 merge_census_chunks.py <outdir> <outjson>

Reads census_*.json and census_*.json.partial in <outdir>, dedupes by q
(setdefault: first occurrence wins; rerun chunks are identical anyway),
sorts by q, and checks full prime coverage for 501 <= q <= 1000.
"""
import json
import sys
from glob import glob


def isprime(p):
    return all(p % d for d in range(2, int(p ** 0.5) + 1))


def main():
    outdir, outjson = sys.argv[1], sys.argv[2]
    entries = {}
    for f in sorted(glob(outdir + '/census_*.json')) + \
             sorted(glob(outdir + '/census_*.json.partial')):
        if f.endswith('.partial'):
            for line in open(f):
                r = json.loads(line)
                entries.setdefault(r['q'], r)
        else:
            for r in json.load(open(f)):
                entries.setdefault(r['q'], r)
    qs = sorted(entries)
    expected = [p for p in range(501, 1001) if isprime(p)]
    missing = [p for p in expected if p not in entries]
    assert not missing, f'missing primes: {missing}'
    assert len(qs) == len(expected), (len(qs), len(expected))
    rows = [entries[q] for q in qs]
    json.dump(rows, open(outjson, 'w'), indent=1)
    exc = [r['q'] for r in rows if r['dim_ker_B'] > 0]
    print(f'{len(qs)} primes, {len(exc)} exceptions: {exc}')


if __name__ == '__main__':
    main()
