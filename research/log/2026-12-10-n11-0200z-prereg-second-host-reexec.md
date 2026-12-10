# 2026-12-10 n11: 0200z prereg checker second-host re-execution (0305z)

Long-lane repo-side session, continuation of the 0255z addendum segment
(same session window). The most recent full n11 prereg kit
(n11-11426-closeout-crossread-prereg-0200z-20261210, commit 498c0513)
received its standing-convention independent-host re-execution: the
pinned checker crossread_prereg_11426.py (8ce86831...) was run twice on
this host in a sibling kit layout, all four staged inputs sha256-gated
against the 0200z MANIFEST (freeze-manifest ca0ee60a..., predictions
49ea3c1f..., results-gate-9001.csv 4fc97acb... and raw-done-9001.txt
021edbeb..., the latter two re-fetched zero-transcription from the
published kit with pad-forced tool-result save and byte-exact jq
extraction).

Result: run1 == run2 == the published 0200z run1/run2 pin,
BYTE-IDENTICAL (9837876d...), CROSSREAD_PREREG11426_OK=35 BAD=0,
exit 0, stderr empty. Published as
`research/experiments/n11-0200z-prereg-second-host-reexec-0305z-20261210/`.

Two independent facts from one run:

- Instrument reproducibility: the 0200z cross-read criteria are now
  verified host-independent (second host, first cross-host
  byte-identical reproduction of the checker output).
- Sixth stall observation, machine-verified: the checker output embeds
  the lane-state observation (S1-S5: 311/311 frozen re-hash,
  frozenrows 4648 B / 5a4f6365..., stall markers, obligation spot
  checks), so byte-identical output at 0305z proves the synced-root
  lane state unchanged since the 0200z observation. Mount driver
  >= 5h30m unresumed (stall began 21:31:10Z). No lane interaction
  (double-start prohibition; the b735ab3f reclaim session owns the
  lane, completion kit expected ~04:10-04:30Z, not yet on main at
  03:05Z).

Bring-up note: the first trial run in the sibling layout gave OK=34
BAD=1 with a single FAIL (S0.pin.verify_closeout_ranks35.sh :: verifier
script absent) -- a staging omission (the verifier script had not been
copied into scripts/), fixed by adding the byte-exact c083eeb6... copy.
No data check ever failed; the checker was never modified.

The kit also re-publishes this host's verifier-midlane baseline
reproduction (8ac79588..., fourth host, from the 0255z segment) so the
re-exec kit is self-contained.

Epistemic status: 11x11 empty board UNKNOWN. Verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not run
(no repo checkout; convention disclosure). Mount unreachable (scheduled
task).
