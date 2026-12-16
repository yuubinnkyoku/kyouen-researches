#!/bin/bash
# X0 re-runner for the 1250z gateesc kit stage (1305z xcheck).
# usage: stage_verify_1305z.sh <path-to-staged-gateesc-kit>
# re-hashes every staged file against the kit's published MANIFEST-sha256.
set -u
KIT="${1:?usage: stage_verify_1305z.sh <staged-kit-dir>}"
cd "$KIT" || exit 2
ok=0; bad=0; miss=0
while read -r h p; do
  if [ ! -f "$p" ]; then echo "MISSING $p"; miss=$((miss+1)); continue; fi
  a=$(sha256sum "$p" | cut -d' ' -f1)
  if [ "$a" = "$h" ]; then ok=$((ok+1)); else echo "MISMATCH $p"; bad=$((bad+1)); fi
done < MANIFEST-sha256
echo "STAGE_VERIFY ok=$ok bad=$bad missing=$miss"
[ "$bad" -eq 0 ] && [ "$miss" -eq 0 ]
