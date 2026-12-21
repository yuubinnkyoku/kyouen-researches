# n11 18683 lane full livecheck + 20423 early rows (1215z, 2026-12-12) — first third-party full livecheck of the 18683 lane, first livecheck of 20423 r6898-r6909, and first verification of the third-side escalation pattern

## What this is

Third-party (independent 1210z/1215z session) livecheck, with a newly
written result-generalized script, of the lane rows that no earlier
publication has verified:

1. **18683 lane (`_n11-180th-class18683-lane`) rows r6666-r6723 — full
   third-party livecheck, the first for this lane.** The 1105z kit
   closed the analogous gap for the 19299 lane with a result=2-only
   verifier; the 18683 lane contains WIN rows (r6677, r6689) and an
   INDET row (r6687) that that verifier form cannot check. The
   earlier 18683 kits (0530z laneside xcheck 8cab704b + 0640z OB3
   addendum) verified only the three backward-obligation rows
   r6675/r6677/r6706; the 1155z noderatio extension (a2994df4)
   screened the lane's node ratios without battery-level checks.
   This kit livechecks all 58 rows present in the mount snapshot:
   57 decided rows (win=2, loss=55) and 1 INDET row.
2. **20423 lane (`_n11-183rd-class20423-lane`) rows r6898-r6909 — the
   12 early rows of the lane, not covered by the 1050z kit
   (r6913-r6920) or the 1155z addendum (r6921 in-flight form).**
   r6907/r6909 were obligation-verified by the owner at publication
   time; this kit re-verifies them independently and livechecks the
   remaining 10 rows for the first time. All 12 rows are decided
   (loss=12).
3. **20417 lane (`_n11-182nd-class20417-lane`) rows r6840-r6890 —
   cross-check of the entire landed set with the new script.** These
   rows were already livechecked by the published byte-identical
   livecheck.py (1015z Kit B / 1050z / 1155z coverage); re-running them
   with an independently written script is a cross-implementation
   confirmation, not new coverage. 50 decided rows + r6890 (gate and
   third pair complete, `.third.done` marker still in flight at the
   ~10:50Z snapshot, reported PENDING).

## Headline: the third-side escalation pattern is verified for the first time

r6702 (18683) and r6900 (20423) exhibit a form the published
result=2-only livecheck.py cannot express: **the gate battery resolves
at 15M while the third implementation escalates to 30M.** The
published script reads third records only at the gate cap, so for
these rows it would find no third.A/third.B at 15M and fail. The new
script reads the third cap from `.third.done` and additionally requires
the third's pre-escalation runlimit record (`third.A.<gatecap>`,
result=0, nodes=gatecap+1) when thirdcap != gatecap:

- r6702: gate `2 13583733 15000000` (4/4 node-exact, key echo
  `1152930850455687168/32`), third A/B pair-identical
  `2 15971404` @30M, pre-escalation third runlimit record @15M —
  all verified.
- r6900: gate `2 13266019 15000000` (4/4 node-exact, key echo
  `1155736254390730752/131072`), third A/B pair-identical
  `2 15520747` @30M, pre-escalation third runlimit record @15M —
  all verified.

## Checks (all exit 0, mount mode == self-contained mode byte-identical, each run twice)

Script: `scripts/livecheck_gen.py`
(sha256 `26647fb3f78bc7e6e6e6a504f5feb14ee35f4f2c269ef1366f66840dceb725cd`),
result-generalized third-party livecheck written by this session
before reading any 1155z addendum content. Per row it checks: `.done`
record form, gate battery 4/4 node-exact at the resolving cap, gate
key echo identity, third record form (pair-identical A/B for decided
rows, single runlimit:cap third.A for INDET rows), 15M
pre-escalation battery for 30M-resolved rows, third pre-escalation
runlimit record for third-side escalations, and node-ratio screening
against the 1115z band [1.10, 1.21].

Node-ratio note: the 1155z all-lanes census (b287816e, published
while this kit was being assembled) supersedes the 1115z band with a
refined pooled band [1.09, 1.25] plus a near-cap exclusion family.
The script screens against the 1115z band as written; since
[1.10, 1.21] is contained in [1.09, 1.25], every row passing here
passes the superseding band as well, and no checked row needed the
near-cap exclusion (the only at-cap row, r6687, is INDET and excluded
from screening under both laws).

