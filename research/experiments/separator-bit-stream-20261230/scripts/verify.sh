#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
repo=${1:?supply repository root}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
r=research/experiments
test "$(git -C "$repo" rev-parse HEAD:$r/packed-dispatch-20261230/scripts/dispatch.cpp)" = 559e784e0389d814216f19b3a99686fe866f8fcb
test "$(git -C "$repo" rev-parse HEAD:$r/sparse-word-retrograde-20261230/scripts/bench.cpp)" = ec275be1122f6fd35ded2f5724eb4fea0ebfaa50
test "$(git -C "$repo" rev-parse HEAD:cpp/solvers/kyouen_residual_micro.hpp)" = 7273772f8391b11c3a5a4f91fe43949ad766cb33
test "$(git -C "$repo" hash-object "$here/output/cases.txt")" = c22c52e69517a1c8b216816c95f03649225de154
git -C "$repo" show HEAD:$r/packed-dispatch-20261230/scripts/dispatch.cpp > "$tmp/dispatch.cpp"
sed '/^int main()/,$d' "$tmp/dispatch.cpp" > "$tmp/dispatch_subset.inc"
git -C "$repo" show HEAD:$r/sparse-word-retrograde-20261230/scripts/bench.cpp > "$tmp/bench.cpp"
git -C "$repo" show HEAD:cpp/solvers/kyouen_residual_micro.hpp > "$tmp/kyouen_residual_micro.hpp"
for flags in '-O2' '-O1 -fsanitize=undefined -fno-sanitize-recover=all'; do
 g++ -std=c++17 $flags -I"$tmp" "$here/scripts/bit.cpp" -o "$tmp/check"
 "$tmp/check" < "$here/output/cases.txt"
done
