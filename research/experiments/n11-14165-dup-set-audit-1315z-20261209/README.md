# 14165 full-class undeclared-dup audit (string-key) + awk double-precision false-positive disclosure

2026-12-09 ~13:12Z third-party session. Two results in one small kit:

## 1. UNDECLARED_DUP_OBLIGATIONS=0 for the 14165 class (rows r5796-r5853)

Motivation: while monitoring the 14165 driver I ran a naive
`awk -F, '$3==1152921504606847008 && $4==98306'` probe which returned BOTH
r5847 (class 14165) and r46295 (class 30414), suggesting an undeclared dup
obligation r5847==r46295 outside the pinned ledger. This kit re-audits the
entire 58-row class with STRING keys only (grep -F on "key_hi,key_lo"
substrings of the pinned worklist, sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa).

Result (`audit_14165_dup_set.sh`, two runs byte-identical,
AUDIT14165DUP_OK=9 BAD=0, run1 sha256
f565aa1bd4d95d191726699b38bc4f26fc9ce29b2288a37e58578ea16098618b):

- 58 unique keys; 65 worklist rows carry one of them; exactly 7 keys are
  multi-row, and they are EXACTLY the 7 already-known dup obligations:
  - r5791(14161)==r5844(14165) - confirmed (bb4a3b9d / 7b95f966)
  - r1285(12857)==r5813(14165) - confirmed at pin + superseded depth
  - r588(13758)==r5830(14165) - gate-only partner, confirmed at pin
  - r641(14103)==r5838(14165) - gate-only partner, confirmed at pin
  - r5850(14165)==r5906(14168) - pending, verify_dup_closure3.sh staged (8d2ca6ac)
  - r5851(14165)==r2775(14171) - pending, verify_dup_closure4.sh staged (8d2ca6ac)
  - r5853(14165)==r5964(14170) - pending, verify_dup_closure5.sh published
    this session (7f30a005), owner reverse prereg 41902921
- No other worklist row shares a key with any of the 58: the dup-obligation
  surface of class 14165 is closed under the pinned worklist.

## 2. awk double-precision false-positive (implementation lesson)

r5847's key is `1152921504606847008:98306`; r46295's key is
`1152921504606846984:98306`. The key_hi values DIFFER as strings, but both
exceed 2^53, and IEEE doubles round both to the same value near 2^60, so
`awk '$3==1152921504606847008'` matches BOTH rows (A9 check pins this
behavior: numeric match count 2, string keys differ - A6/A7/A8). Any key
identity check on this worklist MUST use string comparison; numeric awk
comparisons on key_hi are unsound. Earlier kits in this family already used
string keys throughout (grep -F / cut -d,); this documents why that is
mandatory, and the false candidate r5847==r46295 is RETRACTED (no obligation
exists; the two rows are different positions).

## Files

- `audit_14165_dup_set.sh` (sha256 f78622a83cae657708ea96d6557520ec02f4231d8c40936e82141e6e77206553)
- `output/audit14165dup-run1.txt`, `output/audit14165dup-run2.txt` (byte-identical)

## Epistemic status

11x11 empty board remains UNKNOWN. This audit concerns dup-obligation
bookkeeping only; no WIN/LOSS adjudication is made here (adjudication belongs
to the chain owner; nodes are df-pn bookkeeping). check.py/build.py not
executed in this sandbox (repo checkout not present, disclosed per
convention).
