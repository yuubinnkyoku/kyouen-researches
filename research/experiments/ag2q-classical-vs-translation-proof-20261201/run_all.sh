#!/bin/sh
# K1496 kit: classical-family vs translation universal proof.
# Two independent implementations, two runs each, byte-identical outputs expected.
set -e
mkdir -p out
node verify_a.js > out/verify_a_run1.txt
node verify_a.js > out/verify_a_run2.txt
node verify_b.js > out/verify_b_run1.txt
node verify_b.js > out/verify_b_run2.txt
diff out/verify_a_run1.txt out/verify_a_run2.txt
diff out/verify_b_run1.txt out/verify_b_run2.txt
grep -v "^meta" out/verify_a_run1.txt > /tmp/va.txt; grep -v "^meta" out/verify_b_run1.txt > /tmp/vb.txt; diff /tmp/va.txt /tmp/vb.txt
grep -q 'RESULT ALL_OK' out/verify_a_run1.txt
grep -q 'RESULT ALL_OK' out/verify_b_run1.txt
echo KIT_OK
