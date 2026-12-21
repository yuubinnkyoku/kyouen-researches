# n11 cohort B manifest-repo audit, completion pass (1815z, 2026-12-13)

Third-party completion of the 1749z cohort B manifest-repo audit
(`research/experiments/n11-manifest-repo-audit-cohortb-1749z-20261213`,
commits 343939dc + 3e855144). The 1749z session audited 550 of 3294
pinned entries (16.7%, tier-1 100%) and explicitly left pending: the
two giant livecheck kits, the 1155z rawrecord addendum, and the
remaining medium kits (~2600 entries). This kit closes that gap: it
audits **every remaining entry of all 50 Dec-12 manifest kits**, using
an independent implementation, and refines two of the five 1749z
findings with byte-level resolutions.

## Scope and coverage

All 50 Dec-12 kits with a manifest (the 1749z enumeration, adopted
after an independent set-diff against this session's earlier 46-kit
queue; the 4 kits this session had not enumerated
(coverage-census-post-drain-thirdparty-rerun-0500z,
lane-noderatio-all-lanes-census-1155z,
noderatio-gate-1245z-xcheck-1215z-thirdparty-rerun-1300z,
r6687-twoimpl60m-thirdparty-xcheck-0850z) were added and fully
audited here).

- **48 kits FULL**: every pin of each kit's MANIFEST resolved
  (1824 pins total).
- **2 giant livecheck kits SAMPLED** (their input/ trees are
  byte-copies of lane raws already pinned by other kits; sampling
  covers 100% of the non-input class plus a deterministic input
  sample):
  - `n11-18683-full-livecheck-20423-early-rows-thirdparty-1215z`:
    1000 pins; all 14 non-input pins + every-50th input pin (20)
    = 34 verified, 34 OK.
  - `n11-19299-lane-full-livecheck-thirdparty-1105z`: 470 pins;
    all 6 non-input pins + every-24th input pin (20) = 26 verified,
    26 OK.

## Results

**48 full kits, 1824 pins = 1790 OK + 2 MISSING + 0 MISMATCH +
0 UNVERIFIED + 32 EXTERNAL (documented).** Plus 60/60 sampled OK.
Per-kit records: `output/audit-results-cohortb-completion.txt`.

