#!/bin/sh
# K1497 kit: cross-family merge classification (universal theorem K1497).
# Two independent implementations, two runs each, byte-identical outputs expected.
set -e
mkdir -p out
node verify_a.js > out/verify_a_run1.txt
node verify_a.js > out/verify_a_run2.txt
node verify_b.js > out/verify_b_run1.txt
node verify_b.js > out/verify_b_run2.txt
diff out/verify_a_run1.txt out/verify_a_run2.txt
diff out/verify_b_run1.txt out/verify_b_run2.txt
grep -v "^#" out/verify_a_run1.txt | grep -v "^meta" > /tmp/va7.txt
grep -v "^#" out/verify_b_run1.txt | grep -v "^meta" > /tmp/vb7.txt
diff /tmp/va7.txt /tmp/vb7.txt
grep -q 'RESULT ALL_OK' out/verify_a_run1.txt
grep -q 'RESULT ALL_OK' out/verify_b_run1.txt
echo KIT_OK
