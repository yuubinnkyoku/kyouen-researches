#!/bin/sh
# e41fortyfirst kit (2110z) cross-host xcheck reproduction script (0050z).
#
# Reproduces the two xcheck layers of this kit (see README.md):
#   X0: the e41 kit's own MANIFEST-sha256 pin audit (21 pins, byte-exact)
#   X1: fresh-cold rerun of all 5 kit scripts (2 runs each), byte-exact
#       against this kit's bundled outputs/run-*.txt (which are byte-identical
#       to the e41 kit's published outputs/, same sha256).
#
# Usage (from this directory):
#   sh verify_e41_xcheck.sh /path/to/e41fortyfirst-2110z-20261222
# The kit dir defaults to the sibling ../e41fortyfirst-2110z-20261222.

set -e
KIT="${1:-../e41fortyfirst-2110z-20261222}"
here=$(pwd)
tmp1="$here/tmp-xcheck-r1.txt"
tmp2="$here/tmp-xcheck-r2.txt"
trap 'rm -f "$tmp1" "$tmp2"' EXIT

echo "== X0: e41 kit MANIFEST-sha256 pin audit (21 pins) =="
(cd "$KIT" && grep '^[0-9a-f]\{64\}  ' MANIFEST-sha256.txt | sha256sum -c -)
echo "  X0: all pins byte-exact [OK]"

echo "== X1: fresh-cold rerun of the 5 kit scripts (2 runs each) =="
for s in e41fortyfirst dbg_a41 gen_prec130_e41 gen_lambdas41 dbg_col2714; do
  case "$s" in
    e41fortyfirst)    out=run-e41 ;;
    dbg_a41)          out=run-dbg_a41 ;;
    gen_prec130_e41)  out=run-gen_prec130_e41 ;;
    gen_lambdas41)    out=run-gen_lambdas41 ;;
    dbg_col2714)      out=run-dbg_col2714 ;;
  esac
  (cd "$KIT" && python3 "$s.py") > "$tmp1" 2>&1
  cmp -s "$tmp1" "$here/outputs/$out-r1.txt" || { echo "  $s run1 MISMATCH"; exit 1; }
  (cd "$KIT" && python3 "$s.py") > "$tmp2" 2>&1
  cmp -s "$tmp2" "$here/outputs/$out-r2.txt" || { echo "  $s run2 MISMATCH"; exit 1; }
  echo "  $s: run1 == run2 == published output [OK]"
done

echo "XCHECK-E41-KIT: ALL PASS"