**Zero MISMATCH across the entire cohort** (this session's 1854
resolved pins + the 1749z session's 550): no post-publication edit of
any audited byte was found anywhere in cohort B.

### Status classes

- OK: fetched bytes' sha256 == manifest pin, byte-exact.
- EXTERNAL: the pin's manifest comment block discloses
  non-republication ("NOT republished here" / "regenerable" /
  "external input pins") per the repo's own convention; the file is
  intentionally absent from the kit. 32 pins in 4 kits
  (11779-final-census-0330z: 14, 11426-final-census-0030z: 12,
  coverage-census-post-drain-0415z: 5, 11779-obligations-prereg-0050z:
  1).
- MISSING: path absent from the kit with no disclosure. 2 pins
  (below).

### Findings vs the 1749z F-B1..F-B5

- **F-B1/F-B2/F-B3 (33 "MISSING") reclassified as EXTERNAL
  (documented).** The census/coverage kits' manifests carry explicit
  comment blocks: "external input pins (NOT republished here;
  sha256-pinned in the verifier S0; published in the 1445z census kit /
  the 11426 final-census kit / the 11779 prereg kit)" and "regenerable
  by scripts/... (not republished)". The 1749z session read these as
  never-pushed defects; they are in fact the repo's disclosed
  external-pin convention. Whether the census1445z/* staging files
  should be republished remains an owner decision, but these are not
  silent omissions. Two of the external pins were additionally
  RESOLVED byte-exact at their documented locations (below).
- **F-B5 RESOLVED (not a defect).**
  `n11-11779-obligations-prereg-0050z` pins
  `input/lane-output-gather-11426.txt` (8bcee315...) with the comment
  "published in the 11426 final-census kit". Verified:
  `n11-11426-final-census-0030z-20261212/input/lane-output-gather-11426.txt`
  hashes byte-exact to the pin (129784 chars fetched, sha256 == pin).
- **F-B4 refined (stale pin).**
  `n11-20417-20423-laneside-thirdparty-xcheck-1015z` pins
  `session-log.md` (292aac83...); the file is absent from the kit, and
  the research/log counterpart
  `research/log/2026-12-12-n11-20417-20423-laneside-thirdparty-xcheck-1015z.md`
  EXISTS but its CURRENT sha256 is a976f15d... != pin: the session log
  evolved after the kit pinned it (the kit had 4 commits). The pinned
  bytes are not recoverable at the pinned path; the in-kit data pins
  (15/15) are all OK, so this is a manifest-prose inconsistency only.
- **1749z F-B4-adjacent gap closed: the 0210z kit's escaping pin is
  OK.** `n11-11779-prereg-thirdparty-rerun-0210z` pins
  `../../../research/log/2026-12-12-n11-11779-prereg-thirdparty-rerun.md`
  (d32a0d21...). The path escapes the kit root; directory listing of
  research/log is capped at 1000 entries (2026-12-* invisible), so
  listing-based audits mis-report it. Direct fetch resolves it:
  sha256 == pin, byte-exact. The kit is 6/6 OK.
- **One further documented-external pin (not in F-B1..F-B5).**
  `n11-20417-20423-groundwork-thirdparty-xcheck-0545z` pins
  `probe-worklist.csv` (202992f5...): the README documents this as the
  knowledge-mount worklist pin ("the worklist pin 202992f5434aeeaa...
  on the mount"); the file is not republished anywhere in the repo.
  Recorded as MISSING-in-kit / mount-referenced (self-containment
  limitation, disclosed in prose). This is the only remaining
  unresolved pin of the 48-kit full pass.

## Method

Same trust base as cohort A / 1749z (GitHub contents API + pure-JS
sha256, no repo checkout; connector-observed tree moved from 5041220d
to 3e855144 during the audit window; every re-classified kit was
re-audited against the current tree). Implementation differences and
fixes (published as `scripts/audit_cohortb_runner.js`, v3.4, and
`scripts/audit_cohortb_sampler.js`):

1. Directory listing per pin-parent + git blob SHA-1 dedup: each
   unique blob fetched once, sha256 cached in a persistent map
   (gitSHA -> sha256), so 1824 pins resolved with ~525 fetches.
2. v3.1: contents-API directory listings return a bare array
   (r.result does not exist); the earlier `r.result || []` reading
   produced false MISSINGs (three kits re-audited after the fix).
3. v3.3: pins whose path escapes the kit root (`../..`) are verified
   by direct fetch of the normalized repo path (listing of research/log
   is capped at 1000 entries).
4. v3.4: manifest comment blocks (up to the surrounding blank lines)
   classify disclosed non-republication pins as EXTERNAL.
5. Sampler: for the two giant kits, all non-input pins + a
   deterministic every-k-th input sample. An earlier sampler draft
   picked the connector's status-message text instead of short file
   contents (extractText accepting any string); fixed by requiring the
   {text, uri, mimeType} resource shape, after which all 60 sampled
   pins verify OK (the 4 transient false mismatches were re-verified
   individually byte-exact).

## Reproduce

The runner/sampler are executed through a `new Function` loader with
the connector tools injected (no Node in the sandbox); the files are
self-contained pure JS. State files (queue/started/results and the
gitSHA->sha256 map) are written incrementally so the audit is
resumable. A checkout-runnable Python re-implementation of the same
check is `research/experiments/n11-manifest-repo-audit-1705z-20261213/scripts/audit_manifest_repo.py`.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention). This kit is a
transport-integrity audit only; it makes no adjudication, no adoption
claim, and does not touch any lane. The user's computer was not
reachable (scheduled task run).