- **18683 r6666-r6723** (`output/genlivecheck-lane18683-{mount,sc}-run{1,2}.txt`):
  **`GENLIVECHECK_OK=181 BAD=0`**, census `rows=58 win=2 loss=55
  indef=1` — identical to the owner's verify-report census for the
  lane. Node-ratio pooled n=57 decided rows, 0 outside band.
  Notable rows, all verified:
  - r6677 **WIN** @15M: gate 4/4 node-exact `1 5041501 15000000`,
    third pair-identical `1 5829819`.
  - r6687 **INDET** @30M: gate 4/4 node-exact `0 30000000 30000000
    indef` (runlimit:cap form), single third.A runlimit
    `0 30000001`, plus the complete 15M pre-escalation battery 4/4
    node-exact in the INDET form. (The owner has since run a 60M
    battery resolving this row to WIN in both implementations —
    adoption-pending, not consumed here; this kit verifies the 30M
    INDET state on disk.)
  - r6689 **WIN** @30M: gate 4/4 node-exact `1 18065772 30000000`,
    third pair-identical `1 21034306` @30M, plus the complete 15M
    pre-escalation battery in the INDET form.
  - r6702 **third-side escalation** (see above).
- **20423 r6898-r6909**
  (`output/genlivecheck-lane20423-{mount,sc}-run{1,2}.txt`):
  **`GENLIVECHECK_OK=40 BAD=0`**, census `rows=12 win=0 loss=12
  indef=0`, node-ratio n=12, 0 outside band. r6907
  (`2 5755092` gate / `2 6623275` third) and r6909 (`2 5181462` /
  `2 5984537`) match the owner's published obligation pins exactly.
  r6900 third-side escalation verified (see above).
- **20417 r6840-r6890**
  (`output/genlivecheck-lane20417-{mount,sc}-run{1,2}.txt`):
  **`GENLIVECHECK_OK=154 BAD=0`**, census `rows=51 win=0 loss=51
  indef=0` (r6890 counted by its gate `.done`; its `.third.done` had
  not landed at snapshot and is reported PENDING), node-ratio n=50,
  0 outside band. Cross-implementation confirmation of every row
  previously verified by the published livecheck.py.
- **Determinism**: every run above was executed twice; run1 == run2
  byte-identical in all six transcript pairs. Mount-mode and
  self-contained-mode transcripts are byte-identical per lane
  (the script emits no path-echo lines).

## Self-contained inputs

`input/lane18683/output/` (480 files), `input/lane20423/output/`
(101 files), `input/lane20417/output/` (405 files) are byte-copies of
the live mount files (verified byte-identical at build time by
`cmp`), covering exactly the files the script reads for the checked
row ranges: per row the `.done`/`.third.done` markers, the gate
battery pp1-pp4 at the resolving cap, the third A/B records at the
third cap, the third pre-escalation runlimit record where
thirdcap != gatecap, and the 15M battery where the resolving cap is
30M. Reproduce with:

```
python3 scripts/livecheck_gen.py input/lane18683/output 6666 6723
python3 scripts/livecheck_gen.py input/lane20423/output 6898 6909
python3 scripts/livecheck_gen.py input/lane20417/output 6840 6890
```

## Epistemic status

- **The 11x11 empty board remains UNKNOWN.** Nothing in this kit
  adjudicates WIN/LOSS for any root; WIN/LOSS adjudication of chain
  values is the chain owner's exclusive privilege, and no verdicts
  were consumed.
- All node counts are df-pn ledger counts as recorded in the raw
  files; no re-search was performed.
- r6687's 60M WIN resolution and 20423 r6921's 30M WIN-form
  in-flight state are adoption-pending owner-side facts; this kit
  verifies only the on-disk 30M INDET / in-flight states.
- The script is ready for the r6921 completion: when its 30M battery
  and third pair land, run it on `input/lane20423/output 6898 6921`
  (after refreshing the raws) to verify the first WIN-form row of the
  20417/20423 lane pair.
