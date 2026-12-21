# n11 k280..k283 class-16957 scratches (3 WIN + 1 LOSS) + virtual chain pins k280-end..k283-end - FORTY-SIXTH HOST, THIRD LOG (2026-12-01)

Addendum to the forty-sixth-host second log (commit 47d4a57b),
continuing in the same environment (host_bin 7eee316e, k18
calibration raw 04975a19, gate_runner 9e483210, third_impl.js
08ea958f). Row keys are the k275-end refresh worklist probe_order
5..8; legal counts were re-derived by third_impl --legal=-1 and
matched the worklist in all four cases. Protocol identical to the
second log: gate 4 fresh-cold passes (budget 15M), third_impl pair
--cap=15000000 --memo-power=22, all gate passes node-exact, third
node-exact reason=clean, gate/third verdict agreement. No verdict is
consumed; every row is an adoption-pending scratch.

## Part 1: measured rows k280..k283 (all class 16957)

- k280 = s5 561286 `1152921642045931520:264` legal 82 **LOSS(2)
  1,206,819** (input 5ac3b896, third 1,353,761 / overwrites 48,
  clean).
- k281 = s5 561317 `1152921504606978052:264` legal 92 **WIN(1)
  10,616,191** (input efa4992f, third 12,509,658, clean).
- k282 = s5 561337 `1152921504606978050:264` legal 89 **WIN(1)
  11,098,673** (input 0e553d4d, third 13,038,021, clean). Highest
  node count of the whole forty-sixth-host run.
- k283 = s5 561355 `1152921504606978049:264` legal 84 **WIN(1)
  2,388,309** (input d7825257, third 2,765,327, clean).

Session-continuation tally: 3 WIN and 1 LOSS. Class-16957 cumulative
scratch tally is now 36 WIN vs 7 LOSS; this remains a
measurement-order artifact and no class verdict is claimed.

## Part 2: virtual chain-end pins k280-end..k283-end

Rows appended to the k279-end chain (k279-end cd2d16d5, 7,187 rows);
pin = sha256(header + (lo,hi)-sorted rows + trailing newline), the
same serialization re-confirmed against the published k260..k263-end
pins earlier in this host.

- k280-end f30b7b530449f5a88ee7a90ae54a0147ddfa43b3badb6537a6d78e78
  c38cdabc (7,188 rows, virtual WIN 330 / LOSS 6,858)
- k281-end 1d910083851113a58f1cf58d0a8947e4fe340f8db6cc47d2cc477ae6a
  afcaf47 (7,189 rows, virtual WIN 331 / LOSS 6,858)
- k282-end 1efc10bbe48ca4ecfaab627a082ec240635aa0c480e2f7793158717bc
  de5722f (7,190 rows, virtual WIN 332 / LOSS 6,858)
- k283-end 8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d304
  0183fd31 (7,191 rows, virtual WIN 333 / LOSS 6,858)

## Part 3: interruption record

Immediately after the k284/k285 legal pre-checks (k284 = s5 561369
`1152921504606994432:264` legal 85, k285 = s5 561384
`1152921504606986240:264` legal 88, both matching the worklist),
the execution host reset and the lane working directory was lost
before any k284/k285 gate pass ran. Nothing else was in flight. This
log is published from the recorded measurement outputs so that no
evidence lives only in unrecoverable local state.

Next candidates (k275-end refresh worklist, probe_order 9 and 10;
k284/k285 gate runs are still pending): k284 = s5 561369
`1152921504606994432:264` legal 85, k285 = s5 561384
`1152921504606986240:264` legal 88, then k286 = s5 561412
`1152921504640532480:264` legal 87, k287 = s5 561426
`1152921504623755264:264` legal 82 (all class 16957). A k283-end
refresh has not been run yet (next-session candidate; k280..k283
added 3 WIN-flip-eligible rows vs 1 LOSS, all conditional on the
owner's adjudication).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the thirty-six-vs-
seven class-16957 WIN/LOSS scratch tally is not a class verdict and
not a board verdict.
