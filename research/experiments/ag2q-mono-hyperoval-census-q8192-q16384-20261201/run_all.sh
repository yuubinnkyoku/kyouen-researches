#!/bin/sh
# K1491 reproduction. Requires node.
set -e
mkdir -p out
echo '--- canaries (regression vs K1481/K1482/K1483/K1484/K1488 published tables) ---'
node census_a.js 5 0x25 32    | tee out/canary_q32.txt
node census_a.js 8 0x11d 32   | tee out/canary_q256.txt
node census_a.js 10 0x409 32  | tee out/canary_q1024.txt
node census_a.js 11 0x805 32  | tee out/canary_q2048.txt
node census_a.js 12 0x1053 64 | tee out/canary_q4096.txt
node census_b.js 12 0x1069 64 | tee out/canary_q4096_b.txt
echo '--- main censuses (each run twice, outputs must be byte-identical) ---'
node census_a.js 13 0x201b 128 | tee out/a_q8192.txt
node census_a.js 13 0x201b 128 | diff - out/a_q8192.txt && echo 'A q8192: 2 runs identical'
node census_b.js 13 0x20af 128 | tee out/b_q8192.txt
node census_b.js 13 0x20af 128 | diff - out/b_q8192.txt && echo 'B q8192: 2 runs identical'
node census_a.js 14 0x402b 128 | tee out/a_q16384.txt
node census_a.js 14 0x402b 128 | diff - out/a_q16384.txt && echo 'A q16384: 2 runs identical'
node census_b.js 14 0x40af 128 | tee out/b_q16384.txt
node census_b.js 14 0x40af 128 | diff - out/b_q16384.txt && echo 'B q16384: 2 runs identical'
echo '--- attribution (pure number theory mod q-1) ---'
node attribution_h13.js | tee out/attribution_h13.txt
node attribution_h14.js | tee out/attribution_h14.txt
