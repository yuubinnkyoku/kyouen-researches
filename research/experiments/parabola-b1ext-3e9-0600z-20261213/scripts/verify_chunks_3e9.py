#!/usr/bin/env python3
# verify_chunks_3e9.py — machine verification of the b1ext (1e9,3e9] chunk
# sweeps' final checkpoints (0600z long-term lane session, 2026-12-13).
#
# Checks, per chunk (c1 = (1e9,2e9], c2 = (2e9,3e9]):
#   V1. board accounting: kills + surv == #{k in (kmin,kmax]: k % 4 != 1}
#       (budget-1 boards only; k % 4 == 1 are budget-0, skipped), and
#       skipped == #{k in window: k % 4 == 1}.
#   V2. kill-reason histogram sums to kills.
#   V3. Theorem D (K2238) EXACT: hist.g_not_div_N ==
#       #{k in (kmin,kcur]: k % 7 == 6 and k % 4 != 1}, at the FINAL ckpt
#       (kcur == kmax). The g_not_div_N kill class is exactly the k=6 mod 7
#       class among budget-1 boards (7-part of g never divides N there).
#   V4. survivors: the JSONL survivor lines in the chunk logs match the
#       expected survivor set for the window (each printed immediately on
#       discovery; surv count in ckpt must equal the number of lines).
#   V5. window continuity: c1.kmax + 1 == c2.kmin, c1.kmin == 10^9+1,
#       c2.kmax == 3e9, and both final kcur == kmax (sweep complete).
#
# Usage: python3 verify_chunks_3e9.py <ckpt_c1.json> <ckpt_c2.json> <c1.log> <c2.log>
import json, sys

def count_in_class(lo_excl, hi_incl, mod, rem):
    # #{k in (lo,hi]: k % mod == rem}  (O(1) arithmetic)
    if hi_incl <= lo_excl:
        return 0
    first = lo_excl + 1 + ((rem - (lo_excl + 1)) % mod)  # strictly > lo_excl
    if first > hi_incl:
        return 0
    return (hi_incl - first) // mod + 1

def count_class(lo_excl, hi_incl, mod, rem, exclude_mod4eq1):
    # #{k in (lo,hi]: k % mod == rem, k % 4 != 1}  (O(1) via CRT: the
    # excluded subclass is a single residue mod lcm(mod,4) when gcd=1)
    from math import gcd
    assert gcd(mod, 4) == 1
    total = count_in_class(lo_excl, hi_incl, mod, rem)
    M = mod * 4
    # find r: r % mod == rem and r % 4 == 1
    r = None
    for cand in range(rem, M, mod):
        if cand % 4 == 1:
            r = cand
            break
    excl = count_in_class(lo_excl, hi_incl, M, r)
    return total - excl

def count_mod4(lo_excl, hi_incl, rem):
    # #{k in (lo,hi]: k % 4 == rem}  (O(1))
    return count_in_class(lo_excl, hi_incl, 4, rem)

def main():
    c1p, c2p, c1l, c2l = sys.argv[1:5]
    fails = 0
    cks = {}
    for tag, p in (("c1", c1p), ("c2", c2p)):
        with open(p) as f:
            cks[tag] = json.load(f)
    c1, c2 = cks["c1"], cks["c2"]
    logs = {}
    for tag, p in (("c1", c1l), ("c2", c2l)):
        surv_lines = []
        with open(p) as f:
            for line in f:
                line = line.strip()
                if line.startswith("{") and '"verdict":"survive"' in line:
                    surv_lines.append(json.loads(line))
        logs[tag] = surv_lines

    for tag, ck in (("c1", c1), ("c2", c2)):
        kmin, kmax, kcur = ck["kmin"], ck["kmax"], ck["kcur"]
        # ckpt semantics: kcur = next UNPROCESSED k, so the processed window is
        # (kmin, kcur-1] while running; at completion kcur == kmax+1 (checked).
        hi = kcur - 1 if kcur <= kmax else kmax
        lo = kmin - 1                      # processed window is [kmin, hi]
        n_b1 = count_mod4(lo, hi, 1)      # budget-0 boards processed
        n_bud = (hi - lo) - n_b1           # budget-1 boards processed
        v1 = (ck["kills"] + ck["surv"] == n_bud) and (ck["skipped"] == n_b1)
        v2 = sum(ck["hist"].values()) == ck["kills"]
        # V3 Theorem D exact at final ckpt
        d_pred = count_class(lo, hi, 7, 6, True)
        v3 = ck["hist"]["g_not_div_N"] == d_pred
        v5done = (kcur == kmax + 1)
        print(f"[{tag}] kmin={kmin} kmax={kmax} kcur={kcur} surv={ck['surv']}")
        print(f"[{tag}] V1 board accounting on processed [{kmin},{hi}] (kills+surv={ck['kills']+ck['surv']} vs budget-1={n_bud}, "
              f"skipped={ck['skipped']} vs budget-0={n_b1}): {'PASS' if v1 else 'FAIL'}")
        print(f"[{tag}] V2 hist sums to kills: {'PASS' if v2 else 'FAIL'} "
              f"(hist={ck['hist']})")
        print(f"[{tag}] V3 Theorem D exact: g_not_div_N={ck['hist']['g_not_div_N']} vs "
              f"#{{k=6 mod 7, k!=1 mod 4}} in [{kmin},{hi}]={d_pred}: "
              f"{'PASS' if v3 else 'FAIL'}")
        print(f"[{tag}] V5 sweep complete (kcur==kmax+1): {'PASS' if v5done else 'FAIL'}")
        if not (v1 and v2 and v3 and v5done):
            fails += 1

    # V4 survivors
    EXPECT = {"c1": {1663807492}, "c2": {2389840764}}
    for tag in ("c1", "c2"):
        got = {r["k"] for r in logs[tag]}
        ck = cks[tag]
        v4 = (got == EXPECT[tag]) and (ck["surv"] == len(logs[tag]))
        print(f"[{tag}] V4 survivors: log={sorted(got)} expected={sorted(EXPECT[tag])} "
              f"ckpt surv={ck['surv']} lines={len(logs[tag])}: {'PASS' if v4 else 'FAIL'}")
        if not v4:
            fails += 1
        for r in logs[tag]:
            sv = r.get("survivors", [{}])[0]
            print(f"[{tag}]   survivor record: k={r['k']} n={r['n']} D={r['D']} "
                  f"Smax={r['Smax']} g={r['g']} S={sv.get('S')} sumsq={sv.get('sumsq')}")

    # V5 continuity
    v5 = (c1["kmax"] + 1 == c2["kmin"]) and (c1["kmin"] == 10**9 + 1) and (c2["kmax"] == 3 * 10**9)
    print(f"[V5] window continuity (1e9,2e9],(2e9,3e9]: {'PASS' if v5 else 'FAIL'}")
    if not v5:
        fails += 1

    print(f"# verify_chunks_3e9: total failures: {fails}")
    sys.exit(0 if fails == 0 else 1)

main()
