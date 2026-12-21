# Third-party xcheck addendum of `2d-strip-embed-1520z-20261212` (K2202) — 1530z lane

Complementary addendum to the third-party xcheck kit
`2d-strip-embed-1520z-thirdparty-xcheck-1545z-20261212` (1545z lane,
15:41Z), which already covers X1 transport pins, X2 verify_witness
byte-exactness, X3 third-predicate witness verification, X4 tight boxes,
X5 frontier witnesses, X6 the 83-face closure, and the embed_gen.py
reproducibility gap (21 vs 83 faces). This 1530z-lane session performed an
independent verification in parallel (~15:35-15:50Z), detected the 1545z
kit pre-push, and publishes only the axes that are **new** plus its
corroborating results. No part was coordinated with either lane.

## New axes (not in the 1545z kit)

### A1 — README/item prose erratum: extras2 a=32 is NOT square

The kit README (main result 1) and the K2202 item state
「他の extras 証人（a=15..40）とチェーン a=8,9 は正方形のまま」.
The kit's own `output/bbox_report.txt` — and this recheck's independent
dihedral computation — show **extras2 a=32 T=49 has tight box
(31,32)/(32,31)**, contradicting that prose.

**No claimed bound is affected**: cap(31,32) ≥ 49 is already implied by
extras a=31 (31×31, T=49) via source-board embedding, and the face lies
outside the audit range (7≤w≤17). Suggested prose fix: 「a=16 は 15×16・
a=32 は 31×32（いずれも新下限なし）・他は正方形」.

### A2 — completeness: the 83-face list is NOT an undercount

The 1520z kit carries no point sets for the 6 baseline witnesses
((7,7)@14, (7,9)@16, (7,12)@18, (8,8)@15, (8,9)@17, (9,9)@16), so a
remaining question is whether their own tight boxes would add improved
faces the 83-list misses. This addendum fetches the two non-trivial ones
— (7,9)@16 and (7,12)@18 from `2d-a7-row-precision-20261212/output/` —
and computes all six tight boxes:

- (7,7)@14 → (7,7) ・ (7,9)@16 → (7,9)/(9,7) ・ (7,12)@18 → (7,12)/(12,7)
- (8,8)@15 → (8,8) ・ (8,9)@17 → (8,9)/(9,8) ・ (9,9)@16 → (9,9)

**All six are source-board-sized** (no tighter box), so adding them to the
box closure yields **zero** additional improved faces: the 83-face list is
complete with respect to every published witness that has a point set.
(X3c in the transcript; the closure with all 42 witnesses' boxes equals
the closure with the 36.)

### A3 — input reconstruction record: 40/40 pins

The kit's unpublished input `witnesses.json` is fully reconstructible from
published kits, with every input byte-verified against its source kit's
MANIFEST-sha256 (40 files: 10 chain + 26 extras + 4 baseline pub
witnesses; `input_pins.txt`). Group split (extras a=15..25 / extras2
a=26..40) follows the order in the kit's own `bbox_report.txt`.

### A4 — published bbox_analyze.py rerun is byte-identical

Rerunning the published `bbox_analyze.py` on the reconstructed inputs
reproduces `output/bbox_report.txt` **byte-identically** (`cmp` clean;
`rerun_bbox_report.txt`). So the per-witness box table and the 36/36
verification line are fully self-reproducing from published sources
(unlike embed_gen.py — the gap the 1545z kit records, which this addendum
independently confirms: its rerun (`rerun_embed_gen.txt`) also lists only
21 faces, and an independent full-propagation closure reproduces the 83
faces field-identically, matching the 1545z X6 result).

## Corroborating axes (independent implementations, same conclusions as 1545z)

- **36 witnesses, 0 forbidden quads** under a **Bareiss fraction-free
  elimination** predicate — a fourth predicate family (kit: cofactor det4;
  engines: Ptolemy; 1545z: Fraction circumcircle; this addendum: Bareiss),
  code-shared with none of them. Predicate sanity 5/5.
- **Tight boxes 36/36 match `boxes.json`** (own sign/swap dihedral routine).
- **83-face closure reproduced field-identically** (own full-propagation
  closure; faces, newLower, baseline, source, box all equal; no extra or
  missing face).
- **8 frontier witnesses regenerated** from source witnesses (identity
  dihedral + translation), Bareiss-verified, and matching the kit's
  `verify_witness.py` rerun output field-for-field (8/8 WITNESS-OK).
- README frontier table, strip growth laws, 83 count, (9,10) note: all
  consistent.

**XCHECK_SE_OK=20 BAD=0** (transcript: `xcheck_se_run.txt`).

## Files

* `xcheck_se.py` — independent checker (Bareiss predicate, own dihedral
  routine, own closure, frontier regeneration; run from this directory
  with `witnesses/` inputs per `input_pins.txt`).
* `xcheck_se_run.txt` — transcript (XCHECK_SE_OK=20 BAD=0).
* `rerun_bbox_report.txt` — published bbox_analyze.py rerun (byte-identical
  to the kit's output).
* `rerun_embed_gen.txt` — published embed_gen.py rerun (21 faces; confirms
  the 1545z reproducibility-gap finding).
* `input_pins.txt` — 40/40 input sha256 pins vs source kits (A3).
* `MANIFEST` — sha256 of every file above.

## Epistemic state

- All K2202 claims are constructive lower bounds; no UNSAT run involved,
  none re-run here. Upper-bound citations (K2199, K2159 Lemma S) not
  re-verified in this addendum.
- **11×11 empty-board game-theoretic value remains UNKNOWN.** No verdicts
  consumed; WIN/LOSS rulings are the chain owner's exclusive prerogative.
- check.py/build.py not run (no repo checkout; customary disclosure).
- Finite computations are not promoted to proofs of unbounded statements.
