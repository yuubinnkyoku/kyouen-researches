#!/bin/sh
# fresh_run.sh — regenerate ALL kit outputs from the pinned scripts (fresh,
# deterministic) and run the fail-closed verifier.
# Requires: zig cc 0.13.0 (pin d45312e6) for the C engine build, python3.
set -e
cd "$(dirname "$0")/.."
ZIG=${ZIG:-./zig-linux-x86_64-0.13.0/zig}
if [ ! -x "$ZIG" ]; then
  curl -sL "https://ziglang.org/download/0.13.0/zig-linux-x86_64-0.13.0.tar.xz" -o zig.tar.xz
  sha256sum zig.tar.xz | grep -q d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea || exit 3
  tar xf zig.tar.xz
fi
"$ZIG" cc -O2 -o cone_keys_even scripts/cone_keys_even.c
mkdir -p out
for q in 4 5 7 8 9; do
  ./cone_keys_even $q 0,1,$q out/cq$q.json
  ./cone_keys_even $q 0,1,$q out/deg$q.json degen
done
./cone_keys_even 4 0,2,8 out/cq4F2.json
./cone_keys_even 8 0,3,24 out/cq8F2.json
for q in 4 5 7 8 9; do
  python3 scripts/py_cone_even.py $q 0,1,$q out/pycq$q.json
done
python3 scripts/boardwide_caps.py 4 out/boardwide_q4.json
python3 scripts/boardwide_caps.py 8 out/boardwide_q8.json
python3 scripts/verify_even.py .
