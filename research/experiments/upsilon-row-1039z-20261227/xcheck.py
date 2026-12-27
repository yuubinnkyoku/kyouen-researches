#!/usr/bin/env python3
# xcheck.py - independent Python re-implementation of the kappa=1 residual engine
# and re-verification of the UPSILON-ROW law (kit upsilon-row-1039z-20261227).
# Cross-checks: (A) exact row values against the JS-engine dump output/js-rows.json,
# (B) the full law on ALL ones=1 has-1 families t=6..16 (census, incl. exception),
# (C) spot families t=17..20, (D) exception detail (2,2,2,1)@t=7.
import json, sys, functools
sys.setrecursionlimit(100000)

def norm(X):
    return tuple(sorted(X, reverse=True))

@functools.lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    if len(X) == 0: return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = norm(X[:i] + (x - 1,) + X[i+1:])
            opts.add(H(R - 1, Y, z))
        else:
            Y = norm(X[:i] + X[i+1:])
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g

def p(k): return k if k % 2 == 0 else k - 1  # largest even <= k

def parts(t, max_len):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        if len(cur) >= max_len: return
        for x in range(min(mx, rem), 0, -1):
            rec(rem - x, x, cur + [x])
    rec(t, t, [])
    return out

def ones1has1(Z):
    return min(Z) == 1 and sum(1 for x in Z if x == 1) == 1

def m2p_of(Z):
    return min(x for x in Z if x >= 2)

def check_fam(Z, tamper=None):
    t = sum(Z); n = len(Z); z = t - 4
    m2p = m2p_of(Z)
    Y1 = norm([t - 1, 1])
    Rm = t + z + n - 2
    dS = (tamper or {}).get('dS', 0)
    dE = (tamper or {}).get('dE', 0)
    swap = (tamper or {}).get('swap', False)
    S = p(t + m2p) + dS
    E = t + z + dE
    Xv = (t + 1) % 2 if swap else t % 2
    violations, extra = [], []
    for R in range(Rm + 1):
        a = H(R, Z, z); b = H(R, Y1, z)
        in_block = (R % 2 == 0 and S <= R <= E)
        if in_block:
            if a != Xv or b != (t + 1) % 2:
                violations.append('%d:%d/%d' % (R, a, b))
        elif a != b:
            extra.append('R%d:%d/%d' % (R, a, b))
    return violations, extra

def main():
    lines = []
    ok = True

    # (A) engine cross-check vs js-rows.json
    rows = json.load(open('output/js-rows.json'))
    pts = 0; bad = 0
    for r in rows:
        Z = norm(r['Z']); z = r['z']
        for R, v in enumerate(r['row']):
            pts += 1
            if H(R, Z, z) != v:
                bad += 1
                if bad <= 5: lines.append('A-BAD %s z=%d R=%d py=%d js=%d' % (Z, z, R, H(R, Z, z), v))
    lines.append('A engine-cross: rows=%d points=%d bad=%d' % (len(rows), pts, bad))
    ok = ok and bad == 0 and len(rows) == 58

    # (B) census t=6..16
    checked = 0; bad = 0; exc_ok = False
    for t in range(6, 17):
        for Z in parts(t, 9):
            if not ones1has1(Z): continue
            checked += 1
            v, e = check_fam(norm(Z))
            key = ','.join(map(str, sorted(Z, reverse=True)))
            is_exc = (key == '2,2,2,1' and t == 7)
            if is_exc:
                exc_ok = (len(v) == 0 and len(e) == 1 and e[0].startswith('R11:2/1'))
            elif v or e:
                bad += 1
                if bad <= 8: lines.append('B-BAD (%s) t=%d [%s]' % (key, t, ' '.join(v + e)))
    lines.append('B census t=6..16: checked=%d bad=%d exception_ok=%s (expect 171/0/True)' % (checked, bad, exc_ok))
    ok = ok and checked == 171 and bad == 0 and exc_ok

    # (C) spots t=17..20 (independent enumeration, max_len 11)
    tot = 0; badc = 0
    for t in range(17, 21):
        n = 0; b = 0
        for Z in parts(t, 11):
            if not ones1has1(Z): continue
            n += 1
            v, e = check_fam(norm(Z))
            if v or e:
                b += 1
                if b <= 4: lines.append('C-BAD (%s) t=%d [%s]' % (','.join(map(str, Z)), t, ' '.join(v + e)))
        lines.append('C spot t=%d: checked=%d bad=%d' % (t, n, b))
        tot += n; badc += b
    lines.append('C spots t=17..20: total=%d bad=%d' % (tot, badc))
    ok = ok and badc == 0 and tot == 314

    # (D) tamper on t=6..14 (Python side, must strongly detect wrong laws)
    for lab, tp in (('S+2', {'dS': 2}), ('E+2', {'dE': 2}), ('swap', {'swap': True}), ('S-2', {'dS': -2})):
        n = 0; f = 0
        for t in range(6, 15):
            for Z in parts(t, 9):
                if not ones1has1(Z): continue
                n += 1
                v, e = check_fam(norm(Z), tp)
                if v or e: f += 1
        lines.append('D tamper %s: checked=%d flagged=%d' % (lab, n, f))
        ok = ok and n == 96 and f >= 48

    print('\n'.join(lines))
    print('XCHECK ' + ('PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)

main()
