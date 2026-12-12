#!/usr/bin/env python3
# quads_sha_check.py — recompute the forbidden-quad census for n=3,4,5 with the
# Bareiss determinant (independent of brute.py's Laplace/Sarrus) and compare
# BOTH the count and the sorted-mask sha256 with the values pinned in
# output/results.json (serialization copied from the README's description:
# masks sorted, each printed as %08x, concatenated, sha256 of the ASCII blob).
import hashlib, itertools, json
import os
HERE = os.path.dirname(os.path.abspath(__file__))

def det4bareiss(mat):
    M = [row[:] for row in mat]
    prev = 1
    for k in range(3):
        if M[k][k] == 0:
            for i in range(k + 1, 4):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    break
            else:
                return 0
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return M[3][3]

def quads_masks(n):
    pts = [(i % n, i // n) for i in range(n * n)]
    masks = []
    for comb in itertools.combinations(range(n * n), 4):
        mat = [[x * x + y * y, x, y, 1] for (x, y) in (pts[i] for i in comb)]
        if det4bareiss(mat) == 0:
            masks.append(sum(1 << i for i in comb))
    return sorted(masks)

def main():
    pub = json.load(open(os.path.join(HERE, 'results.json')))['quads']
    ok = bad = 0
    for n in (3, 4, 5):
        m = quads_masks(n)
        blob = ''.join('%08x' % x for x in m).encode('ascii')
        sha = hashlib.sha256(blob).hexdigest()
        p = pub[str(n)]
        cnt_ok = len(m) == p['nquads']
        sha_ok = sha == p['sha256_python']
        ok += cnt_ok and sha_ok
        bad += not (cnt_ok and sha_ok)
        print(f"n={n}: count {len(m)} vs {p['nquads']} {'OK' if cnt_ok else 'BAD'}; "
              f"sha256 {sha[:16]}... vs {p['sha256_python'][:16]}... {'OK' if sha_ok else 'BAD'}")
    print(f"QUADS_SHA_CHECK OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
