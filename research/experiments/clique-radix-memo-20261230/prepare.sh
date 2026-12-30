#!/bin/sh
# Use a checkout with the pinned objects; non-destructive temp build outside the checkout.
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo=$1
tmp=$2
mkdir -p "$tmp"
r=research/experiments
grab(){ hash=$1; out=$2; git -C "$repo" cat-file blob "$hash" > "$tmp/$out"; test "$(git -C "$repo" hash-object "$tmp/$out")" = "$hash"; }
grab 97fb64b1dfcb4758dd39cd6c5ee7e26db7286212 k8122.cpp
sed '/^struct Counts/,$d' "$tmp/k8122.cpp" > "$tmp/k8122_subset.inc"
grab 66038db1355af181501aa50663945cd9f7eeed4e lut.cpp
sed '/^int main()/,$d' "$tmp/lut.cpp" > "$tmp/lut_subset.inc"
grab 559e784e0389d814216f19b3a99686fe866f8fcb dispatch.cpp
sed '/^int main()/,$d' "$tmp/dispatch.cpp" > "$tmp/dispatch_subset.inc"
grab ec275be1122f6fd35ded2f5724eb4fea0ebfaa50 bench.cpp
grab 7273772f8391b11c3a5a4f91fe43949ad766cb33 kyouen_residual_micro.hpp
grab c22c52e69517a1c8b216816c95f03649225de154 fixed27
grab 001d46c2ea8c834a03210b175fb7dabce9206676 holdout36
grab 710fbea29d721276fd2cf956c0240a6060c4554c k8125.cpp
sed -n '/^struct Perm {/,/^};/p' "$tmp/k8125.cpp" > "$tmp/perm.inc"
grab 37f8f1da97f3a8c72d8f8c6eee790cff2b563d17 holdout.py
grab 24fdd8de0deb06b40dc485af36d4dd008c58159b holdout.json
# Third argument allows the exact Phase44 experiment folder when its Git blobs are not yet fetched.
p44=${3:-}
p44grab(){ if [ -n "$p44" ]; then cp "$p44/$2" "$tmp/$2"; test "$(git -C "$repo" hash-object "$tmp/$2")" = "$1"; else grab "$1" "$2"; fi; }
p44grab 62dfcce16646404a24186a142ce4b6806bafbf4c compare.cpp
p44grab 9d277f0bd4bc5dbff31173522a995169c2340c1b permuted.cpp
p44grab 1f57ad123cb5c7799ef59c57c79d4a78f28310a7 fresh36.txt
