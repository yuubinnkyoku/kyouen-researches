# 2026-12-07 n11 178th-battery SHV second-host verification (189th host, nominal)

## Summary

Second-host verification of the 180th host kit 1
(`n11-178th-battery-second-host-verification-one-hundred-eightieth-host`,
7 files), which itself second-host-verified the published 178th-host
class-34948 segment 1181-1233 battery kit (67 manifest entries) and
disclosed the duplicate-driver race (pid 238 vs pid 438 on rows
r1231-r1233) from the pid-438 side. Third SHV-of-SHV in the n11
chain. Published as
`research/experiments/n11-178th-battery-shv-second-host-verification-one-hundred-eighty-ninth-host/`
(README.md, MANIFEST-sha256, session-log.md,
scripts/verify-180k1-second-host-189th.py,
output/second-host-verification-189.txt).

## What was verified (all offline against main-fetched mirrors)

1. Mirror payload: 7/7 files of the 180th kit 1 and 68/68 files of
   the 178th battery kit (67 manifest entries + its MANIFEST itself)
   fetched banner-sha-verified from live main; MANIFEST re-hash
   67/67; git blob sha1 recomputed locally 75/75 across both
   mirrors.
2. Unmodified 180th driver: 3 staged reruns rc=0, byte-identical,
   md5 66d092e827aec9a55946d6a1526cc6c2, stdout 882 bytes; published
   verify-gates-output.txt == stdout + one trailing "rc=0" line
   (capture convention, same as the 180th kit 3).
3. Comparison-document consistency: the 3 cited published sha256s
   match the mirror byte-exact, DIFFER blocks are exactly those 3
   files, summary arithmetic 64+3=67; the staging-side match=64
   claims are disclosed as non-reproducible (unpublished staging).
4. Independent re-derivation from the 178th raws: MANIFEST 67
   well-formed; results CSV rows 1181..1233, WIN=[1191], 52 LOSS,
   r1219 30M, two-impl 53/53; verify report BAD=0; lane log 3
   banners/81 SKIPs/no DONE/clobber fragments/pinned tail;
   raw-third 107 lines with r1233 A nodes=8822744 wallS=25.19 and
   r1219 15M-INDET + 30M-resolved structure; raw-gate-passes 216
   replay lines, ALL 54 groups 4/4 node-exact on
   budget,result,nodes.

## Audit finding (verdict-neutral)

The published 180th kit 1 driver's G6 labels its check "4/4
node-exact" but its slice [3:8] covers only
[replay,id,stones,legal,is_or] and excludes the nodes field (index
10): the gate would pass even if node counts differed. The
underlying claim is TRUE (all 54 groups re-verified node-exact by
this kit's stronger gate 5.6), but the published gate enforces less
than its label. Tamper control T3 demonstrates the gap live: on a
staged nodes-tampered raw-gate-passes.txt (r1233 pp1 7420733→7420734)
the unmodified 180th driver still returns rc=0 md5-unchanged, while
this kit's gates 2.1/2.2/5.6 fire exactly as designed.

## Result

21-gate driver ALL PASS, 3 runs byte-identical rc=0 (capture sha256
dbd7682cfa6a2c33e33543841df47e56f616af4f830bcea5448f0dc9d8a17b8c).
Own tamper controls: T1 {1.1,1.2,1.3}, T2 {1.1,1.2,1.3,3.3}, T3
{2.1,2.2,5.6} (demonstration: 180th driver passes tampered input),
T4 {0.4} fail-closed, T5 {1.1,1.2,1.3,4.1,4.2}, all rc=1.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes UNKNOWN at
all times. No verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. No
measurement made; nodes/wall_s are df-pn bookkeeping owned by their
lanes.
