# n11 dup-pair cross-lane consistency audit (1515z, 2026-12-14)

Long-term-lane session (the 1455z reclaim session). Fleet-level
WIN/LOSS-conflict sweep over the entire knowledge-mount measurement
ledger: every duplicate-key group of the pinned probe worklist whose
members are measured is cross-checked for verdict agreement AND
node-exactness, plus a within-row multi-context agreement check over
ALL ledger rows (rows measured in more than one context: gate-only
lane vs full lane, esc/indef battery vs lane, side kit vs lane,
completion-kit gap battery vs lane).

## Result (DUPAUDIT_OK, 0 conflicts)

- worklist dup groups: 3,597 (63,758 rows, 59,962 unique keys —
  reproduces the 1250z dup-horizon census exactly)
- knowledge-mount ledger rows with measurements: 2,886
  (dirs walked 2,953; sources: lane outputs, side-kit banks, esc and
  indef-100M batteries, completion-kit gap batteries)
- rows measured in >1 context (within-row checked): 52 —
  all agree; 8 of them have one decisive and one INDET context
  (different caps: cap-consistent, not comparable, no conflict)
- dup groups with >=2 decisive members (cross-checked): 98
  - verdict agree 98/98 (67 LOSS-form, 31 WIN-form)
  - gate node-exact agree 98/98
  - third node-exact agree 84/84 (groups with >=2 third measurements)
- partial groups (exactly 1 decisive member; pin obligation pending
  for the partner): 226
- unmeasured groups: 3,273
- **CONFLICTS: 0** (no WIN/LOSS conflict, no node mismatch anywhere)

## Scope and limitations (disclosed)

- Ledger source is the knowledge mount ONLY (r<row>.done /
  r<row>.third.done convention). Measurements that exist only in
  published kits on main but not on the mount (e.g. host-era kits
  whose raws were not banked) are outside this ledger; such rows
  count as unmeasured here. This undercounts coverage but cannot
  create false agreement.
- INDET measurements are cap-dependent and are never compared across
  caps; a decisive-vs-INDET pair is reported as consistent-pending.
- The three running lanes (4725/6239/8247) keep adding measurements;
  this audit is a snapshot at 2026-12-14 ~15:13Z (r2353 gate, r2452,
  r2567 in flight). Re-run to refresh.
- verdicts are NOT consumed by this audit; all rows remain
  adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
  Standard 11x11 empty board remains UNKNOWN.

## Reproduction

- `python3 scripts/dump_ledger.py output/ledger.json` — walks the
  knowledge mount (slow over FUSE, ~16 min this run), writes the
  ledger. The ledger snapshot of this audit is NOT republished in
  the kit (422 KB, kit convention for large derived intermediates):
  sha256 pin `90d9de90a3b154afe5671fa4f9323336b78248ef5a8b2fa80712c7b33015196b` (422,348 bytes). The
  committed report/groups JSON are byte-exact re-derivations from it
  (repro diff clean), so the audit conclusion does not depend on
  republishing the ledger.
- `python3 scripts/analyze_ledger.py output/ledger.json
  output/dup-audit-report.txt output/dup-audit-groups.json` — pure
  re-derivation from the ledger + pinned worklist; verified
  byte-identical on re-run (repro/ diff clean).
- The analyze step is fully deterministic and self-contained; the
  report and groups JSON committed here are the byte-exact outputs.

## DOC-NOTE addendum (same session, ~15:25Z): the 226 "partial" groups decomposed

Post-publication decomposition of the 226 partial groups
(output/pin-horizon.json, machine-derived from the same ledger +
worklist):

- 18 groups: partner rows all in 1..544 (host-era range; ledgers
  published on main in host-era kits, not banked on the mount).
  These are NOT new pin obligations — a subset was historically
  cross-verified (e.g. r2317==r350 CORROBORATED 1105z, r7027==r351
  side kit 2384c995). "Pin pending" in the report is
  mount-ledger-relative phrasing, not an absolute claim.
- 208 groups / 220 partner rows in 154 distinct classes beyond row
  544: genuine future pin obligations under the mount ledger (each
  partner row, when its class lane eventually measures it, must
  reproduce the already-measured side's verdict AND node counts
  exactly; WIN/LOSS conflict must be flagged at assembly).

**New enumeration finding**: class 9211 (the class holding the two
known forward pins r3627==r2468 and r2580==r3646) has a THIRD
backward pin, r3625==r1416 (key 6341068344057135104:65536, legal 84;
r1416 measured by the 167th-class5160 lane: WIN(1) gate
@4,005,442 15M + third pair 1 @4,619,627). No lane README or
pincheck script records it (machine-checked: this audit is the first
enumeration). The future class-9211 lane's pincheck must include
all three: r3625, r3627, r3646.
