#!/bin/bash
# Mutation spot tests (see outputs/mutation-summary.md for expected results)
set -e
sed 's/return gcd(gcd(rx, ry), q0) === 1;/return true;/' config_enum_chunk.js > /tmp/mutA_denom.js
sed 's/const sp = Math.max(maxx - minx, maxy - miny);/const sp = Math.min(maxx - minx, maxy - miny);/' config_enum_chunk.js > /tmp/mutB_span.js
sed 's/const sp = Math.max(maxx - minx, maxy - miny);/const sp = Math.max(maxx - minx, maxy - miny) + 1;/' config_enum_chunk.js > /tmp/mutC_spanoff.js
node config_enum_chunk.js --q0 118 --s 81 --uxlo 1 --uxhi 81
node /tmp/mutA_denom.js --q0 118 --s 81 --uxlo 1 --uxhi 81
node /tmp/mutB_span.js --q0 118 --s 81 --uxlo 1 --uxhi 81
node /tmp/mutC_spanoff.js --q0 118 --s 81 --uxlo 1 --uxhi 81
