#!/usr/bin/env bash
# K1433 fresh run: regenerate every output from published bytes only. Deterministic; byte-reproducible.
set -euo pipefail
cd "$(dirname "$0")"
ZIG=zig-linux-x86_64-0.13.0/zig
if [ ! -x "$ZIG" ]; then
  curl -sL -o zig.tar.xz https://ziglang.org/download/0.13.0/zig-linux-x86_64-0.13.0.tar.xz
  echo "d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea  zig.tar.xz" | sha256sum -c -
  tar xf zig.tar.xz
fi
$ZIG c++ -O2 -std=c++20 -o bin_census src/census.cpp
$ZIG c++ -O2 -std=c++20 -o bin_classify src/classify.cpp
mkdir -p out
./bin_census out/hyperovals.bin > out/census_raw.txt
grep -v '^wall_s' out/census_raw.txt > out/census_counts.txt
./bin_classify out/hyperovals.bin > out/classify_raw.txt
grep -v '_wall_s' out/classify_raw.txt > out/classify_summary.txt
[ "$(grep -c 'PASS' out/classify_summary.txt)" -ge 6 ] || { echo "classify PASS count low"; exit 1; }
rm -f out/chunk_*.json out/res_*.json
for lo in 0 8 16 24 32 40 48 56; do
  hi=$((lo+8))
  python3 src/verify_indep.py out/hyperovals.bin "$lo" "$hi" "out/chunk_${lo}.json" "out/res_${lo}.json" > /dev/null
done
python3 src/merge_chunks.py 'out/chunk_*.json' out/ag6_chunks_merged.json
python3 - <<'PY'
import json, glob
res = None
for fn in sorted(glob.glob('out/res_*.json')):
    d = json.load(open(fn)); d.pop('v4_ag6_census', None)
    if res is None: res = d
    else: assert res == d, fn
res['v4_ag6_census'] = json.load(open('out/ag6_chunks_merged.json'))
res['v4_ag6_census']['mode'] = '8 chunks merged; per-chunk files in out/chunk_*.json'
json.dump(res, open('out/verify_indep.json', 'w'), indent=1, sort_keys=True)
print('RES-CONSOLIDATED', len(res), 'keys')
PY
python3 - <<'PY'
data = open('out/hyperovals.bin','rb').read()
assert len(data) % 10 == 0 and len(data)//10 == 32704
lines = [' '.join(str(v) for v in data[10*i:10*i+10]) for i in range(len(data)//10)]
open('out/hyperovals.txt','w').write('\n'.join(lines)+'\n')
print('hyperovals.txt written', len(lines))
PY
python3 src/claims.py out/nc6hyp_closed_form.json
python3 src/q4_contrast.py out/q4_contrast.json > out/q4_contrast_stdout.txt
echo "FRESH-RUN OK (incl. L1 q16 addendum)"
sha256sum out/hyperovals.bin out/census_counts.txt out/classify_summary.txt \
  out/verify_indep.json out/ag6_chunks_merged.json out/nc6hyp_closed_form.json out/q4_contrast.json
$ZIG c++ -O2 -std=c++20 -o bin_l1q16 src/l1_q16.cpp
./bin_l1q16 > out/l1_q16.txt
grep -q 'L1-Q16 ALL=PASS' out/l1_q16.txt || { echo "l1_q16 failed"; exit 1; }
