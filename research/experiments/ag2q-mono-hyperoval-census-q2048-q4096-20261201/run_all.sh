#!/bin/sh
# K1488 reproduction. Requires node.
set -e
mkdir -p out
echo '--- canaries (impl A) ---'
node census_a.js 5 0x25 32   | tee out/canary_q32.txt
node census_a.js 8 0x11d 32  | tee out/canary_q256.txt
node census_a.js 10 0x409 32 | tee out/canary_q1024.txt
echo '--- main censuses (each run twice, outputs must be byte-identical) ---'
node census_a.js 11 0x805 128 | tee out/a_q2048.txt
node census_a.js 11 0x805 128 | diff - out/a_q2048.txt && echo 'A q2048: 2 runs identical'
node census_a.js 12 0x1053 64 | tee out/a_q4096.txt
node census_a.js 12 0x1053 64 | diff - out/a_q4096.txt && echo 'A q4096: 2 runs identical'
node census_b.js 11 0xa01 128 | tee out/b_q2048.txt
node census_b.js 11 0xa01 128 | diff - out/b_q2048.txt && echo 'B q2048: 2 runs identical'
node census_b.js 12 0x1069 64 | tee out/b_q4096.txt
node census_b.js 12 0x1069 64 | diff - out/b_q4096.txt && echo 'B q4096: 2 runs identical'
echo '--- attribution ---'
node closure_attribution.js | tee out/attribution.txt
