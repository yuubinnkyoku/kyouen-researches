#!/bin/bash
cd /home/user/kyouen_longterm/xcheck-row4
set -x
node scripts/row4_spectrum.js 3 3 6  rr_sp_3x3_at6
node scripts/row4_spectrum.js 3 4 7  rr_sp_3x4_at7
node scripts/row4_spectrum.js 3 5 8  rr_sp_3x5_at8
node scripts/row4_spectrum.js 3 6 9  rr_sp_3x6_at9
node scripts/row4_spectrum.js 4 3 7  rr_sp_4x3_at7
node scripts/row4_spectrum.js 4 4 8  rr_sp_4x4_at8
node scripts/row4_spectrum.js 4 5 10 rr_sp_4x5_at10
node scripts/row4_spectrum.js 5 5 10 rr_sp_5x5_at10
node scripts/row4_spectrum.js 4 6 10 rr_sp_4x6_at10
node scripts/row4_spectrum.js 5 6 11 rr_sp_5x6_at11
node scripts/row4_spectrum.js 4 7 11 rr_sp_4x7_at11
node scripts/row4_spectrum.js 4 8 12 rr_sp_4x8_at12
node scripts/row4_witness.js 4 4 7  rr_w_4x4_at7
node scripts/row4_witness.js 4 5 9  rr_w_4x5_at9
node scripts/row4_witness.js 4 6 9  rr_w_4x6_at9
node scripts/row4_witness.js 4 7 10 rr_w_4x7_at10
node scripts/row4_witness.js 4 8 11 rr_w_4x8_at11
echo ALL_DONE
