#!/usr/bin/env python3
"""C6 addendum: closed form of the eps-xor constant xi(P).

Claim (derived from T1c, notes-1100z.md section 6.1): for every pair P,
  eps1(a, s(P)) xor eps2(rho a, P) = xi(P)
with the pair-only constant given by the closed class-index comparison
  xi(P) = [ (P + h) mod ncls < (d - P - h) mod ncls ]
i.e. xi(P) = 1 iff the s-image of the representative class of pair P
(class index P + h mod ncls) is the representative class of pair s(P).

Derivation (given T1c c_P(rho a) = ext_{sP}(a) + h, applied twice):
  eps1(a, sP) = [c_{sP}(a) != sP] with c_{sP}(a) = ext_P(rho a) + h.
  Case eps2 = 1 (ext_P(rho a) = P):   eps1(a, sP) = [(d-P-h) mod < (P+h) mod]
  Case eps2 = 0 (ext_P(rho a) = d-P): eps1(a, sP) = [(P+h) mod < (d-P-h) mod]
  (class indices taken mod ncls into [0, ncls); the two compared values are
  the two classes of pair s(P), hence never equal). XOR-ing with eps2,
  both cases give xi(P) = [(P+h) mod ncls < (d-P-h) mod ncls]. QED

This script checks the closed form against the xi tables recorded in
outputs/anchor_transfer.json (no geometry rebuild needed). Python's % is
always non-negative, matching the class-index convention.

Usage: python3 check_xi_closed_form.py [outputs/anchor_transfer.json]
"""
import json
import sys


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'outputs/anchor_transfer.json'
    data = json.load(open(path))
    bad = 0
    tot = 0
    for rec in data:
        q = rec['q']; h = rec['h']; d = rec['d']; ncls = q + 1
        for k, v in rec['xi'].items():
            P = int(k)
            pred = 1 if (P + h) % ncls < (d - P - h) % ncls else 0
            tot += 1
            if pred != v:
                bad += 1
                print(f"q={q} P={P}: xi={v} pred={pred} MISMATCH")
    print(f"xi closed form: {bad} mismatches / {tot} pairs "
          f"({len(data)} primes)")
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
