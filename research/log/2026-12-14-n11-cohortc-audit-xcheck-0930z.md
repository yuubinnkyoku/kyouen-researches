# Session log: n11 cohort C addendum 17 xcheck + 4137 lane asset pins (0930z, 2026-12-14)

Long-term lane (n11), 0930z slot. Resume from the 0730z session state
(knowledge: addendum 16 xcheck + addendum 1/2 published through 6f004368).

## Resume and environment recovery

- Latest main re-fetched at session start: HEAD 6f004368 (own 0730z
  session's last commit; no new audit-lane commits).
- `upgrade_execution_environment` succeeded this time (two failures with
  "no such ref" in the 0730z session). This unlocked the two blocked
  items: the lane asset pin verification and (potentially) the 4137 esc.

## 4137 lane asset pins: all verified (previously never done)

Full sha256 verification on the knowledge mount, matching the recorded
pins exactly:

- host_bin 36542394eb3f7ab0... (14,559,624 B) - the full pin, previously
  unverified, now confirmed
- third_impl.js 08ea958ff59c3234...
- probe-worklist.csv 202992f5434aeeaa...
- rows2276-2331-facts.txt 51f7804aa331a13...
- queue.txt 7b4179a1d69fb989...

## 4137 esc lane: already running (parallel instance), not duplicated

The lane log shows a fresh `LANE4137_START pid=969 deadline=1797248920
(=11:48:40Z) bin=36542394eb3f7ab0 third=08ea958ff59c3234` at 08:48:40Z,
i.e. a parallel instance of this hourly task had already recovered the
execution environment and (re)launched `lane4137.sh`. The process is not
visible from this session's bash namespace (different container, shared
knowledge mount), so this session deliberately did NOT start a second
lane instance. Observations (read-only, from output/):

- r2276-r2311 SKIP (done), r2312 third pair completed at 30M
  (the interrupted third verification from 2026-12-13), then
  r2313... sequential. By 09:21Z: r2313-r2320 done, r2321 in progress.
  Notable rows: r2319 gate-indef-30m (4/4 node-exact INDET at 30M,
  third INDET at 30M), r2320 15M 4/4 node-exact result=2
  (nodes=14,573,135), third pair node-identical at 30M
  (nodes=17,192,077).
- These are gate battery replay results (df-pn ledger counts); no
  verdicts consumed, no WIN/LOSS interpretation. Harvest and the
  completion kit are deferred to the lane-owning instance / next
  session per the standing protocol (long jobs are not claimed as
  results at launch time).

## Addendum 17 xcheck: 43/43 scopes agree, 0 defects (main work)

Third-party cross-check of the parallel lane's addendum 17 (idx 220-268,
48 scopes; 5 were already verified by the 0730z session: kit self-verify,
idx 221, idx 229, C13 cross-confirmation, C14/C15/C16). This session
verified the remaining 43:

- 37 scopes fully (every manifest row), 6 sampled (first 3 + last 3 rows
  of idx 243/244/250/256/264/268).
- 314 rows sha256 OK, 0 MISMATCH, 0 unexpected MISSING.
- Every manifest sha256 + length matches the addendum 17 record; every
  parsed (path,pin) set matches (setMatch 43/43); every row agrees with
  the record row status.
- idx 263's 3 MISSING rows confirmed benign: the manifest itself
  documents them as non-published external binaries (masks25s4.bin
  6,351,900 B regenerable byte-identical via enum.c, zig cc enum binary,
  zig toolchain tar.xz pin). 8 published files all OK.
- All UNPARSED rows re-examined directly: header/comment lines
  (idx 225/226/227/257/261/263) or regenerable non-published mask file
  annotations (idx 264). Benign.
