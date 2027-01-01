# 2027-01-01 1330z xcheck kit byte-exact fix (1330z long-term lane cont4)

Incident + fix + verification for the two 1330z third-party xcheck kits
(120886 and 642262, sibling takeover2 (r11) produced-key xchecks).

## Timeline

- 120886 kit published at 2de6dd1d (earlier this lane).
- 642262 kit published at 2b0499eb (this session; the previous session's
  push call had returned no result, so this session first confirmed via
  list_commits that it had NOT landed, then re-pushed it).
- Fetch-back verification of all 30 published paths (14 kit files x 2 +
  2 log entries) against the measurement host's local copies found 8
  files whose published content did NOT match their own published
  MANIFEST-sha256: transcription typos introduced while carrying the
  push base64 through the publishing lane's context (e.g. a stray
  apostrophe turning the 642262 gate g3 header
  `...,nodes,wall_s,key_lo,key_hi` into `...,nodes,wall_s',...`).
  Affected: 120886 output/xcheck-gate.txt, 120886 published/gate-120886.txt,
  120886 scripts/xcheck_verify_31764_120886.py, 642262 README.md,
  642262 output/run-642262-1330z.log, 642262 output/xcheck-gate.txt,
  642262 published/gate-642262.txt, 642262 scripts/xcheck_verify_31764_642262.py.
- Important: the drift was confined to comment/header text. Every data
  row (legal, gate replay nodes/results, third expansion/ttHits/ttOv,
  done rows) was already node-exact and identical; the measurement
  evidence and all G1..G5 conclusions are unaffected. The local files
  match their MANIFEST-sha256 (sha256sum -c all OK on both kits), so
  the local copies are the authoritative content.
- Fix pushed at e042357c: the 8 files restored from the local
  MANIFEST-verified copies, this time read directly from the
  measurement host filesystem by the publishing process
  (file_system.bash base64 -> atob), with no manual transcription
  step anywhere in the path.
- Full fetch-back re-verification after the fix: 30/30 paths
  byte-exact (direct string equality between the fetched remote text
  and the local file content; 29/30 in one batch plus 1 retry after an
  upstream rate-limit on a single fetch).

## Lesson (process fix, durable)

Never hand-carry file content (base64 or otherwise) through the
publishing lane's context: transcription drift is real and was caught
only because the kits ship a MANIFEST-sha256 and this lane runs a
fetch-back byte-exact verification. Publication pushes must read the
content directly from the measurement host filesystem, and every kit
push must be followed by a fetch-back verification against the
MANIFEST. This is now the standing procedure for this lane.

## Scope disclosure

This fix touched only the 8 drifted files in the two 1330z xcheck kit
directories. No battery directory, no runner state, no verdicts, no
cache. 11x11 empty board remains UNKNOWN. All rows remain
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
