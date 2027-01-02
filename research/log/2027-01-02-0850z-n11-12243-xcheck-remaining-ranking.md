# 2027-01-02 0850z: n11-12243 xcheck remaining-key ranking (0800z long-term lane, census note)

After xcheck batch 9 (b0fff588: 413619+349939+395741), 36 of the
63 measurement-complete n11-12243 battery keys remain un-xchecked.
This note publishes the full lightness ranking (published pp1 gate
nodes @15M, machine-read from the battery kit raws on main) so the
next xcheck lane does not have to re-fetch 36 gate files, plus one
structural observation.

## Next-lightest un-xchecked (pp1 nodes @15M ascending)

1. 414108 (7,183,193; legal 114)
2. 413812 (7,450,221; legal 107)
3. 367896 (7,462,686; legal 112)
4. 361029 (7,539,520; legal 111)
5. 410159 (7,696,063; legal 114)
6. 347118 (7,723,691; legal 112)
7. 412723 (8,073,489; legal 113)
8. 398966 (8,124,846; legal 110)
9. 411366 (8,147,404; legal 114)
10. 333227 (8,256,635; legal 109)
11. 403328 (8,432,144; legal 113)
12. 413366 (8,459,488; legal 115)
13. 274085 (8,554,228; legal 108)
14. 121686 (8,641,093; legal 102)
15. 342815 (8,949,798; legal 114)
16. 414381 (9,059,977; legal 106)
17. 255172 (9,360,591; legal 109)
18. 338143 (9,781,813; legal 114)
19. 414216 (9,923,607; legal 114)
20. 393825 (9,983,129; legal 112)
21. 353316 (10,021,031; legal 105)
22. 404691 (10,079,171; legal 111)
23. 412339 (10,165,240; legal 113)
24. 364405 (10,330,682; legal 109)
25. 389668 (10,387,490; legal 109)
26. 168321 (10,657,283; legal 108)
27. 407785 (10,711,185; legal 112)
28. 379876 (10,804,629; legal 112)
29. 408666 (11,441,464; legal 111)
30. 410779 (11,493,676; legal 114)
31. 148406 (12,562,631; legal 108)
32. 6721 (12,915,075; legal 104)
33. 371162 (14,085,772; legal 114)
34. 400585 (14,405,726; legal 111)
35. 374238 (14,869,700; legal 111)
36. 406808 (15,000,000 cap; legal 114)

All rows result=2 LOSS at 15M except 406808.

## Structural observation: 406808 is a 30M-battery archetype key

406808's published rows (machine-read from the battery kit raws,
done marker `KEY_DONE 406808 capres=30000000 res15=0`): pp1-pp4
@15M all INDET (result=0 at the 15M cap), b1-b4 @30M all LOSS(2)
node-exact at 16,177,569, third A/B @30M pair-identical result=2
(expansion 19,555,468 / ttHits 9,263,310 / ttOverwrites 15,361,164)
clean - no A30/B30 escalation. The same 30M-battery archetype as
the 12166 battery's 410665. An xcheck batch that assumes the
standard @15M archetype (batch 1-9 kit pattern) cannot take it
as-is: the gate xcheck must run the b1..b4 @30M battery rows
(g1-g4 @15M INDET can be skipped or run as a prefix) and the third
xcheck must run at the 30M resolving cap. It is also the heaviest
key of the remaining 36 (rank 36), so it can be left last.

## Suggested next batch (batch 10)

414108 + 413812 + 367896 (lightest trio, all standard @15M
archetype, same kit pattern as batches 1-9).

11x11 empty board UNKNOWN. This is a selection-priority note about
published measurement evidence, not a verdict. WIN/LOSS
adjudication is the chain owner's exclusive right.