- **VARIANT-F (new manifest format variant, idx 257 and 258)**:
  `k1928-kcirc-witness-curve-audit-20261209` and
  `k1927-box-2210-237-335-20261209` use
  `<sha256>  <byte-size>  <path>` (size column between pin and path).
  The standard parser mis-captures the size into the path; the addendum
  17 runner parsed both correctly (record is right), and all 3 rows of
  each scope verify OK with the corrected parser. Correction to this
  log's first push, which credited only idx 258; the parallel 0845z
  session correctly noted idx 257. Not a defect; recorded as VARIANT-F
  alongside A/B/C/D/D2/E.

Kit published:
`research/experiments/n11-manifest-repo-audit-cohortc-addendum17-xcheck-0930z-20261214/`
(scripts + output, then README + MANIFEST, then this log).

## Refuted: parallel-session findings C17/C18 (false positives)

The 0845z parallel session (published 09:21-09:22Z) reported FINDING
C17 (idx 220 `scripts/e2_branch_table_16m.log` JSONL pin "one digit
corrupt": `df2a8a` vs `df1a8a`) and C18 (idx 242 `output/run2/e9.log`
pin `5703586bb` vs `5703582bb`), proposing an owner action to
"correct" the addendum 17 JSONL pins. Byte-level re-verification
refutes both claims:

- The published JSONL blob (65,590 B) hashes to
  `94d423c371950c5d4e31bbbee9db416081a200f00f0943e098484d4a021cbca0`,
  matching the addendum 17 kit MANIFEST pin — verified twice
  (saved-copy bash sha256sum; fresh in-memory fetch from latest main).
  The idx 255-268 blob (50,880 B) likewise matches its pin
  (`9511778dd93e41c7c4d7b9b76c8277eb48f52ac023b72bd8836a4598ee08d7f6`).
- The idx 220 row pin is the full 64-hex
  `72d005a18912fd21f09c62ca6df1a8a628f2be2871b08b8e04969416a2bc5c4a`;
  `df1a8a` is a mid-pin substring (chars 25-30). `df2a8a` occurs
  nowhere in either blob (grep count 0).
- The idx 242 row pin is
  `4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7`;
  `5703582bb` is a substring (chars 51-59). `5703586bb` occurs nowhere
  (grep count 0).
- Row-level: record pin == manifest pin == recomputed sha256 of the
  actual file on main for both rows (status OK, gotHash == pin). idx
  227/228 carry the same content hash `72d005a1...` at other paths,
  all OK — cross-consistent.
- The parallel session's own C17 cites blob sha256 `94d423c3...` as
  the published JSONL — the very bytes that contain the correct full
  pins. Internally inconsistent.
- Historical check (post-publication of this log's first push): the
  JSONL is byte-identical (`94d423c3...`, 65,590 B, corrupt strings
  absent) at a4cd182b (publication 07:47Z), 6f004368 (08:08Z),
  a20f7538 (08:55Z) and 9084df4b (09:22Z, the parallel kit's own
  publication commit). The corrupt strings never existed on main
  during the parallel session's entire window.

Conclusion: C17/C18 are false positives from the parallel session's
own read path (mis-transcribed full-pin substrings), not defects in
the published JSONL. The proposed owner action must NOT be executed;
it would corrupt a clean published artifact. All other overlapping
conclusions of the two sessions agree (42 scopes clean, idx 255
confirmed, idx 263 benign, VARIANT-F at idx 257/258 — independently
found by both).

## Forensic addendum: the parallel 0845z kit and the C17/C18 failure mode

The parallel session's own kit
(`.../addendum17-xcheck-0845z-20261214/`, 4 pinned files) was
transport-verified here: all 4 files (README, xcheck-verdicts JSONL,
FINDING-C17-idx220.md, FINDING-C18-idx242.md) match their MANIFEST
pins exactly. Their kit is internally consistent; only the C17/C18
conclusions are wrong.

Their FINDING files quote the "corrupt JSONL pin" as a **full 64-hex
string** differing from the true pin at exactly one hex position:

- C17: claimed `72d005a18912fd21f09c62ca6df2a8a...` vs true
  `72d005a18912fd21f09c62ca6df1a8a...` (position 26: '1'->'2').
- C18: claimed `4c7c6722...e37dc15703586bb...` vs true
  `4c7c6722...e37dc15703582bb...` (position 57: '2'->'6').

Since the published addendum 17 blob (byte-identical across
a4cd182b/6f004368/a20f7538/9084df4b) contains only the true pins, the
"corrupt" full-length strings never existed on main: they were
introduced inside the parallel session's own read path between
fetching the JSONL and writing the FINDING files (single-hex-digit
transcription artifacts). This closes the failure-mode
characterization: not a GitHub-side corruption, not a manifest
defect, and not a later repair — an in-pipeline transcription error,
same class their own README warns about for push-content extraction.

## Full per-scope agreement map (closing check)

The parallel session's `output/xcheck-verdicts-0845z.jsonl` (48 scopes)
was diffed against this session's 43-scope machine record: **41/43
agree on OK-status; the only 2 disagreements are idx 220 and idx 242,
i.e. exactly C17 and C18** (refuted above). The 5 scopes in their
record not re-verified here (idx 221, 229, 247, 253) were verified by
the 0730z session's addendum 2, and idx 255 (CONFIRMED, 5 audit
MISMATCH rows reproduced byte-exactly) is their own independent work.
The two xchecks of addendum 17 are therefore in complete agreement
everywhere except the two refuted false positives.

