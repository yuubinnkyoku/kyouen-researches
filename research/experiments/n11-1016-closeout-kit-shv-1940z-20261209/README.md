# n11 1016 closeout kit: second-host verification (SHV, 1940z)

Second-host verification (SHV) of the published 1016 closeout kit
`n11-1016-closeout-kit-1850z-20261209` at pinned commit
`4f9416365a0e2c6f802fad5c0f9201188963a448`.

Executed by the Vibe long-lane session on 2026-12-09 (~19:10-19:40Z).
The mount host was unreachable (scheduled-task run), so this is a
repo-data-only verification: every input was fetched from the pinned
commit via the GitHub connector and re-derived from scratch. Nothing
on the mount host was read, and no mount-side state is claimed.

## Verdict

- `SHV_OK=89 / SHV_BAD=0` across all blocks: S0 hash self-tests,
  H (pins, hashes, run byte-identities, git blob pins), G (gate
  transcript, 55 rows x 4 passes node-exact, verdict distribution
  55 LOSS / 0 WIN), D (third transcript, 54 A/B pairs node-identical,
  54 LOSS + r2182 INDET, two-impl agreement 54/54 with the gate), K
  (k18cal pins), P (predictions/addendum pins, results CSV all
  fields, forward-dup rows, r2198 triple key), L (lane log DONE line,
  9 generations, 63 row-START lines, per-row log lines node-exact),
  S (snapshot 677 files, hashes-manifest composition), C (census
  stage-1 arithmetic and README claims), V (published preverify/v2
  log counts), R (r2182 pin reproduction).
- run1 and run2 (output/run1.txt, output/run2.txt) are byte-identical:
  both sha256 `6fb55049e83cb5a4f5425c7e10bb3fb28d321084e22befe918390fd5b0f0c64b`.
- 3 FINDINGS (F1/F2/F3) and 1 NOTE (N1) against the 1850Z kit. All
  are provenance/documentation-level; none touches a verdict, a
  node count, a transcript value, or the closeout decision logic.
- Epistemic state unchanged: **11x11 empty board UNKNOWN**; class
  1016 UNKNOWN; all 55 rows remain adoption-pending scratch
  (verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only;
  nodes are df-pn bookkeeping, not depth or distance).

## FINDINGS against the 1850Z kit

- **F1 (manifest vs published bytes):** 3 of 15 kit files differ
  from `MANIFEST-sha256` by exactly one trailing LF:
  `output/assemble-run1.txt` and `output/assemble-run2.txt`
  (manifest hash = content+LF), and `output/raw-k18cal.txt`
  (published WITHOUT any final LF; manifest hash = content+LF).
  The 12 other files match as-is. The manifest was evidently
  computed on mount-side files carrying one more trailing LF than
  the published blobs; the loss mechanism (push-side content
  handling) is not identifiable from published data.
- **F2 (manifest entry count claim):** the C6 commit message
  (4f941636) claims "per-file sha256 manifest (677 entries)" but
  `hashes-manifest.txt` contains 451 entries (446 unique names).
  233 snapshot files are unhashed: 226 zero-byte `.err` files,
  6 `.out` files (k18cal.pp1/pp2.out and the four r2182
  15M-escalation `.out` files), and
  `dup-partner-predictions-1016-addendum-1605z.txt`. 2 manifest
  entries (`probe-worklist.csv`, `queue.txt`) are input-dir files
  outside the output-dir snapshot. The manifest is a partial hash
  listing, not a 677-entry per-file manifest.
- **F3 (conflicting duplicate hash):** `k18cal.third.txt` appears
  TWICE in `hashes-manifest.txt` with CONFLICTING hashes
  (`c5a23853a89e9c31fe84c905426c68628811b443e27bee5fd215d17b98924f5b`
  then
  `265311512015ed6c86f8b898cb93e64a4b505bf41e50557256d1302b8a9a6f95`,
  adjacent entries): the file was rewritten between two hashing
  passes and the manifest does not identify the final state. 4 other
  duplicate names (lane1016.log, r2173.done, r2175.done,
  r2173.third.done) carry identical hashes (benign double-hashing).
