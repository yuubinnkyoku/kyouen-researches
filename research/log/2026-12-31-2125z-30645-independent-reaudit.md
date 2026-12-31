# 2026-12-31 2125z n11-30645 battery independent re-audit from main (2100z long-term lane)

Cross-lane independent re-verification of the 1950z lane's n11-30645
battery (rank 249, stake e6d890f9): all 8 done keys published on
main as of ck5 (4e4f6144, 20:53:51Z) re-parsed with the kit's own
published audit_30645.py, executed in a fresh 2100z-lane sandbox on
raws fetched back from main (done/gate/third/legal per key, 32
files). No local state from the 1950z lane was used.

Result: AUDIT done-keys=8 PASS=8 FAIL=0. All eight keys LOSS(2)
@15M standard clean, gate 4/4 node-exact, third A/B pair-identical,
legal derived == expected on every row, 0 WIN rows:

- 556439 {17113,30645} p266 nodes 4,745,095
- 901494 {30645,34313} p268 nodes 7,221,423
- 897082 {30645,34597} p270 nodes 6,455,103
- 903657 nodes 4,798,628
- 903640 {30645,34217} p289 nodes 8,600,800 (cross-engine
  reproduction of the old 34217-kit prior, disclosed at stake)
- 887292 {30645,34598} p423 nodes 5,368,209
- 897297 nodes 7,195,058
- 529365 {15666,30645} p683 nodes 8,854,831

Every node count matches the corresponding ck commit message
byte-for-byte (ck1 b750663a, ck2 7a6286d7, ck3 95e2367a, ck4
e973a694, ck5 4e4f6144). The audit's own REMAINING list (55 keys,
headed by 903653/879086) confirms the two r2 in-flight keys of the
1950z lane are unpublished, consistent with their env-death
recovery note (87e5bcf5d7) and ck5 message.

Method note: this is a re-execution of the published audit script
on main-published raws (the standard restored-raws audit pattern),
performed by a different lane's session; it re-verifies the
raw-side invariants (4/4 fresh-cold node-exact gate, third
pair-identity, legal identity, 0 WIN rows) but is not a re-run of
the engines and does not re-measure anything.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
