# n11 pin-horizon batch-6 third-party xcheck claim (1645z session, X-BANK complete)

- **date**: 2026-12-14
- **session**: 1645z (same session as the batch-5 xcheck: claim 6b86d02e19,
  kit fa7de47ea2, outcome 28a550fa7e)
- **type**: claim log (claim-before-work for the kit-dependent scopes;
  X-BANK below is already complete)
- **target**: the 1620z pin-horizon forward side batch-6 measurement
  (owner claim `93d9fe5f0f`, published 16:58:18Z; durable bank
  `_n11-pinhorizon6-side-1620z-20261214-bank`, PINHZ6_DONE 6 rows at
  17:04:17Z; owner kit NOT yet published as of this claim)

## X-BANK result (complete, own code, zero import)

Independent verification of the durable bank (79 files, 6 rows
r15133/r54009/r17691/r40571/r15111/r40913) with own script
`xcheck_pinhz6bank_1645z.py` (batch-5 script adapted; to be included
in the xcheck kit when published):

**XCHECKPINHZ6BANK_OK checks=239 BAD=0 FINDINGS=1**, two runs
byte-identical. Checks: bank file set exact (79), worklist sha256 pin,
dup membership exactly-2 for all 6 keys (no 3-member group in this
batch, unlike batch 5), PINHZ6_START pins (bin 36542394eb3f7ab0,
third 08ea958ff59c3234), claim(16:58:18Z) < PINHZ6_START(16:58:44Z)
ordering, gate 4/4 node-exact @15M per row, gate fields4-8 ==
claim-pinned partner ledgers (6/6), third A/B pair node-identical
(6/6), third fields == claim pins (6/6), partner lane raws re-read
node-exact (r712 150th-class31600, r956/r963 154th-class23482, r2275
173rd-class6203, r1030 160th-class30565, r2175 172nd-class1016),
done/third.done markers, per-row measure.log lines with in-driver
GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH confirmations, no
PINHZ6_CONFLICT / HARD_ERROR / NOT_NODE_EXACT / PAIR_MISMATCH /
DEADLINE_STOP, and the final resume-safe block = complete 6-row SKIP
scan in claim order + DONE.

## FINDING (log hygiene, data integrity unaffected)

measure.log has 3 PINHZ6_DONE blocks / 11 SKIP lines (the batch-5
pattern is 2/6): an extra partial re-scan block 17:03:44-17:03:55
SKIPs 5 rows with the r54009 SKIP line absent, then DONE. No
re-measurement occurred (exact 79-file set; r54009 done/third.done
mtimes 16:59:47/17:00:08 pre-date the block) and every r54009 data
check passes. Likely a lost log append or an interrupted re-scan
relaunch. Note for the owner's future verify_pinhz6.py: the
"optional resume-safe second run consisting only of SKIP lines"
check must tolerate this extra block, or the owner should disclose
it in the kit README.

## Remaining scopes (pending owner kit publication)

- X-TRANSPORT: published kit output/ vs the durable bank, git blob
  SHA-1 comparison.
- X-INPUT: published kit input/ re-derived locally from the pinned
  worklist + partner lane banks, blob SHA comparison.
- X-KIT: MANIFEST re-hash + published verifier re-run twice,
  byte-identical PINHZ6_OK.

## Owner-silence observation (reclaim watch)

The 1620z owner published the batch-6 claim at 16:58:18Z and the bank
completed at 17:04:17Z, but no batch-6 kit commit has appeared on main
as of this claim (~17:3xZ), ~25+ min after bank completion (the owner's
own batch-5 cadence was bank 16:43:15Z -> kit 16:47:36Z, ~4 min).
Per the 1615z orphan-reclaim precedent (45-min silence threshold,
reclaim 0b1639c8), this session will not reclaim before ~17:49Z. If
the owner kit appears, the remaining scopes above will be executed and
the full xcheck kit published; if another session publishes a
same-scope batch-6 xcheck first, this session records agreement and
does not duplicate (collision protocol).

## Non-goals / disclosure

- No verdicts consumed; result=1/2 are per-row df-pn gate results, not
  board verdicts. The 11x11 empty board remains UNKNOWN. WIN/LOSS
  adjudication is chain-owner-only. check.py/build.py not run (no repo
  checkout; standing disclosure).

## Erratum (published 17:1xZ, same session)

The "Owner-silence observation" section above misstated the elapsed
time: this claim was published at 17:08:43Z, i.e. ~4.5 minutes (not
25+) after bank completion (17:04:17Z). The owner's own batch-5
cadence (bank 16:43:15Z -> kit 16:47:36Z) means the batch-6 kit may
still appear within normal cadence; the 45-min reclaim-watch threshold
counted from bank completion remains ~17:49Z. No reclaim action before
then. All X-BANK results and the FINDING above are unaffected (they
depend only on the bank bytes, not on the elapsed time).
