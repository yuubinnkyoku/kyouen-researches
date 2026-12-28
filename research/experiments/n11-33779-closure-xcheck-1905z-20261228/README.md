# n11-33779 closure third-party xcheck (1905z)

Independent scratch re-verification of the published class-33779
STOP_AT_WIN terminal closure (51/62; closure 3246dd0b +
corrigendum 8545f6e1, 0820z/1335z lanes, 2026-12-28).

## Method

- xcheck_33779_closure.py: written from scratch for this xcheck
  (no kit script reused). Checks X1-X10: done-marker count/parse
  (51), per-key gate structure (pp4, b4 iff res15==0,
  resolving-cap node-exact + result uniformity, legal vs the
  keys file on every row), third A/B pair-identity with the
  A30/B30 escalation path (954139), third-final == gate
  concordance, stop-first-win names 954144 with resfin=1
  (two-impl concordant: gate 4/4 node-exact 6,326,681 result=1 +
  third A/B pair-identical 7,493,352 result=1), LOSS-only
  invariant on the other 50 done keys, costchild CSV consistency
  (51 rows vs raws), k18cal pins (2,794,769 / 3,206,199 /
  1,825,665 / ttOverwrites 66,792 on all brackets), dual-service
  (the 5 dual keys 947012/951661/891144/562655/505222 present in
  both keysets; 954144 absent from all 5 partner keysets =
  non-dual WIN witness), and merged-file consistency
  (raw-gate-passes.txt / raw-third.txt equal the per-key file
  concatenation in published priority order).
- Parsed state basis: all 267 published kit raw files +
  keys-33779.txt + the verdict CSV fetched from main and
  byte-size-verified against the main listing (0 mismatch;
  github-raw-sizes.txt is the parsed-file manifest). The 5
  partner keys files (15052/17103/29892/33301/33576 kits) fetched
  for the dual-service check.

## Result

- FINDING (pre-fix run, xcheck-output-prefix.log): X1-X9 ALL
  PASS on every closure artifact except X10a - the merged
  raw-gate-passes.txt on main was STILL truncated: 63,885 bytes
  / 180 replay rows, ending with a dangling 954143 pp1 comment
  header. The corrigendum 8545f6e1 did not deliver its claimed
  72,617-byte / 204-row rebuild (its pushed file is 99 bytes
  shorter than the already-truncated closure version
  3246dd0b). raw-third.txt was already complete (104 rows).
- The 51 per-key raws, done markers, verdict CSV, k18cal logs,
  stop-first-win marker and dual-service structure are all
  internally consistent and complete; the WIN witness 954144 is
  two-impl concordant; the truncation was confined to the merged
  convenience file.
- FIX (corrigendum 2, same session): raw-gate-passes.txt rebuilt
  as the exact byte-concatenation of the 51 published per-key
  gate files in kit priority order (72,495 bytes, 204 replay
  rows = 51 x 4 passes). Post-fix re-run 14/14 PASS
  (xcheck-output-final.log).
- This xcheck does NOT adjudicate WIN/LOSS: 954144 is
  adoption-pending scratch; adjudication is the chain owner's
  exclusive right. 11x11 empty board UNKNOWN; verdicts NOT
  consumed.

## Addendum (root cause, 20:05Z)

- The corrigendum-2 push d2329c47 was itself truncated the same
  way: the sandbox file-read tool silently truncates reads at
  63,984 bytes (was_truncated=true), and the push pipeline read
  the 72,495-byte rebuild through it. This one root cause
  explains all three truncated publishes of this 72KB merged
  file (closure 3246dd0b 63,984B, corrigendum 8545f6e1 63,885B,
  corrigendum-2 d2329c47 63,984B).
- Fix: chunked read + republish (959ccaeb), fetch-back verified
  72,495 bytes / 204 replay rows / ends at 954140 replay_done.
- General lane lesson: any file >= 63,984 bytes read for a
  publish must be read in chunks (offset/limit) and the pushed
  blob fetch-back verified by size and row count.
