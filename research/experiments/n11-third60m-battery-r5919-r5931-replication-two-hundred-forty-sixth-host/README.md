# n11 third-60M replication battery: r5919 + r5931 (246th host kit, 2026-12-09)

Closeout of the acc00d42-preregistered r5919/r5931 third-60M battery
(class-14170 segment, 178th lane third-INDET rows x2), completed and
published as an INDEPENDENT REPLICATION of results that were already
published on main by the 237th and 239th host kits.

## Honest duplication disclosure (read first)

The prereg `acc00d42` (23:17:34Z, pushed BEFORE launch, by the
22:49Z owner session of the 14170 lane per claim 46b7c60b) was
written on a stale premise: it states the two rows are unresolved
("60M battery pending"), but main already carried their full
resolutions at prereg time:

- r5919: 237th host kit (`59b7128c`, 18:54:26Z) - third WIN(1)
  @30,483,305, A/B node-identical (wall 202.10/194.72), clean.
- r5931: 239th host kit (`69f265d7`, 19:46:34Z) - third WIN(1)
  @31,921,560, A/B node-identical (wall 90.22/88.36), clean.

The prereg session's main check missed both kits (the 23:16Z preverify
`8da547d8` likewise lists both rows as "60M battery pending"). The
battery was therefore redundant work. Rather than discard it, this
kit completes it (r5931 B side, the only side the ~23:44Z hosting-env
death left unfinished) and publishes the full raw set as a clean
two-generation replication: every completed side is node-identical
(fields 1-8,10-, wallS excluded) to the corresponding published
237th/239th kit output - a free third and fourth independent 60M
confirmation of both rows. The process lesson is recorded in the
closeout log: before writing any escalation prereg, re-check main
for an already-published resolution of the same row (the 237th/239th
kits were 4-5 hours old and directly on main).

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (published) | published kit (identical) |
|-----|-------|-----|-------|-------------------|----------------------|---------------------------|
| r5919 | 14170 | 1152921504606847009:68719476738 | 97 | result=1 @30,483,305, clean | result=1 @24,981,947 | 237th (59b7128c) |
| r5931 | 14170 | 1152921504606851104:68719476738 | 104 | result=1 @31,921,560, clean | result=1 @26,656,768 | 239th (69f265d7) |

Both A/B pairs are node-identical on fields 1-8,10- (wallS excluded:
r5919 545.94 A / 481.85 B; r5931 542.62 A / 573.91 B); both rows resolve within the 60M budget (status clean). The
battery ran under a 4-driver CPU-sharing host, so wallS is ~2.7-6x
the published kits' walls; node counts are load-independent and
match the published kits exactly (ttOverwrites included:
26,289,001 for r5919, 27,727,256 for r5931).

Two-implementation agreement holds on both rows: the third
implementation corroborates the published gate WIN verdicts
(r5919 gate WIN(1) @24,981,947 @30M; r5931 gate WIN(1) @26,656,768
@30M), consistent with the r1016/r2746/r1564/r1399/r5919/r5931
escalation family pattern (third ~1.2x gate nodes).

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; `scripts/third_impl.js` byte-exact copy of the 237th
  kit's pinned copy, sha-verified after copy), run as
  `node third_impl.js --lo=<lo> --hi=<hi> --stones=5 --legal=<legal>
  --row=<row> --cap=60000000` per side (independent A/B runs).
- Driver `scripts/third60m_r5919_r5931.sh` (this kit's byte-exact
  completion driver; the prior generation's launch script was
  identical in effect per the prereg and battery.log). Resume-safe
  per-side SKIP guard (a side whose output already carries a
  `^third,` verdict line is skipped, not re-run).
- Two generations, honestly recorded:
  - gen-1 (prereg acc00d42, owner session): BATTERY_START
    2026-12-08 23:17:49Z pid 1057; r5919 A done 23:26:59Z, r5919 B
    done 23:35:02Z, r5931 A done 23:44:07Z; hosting env died ~23:44Z
    with r5931 B in flight (0-byte output, discarded by the SKIP
    guard's verdict-line check).
  - gen-2 (this session, reclaim claim 04f5c9e1 pushed BEFORE
    relaunch): BATTERY_RESUME 2026-12-09 00:09:44Z pid 936; 3 SKIP
    lines; r5931 B run to completion; summary + BATTERY_END.
- Row facts from the pinned probe worklist (sha
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
  key/legal verified against the 14170 lane facts file and the
  published preverify 8da547d8.
- Outputs on the knowledge mount at `_r5919-r5931-third60m-battery/`
  (byte-exact copies in this kit's `output/`); the 14170 lane dir
  was not touched by this battery.

## Verification

`scripts/verify-third60m-246th.py` re-derives everything from this
kit's files alone (V1-V6 + engine pin, deterministic): line
well-formedness and facts agreement, A/B pair node-identity,
verdict/nodes/status gates, cross-kit node-identity vs the published
237th/239th raws (pinned expected strings fetched from latest main
at kit-build time), benign-stderr sidecars, and battery.log
two-generation consistency (single START, single RESUME, single END,
3 SKIP lines, 4 done lines). Raw transcripts in `output/`.

## Incidents (honest record)

1. The duplication itself (disclosed above): prereg acc00d42 was
   written after the 237th/239th resolutions were already on main.
   No verdict, pin, or row state is affected; the published kits
   remain the resolution of record for both rows, and this kit is
   a replication only.
2. Gen-1 hosting-env death ~23:44Z left r5931 B in flight; the 0-byte
   partial was superseded by the gen-2 run (the SKIP guard checks
   for a verdict line, not mere existence, so the partial was
   correctly re-run rather than skipped).
3. Concurrent sessions: this host also runs the four lane drivers
   14161/14168/14170/14171 (reclaim 04f5c9e1, relaunched 00:09Z,
   nice 19); the battery ran at the same nice level. WallS is
   excluded from every identity gate; node counts are
   load-independent.

## Ordinal record (honest)

The 246th host-kit ordinal is claimed by this kit's push. At this
kit's push, the highest published host ordinal is the 245th
(923a8882, r2746 third-60M battery); host ordinals were re-checked
against latest main immediately before the push.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (14170
included) remain UNKNOWN at every point. No verdict is consumed;
both rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping, not win/loss distance. check.py/build.py not run (no
repo checkout on this host; standing disclosure).
