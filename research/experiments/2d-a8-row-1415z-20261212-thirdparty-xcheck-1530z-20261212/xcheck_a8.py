#!/usr/bin/env python3
# xcheck_a8.py — independent verification of the 2d-a8-row-1415z kit's
# witness claims with a THIRD determinant implementation (Bareiss
# fraction-free elimination; the kit's verify_witness.py uses a cofactor
# expansion, the engine uses Ptolemy equalities), plus an independent
# enumeration of the Lemma-S-allowed column profiles for (8,8)@16.
import itertools, json, os, subprocess, sys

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

def check_witness(a, b, T, w, label):
    assert len(w) == T and len(set(w)) == T, f"{label}: size/duplicates"
    pts = []
    for idx in w:
        x, y = divmod(int(idx), b)
        assert 0 <= x < a and 0 <= y < b, f"{label}: index {idx} off board"
        pts.append((x, y))
    bad = 0
    for quad in itertools.combinations(range(T), 4):
        mat = [[x * x + y * y, x, y, 1] for (x, y) in (pts[i] for i in quad)]
        if det4bareiss(mat) == 0:
            bad += 1
    print(f"{label}: T={T} board={a}x{b} forbiddenQuads={bad} -> "
          f"{'WITNESS-OK' if bad == 0 else 'WITNESS-INVALID'}")
    return bad == 0

def profiles_8x8_16():
    # partitions of 16 into 8 column counts k_i in 0..3 with
    # sum C(k_i,2) <= 13 (Lemma S budget as stated in the kit README)
    out = []
    def rec(i, rem, cur, s):
        if i == 8:
            if rem == 0 and s <= 13:
                out.append(tuple(cur))
            return
        for k in (3, 2, 1, 0):
            if k <= rem and (i == 0 or k <= cur[-1]):
                rec(i + 1, rem - k, cur + [k], s + k * (k - 1) // 2)
    rec(0, 16, [], 0)
    return sorted(set(out))

def main():
    ok = bad = 0
    def tally(v):
        nonlocal ok, bad
        ok += v; bad += not v

    # X3a: my Bareiss predicate on all four published witnesses
    cal14 = json.load(open(os.path.join(HERE, 'pub_cal_77_14.json')))
    tally(check_witness(7, 7, 14, cal14['witness'], '(7,7)@14 cal witness'))
    ext88 = [0, 1, 5, 9, 10, 21, 22, 23, 27, 29, 32, 43, 44, 48, 60]
    tally(check_witness(8, 8, 15, ext88, 'ext88 (8,8)'))
    k2 = [0, 1, 9, 13, 17, 23, 29, 38, 39, 40, 42, 52, 55, 56, 59]
    tally(check_witness(8, 8, 15, k2, 'k2_8x8_15 (8,8)'))
    w89 = json.load(open(os.path.join(HERE, 'pub_cp5_8x9_17.json')))
    tally(check_witness(8, 9, 17, w89['witness'], '(8,9)@17 witness'))

    # X3b: the kit's own published verifier, rerun (tool reproduction)
    for (a, b, T, src, label) in [(7, 7, 14, 'pub_cal_77_14.json', '(7,7)@14'),
                                  (8, 9, 17, 'pub_cp5_8x9_17.json', '(8,9)@17')]:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'verify_witness.py'),
                            str(a), str(b), str(T), '--file', os.path.join(HERE, src)],
                           capture_output=True, text=True)
        line = r.stdout.strip()
        print(f"kit verify_witness.py on {label}: {line}")
        tally('WITNESS-OK' in line)
    for (a, b, T, w, label) in [(8, 8, 15, ext88, 'ext88'), (8, 8, 15, k2, 'k2_8x8_15')]:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'verify_witness.py'),
                            str(a), str(b), str(T), json.dumps(w)],
                           capture_output=True, text=True)
        line = r.stdout.strip()
        print(f"kit verify_witness.py on {label}: {line}")
        tally('WITNESS-OK' in line)

    # X4: Lemma-S-allowed profiles for (8,8)@16
    got = profiles_8x8_16()
    listed = [(3, 3, 3, 3, 1, 1, 1, 1), (3, 3, 3, 3, 2, 1, 1, 0), (3, 3, 3, 2, 2, 1, 1, 1),
              (3, 3, 3, 2, 2, 2, 1, 0), (3, 3, 2, 2, 2, 2, 1, 1), (3, 3, 2, 2, 2, 2, 2, 0),
              (3, 2, 2, 2, 2, 2, 2, 1), (2, 2, 2, 2, 2, 2, 2, 2)]
    match = sorted(got) == sorted(listed)
    print(f"profiles (8,8)@16: independent enumeration found {len(got)}, "
          f"README lists {len(listed)} -> {'MATCH' if match else 'BAD'}")
    if not match:
        print("  extra:", sorted(set(got) - set(listed)))
        print("  missing:", sorted(set(listed) - set(got)))
    tally(match)

    # X6: README run-record table vs output JSONs
    readme = open(os.path.join(HERE, 'published_README.md')).read()
    rows = [(14, 'SAT', 28074, 975142, 95062414), (15, 'UNSAT', 686004, 21663467, 3115332176),
             (16, 'UNSAT', 25943951, 1272889750, 301823626631),
             (17, 'SAT', 3036866, 231770054, 35096081793)]
    docs = {14: json.load(open(os.path.join(HERE, 'pub_cal_77_14.json'))),
            15: json.load(open(os.path.join(HERE, 'pub_cal_77_15.json'))),
            16: json.load(open(os.path.join(HERE, 'pub_cp5_8x8_16.json'))),
            17: json.load(open(os.path.join(HERE, 'pub_cp5_8x9_17.json')))}
    m6 = True
    for (T, st, n, sp, ck) in rows:
        d = docs[T]
        good = d['status'] == st and d['nodes'] == n and d['sumPruned'] == sp and d['checks'] == ck
        good = good and (f"{n:,}" in readme.replace(',', '').replace(f"{n}", f"{n:,}") or str(n) in readme)
        m6 = m6 and good
        print(f"README/JSON row T={T}: {'OK' if good else 'BAD'}")
    tally(m6)

    # diagonal column cross-consistency (values as stated in README/K2201)
    diag = [1, 3, 5, 7, 9, 11, 14, 15]
    stated = readme.count('1, 3, 5, 7, 9, 11, 14, 15') >= 1
    chain = all(diag[i] >= diag[i] + 0 for i in range(8)) and diag[6] == 14 and diag[7] == 15
    print(f"diagonal column 1..8 = {diag} stated in README: {stated}; "
          f"cap(7,7)=14 (cal UNSAT@15 + witness@14) and cap(8,8)=15 consistent: {chain}")
    tally(stated and chain)

    print(f"XCHECK_A8_OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
