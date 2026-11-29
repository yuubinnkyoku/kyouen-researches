# 2026-11-29 n11 k21 415109 15M adoption premeasure INDEPENDENT VERIFICATION

Parallel-lineage race record and dual-construction independent
verification of the published k21 415109 15M canonical LOSS-row
adoption premeasure (commit 751f6449, script b454c244, log
research/log/2026-11-29-n11-k21-415109-15m-adoption-premeasure.md).
This session built the premeasure independently from the published
k20 template (commit 9834c621) BEFORE re-fetching main; the
re-fetch found the owner's parallel execution already publishing
the identical premeasure.  Per the single-owner rule no duplicate
premeasure is pushed; the independent verification below is
published instead.  Nothing is adopted and no verdict is consumed.

## Independent verification (all PASS)

(a) Hand-merge calibration 5/5 byte-exact on this host BEFORE the
SCEN merge: k15 head 54aaa796... + k16 increment row ->
a0aeb868..., k16 head + k17 increment row -> 5d4106a5..., k17
head + k18 increment row -> 0efa02ca..., k18 head + k19 increment
row -> eb147098..., k19 head + k20 increment row -> a6dfdd15...
(all five published head caches fetched from main and sha-verified
first; this extends the published premeasure's 4-item chain by
reproducing the k15->k16 link live as well).
(b) Independent SCEN construction: published BASE a6dfdd15...
(6,928 rows WIN 234 / LOSS 6,694) + the single published k21 row
s5verdict,1152921538966586401,0,5,2,3618190 -> candidate merged
head sha256 30db3ff380ad095f1b15272ad3eee460b6dd9defcff809e2415eecbe14c05001
(6,929 rows WIN 234 / LOSS 6,695) - BYTE-IDENTICAL to the
published premeasure's SCEN pin (independent construction, zero
deviation).
(c) Dual-construction script cross-check: this session's
independently authored 3-region byte-clone of the k20 refresh
(my scratch sha 86c9abfb...) and the published script b454c244...
have BYTE-IDENTICAL computation regions (machine-verified: the
post-docstring region of both files is identical; only the
independently written docstrings differ).  The published script
was fetched from commit 751f6449 and fresh-executed TWICE on this
host against the sha-verified SCEN: ALL outputs byte-identical
across both runs AND against this session's 3 earlier independent
runs - refresh-summary 934a4a8c..., closure-classes 2b0b65ea...,
per-root-coverage 804b1b30..., probe-worklist 5ed98a59...
(3,713,014 B) - matching the published premeasure's pinned output
shas exactly.
(d) Standing-anchor diff reproduced: published k20 adoption-reaudit
outputs (closure 2d27605c..., per-root 08da0fde...) fetched from
main and diffed against the SCEN outputs - EXACTLY ONE closure
cell changes (rank 1 class 12264 unknown_now 21 -> 20; 796 STAY,
zero membership/rank churn) and exactly ONE per-root reroute
(root5 2,853 -> 2,852; root3 5,431 unchanged).
(e) Owner union measured independently at the frozen graph
54f9c364: [12264, 12288, 12289, 30683], cost frames
21/103/105/112 -> 20/102/104/111, direct-superset frames
21/36/60/71 -> 20/35/59/70 (all four owners IMMEDIATE
direct-superset descendants; all three co-owners off-ladder) -
identical to the published premeasurement.  The measurement method
was calibrated FIRST by reproducing the published k20 measurement
byte-exactly (union [12264, 12284, 12285, 33304], cost frames
22/105/111/109 -> 21/104/110/108, direct frames 22/39/73/69 ->
21/38/72/68).

## Minor wording note (no computational impact)

The published premeasure log states the k21 increment insert
position as 767; the data fact in the SCEN bytes is 767 data rows
PRECEDing the inserted row, i.e. 1-based position 768 (the k20
premeasure's "insert position 647" used the 1-based convention:
646 rows precede the k20 row).  The published SCEN sha pin
30db3ff3... is byte-identical to this session's independent
construction, so this is an off-by-one wording slip in the owner
log only, disclosed here per the erratum precedent; no re-push of
the owner kit is requested.

## All other pre-registered deltas cross-checked identical

ZERO census flips (34,334/186/39/390), update8 resolved 314 ->
315 inside baseline with remaining_now 31,321 and win-hit group
set (40) and groups_free_now (131) unchanged, joint greedy 43,163
UNCHANGED (sixth consecutive zero-change), worklist 64,226 ->
64,225 with new head s5 415110 (key 1152921573326324769:0, legal
76, serving class 12264, class_unknown_now 20; second 415111
legal 87; third 415112 legal 88), inputs 6,928 -> 6,929 (LOSS
6,694 -> 6,695), cache_rows_in_universe 1,084 -> 1,085, known
universe 1,107 -> 1,108.

## Resume

The k21 adoption Part (declaration -> kit -> completion log) and
the adoption reaudit belong to the premeasure owner per the
single-owner rule; this session does not duplicate them.  The
next escalation row after a k21 adoption would be the new
worklist head s5 415110 (legal 76).  Before ANY further Part,
re-fetch latest main and check for the owner's adoption
declaration (hourly parallel-execution race).

## Claim status

NO verdict claimed or consumed; the standard 11x11 empty board,
all 19 central-reply roots, two-stone root {60,27}, third-move
pair {100,108} and every closure class (12264, 12288, 12289,
30683 and all co-owners included) remain UNKNOWN.  Nodes, wall_s
and all greedy/worklist arithmetic above are bookkeeping, never
verdicts.
