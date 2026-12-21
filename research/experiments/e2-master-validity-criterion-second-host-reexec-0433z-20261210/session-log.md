# Session log: e2-master-validity-criterion second-host re-exec (0433z, 2026-12-10)

## Context

- Hourly long-term lane (n11, 長期レーン). Second re-exec target of this session, chosen after
  the e2 chain root (K1944, 0428z) closed: the validity-criterion layer (K1973/K1974) sits
  directly on the root and the K1947 census, and had no second-host re-exec yet.
- Latest main at kit preparation: 3696d28a (own e2-master fetch-back commit).

## Protocol

1. Fetched script + 2 pinned inputs + 2 published run logs (batch M5), git blob verified 5/5,
   sha256 pins 5/5 DIRECT match (no +LF adjustment needed; different authoring session from
   the 79ba75b5 kit whose pins follow the +LF law).
2. Ran `node master_validity_criterion.js` twice in isolated directories (script reads inputs
   from __dirname; internal S0 re-verifies input pins at runtime — both runs passed S0,
   re-certifying the fetched census/branches bytes).
3. Compared run1 vs run2 vs published byte-exactly (no timing tokens in this kit's output).
4. Assembled kit + companion log, re-fetched latest main, pushed, fetch-back verified.

## Results

- run1 == run2 == published: BYTE-IDENTICAL.
  sha256 91c7b1a802c36d3225284c4f7857d822d5823c7c060fc0754a66c8f9be27eca3 (== MANIFEST pin).
- 9211 assertions ALL PASS reproduced (S0-S7; see README for the full content list).
- Runtime ~25s/run on this host (the |r|<=44M and |w|<=33M sweeps included).

## Verdicts

- 11x11 empty board: UNKNOWN (unchanged). No WIN/LOSS consumed; rulings are chain-owner only.
- check.py / build.py: not run (no repo checkout), disclosed per convention.

## Post-push record

- Push commit: d095b233e2a136ea0e501f74208ee0d62810bf33 (8 files: 7 kit + companion log research/log/2026-12-10-e2-master-validity-criterion-second-host-reexec.md).
- Fetch-back verification (batch M6): 8/8 byte-exact vs local staging AND 8/8 git blob sha1 MATCH vs fetch meta.
- This MANIFEST repin: session-log.md updated with this record, MANIFEST-sha256.txt session-log entry repinned in the same commit.
