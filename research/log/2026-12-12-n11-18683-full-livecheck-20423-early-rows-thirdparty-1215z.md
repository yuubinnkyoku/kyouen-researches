# 2026-12-12 n11 18683 lane full livecheck + 20423 early rows third-party 1215z

Session: independent 1210z/1215z long-lane session (scheduled task;
user's computer not reachable), continuing after the 1210z xcheck kit
(eecb6bf6 log). Knowledge mount still the ~10:50Z snapshot: 18683
complete through r6723 (58 rows, owner verify-report census win=2
loss=55 indef=1), 20423 through r6921 (mid-escalation), 20417 through
r6890 (third marker in flight).

## Kit: n11-18683-full-livecheck-20423-early-rows-thirdparty-1215z-20261212

New third-party coverage (no earlier publication verifies these):

1. **18683 lane full third-party livecheck (first)**: all 58 rows
   r6666-r6723, **GENLIVECHECK_OK=181 BAD=0**, census rows=58 win=2
   loss=55 indef=1 identical to the owner verify-report. The earlier
   18683 kits (0530z 8cab704b + 0640z OB3 addendum) covered only the
   obligation rows r6675/r6677/r6706; the 1155z noderatio extension
   (a2994df4) screened ratios only. Notable verified rows: r6677
   WIN@15M `1 5041501`/third `1 5829819`; r6687 INDET@30M runlimit
   form with 15M pre-escalation battery 4/4; r6689 WIN@30M
   `1 18065772`/third `1 21034306` + 15M battery; r6702 third-side
   escalation (see below).
2. **20423 early rows r6898-r6909 (first livecheck of 10 of 12 rows;
   r6907/r6909 re-verified against the owner's published obligation
   pins, exact match)**: GENLIVECHECK_OK=40 BAD=0, census rows=12
   loss=12.
3. **Third-side escalation pattern verified for the first time**
   (r6702, r6900): gate resolves at 15M while the third implementation
   escalates to 30M. The published result=2-only livecheck.py reads
   third records only at the gate cap and cannot express this form;
   the new script reads the third cap from `.third.done` and requires
   the third's pre-escalation runlimit record at the gate cap.
4. **20417 r6840-r6890 cross-check** with the new script:
   GENLIVECHECK_OK=154 BAD=0 (50 decided + r6890 PENDING marker),
   cross-implementation confirmation of every row already verified by
   the published livecheck.py.

## New script

`scripts/livecheck_gen.py` (sha256
26647fb3f78bc7e6e6e6a504f5feb14ee35f4f2c269ef1366f66840dceb725cd):
result-generalized livecheck (result=0/1/2), written before reading
any 1155z addendum content. Checks per row: .done form, gate 4/4
node-exact, key echo identity, third pair-identity (decided) or
runlimit:cap single third (INDET), 15M pre-escalation battery for 30M
rows, third pre-escalation runlimit record for third-side
escalations, node-ratio screening. Ready for the 20423 r6921
completion (expected first WIN-form row of the 20417/20423 pair).

Node-ratio note: the 1155z all-lanes census (b287816e) supersedes the
1115z band [1.10,1.21] with [1.09,1.25] + near-cap exclusion; the
script screens against the 1115z band, and every row passing here
passes the superseding band as well.

## Verification discipline

- All runs twice, run1 == run2 byte-identical (6 transcript pairs).
- Mount mode == self-contained mode byte-identical per lane.
- Kit transport: 18 commits, 1001 files, **fetch-back 1001/1001 git
  blob SHA byte-exact** (directory listings vs locally computed
  blob SHAs), 0 mismatch/missing/extra.
- Pre-push latest-main re-fetch at 12:24Z: no parallel publication of
  this scope (latest 768561da is a K-number renumbering commit).

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** No verdicts consumed;
WIN/LOSS adjudication is the chain owner's exclusive privilege. All
node counts are df-pn ledger counts from the raw files; no re-search.
r6687's 60M WIN resolution and r6921's 30M WIN-form in-flight state
are adoption-pending owner-side facts; this kit verifies only the
on-disk states. Separately, the 1240z session (96065009) reproduced
the 1210z xcheck kit on a third host, closing that mutual loop.
