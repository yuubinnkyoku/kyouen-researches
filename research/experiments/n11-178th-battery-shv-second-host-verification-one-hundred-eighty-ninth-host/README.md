# Second-host verification of the 180th host kit 1 (178th class-34948 battery SHV + race disclosure) (189th host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-178th-battery-second-host-verification-one-hundred-eightieth-host/`
(the 180th host kit 1, 7 files). That kit second-host-verified the
published 178th-host class-34948 segment 1181-1233 battery kit (67
manifest entries, commits edd3b647..7025cd06) and disclosed the
duplicate-driver race (pid 238 vs pid 438 on rows r1231-r1233) from
the pid-438 side. This kit re-verifies its mirror pins, its
unmodified driver reruns, its capture convention, the internal
consistency of its published comparison document, and re-derives the
178th battery's verdict-relevant claims from the published raws with
a parser written for this kit. Verification-only: no measurement, no
verdict consumption; the standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~12:5x-13:0xZ)

1. **Mirror fetch with zero manual transcription**: all 7 files of
   the 180th kit 1 and all 68 files of the 178th battery kit (67
   manifest entries + its MANIFEST-sha256 itself) were fetched from
   live main via the connector with per-file banner git blob sha1
   verification during fetch; all sha256s recomputed locally match
   the 178th kit's own MANIFEST-sha256 pins (67/67) — end-to-end
   transport integrity. All driver pins in this kit were generated
   programmatically from the fetched bytes (no hand transcription).
2. **Unmodified 180th-driver reruns**: the mirrored
   `verify-178th-battery-second-host-180th.py` ran 3 times against a
   staged copy of the mirrored 178th kit: rc=0, byte-identical, md5
   `66d092e827aec9a55946d6a1526cc6c2`, stdout 882 bytes.
3. **Capture convention verified**: the published
   `verify-gates-output.txt` (887 bytes) equals the rerun stdout
   plus exactly one trailing `rc=0` line — the same convention the
   188th host pinned for the 180th kit 3.
4. **Comparison-document consistency**: the published
   `second-host-verification.txt` cites three published sha256s
   (README.md, output/lane34948.log, output/raw-third.txt); each
   appears exactly once and matches the mirror-178 files byte-exact;
   its DIFFER blocks are exactly those 3 files and its summary
   arithmetic is 64+3=67. (The 64 "match" claims were against the
   180th host's own unpublished staging and are not reproducible
   here; this kit verifies what is checkable and discloses the
   rest — honest limits.)
5. **Independent re-derivation from the 178th raws** (parser written
   for this kit): MANIFEST 67 well-formed entries; results CSV rows
   exactly 1181..1233 with WIN=[1191], 52 LOSS, r1219 at the 30M
   cap, two-implementation agreement 53/53; verify report BAD=0
   with 53/53 measured; lane log race structure (3 driver banners
   719/238/438, 81 SKIP lines, no DONE line, clobber fragments,
   pinned tail); raw-third structure (107 lines, r1233 A
   nodes=8822744 wallS=25.19, r1219 15M-INDET probe + 30M A/B
   resolved at nodes=21095546); raw-gate-passes 216 replay lines in
   54 (row,cap) groups, ALL 4/4 node-exact on budget,result,nodes.

## Audit finding (verdict-neutral, gate-strength disclosure)

The published 180th kit 1 driver's G6 labels its check "r1231/
r1232/r1233 4/4 node-exact across both racing drivers", but its
comparison slice `l.split(",")[3:8]` covers only
[replay,id,stones,legal,is_or] — the nodes field (index 10) is
outside the slice, so the gate would pass even if the node counts
differed across passes. The underlying claim is TRUE (this kit's
stronger gate 5.6 re-derives 4/4 node-exactness on
budget,result,nodes for ALL 54 groups, including the raced rows,
and passes), but the published gate enforces less than its label.
This kit's tamper control T3 demonstrates the gap live: with
r1233-pp1 nodes tampered (7420733→7420734) in a staged copy, the
unmodified 180th driver still returns rc=0 with its md5 unchanged
(gates 3.1-3.3 of this kit PASS on the tampered input), while this
kit's sha pins (2.1, 2.2) and stronger re-derivation (5.6) fail
exactly as designed. No published data was harmed; the tamper is
in-memory/staged only.

## Result

**ALL 21 GATES PASS** (`output/second-host-verification-189.txt`,
3 runs byte-identical, rc=0). The 180th kit 1's verification of the
178th battery and its race disclosure are independently confirmed
on a second host, with one gate-strength finding recorded above.

## Verification kit

- `scripts/verify-180k1-second-host-189th.py <mirror-180k1-dir>
  <mirror-178-dir>`: 21 gates, offline, fail-closed. Both mirror
  dirs must be fetched fresh from live main by the running host. 3
  runs byte-identical, rc=0 (capture sha256
  `dbd7682cfa6a2c33e33543841df47e56f616af4f830bcea5448f0dc9d8a17b8c`,
  md5 `f9833c40d8c0668537c05d48d52bf9f3`, 2542 bytes).
- Own negative controls (measured before this README was pinned; all
  rc=1): T1 (mirror-180k1 README +1 byte, in-memory) fires
  {1.1, 1.2, 1.3}; T2 (mirror-180k1 verify-gates-output.txt +1 byte,
  in-memory) fires {1.1, 1.2, 1.3, 3.3}; T3 (staged raw-gate-passes
  r1233-pp1 nodes 7420733→7420734, the demonstration control) fires
  {2.1, 2.2, 5.6} while the 180th driver passes on the same tampered
  input; T4 (mirror-178 verify-report dropped) fail-closes at {0.4};
  T5 (cited README sha256 hex altered in the comparison document)
  fires {1.1, 1.2, 1.3, 4.1, 4.2}.

## Honest limits

- The mirror pins were re-derived from live main at this session's
  fetch time; the git blob sha comparison verifies content
  integrity of the fetched text end-to-end but does not re-derive
  shas from a git checkout on this host (no repo clone; standing
  disclosure).
- This kit does not re-run the 34948 battery searches and does not
  reproduce the 180th host's own staging (unpublished); the
  match=64/differ=3 staging comparison is verified only for its
  internal consistency and its three cited published sha256s.
- The 180th kit's own honest limits carry over unchanged.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit
performs no measurement; nodes/wall_s figures in the verified kits'
raws are df-pn bookkeeping owned by their respective lanes.