## Cross-lane notes

- **K2318 kit transport xcheck (s0 lane, published 09:32-09:33Z)**:
  `parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/`
  verified here right after publication: all 12 MANIFEST rows sha256
  OK (README, 8 scripts, dx-log.json, dx-run1/run2.log). The 4 reused
  scripts (q20_extract de8329e2, pair_push_family f2cee9c7,
  anchor_ladders 1ade95ab, family_visibility 7dd6ffac) are
  byte-identical to the 0615z published blobs pinned through the 0846z
  byte-integrity repair — canonical-blob reuse confirmed. dx-run1.log
  and dx-run2.log share one sha256 (c3722f95), i.e. the double run
  was byte-identical, consistent with the kit's claim.

- The s0 fast lane (0846z session) had a byte-integrity incident
  (trailing newlines lost in pushes 66d7fbe9/80fb50f0; repairs
  a20f7538, 6a2c8c43, 7ab990f9, log Addendum 21 at 7d15099d). All
  fetches in this xcheck were made at a20f7538 or later, i.e. against
  the post-repair canonical bytes; the 314 OK pins double as
  post-repair spot confirmations for the e-series kits touched here.
- Gateway rate limiting hit once mid-run (idx 243 batch, ~09:0xZ);
  the driver treats rate-limit errors as transient (not persisted) and
  the scope was re-verified cleanly after a pause.

## Epistemic status

- 11x11 empty board remains **UNKNOWN**. Verdicts not consumed; WIN/LOSS
  rulings stay with the chain owner. Lane battery results are df-pn
  ledger counts, not distances; all 4137 rows remain adoption-pending
  scratch.
- This session's work is transport-integrity verification and asset
  pinning, not a re-run of any search.
- check.py / build.py not run (no repo checkout; disclosed per
  convention). The user's computer was unreachable (scheduled task).

## Next resume

1. 4137 esc harvest: the lane (parallel instance, deadline 11:48:40Z)
   should finish r2321-r2331 around 10:15-10:45Z. Next session: collect
   output/, re-run the completion verification (2155z kit's
   verify_esc_4137.py pattern), publish the completion kit. Check main
   first: the lane-owning instance may have published it already.
2. Owner actions still pending (from 0730z log, 8 items): C12 e15 repin,
   C13 g-reconfig repin, C15/C16 k1922 repins, C14 hesse path rewrite,
   sidon d6-d10 repin, nested README, C9 #13 e2-master repin.
3. Cohort C v2: heavy scopes (34) after light completion; addendum 17
   xcheck is now complete for all 48 scopes.
4. 4725 watcher residual rows (r2348..r2387) remain unmeasured; lane
   restart is an owner decision.
