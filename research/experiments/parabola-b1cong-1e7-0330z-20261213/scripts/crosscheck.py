#!/usr/bin/env python3
# crosscheck.py — cross-validate b1cong (congruence solver) vs b1direct
# (faithful port of published b1moment.mjs) on the valid+parity S sets.
# The published classification (kills/survivors) is range-filtered downstream;
# here we compare the mathematical sets {S in range: D|N+2AS^2, parity ok}.
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import b1direct
import b1cong

def C3(k):
    return k * (k - 1) * (k - 2) // 6

def main():
    kmin = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
    sc = b1cong.Scanner(kmax)
    mismatches = 0
    nboards = 0
    for k0 in range(kmin, kmax + 1, 5000):
        k1 = min(k0 + 5000, kmax + 1)
        cof, facs = sc.factor_chunk(k0, k1)
        for i in range(k1 - k0):
            k = k0 + i
            if k < 4 or (C3(k) + k - 1) % 2 == 0:
                continue
            nboards += 1
            n = (C3(k) + k - 2) // 2
            D = k * k - 5 * k + 8
            A = (k * k * (k - 3) * (k - 3)) // 4 - (k - 2)
            N = 2 * n * (n + 1) * (2 * n + 1) // 3
            Smax = (6 * n) // (k * (k - 3))
            fac = list(facs[i])
            if cof[i] > 1:
                assert b1cong.is_probable_prime(cof[i]), (k, cof[i])
                fac.append((cof[i], 1))
            Ss_cong = sc.valid_S(k, n, D, A, N, Smax, fac)
            # direct: replicate published iteration
            Ss_dir = []
            for S in range(-Smax, Smax + 1):
                num = N + 2 * A * S * S
                if num % D == 0:
                    Ss_dir.append(S)
            # parity sets
            par_cong = sorted(S for S in Ss_cong if ((N + 2 * A * S * S) // D) % 2 == S % 2)
            par_dir = sorted(S for S in Ss_dir if ((N + 2 * A * S * S) // D) % 2 == S % 2)
            if Ss_cong != Ss_dir or par_cong != par_dir:
                mismatches += 1
                print(f"MISMATCH k={k}: cong={Ss_cong} dir={Ss_dir}")
                if mismatches > 20:
                    sys.exit(1)
    print(f"# crosscheck k={kmin}..{kmax}: boards={nboards} mismatches={mismatches} "
          f"{'ALL MATCH' if mismatches == 0 else 'FAILED'}")

if __name__ == '__main__':
    main()
