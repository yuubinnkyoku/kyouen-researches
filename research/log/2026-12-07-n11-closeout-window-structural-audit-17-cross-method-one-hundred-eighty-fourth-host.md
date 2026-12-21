# n11 184th host: audit-17 cross-method verification of the 182nd publish + version-pin layer + connector pinning pitfall disclosure

Closeout window structural audit 17, cross-method layer. The 182nd
host (f3ac471e, 12:00:51Z) published the 20-commit window
(fb394c58, 2a6e821a] audit with a correctly `sha`-pinned census
(199/199 git blob sha1 exact, 185/185 added line counts, 29 gates,
md5 ed2d57a1). This host (184th; the 183rd host cf83b256 independently performed second-host verification of the 182nd kit) adds three verification layers,
all machine-checked (55 gates, 3 runs byte-identical md5 cbc0730d,
8 tamper controls all rc=1):

1. **Second-host verification of the 182nd kit**: their published
   driver re-run on their published dataset reproduces their
   published capture byte-identically (3 runs); their tamper T1-T5
   fire exactly their claimed gate sets.
2. **Cross-method agreement, 0 disagreements**: this host's
   content reconstruction from immutable commit patches
   (get_commit full_patch; 173/179 added byte-exact + 11 patch
   chains covering the 6 added-then-modified exceptions and all 14
   modified records, bases cross-anchored to the published audit-16
   dataset of the 179th host and its 181st-host re-derivation)
   versus the 182nd's sha-pinned fetch census: 179/179 added +
   14/14 modified versions + 6/6 bases agree; sub-window totals and
   per-commit stats/date/message agree 19/19.
3. **Connector pinning pitfall disclosed and repaired**:
   get_file_contents has no `branch` parameter; out-of-schema
   arguments are silently ignored and fetches return default-branch
   HEAD content. The 180th session's 184 census fetches were
   effectively unpinned (transport integrity held, version pinning
   did not). Correct parameter: `sha` (validated live at
   ad7b1e79/c8e6ee15 against the published audit-16 blobs). Every
   census record was re-verified against commit patches; the
   sub-window dataset ships with the full version_pin layer.

Also disclosed: this host's own full-sha transcription error
(5ad8fdac ...c902 vs live ...c901), caught by the cross-check
against the 182nd dataset, corrected before publish; lesson: capture
full commit shas programmatically, never hand-transcribe.

Audit-only: verdicts NOT consumed; standard 11x11 empty board,
19 roots, two-stone root {60,27}, third move {100,108}, all closure
classes remain UNKNOWN at every point. All lane rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner only.
