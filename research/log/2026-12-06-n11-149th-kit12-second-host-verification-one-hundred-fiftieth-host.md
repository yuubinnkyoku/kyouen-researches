# n11 150th host kit 9 session log

## Kit identity

- Kit: 150th host kit 9 = second-host verification of the 149th
  host kit 12 (commit 1cfcc3d5, namespace
  n11-148th-kit8-second-host-verification-one-hundred-forty-ninth-host).
- Chain: 149th kit 12 -> 148th kit 8 (ad7dc6f8) -> 149th kit 3
  (0f4e1c30) -> 148th kit 3 (674a23c2), merge-aware closeout
  window (451ff71a, 23801146] structural audit (first
  merge-bearing window of the series, 14 commits, 68
  path-instances).
- Namespace pushed:
  research/experiments/n11-149th-kit12-second-host-verification-one-hundred-fiftieth-host/
- Payload: README.md, MANIFEST-sha256 (3 entries),
  scripts/verify-149th-kit12-second-host-one-hundred-fiftieth-host.py,
  output/second-host-verification.txt (raw stdout capture).

## Mirrors (all fetched fresh from main this session, all pins
recomputed locally)

- kit9-mirror = 149th kit 12 payload (4 files). Blob pins matched:
  MANIFEST 6d743aa277b75b06237018ff1e9ceb331687bd58, README
  8b40a43f7a64db0de238572efc76e68a86d0a47c, driver
  d01736e0cd6387d07bdde501ae90d2a95c542b3c, capture
  a5281ac7fb1dec36f4dea996d6ad07ebd6442318.
- m148k8 = 148th kit 8 payload (4 files), blobs cb0e8468.../
  b6489ccf.../a854e58c.../25433c7c... all matched.
- m149k3 = 149th kit 3 payload (5 files), blobs 2b42e46a.../
  3ed14aea.../14ba0c47.../8835e39b.../6ad3c29d... all matched.
- m148k3 = 148th kit 3 window-audit payload (5 files), blobs
  098184bb.../56974d35.../92b89154.../fd9c8166.../77eddf78...
  all matched.

## Measurements (all on the unchanged kit 12 driver, this host)

- Clean re-execution: rc=0 twice, byte-identical, byte-identical
  with the published capture c7600971a1746cd47d7925850a1b443f8d9
  96105c43038072101dde32750258e, 23 gates ALL PASS.
- T1 (tamper +1 additions 1247->1248 in the 148th kit 3 mirror
  window-audit JSON, passed as input 3): rc=1, fails exactly
  ['3.2','3.4','4.1','4.2','4.4','4.5'], then the driver aborts
  fail-closed on its own internal-T1 precondition assert
  (expects 1247), so its 5.* gates are never printed; 20 gate
  lines; 14 PASS.
- T1b (same tamper in the 149th kit 3 mirror window-audit JSON,
  input 2): rc=1, fails exactly
  ['2.2','2.4','4.1','4.2','4.4','4.5','5.T1','5.T2'], 23 gate
  lines (the internal T1 and T2 experiments also see the
  tampered mirror, so their expected fail sets no longer match).
- T2 (README byte appended to a copy of the kit 12 payload,
  driver run from the tampered copy): rc=1, fails exactly
  ['0.2'], 22 PASS / 23 lines.

## Verification driver

- Same design as the 150th kit 8 driver (4 mirror args, 28
  gates: 0.1-0.2 own manifest, 1.1-1.4 kit 12 mirror, 2.1-2.4
  148th kit 8 mirror, 3.1-3.4 149th kit 3 mirror, 4.1-4.4 148th
  kit 3 mirror, 5.1-5.6 live re-execution, 6.T1/6.T1b/6.T2/6.T3
  negative controls). Written fresh (not a byte transform) with
  the kit 12 tamper method (regex additions 1247->1248 on the
  window-audit JSONs).
- Gate 5.5 checks "summary: ALL GATES PASS" (the gate-label
  substring lesson from kit 8 applied from the start).
- Fixed-point procedure: empty capture -> manifest -> run ->
  copy output to capture -> manifest update -> runs byte-identical.

## Publication

- Capture sha256:
  0137d0b4b8659536a4be63ee15af1d6d11eb04a1ce9ea14303c74971bf21d3fb
  (raw stdout; 28 gate lines ALL PASS; 3 runs byte-identical,
  rc=0 each).
- (push details to be recorded after the push)
