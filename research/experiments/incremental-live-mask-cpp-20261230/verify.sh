#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo=$1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
r=research/experiments
grab() { p=$1; sha=$2; out=$3; test "$(git -C "$repo" rev-parse "HEAD:$p")" = "$sha"; git -C "$repo" show "HEAD:$p" > "$out"; }
grab "$r/five-active-core-calibration-20261230/lut/bench.cpp" 66038db1355af181501aa50663945cd9f7eeed4e "$tmp/lut.cpp"
sed '/^int main()/,$d' "$tmp/lut.cpp" > "$tmp/lut_subset.inc"
grab "$r/packed-dispatch-20261230/scripts/dispatch.cpp" 559e784e0389d814216f19b3a99686fe866f8fcb "$tmp/dispatch.cpp"
sed '/^int main()/,$d' "$tmp/dispatch.cpp" > "$tmp/dispatch_subset.inc"
grab "$r/sparse-word-retrograde-20261230/scripts/bench.cpp" ec275be1122f6fd35ded2f5724eb4fea0ebfaa50 "$tmp/bench.cpp"
grab cpp/solvers/kyouen_residual_micro.hpp 7273772f8391b11c3a5a4f91fe43949ad766cb33 "$tmp/kyouen_residual_micro.hpp"
grab "$r/packed-dispatch-20261230/output/cases.txt" c22c52e69517a1c8b216816c95f03649225de154 "$tmp/cases.txt"
g++ --version | head -1
for flags in '-O2' '-O1 -fsanitize=undefined -fno-sanitize-recover=all'; do
  echo "$flags"
  g++ -std=c++17 $flags -I"$tmp" "$here/compare.cpp" -o "$tmp/run"
  "$tmp/run" < "$tmp/cases.txt"
done
