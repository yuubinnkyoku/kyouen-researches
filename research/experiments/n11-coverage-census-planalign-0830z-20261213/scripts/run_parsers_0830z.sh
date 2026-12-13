#!/usr/bin/env bash
# 0830Z census parser runner (plan-align edition) (adapted from run_parsers_1845z.sh; same
# pinned parsers, git blob SHA-1 verified before execution:
# dupkey_ledger_v4 f585362b86d0ebd2004b3e800c5087589980a06d,
# class_planner_v4 585e4b0b89d1cf5fec81eb8dd1ad3db540f02e21).
# Splits the assembled snapshot into ~44KB parts (publishing toolchain
# ~64KB/call cap convention) and runs the pinned parsers once per
# invocation. Determinism is checked by the caller running this twice
# and diffing output/ byte-exactly (verify/determinism-check.txt).
# 0415Z edition note: input/results-170th-kit.md and
# input/results-180th-shv.md were staged into this edition's input/
# from the 2100Z edition (sha256-identical to the 1445Z/1730Z copies:
# 868320c39a2f0f00... / 1776dd8781b671af...); the 0415Z staging had
# omitted them but the pinned parsers read them unconditionally.
set -eu
HERE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$HERE"
test -f input/.assembled || { echo "input/.assembled missing: gather not complete"; exit 1; }
python3 - <<'PY'
import os
src = 'input/raw-done-snapshot.txt'
data = open(src, 'rb').read()
lines = data.splitlines(keepends=True)
n = max(1, -(-len(data) // 44000))
# keep part count <= 9 so sorted(glob) lexical order is numeric order,
# and every part <= 64000 bytes (publishing toolchain cap)
while n > 9:
    n = n - 1 if (len(data) + n - 2) // (n - 1) <= 64000 else n
    if n <= 9: break
# 0415Z FIX: split at LINE boundaries, not byte boundaries. The 2100Z
# runner (never executed before this edition) cut parts mid-line; the
# torn line "6851 15000000 pair-identical" (from "1 13066851 15000000
# pair-identical") parsed as a 3-token third record with
# cap='pair-identical' and crashed dupkey_ledger_v4.py at best().
# The 1445Z edition split line-aligned ("2,546 lines x 4 + 2,542").
size = -(-len(lines) // n)
for i in range(n):
    chunk = b''.join(lines[i*size:(i+1)*size])
    with open(f'input/raw-done-snapshot.txt.part{i+1}of{n}', 'wb') as f:
        f.write(chunk)
print(f'snapshot bytes={len(data)} lines={len(lines)} parts={n} lines_per_part={size}')
PY
# rejoin must be byte-exact (mid-line cuts are structurally impossible now)
cat input/raw-done-snapshot.txt.part* > input/.rejoin-check.tmp
cmp input/.rejoin-check.tmp input/raw-done-snapshot.txt || { echo "REJOIN MISMATCH"; exit 1; }
rm -f input/.rejoin-check.tmp input/raw-done-snapshot.txt.part*.tmp
python3 scripts/dupkey_ledger_v4.py > output/ledger-run.log 2>&1 || { echo "dupkey_ledger_v4.py FAILED"; tail -5 output/ledger-run.log; exit 1; }
python3 scripts/class_planner_v4.py > output/planner-run.log 2>&1 || { echo "class_planner_v4.py FAILED"; tail -5 output/planner-run.log; exit 1; }
echo "== parser runs complete"
tail -2 output/ledger-run.log 2>/dev/null || true
cat output/key-secured-gain.txt 2>/dev/null || true
