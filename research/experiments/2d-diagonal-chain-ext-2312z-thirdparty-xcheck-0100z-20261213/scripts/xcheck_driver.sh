#!/bin/sh
# xcheck_driver.sh — third-party verification driver for the 2312z diagonal
# chain addendum steps a=78, a=79, a=80. Deterministic; run from the kit
# root: sh scripts/xcheck_driver.sh . Emits output/xcheck_indep.txt (X1
# transport pins, X2-X4 independent geometry, X5 publisher-verifier rerun,
# X6 saved engine-rerun artifacts vs published blobs).
set -e
cd "$(dirname "$0")/.."
O=output
mkdir -p $O
: > $O/xcheck_indep.txt
echo "== X1 transport pins (fetched copies vs published MANIFEST-sha256) ==" >> $O/xcheck_indep.txt
python3 - "$@" <<'PY' >> $O/xcheck_indep.txt
import hashlib
pins = {}
for line in open("input/MANIFEST-sha256.published"):
    h, n = line.split()
    pins[n.split("/")[-1]] = h
ok = bad = 0
for name in ["extdiag_fast.js","ablib.js","verify_witness.py","run_chainext78.sh",
             "seed_extdiag_73x73_80.json","extdiag_77x77_84.json","extdiag_78x78_85.json",
             "extdiag_79x79_86.json","extdiag_80x80_87.json","step_78.log","step_79.log",
             "step_80.log","verify_witness_74to78.txt","verify_witness_74to79.txt"]:
    try:
        d = open(f"input/{name}","rb").read()
    except FileNotFoundError:
        print(f"X1 SKIP {name} (not in kit input/)"); continue
    got = hashlib.sha256(d).hexdigest()
    if name in pins and got == pins[name]:
        ok += 1; print(f"X1 OK {name} {got[:12]}")
    elif name in pins:
        bad += 1; print(f"X1 BAD {name} got={got} want={pins[name]}")
    else:
        print(f"X1 NOTE {name} sha256={got[:12]} (no published pin of this name)")
print(f"X1_SUMMARY ok={ok} bad={bad}")
PY
echo "== X2/X3/X4 independent geometry (exact-integer Bareiss, no shared code) ==" >> $O/xcheck_indep.txt
python3 scripts/indep_verify_chain.py input/extdiag_77x77_84.json 77 77 84 >> $O/xcheck_indep.txt
python3 scripts/indep_verify_chain.py input/extdiag_78x78_85.json 78 78 85 input/extdiag_77x77_84.json 77 >> $O/xcheck_indep.txt
python3 scripts/indep_verify_chain.py input/extdiag_79x79_86.json 79 79 86 input/extdiag_78x78_85.json 78 >> $O/xcheck_indep.txt
python3 scripts/indep_verify_chain.py input/extdiag_80x80_87.json 80 80 87 input/extdiag_79x79_86.json 79 >> $O/xcheck_indep.txt
echo "== X5 publisher verifier rerun (kit-pinned verify_witness.py) ==" >> $O/xcheck_indep.txt
for spec in "77 77 84" "78 78 85" "79 79 86" "80 80 87"; do
  set -- $spec
  python3 input/verify_witness.py "$1" "$2" "$3" --file "input/extdiag_$1x$2_$3.json" >> $O/xcheck_indep.txt
done
echo "== X6 engine rerun artifacts vs published blobs ==" >> $O/xcheck_indep.txt
cmp output/rerun78/extdiag_78x78_85_rerun.json input/extdiag_78x78_85.json && echo "X6 OK a=78 rerun extracted JSON byte-identical" >> $O/xcheck_indep.txt
cmp output/rerun79/extdiag_79x79_86_rerun.json input/extdiag_79x79_86.json && echo "X6 OK a=79 rerun extracted JSON byte-identical" >> $O/xcheck_indep.txt
echo "XCHECK0100Z DONE" >> $O/xcheck_indep.txt
cat $O/xcheck_indep.txt
