# 2026-12-13 n11 1535z: 20418 remaining-4-pins in-repo closure (455 OK / 0 BAD)

Long-term-lane session 1535z (2026-12-13, ~15:27Z start). Lane container
unreachable (scheduled task without desktop app): 4137 (deadline 21:04Z)
and 4725 driver states could not be recovered; no new owner commits since
14:48Z (b1ca3c4b). Session therefore did repo-side third-party work only.

## What was done

The 1435z addendum (b1ca3c4b) closed 3 of the 7 class-20418 backward pins
from in-repo partner completion CSVs and left 4 pins (r8203=r817,
r8205=r1997, r8225=r6715, r8238=r907) on the 1100z knowledge-mount record,
stating no in-repo partner CSV exists for classes 16901/16686/18683/19749.
This session found that the partner measurements ARE in-repo in raw form:

- 16901 r817, 16686 r1997, 19749 r907: segment-battery host kits
  (158th/217th/155th hosts, 2026-12-06..08) publish results CSVs AND the
  full raw-gate-passes/raw-third transcripts with the same pinned binaries
  (36542394eb3f... / 08ea958ff59c...) as the 20418 lane.
- 18683 r6715: THREE independent in-repo raw copies (18683 full-livecheck
  kit input/lane18683/output + four byte-identical livecheck transcripts;
  groundwork 0700z valuepin kit input; block-pin-registry 0920z kit
  input/raws + registry.csv row) plus the third pair in the 0730z
  thirdparty-xcheck kit.

New verifier `inrepo_pin_closure_20418.py` (kit-dir independent, takes a
repo root; pin constants are parsed from the in-repo pincheck_20418.py, not
hardcoded): S0 MANIFEST sha256 verification of every used file, S1 20418
fresh-side re-derivation (CSV + 4/4 node-exact gate battery + third A/B
pair), S2 partner-side re-derivation from each kit's own raws (r6715:
cross-copy byte-identity, transcript consistency, registry row), S3
two-sided pin agreement, S4 1100z transcript cross-reference.

**Result: 455 OK / 0 BAD, exit 0, two runs byte-identical.** All four pins
match on key, legal, gate verdict+nodes, third verdict+nodes. Published as
`research/experiments/n11-20418-remaining4pins-inrepo-closure-1535z-20261213/`.

With this, ALL SEVEN armed pins of the class-20418 lane are closed from
in-repo data on both sides; the lane's pin surface no longer depends on
the ephemeral knowledge mount.

## New observation: ttOverwrites cross-cap invariance

Partner third pairs ran at 15M, 20418 fresh third pairs at 30M
(noderatio-v3 cross-cap determinism). Beyond node counts, the ttOverwrites
counters are identical across the cap difference for all four pins
(409165 / 3695928 / 7450518 / 927552; quads=95670, memoPower=22 likewise).
Now checked mechanically as a stronger reproduction signature than
node-exactness alone.

## Findings / lessons

1. The 1435z "no in-repo partner CSV" statement was too narrow: it checked
   completion-kit CSVs only. The segment-battery era kits publish the
   partner raws themselves, which is stronger evidence than a CSV. When
   closing pins in-repo, search by KEY STRING (GitHub code search on the
   key_lo value) across all experiment kits, not by kit-name patterns.
2. `file_system.write_file` (sandbox) normalizes CRLF to LF: the BPR kit's
   registry.csv is CRLF (1368 B) and arrived as 1348 B, detected as an S0
   MANIFEST sha256 mismatch. The repo kit itself is internally consistent
   (aae368df...); the loss was purely local and was repaired before the
   recorded run. Byte-exactness of every other fetched file was proven by
   its kit's MANIFEST sha256 (S0), so no other file was affected.
3. The 1100z 7pins kit publishes no MANIFEST-sha256 (README + transcript
   only). It is used here as a prose-tier S4 cross-reference only; the
   verifier emits a NOTE, not a BAD, for it.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only; nodes
are df-pn ledger counts, not distances. This session adds
measurement-record verification only; no search was re-run. check.py /
build.py not run (no repo checkout; n11-lane convention).

## Next resume points (unchanged from 1435z unless noted)

1. 4137 (deadline 21:04Z, resume-safe script 0df1be57): progress recovery;
   if complete, complete_4137.sh (rcfix applied) -> pincheck r2317==r350 ->
   completion kit publication (xcheck_20418.py pattern applies).
2. 4725 r2341 60M esc: verify with the xcheck_4725.py pattern when the
   owner publishes.
3. 4137 residue 3 rows (r2288/r2289/r2292) + r2301 60M battery after both
   drivers stop (CPU headroom required).
4. New option: the same key-string search can close other lanes' mount-only
   pins (e.g., forward anchors of 16513 r659==r3013 / r696==r3014 against
   class-34197 data if any is in-repo) - check before relying on the mount.
