# n11 150th host kit 8 session log (draft, completed at publication)

## Kit identity

- Kit: 150th host kit 8 = second-host verification of the 149th host
  kit 11 (commit 509a8d22, namespace
  n11-148th-kit7-second-host-verification-one-hundred-forty-ninth-host).
- Chain: 149th kit 11 -> 148th kit 7 (7918a4fd) -> 149th kit 2
  (4055f2a9) -> 148th kit 2 (23801146) -> 147th kit 3 closeout
  window (a630ca6c, 451ff71a] structural audit.
- Namespace pushed:
  research/experiments/n11-149th-kit11-second-host-verification-one-hundred-fiftieth-host/
- Payload: README.md, MANIFEST-sha256 (3 entries),
  scripts/verify-149th-kit11-second-host-one-hundred-fiftieth-host.py,
  output/second-host-verification.txt (raw stdout capture).

## Mirrors (all fetched fresh from main this session, all pins
recomputed locally)

- kit8-mirror = 149th kit 11 payload (4 files). Blob pins matched:
  MANIFEST 48c7e12a3ed913bae7017e70d92a9bb6da967e12, README
  513aab4fd84959fa23dd464506dc3a749b2053b3, driver
  2265eefcad81f9acd93af9205a6802ed0df87eab, capture
  1e384d836bcfaa6ebfc9220c8fe0124c8840368d.
- m148k7 = 148th kit 7 payload (4 files), blobs 52d8030a.../
  ad2b0a8c.../f4de32d3.../03ee7dbc... all matched.
- m149k2 = 149th kit 2 payload (5 files; the capture
  output/second-host-verification.txt blob b5595f55... was missed
  on the first fetch attempt - the kit 11 driver gate 2.1 requires
  5 files - and fetched in a follow-up call), blobs all matched.
- m148k2 = 148th kit 2 payload (5 files), blobs 737fd0cb.../
  127724ac.../409eb79b.../cca22d24.../eccd5cd1... all matched.

## Measurements (all on the unchanged kit 11 driver, this host)

- Clean re-execution: rc=0 twice, byte-identical, byte-identical
  with the published capture 5c9935f852b8a0da064e2a933a0f74fa6b8c
  622ca4d5e5eb8f0f2037fd0b71f9, 23 gates ALL PASS.
- T1 (tamper +1 additions 1013->1014 in the 148th kit 2 mirror
  live-recol, passed as input 3): rc=1, fails exactly
  ['3.2','3.4','4.1','4.2','4.4','4.5'], then the driver aborts
  fail-closed on its own internal-T1 precondition assert
  (expects 1013), so its 5.* gates are never printed; 20 gate
  lines; deterministic across two runs.
- T1b (same tamper in the 149th kit 2 mirror live-recol, input 2):
  rc=1, fails exactly
  ['2.2','2.4','4.1','4.2','4.4','4.5','5.T1'], 23 gate lines.
- T2 (README byte appended to a copy of the kit 11 payload,
  driver run from the tampered copy): rc=1, fails exactly ['0.2'],
  22 PASS / 23 lines.

## Verification driver

- New design (not a pure transform: the kit 11 driver takes 3
  mirror args and its capture is raw stdout, so the kit 7 driver
  transform base did not fit); modeled on the kit 11 driver
  structure one level up. 28 gates: 0.1-0.2 own manifest, 1.1-1.4
  kit 11 mirror, 2.1-2.4 148th kit 7 mirror, 3.1-3.4 149th kit 2
  mirror, 4.1-4.4 148th kit 2 mirror, 5.1-5.6 live re-execution,
  6.T1/6.T1b/6.T2/6.T3 negative controls.
- Implementation fix caught pre-publication by the fixed-point
  run: the first 6.T1 condition required "ALL GATES PASS" not in
  the tampered output, but the kit 11 driver's own gate 4.5 label
  text ("[4.5 live run reports ALL GATES PASS (25 gate lines)]")
  contains the phrase, so the check false-positived; fixed to
  "summary: ALL GATES PASS" not in output. After the fix: 28
  gates ALL PASS.
- Fixed-point procedure: empty capture -> manifest -> run ->
  copy output to capture -> manifest update -> runs 2/3/4 all
  byte-identical with the capture.

## Publication

- Capture sha256:
  78ffee1a21785220b58c1b2e1de8f5c86889d444b15f6ae12b6d478a5007b24f
  (raw stdout; 2964 bytes; 28 gate lines ALL PASS; 3 runs
  byte-identical, rc=0 each).
- Payload git blob sha1s (local recompute, to be matched against
  the API envelope after push): README
  bf519037be98076ad43333329da5a2c727643113, MANIFEST-sha256
  21aa063db6b5aff69bf712b4d43e88c6f80c3653, driver
  5fd8ab3145575aecbdbc244ee13e57d534a2601c, capture
  ddb2abffb291e833a69107fba9260105da14c0e4.
- Session log pushed to
  research/log/2026-12-06-n11-149th-kit11-second-host-verification-one-hundred-fiftieth-host.md
  (outside the payload namespace; the payload manifest covers
  exactly the 3 payload content files).
- (push sha to be recorded after the push)