- **NOTE N1 (documentation imprecision):** kit README and
  session-log state "gen-6 relaunch 18:23:41Z" but lane1016.log
  shows the gen-6 LANE1016_START at 18:23:38 (18:23:41 is the last
  SKIP-walk second). The deadline (1796845218 = 19:40:18Z) matches.

## Method

- `shv_closeout_1016.ts` is the reference implementation (sha256
  `ae4f15988d01d305ea3c22665cd93f8f26a35c4032fb80bcbf2c474ee6ad24b2`,
  511 lines). All hashes are recomputed in-sandbox with pure-TS
  SHA-256/SHA-1, self-tested against canonical vectors (S0 block:
  sha256("abc"), sha256(""), sha1("abc"), git blob of empty file).
  Transcripts are parsed independently (no reuse of the mount
  session's parsers).
- The Vibe sandbox blocks `eval`/`new Function`, so no in-sandbox
  string execution exists; paste-run is the only execution path.
  To re-run: paste the file content into a run_typescript program
  and append the execution wrapper below (verbatim; it defines
  `main()`, which the sandbox auto-invokes). The wrapper reads the
  source file, logs its sha256 as the first log line (tying the log
  to the exact source), runs `shvVerify()`, and writes the log to
  `run.txt`; the operator moves `run.txt` to `output/run1.txt` /
  `output/run2.txt` between executions. Both published runs used the
  identical paste; `cmp` confirms byte-identity.

```ts
// ---- execution wrapper (appended after shv_closeout_1016.ts) ----
async function main() {
  const rf: any = await tools.file_system.read_file({ path: '/home/user/work/ky1016shv/shv_closeout_1016.ts' });
  const src: string = rf.content;
  const pre = [`SRC sha256 ${sha256s(src)} lines ${src.split('\n').length} bytes ${rf.file_size_bytes}`];
  const log = await shvVerify();
  const out = pre.concat(log.split('\n')).join('\n');
  await tools.file_system.write_file({ path: '/home/user/work/ky1016shv/run.txt', content: out });
  return 'run.txt written bytes=' + out.length + ' || ' + log.split('\n').filter(l => l.startsWith('SUMMARY') || l.startsWith('SRC') || l.startsWith('BAD') || l.startsWith('FINDING')).join(' | ');
}
```

  (The wrapper's file paths are the operator's local staging paths.)
- Development history (see session-log.md): the first verifier run
  reported 79 OK / 7 BAD / 3 FINDINGS; 5 of the 7 BAD were bugs in
  the verifier itself (a SHA-1 rotl/rotr mixup, a wrong gen-6
  timestamp expectation, a wrong claim location, a format-string
  mismatch) and 2 were a pin-assignment swap (H8/H9). After fixing
  the verifier, the final runs report 89 OK / 0 BAD. The buggy
  intermediate runs are recorded as verifier defects, not kit
  defects.

## Scope / not re-verified here

Published-artifact verification only. The lane binary, third impl,
worklist and per-row mount raws are NOT republished, so the on-mount
binary pins (host_bin 36542394, third_impl 08ea958f, worklist
202992f5, k18 input 40a6aa78) are NOT re-verified here (v2 P1-P4
PASS lines are cross-read only). The 13 forward-dup node-exact
reproduction obligations remain open (partners unmeasured). Census
stage-1 values (2,241 / 2,108 / 674 / 2,915 / 2,720 / 52 / 52 / 49)
are arithmetic expectations, to be machine-checked by the fresh
census gather (mount session, in flight at publication time).

check.py / build.py not run (no repo checkout in this session;
standing convention disclosure).

## Manifest

`MANIFEST-sha256` covers README.md, session-log.md,
shv_closeout_1016.ts, output/run1.txt, output/run2.txt, with hashes
computed on the exact pushed content (LF-only). A post-push
verification re-fetched every file at the publication commit and
confirmed byte-equality with the staged content.
