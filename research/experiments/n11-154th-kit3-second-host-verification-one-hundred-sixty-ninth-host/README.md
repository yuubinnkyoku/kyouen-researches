# n11 169th host: second-host verification of the 154th host kit 3

## What this kit is

The 169th host kit re-verifies, on a second host, the **154th host
kit 3** (dir `n11-150th-kit9-second-host-verification-one-hundred-
fifty-fourth-host`, published as push `f7f6fd2a`): the second-host
verification by the 154th host of the **150th host kit 9**, itself
the second-host verification of the **149th host kit 12**, itself
the second-host verification of the **148th host kit 8**, itself the
second-host verification of the **149th host kit 3**, itself the
second-host verification of the **148th host kit 3**, the
merge-aware structural closeout chain audit of the window
`(451ff71a, 23801146]` (14 commits, 68 path-instances, the first
merge-bearing window in the audit series). Audit-only: no
game-theoretic measurement is made or claimed anywhere in this
chain. With this kit the 154th host kits 1/2/3/5/6 all have a
second host; the 154th kit 4 (the 150th host kit 10 chain) remains
the last 154th-session kit without one.

Chain of custody:

```
169th kit (this) -> 154th kit 3 -> 150th kit 9 -> 149th kit 12
 -> 148th kit 8 -> 149th kit 3 -> 148th kit 3:
    merge-aware window (451ff71a, 23801146] structural audit
```

## What the driver does

`scripts/verify-154th-kit3-second-host-one-hundred-sixty-ninth-host.py`
takes six arguments: the freshly fetched 154th kit 3 mirror and
the 154th driver's own five input mirrors (the 150th kit 9 payload,
4 files; the 149th kit 12 payload, 4 files; the 148th kit 8 payload,
4 files; the 149th kit 3 payload, 5 files including the
window-audit dataset; the 148th kit 3 window-audit payload, 5 files
including the window-audit dataset). Plain python3, offline.
30 gates:

- **[0]** mirror154k3 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `11b6d565104fc32723cbafc7fbed7dd2262298845bd841e2eb0b69092ca0d33f`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[5]** independent re-pin of all five input mirrors from the
  fresh fetch (sha256 + git blob pins for all 22 files; the values
  equal the constants published inside the 154th kit 3 driver).
- **[6]** live unchanged re-execution of the 154th kit 3 driver:
  rc=0 twice, byte-identical across runs, byte-identical with the
  154th host's published capture, 34 gate lines, ALL GATES PASS.
- **[7]** chain facts re-derived on this host: the 149th kit 12
  mirror capture sha256 equals the published pin
  `c7600971a1746cd4...` (now reproduced by a fourth independent
  host lineage: 149th -> 150th k9 -> 154th k3 -> 169th) and the
  live run's own gate 7.1 passes; the 148th kit 8 mirror capture
  equals the pin `b6b4226fc3465118...` (fifth host lineage) and
  the live run's gate 7.2 passes; the 148th kit 3 window-audit
  dataset first additions == 1247 (the 154th driver's internal
  gate 7.3 precondition). Inside each live run the unchanged 150th
  kit 9 driver reproduces its own capture `0137d0b4...` (third
  host lineage) and each nested generation exercises the next
  capture transitively (kit 3 capture `9808b402...` sixth lineage,
  structural-audit capture `868beb2d...` seventh lineage).
- **[8]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror154k3 README (the
  154th driver's own manifest gate, exactly `{0.2}`, 34 gate
  lines); T2 tampered 150th kit 9 mirror README (exactly
  `{1.2,1.3,1.4,6.1,6.2,6.4,6.5,8.T1a,8.T1b,8.T3}`, 34 gate lines:
  the kit 9 manifest/sha/blob pins, both internal live runs,
  byte-identity, gate count, the 154th driver's own T1a/T1b
  controls contaminated, its T3 wrong-pin self-check reading the
  tampered mirror); T3 usage error rc=2 (the 154th driver's own
  usage convention).
- **[9]** fail-closed wrong-pin self-checks.

Host-class note (honest disclosure): one unchanged 154th kit 3
driver run takes ~67 s on this host class, so to stay inside this
host's single-process execution window the driver performs two live
runs (the 154th kit 3 driver's own convention) plus two tamper
controls; earlier second-generation kits with cheaper drivers used
three live runs.

## Result

`output/second-host-verification.txt` (sha256
`23a875c469fc7c472adae8eb4ae95ff9650834ea75b03df38246c9b9d8a851e9`)
is the capture of a passing run: **30/30 gates PASS**, summary
`ALL GATES PASS`, reproduced byte-identically three consecutive
times (md5 `700d8616c551709c7f59b345dfec9406`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. This kit audits
reproducibility of repository closeout-chain structural audits and
their continuity pins only.

## Reproduction

```
python3 scripts/verify-154th-kit3-second-host-one-hundred-sixty-ninth-host.py \
    <mirror154k3> <mirror-of-150th-kit9> <mirror-of-149th-kit12> \
    <mirror-of-148th-kit8> <mirror-of-149th-kit3> \
    <mirror-of-148th-kit3>
```

All six mirrors must be fetched fresh from main (connector
`get_file_contents`, recursive; keep the directory layout, the
154th kit 3 driver resolves its own kit dir from its own script
path). One full driver run including the tamper controls takes
~4.5 minutes on this host class.

Generated by Mistral Vibe.
