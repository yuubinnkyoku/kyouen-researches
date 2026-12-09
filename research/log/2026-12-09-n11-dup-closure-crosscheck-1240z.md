# 2026-12-09 n11 long-lane session (~12:18-12:40Z): r5844==r5791 and r5967==r5910 dup closures cross-checked by a second independent implementation (VERIFY_OK=50/BAD=0 x2 byte-identical)

## Session context

Resumed from the 12:2xZ session state (r5965/r5840 re-parses published,
census 1130Z complete: measured keys 2635 / row-secured 48 / closed
dup groups 43). Latest main at session start: 3f425a11 (12:12:46Z).
Both lane drivers alive on the mount (14165 finishing r5844 third pair
at 12:15Z, 14170 finishing r5967 third B at 12:17-12:19Z); this session
is read-only with respect to the lanes (no ownership, no writes to lane
dirs, no env upgrade performed to avoid killing the live drivers; the
sandbox has no python3/node, so the verifier is bash/awk/sha256sum).

## What happened

1. Read the r5844/r5967 primary raws as they completed, plus the
   partner raws (r5791 on 14161, r5910 on 14168), the pinned
   prediction files/kits, and the worklist pin.
2. Built an independent verifier (verify_dup_closure.sh, F1-F13):
   **VERIFY_DUPCLOSURE_OK=50 / BAD=0, two runs byte-identical
   (exit 0 both)**. WIN/LOSS conflicts 0, node-exact violations 0.
3. While preparing the push, the parallel session published BOTH
   closures first (bb4a3b9d 12:19:02Z CHECK_R5844_OK=16/BAD=0;
   224c4d05 12:21:18Z CHECK_R5967_OK=24/BAD=0 + r5966 two-impl-open
   observation). Per the no-force rule, this session's kit is therefore
   published as an INDEPENDENT SECOND-IMPLEMENTATION CROSS-CHECK with
   explicit references, not a competing first publication. Conclusions
   agree on every point (dual verification, 8583-closeout precedent).

## Machine facts (both sessions agree)

- **r5844 (14165) == r5791 (14161)**, FULL two-impl closure: gate 4/4
  node-exact WIN(1) @14,107,041 @15M (12:10:04Z) + third A/B
  node-identical WIN(1) @16,848,100 @30M pair-identical clean
  (12:15:20Z). The pinned prediction (08:52:00Z, the most important
  pending dup obligation, the only WIN(1) reproduction duty) matched
  byte-exact. Cross-lane: input CSV sha c8b0008a..., third raw identity
  (second 8,598,880 / tt 12,653,796), escalation identity (runlimit
  @15,000,001, second 7,688,456).
- **r5967 (14170) == r5910 (14168)**, FULL two-impl closure: gate 4/4
  node-exact LOSS(2) @14,766,033 @15M (12:13:55Z) + third A/B
  node-identical LOSS(2) @17,614,366 @30M pair-identical clean
  (12:19:09Z). Pinned prediction (09:04Z owner predictions / 09:36Z
  prereg kit) matched byte-exact. Input CSV sha 9d39bc8f..., third raw
  identity (second 8,886,423 / tt 13,420,062), escalation identity
  (second 7,525,598).
- **r5966 (14170) is a new two-impl-open row** (also recorded by
  224c4d05): gate 4/4 node-exact LOSS(2) @27,783,895 @30M (12:04:41Z)
  but third runlimit:cap @30M (`0 30000001 30000000 indef`, second
  15,147,662). Owner-side third-60M battery with prereg is the
  escalation path. Key ...:68753031170 legal 97, worklist-unique.
- Worklist pin 202992f5...fdb0aa re-verified; s5_index shared within
  each pair (483900 / 483959); third_impl pin 08ea958f... identical on
  all four lanes; host_bin inherited pin 36542394eb3f7ab0 (this
  sandbox cannot open the 14.5MB binary; disclosed).

## Census effect

Closed dup groups 43 -> 45 expected at the next coverage census.
Remaining open dup obligations: 14165 r5850==r5906, r5851==r2775
(driver approaching), r5853==r5964 reverse (check-r5853-dup.py
f181dcc5), 14170 r5969==r2779 (driver approaching; partner r2779 on
14171 measured: gate "2 7147849 15000000", third "2 8417208 15000000
pair-identical").

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes remain UNKNOWN at
all times; no verdicts consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn
bookkeeping, not game outcomes or distances; check.py / build.py not
run (no repo checkout, customary disclosure); computer unreachable
(scheduled-task run).
