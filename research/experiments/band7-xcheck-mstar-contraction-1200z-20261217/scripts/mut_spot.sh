#!/bin/bash
# 1200z mutation battery: single-line diffs on scan_even7.py copies, range [1,4e6]
# baseline (main run): 46->772850, 21->929305, 25->1623449, 41->3788705
set -e
run_mut () {
  name=$1; sedexpr=$2
  cp scan_even7.py mut_$name.py
  sed -i "$sedexpr" mut_$name.py
  python3 mut_$name.py --from 1 --to 4000000 --state out-mut-$name.json > /dev/null 2>&1
  python3 - <<PY
import json
st = json.load(open('out-mut-$name.json'))
fa = st['firstAdmissible']
nc = {q: st['targets'][q].get('ncut5min') for q in ['46','21','25','41'] if q in st['targets'] and st['targets'][q].get('firstAdmissible')}
print('$name', dict(fa), nc)
PY
  rm -f mut_$name.py
}
echo "== MUT-A primitivity removal =="
run_mut A "s/if len(rl) >= 5 and gcd(gcd(rho\[0\], rho\[1\]), q0) == 1:/if len(rl) >= 5 and True:/"
echo "== MUT-B size threshold 5->4 =="
run_mut B "s/if len(rl) >= 5 and gcd(gcd(rho\[0\], rho\[1\]), q0) == 1:/if len(rl) >= 4 and gcd(gcd(rho\[0\], rho\[1\]), q0) == 1:/"
echo "== MUT-C rep swap removal =="
run_mut C "s/                out.add((y, x))/                pass/"
echo "== MUT-D ncut5 span off-by-one (+1 -> +2) =="
run_mut D "s/n = None if s is None else s + 1/n = None if s is None else s + 2/"
