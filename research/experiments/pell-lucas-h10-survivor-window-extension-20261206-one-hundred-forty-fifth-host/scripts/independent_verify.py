#!/usr/bin/env python3
"""independent_verify.py — language-independent verification of the production
survivor sets and kill certificates (145th host, pure Python, no JS reuse).

Checks, per side:
  (a) every survivor in the JS scan output passes ALL base moduli M in [2,300]
      via the period path (r mod A_M -> filter);
  (b) every kill (r, M) in the kill certificate is confirmed via the period
      path (r mod A_M -> NOT in the image);
  (c) a pseudo-random sample of kills is re-verified by direct binary
      exponentiation of the recurrence from r itself (no period table);
  (d) class rep 1 passes all moduli up to the searched killmax (obstacle lemma).

Usage: python3 independent_verify.py SIDE SCANJSON KILLJSON SAMPLE OUTJSON
"""
import json
import random
import sys

def period(u0, u1, c, M):
    p, q = u0 % M, u1 % M
    p0, q0 = p, q
    t = 0
    while True:
        r = (c * q - p) % M
        p, q = q, r
        t += 1
        if (p, q) == (p0, q0):
            return t

def residues(u0, u1, c, M, T):
    out = []
    p, q = u0 % M, u1 % M
    for _ in range(T):
        out.append(p)
        p, q = q, (c * q - p) % M
    return out

def filter_data(M):
    A = period(1, 3, 6, M)
    B = period(2, 3, 3, M)
    X = residues(1, 3, 6, M, A)
    G = residues(2, 3, 3, M, B)
    imG = set(G)
    imX = set(X)
    okX = [1 if x in imG else 0 for x in X]
    okG = [1 if g in imX else 0 for g in G]
    return A, B, okX, okG, imG, imX

def x_mod(r, M):
    """x_r mod M by binary exponentiation: (x+v*sqrt2) = (3+2sqrt2)^r"""
    x, v = 1 % M, 0
    for bit in bin(r)[2:]:
        x, v = (x * x + 2 * v * v) % M, (2 * x * v) % M
        if bit == '1':
            x, v = (3 * x + 4 * v) % M, (2 * x + 3 * v) % M
    return x

def g_mod(r, M):
    """g_r mod M by 2x2 matrix power: (g_m, g_{m+1}) = C^m (2,3), C=[[0,1],[-1,3]]"""
    a, b, c, d = 1 % M, 0, 0, 1 % M
    for bit in bin(r)[2:]:
        a, b, c, d = (a * a + b * c) % M, (a * b + b * d) % M, (c * a + d * c) % M, (c * b + d * d) % M
        if bit == '1':
            a, b, c, d = c % M, d % M, (M - a + 3 * c) % M, (M - b + 3 * d) % M
    return (a * 2 + b * 3) % M

def main():
    side, scan_path, kill_path, sample_n, out_path = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    is_n = side == 'n'
    scan = json.load(open(scan_path))
    kill = json.load(open(kill_path))
    KBASE = scan['kmax']
    survivors = [int(s) for s in scan['survivors']]

    # (a) all survivors pass all base moduli
    base = {}
    for M in range(2, KBASE + 1):
        base[M] = filter_data(M)
    pass_all = True
    viol = []
    for M in range(2, KBASE + 1):
        A, B, okX, okG, _, _ = base[M]
        per, ok = (A, okX) if is_n else (B, okG)
        for r in survivors:
            if not ok[r % per]:
                pass_all = False
                if len(viol) < 10:
                    viol.append({'M': M, 'r': str(r)})
                break
        if not pass_all:
            break

    # (b) every kill confirmed via the period path
    kills_ok = True
    kill_viol = []
    for entry in kill['kill_table']:
        r = int(entry['r'])
        M = entry['M']
        if M is None:
            kills_ok = False
            kill_viol.append({'r': entry['r'], 'M': None})
            break
        A, B, okX, okG, _, _ = base[M] if M <= KBASE else filter_data(M)
        per, ok = (A, okX) if is_n else (B, okG)
        if ok[r % per]:
            kills_ok = False
            if len(kill_viol) < 10:
                kill_viol.append({'r': entry['r'], 'M': M})

    # (c) sample re-verification by direct exponentiation
    rng = random.Random(20261206)
    table = kill['kill_table']
    idxs = set(rng.sample(range(len(table)), min(sample_n, len(table))))
    sample_ok = True
    sample_checked = 0
    sample_viol = []
    for i in sorted(idxs):
        entry = table[i]
        r = int(entry['r'])
        M = entry['M']
        A, B, okX, okG, imG, imX = base[M] if M <= KBASE else filter_data(M)
        img = imG if is_n else imX
        val = x_mod(r, M) if is_n else g_mod(r, M)
        sample_checked += 1
        if val in img:
            sample_ok = False
            if len(sample_viol) < 10:
                sample_viol.append({'r': entry['r'], 'M': M, 'val': val})

    # (d) class rep 1 passes all moduli up to searched killmax (direct exponentiation)
    poison_ok = True
    for M in range(2, kill['killmax_searched'] + 1):
        A, B, okX, okG, imG, imX = base[M] if M <= KBASE else filter_data(M)
        img = imG if is_n else imX
        val = x_mod(1, M) if is_n else g_mod(1, M)
        if val not in img:
            poison_ok = False
            break

    out = {
        'side': side,
        'survivors_pass_all_base_moduli': pass_all,
        'survivor_violations': viol,
        'kills_confirmed_period_path': kills_ok,
        'kill_violations': kill_viol,
        'kill_sample_direct_exponentiation': sample_ok,
        'kill_sample_size': sample_checked,
        'kill_sample_violations': sample_viol,
        'poison_class_1_direct_pass_all': poison_ok,
        'generated_by': 'independent_verify.py',
    }
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print(f"py verify side={side}: passAll={pass_all} killsOk={kills_ok} sampleOk={sample_ok} ({sample_checked}) poisonOk={poison_ok}", file=sys.stderr)

if __name__ == '__main__':
    main()
