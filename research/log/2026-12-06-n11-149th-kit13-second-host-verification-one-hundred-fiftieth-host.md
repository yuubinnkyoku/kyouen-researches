# n11 150th host kit 10 session log

## Kit identity

- Kit: 150th host kit 10 = second-host verification of the 149th
  host kit 13 (commit 68b8ae70, namespace
  n11-148th-kit9-second-host-verification-one-hundred-forty-ninth-host).
- Chain: 149th kit 13 -> 148th kit 9 (4d5a29f2) -> 149th kit 4
  (ba680fa3) -> 148th kit 1 (2ccc042c) -> 147th kit 1 closeout
  window (2f90acb9, a630ca6c] structural audit (139 commits, 746
  path-instances, 961 ancestry). Deepest chain verified by the
  150th host so far (4 driver generations + 2 session logs).
- Namespace pushed:
  research/experiments/n11-149th-kit13-second-host-verification-one-hundred-fiftieth-host/
- Payload: README.md, MANIFEST-sha256 (3 entries),
  scripts/verify-149th-kit13-second-host-one-hundred-fiftieth-host.py,
  output/second-host-verification.txt (raw stdout capture).

## Mirrors (all fetched fresh from main this session, all pins
recomputed locally)

- kit10-mirror = 149th kit 13 payload (4 files). Blob pins
  matched: MANIFEST e812aedbe31b0ea058920698f0247a765df4442f,
  README ec3e32bd46266730d18db8531a87d0cea5a5162a, driver
  90d175e679c7cf774870866bbc92de6bcc0a3b17, capture
  3ee8da66a9783383d90a0c67bfbc4aef5bb6d4c6.
- m148k9 = 148th kit 9 payload (4 files, relative 3-entry
  manifest), blobs 63491e12.../39f797b1.../01501699.../552344f6...
  all matched.
- m149k4 = 149th kit 4 payload (5 files; full-path 5-entry
  manifest that also pins its session log), blobs d641c06b.../
  6390ebc9.../bc385bfc.../0c151af0.../a5181165... all matched.
- m148k1 = 148th kit 1 payload (5 files; full-path 5-entry
  manifest incl. its log), blobs 07c0a666.../6abcf67f.../
  419bdd44.../f17e09cf.../20e4ed60... all matched.
- m147k1 = 147th kit 1 window-audit payload (4 files; full-path
  4-entry manifest incl. its log), blobs 3e369576.../3d0bffdb.../
  d7102d99.../67b8f7a6... all matched.
- log147.md (147th session log, sha256 2f523112... verified),
  log148.md (148th session log, sha256 d8b6e47e... verified).

## Measurements (all on the unchanged kit 13 driver, this host)

- Clean re-execution: rc=0 twice, byte-identical, byte-identical
  with the published capture e1fabc13def0cddd0da74cf6c809cc133f0
  69ff381340bdae1aabab2376614eb, 29 gates ALL PASS.
- T1 (tamper +1 on first "sa" 98->99 in the 148th kit 1 mirror
  live-recol-148.json, passed as input 3): rc=1, fails exactly
  ['3.2','3.3','3.4','6.1','6.2','6.4','6.5'], then fail-closed
  abort on the internal-T1 precondition assert (expects 98), so
  its 7.* gates are never printed; 26 gate lines of 29; 19 PASS.
- T1b (same tamper in the 149th kit 4 mirror
  live-recol-149-kit4.json, input 2): rc=1, fails exactly
  ['2.2','2.3','2.4','6.1','6.2','6.4','6.5','7.T1','7.T2'],
  29 gate lines (the internal T1 and T2 experiments also see the
  tampered mirror, so their expected fail sets no longer match).
- T2 (README byte appended to a copy of the kit 13 payload,
  driver run from the tampered copy): rc=1, fails exactly
  ['0.2'], 28 PASS / 29 lines.

## Verification driver

- New design adapted to the kit 13 driver's 7-argument shape (4
  mirrors + 2 session logs + the verified kit mirror). 34 gates:
  0.1-0.2 own manifest, 1.1-1.4 kit 13 mirror, 2.1-2.4 148th kit
  9 mirror, 3.1-3.4 149th kit 4 mirror (full-path manifest
  check), 4.1-4.4 148th kit 1 mirror (full-path), 5.1-5.4 147th
  kit 1 mirror (full-path), 6.1-6.2 session log pins, 7.1-7.6
  live re-execution, 8.T1/8.T1b/8.T2/8.T3 negative controls.
- Pre-publication fix: the README result line said "30 checks"
  but the driver has 34 gates; corrected to 34 before the
  fixed-point finalization (caught by counting the first
  fixed-point run's gate lines).
- Fixed-point procedure: empty capture -> manifest -> run ->
  copy output to capture -> manifest update -> runs 2/3
  byte-identical with the capture.

## Publication

- Capture sha256:
  b5a6b149eefa21d3e0667dca216628d34a7e07753074e91827ceabdfd3b36e1a
  (raw stdout; 34 gate lines ALL PASS; 3 runs byte-identical,
  rc=0 each).
- (push details to be recorded after the push)
