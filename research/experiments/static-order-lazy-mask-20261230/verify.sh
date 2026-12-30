#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo=$1
tmp=$(mktemp -d "$here/repro.XXXXXX")
trap 'rm -r "$tmp"' EXIT
r=research/experiments
rev=ed9b97ede6e899bd9cd455e7ba63ef04f48ca66e
grab() { p=$1; sha=$2; out=$3; test "$(git -C "$repo" rev-parse "$rev:$p")" = "$sha"; git -C "$repo" show "$rev:$p" > "$out"; }
grab "$r/incremental-live-mask-cpp-20261230/compare.cpp" 97fb64b1dfcb4758dd39cd6c5ee7e26db7286212 "$tmp/k8122.cpp"
sed '/^struct Counts/,$d' "$tmp/k8122.cpp" > "$tmp/k8122_subset.inc"
grab "$r/five-active-core-calibration-20261230/lut/bench.cpp" 66038db1355af181501aa50663945cd9f7eeed4e "$tmp/lut.cpp"
sed '/^int main()/,$d' "$tmp/lut.cpp" > "$tmp/lut_subset.inc"
grab "$r/packed-dispatch-20261230/scripts/dispatch.cpp" 559e784e0389d814216f19b3a99686fe866f8fcb "$tmp/dispatch.cpp"
sed '/^int main()/,$d' "$tmp/dispatch.cpp" > "$tmp/dispatch_subset.inc"
grab "$r/sparse-word-retrograde-20261230/scripts/bench.cpp" ec275be1122f6fd35ded2f5724eb4fea0ebfaa50 "$tmp/bench.cpp"
grab cpp/solvers/kyouen_residual_micro.hpp 7273772f8391b11c3a5a4f91fe43949ad766cb33 "$tmp/kyouen_residual_micro.hpp"
grab "$r/packed-dispatch-20261230/output/cases.txt" c22c52e69517a1c8b216816c95f03649225de154 "$tmp/cases.txt"
python3 "$here/holdout.py" "$tmp/holdout.txt" "$tmp/holdout.json"
cmp "$tmp/holdout.txt" "$here/holdout.txt"; cmp "$tmp/holdout.json" "$here/holdout.json"
g++ --version | head -1
g++ -std=c++17 -O2 -I"$tmp" "$here/compare.cpp" -o "$tmp/run"
for rep in 1 2 3; do
  echo "O2 process $rep fixed27"; "$tmp/run" < "$tmp/cases.txt"
  echo "O2 process $rep holdout36"; "$tmp/run" < "$tmp/holdout.txt"
done
g++ -std=c++17 -O1 -fsanitize=undefined -fno-sanitize-recover=all -I"$tmp" "$here/compare.cpp" -o "$tmp/run"
echo "UBSan fixed27"; "$tmp/run" check < "$tmp/cases.txt"
echo "UBSan holdout36"; "$tmp/run" check < "$tmp/holdout.txt"
