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
echo '--- h=15 (q=32768) added same day ---'
node census_a.js 15 0x8003 128 | tee out/a_q32768.txt
node census_a.js 15 0x8003 128 | diff - out/a_q32768.txt && echo 'A q32768: 2 runs identical'
node census_b.js 15 0x8017 128 | tee out/b_q32768.txt
node census_b.js 15 0x8017 128 | diff - out/b_q32768.txt && echo 'B q32768: 2 runs identical'
node attribution_h15.js | tee out/attribution_h15.txt
echo '--- h=16 (q=65536) chunked: 8 range chunks x 2 impls (each chunk also rerun for byte-identity, see log) ---'
node census_a_r.js 16 0x1002d 128 1 8192      | tee out/a_q65536_c1.txt
node census_a_r.js 16 0x1002d 128 8193 16384  | tee out/a_q65536_c2.txt
node census_a_r.js 16 0x1002d 128 16385 24576 | tee out/a_q65536_c3.txt
node census_a_r.js 16 0x1002d 128 24577 32768 | tee out/a_q65536_c4.txt
node census_a_r.js 16 0x1002d 128 32769 40960 | tee out/a_q65536_c5.txt
node census_a_r.js 16 0x1002d 128 40961 49152 | tee out/a_q65536_c6.txt
node census_a_r.js 16 0x1002d 128 49153 57344 | tee out/a_q65536_c7.txt
node census_a_r.js 16 0x1002d 128 57345 65535 | tee out/a_q65536_c8.txt
node census_b_r.js 16 0x100bd 128 1 8192      | tee out/b_q65536_c1.txt
node census_b_r.js 16 0x100bd 128 8193 16384  | tee out/b_q65536_c2.txt
node census_b_r.js 16 0x100bd 128 16385 24576 | tee out/b_q65536_c3.txt
node census_b_r.js 16 0x100bd 128 24577 32768 | tee out/b_q65536_c4.txt
node census_b_r.js 16 0x100bd 128 32769 40960 | tee out/b_q65536_c5.txt
node census_b_r.js 16 0x100bd 128 40961 49152 | tee out/b_q65536_c6.txt
node census_b_r.js 16 0x100bd 128 49153 57344 | tee out/b_q65536_c7.txt
node census_b_r.js 16 0x100bd 128 57345 65535 | tee out/b_q65536_c8.txt
node merge_q65536.js | tee out/q65536_summary.txt
node attribution_h16.js | tee out/attribution_h16.txt
