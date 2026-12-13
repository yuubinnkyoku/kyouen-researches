#!/usr/bin/env python3
# ledger_check.py — verify the Python-pin chunk ledger of the 94,906,269..1e9 sweep:
# 91 contiguous chunks covering exactly k = 94,906,269..1,000,000,000,
# kills summing to the JS BigInt sweep total (678,820,298), exactly 1 survivor
# (k = 115,965,452, in the chunk containing it), skipped (budget-0) summing to
# 226,273,433, and the "ALL CHUNKS DONE" terminator present.
import re, sys

LEDGER = sys.argv[1]
KMIN, KMAX = 94_906_269, 1_000_000_000
JS_KILLS, JS_SURV, JS_SKIP, JS_BOARDS = 678_820_298, 1, 226_273_433, 678_820_299

kills = surv = skipped = 0
expect_lo = KMIN
n = 0
surv_chunk_ok = False
done = False
for line in open(LEDGER):
    line = line.strip()
    if line.startswith('# b1fast_scan.py: k='):
        m = re.match(r'# b1fast_scan\.py: k=(\d+)\.\.(\d+): kills=(\d+) survivors=(\d+) skipped=(\d+)', line)
        if not m:
            print(f'FAIL: unparseable ledger line: {line}'); sys.exit(1)
        lo, hi, ki, su, sk = map(int, m.groups())
        if lo != expect_lo:
            print(f'FAIL: chunk gap/overlap at k={lo} (expected {expect_lo})'); sys.exit(1)
        if hi - lo + 1 != 10_000_000 and hi != KMAX:
            print(f'FAIL: chunk width at k={lo}'); sys.exit(1)
        # budget-1 boards in this k-range = #{k not congruent 1 mod 4}
        width = hi - lo + 1
        b1 = sum(1 for k in range(lo, lo + 4) if k % 4 != 1) * (width // 4) + \
             sum(1 for k in range(lo + 4 * (width // 4), hi + 1) if k % 4 != 1)
        if ki + su != b1:
            print(f'FAIL: chunk k={lo}: kills+survivors {ki+su} != budget-1 boards {b1}'); sys.exit(1)
        if sk != width - b1:
            print(f'FAIL: chunk k={lo}: skipped {sk} != {width - b1}'); sys.exit(1)
        if su > 0 and not (lo <= 115_965_452 <= hi):
            print(f'FAIL: survivor chunk k={lo} does not contain 115965452'); sys.exit(1)
        if lo <= 115_965_452 <= hi:
            surv_chunk_ok = (su == 1 and ki == b1 - 1)
        kills += ki; surv += su; skipped += sk
        expect_lo = hi + 1
        n += 1
    elif line.startswith('ALL CHUNKS DONE'):
        done = True

ok = True
def chk(cond, msg):
    global ok
    print(('PASS: ' if cond else 'FAIL: ') + msg)
    ok = ok and cond

chk(expect_lo == KMAX + 1, f'chunks contiguous through KMAX (next lo = {expect_lo})')
chk(n == 91, f'chunk count = {n} (expect 91)')
chk(kills == JS_KILLS, f'kills total = {kills} (JS: {JS_KILLS})')
chk(surv == JS_SURV, f'survivors total = {surv} (JS: {JS_SURV})')
chk(skipped == JS_SKIP, f'skipped total = {skipped} (JS: {JS_SKIP})')
chk(kills + surv == JS_BOARDS, f'budget-1 boards total = {kills+surv} (JS: {JS_BOARDS})')
chk(surv_chunk_ok, 'survivor chunk has exactly 1 survivor (k=115965452)')
chk(done, 'ALL CHUNKS DONE terminator present')
print(f'# ledger_check: {"ALL PASS" if ok else "FAILURES"}')
sys.exit(0 if ok else 1)
