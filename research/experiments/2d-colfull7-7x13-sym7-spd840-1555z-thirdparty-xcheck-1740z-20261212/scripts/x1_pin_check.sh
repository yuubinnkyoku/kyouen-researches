#!/bin/sh
# x1_pin_check.sh — X1: verify kit input/ files against source-kit MANIFEST pins
# (generated mechanically from the fetched source MANIFESTs; no hand transcription).
# Sources: spd840 kit MANIFEST-sha256 (1555z), 1250z recursive-flip kit
# MANIFEST-sha256.txt, 1215z position7-13 kit MANIFEST-sha256,
# colfull6-engine-1210z kit MANIFEST-sha256.
cd "$(dirname "$0")/.."
fail=0; n=0
check() { n=$((n+1)); got=$(sha256sum "$1" | cut -d" " -f1); if [ "$got" = "$2" ]; then echo "PASS $1"; else fail=$((fail+1)); echo "FAIL $1 want=$2 got=$got"; fi; }
# spd840 kit pins (engine scripts + published outputs)
check input/colfull7.js db80baddebab3f53b4db29c3fee7af8a23aa449748bdd4d54f21eabbe7728093
check input/ablib.js 04d82a1072a802d0083cb362cf4c31209836dd88b5a647e4df0a0a06dfc5e866
check input/twod_capacity3.js 86fc5e2017dbfb1d0444bd9a8016dbd3bf00c155486217cd2b8e859696a13d16
check input/pub_cf7_7x13_21_sym7.json 22f413c67fdfa7d472ec3ba9b1b8f5ed08a029d70381a8ad428a55872403d514
check input/pub_cal_cf7_3x6_sym7.json c31e1c3e8f361836a6f986a97c027693ee302f83f7b77a78a9bfbc45abd9a54a
check input/pub_cal_cf7_5x11_sym7.json 8642b33e28a280fa1118712cfcefe7c64535992ded613d7431b784d4fe96c95b
# cross-kit: the three engine scripts byte-identical in the 1250z recursive-flip kit
check input/colfull7.js db80baddebab3f53b4db29c3fee7af8a23aa449748bdd4d54f21eabbe7728093
check input/ablib.js 04d82a1072a802d0083cb362cf4c31209836dd88b5a647e4df0a0a06dfc5e866
check input/twod_capacity3.js 86fc5e2017dbfb1d0444bd9a8016dbd3bf00c155486217cd2b8e859696a13d16
# published (5,9)@15 sym7 battery run (1250z) - b=9 SPD observation source
check input/pub_1250z_o_5x9_sym7.json 2d43fb02366a46bc96997f844c86c0a68a11929f59f48be14d6fb1a348c7e7f6
# K2163 colfull6 (7,13)@21 sym published run (1215z kit)
check input/pub_K2163_v6s_7x13_21.json 589383eba8f6b794692013bdb58dd87e842d048571228195651ccafeb48c793b
# colfull6 engine + published (5,11)@15 sym calibration (colfull6-engine kit)
check input/colfull6.js 3d78965585db929902749908c317d295768b7397f3c002c5ba4fedb7eabd14c1
check input/pub_cf6_v6s_5x11_15.json aaac179be2f3ef542a5a4bdd53fce66d3c3a874249a123b0f3f2e33c8531d3e9
echo "X1 pin check: $n checks, $fail failures"
[ $fail -eq 0 ] && echo "X1-PIN-OK" || echo "X1-PIN-FAIL"
