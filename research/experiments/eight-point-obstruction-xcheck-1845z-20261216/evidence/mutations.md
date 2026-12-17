# X2 — external mutation testing (1845z xcheck)

10 external mutations of `scripts/eight_point_obstruction.js` (sed-based, one
const / expression / literal each). Kill = at least one of the 7 checks FAILs.

| id | mutation | result | killed by |
| --- | --- | --- | --- |
| M1 | `CAP_NUM = 13452n` → `13453n` (cap upper bound corrupted) | **KILLED** | CHK-CROSS-K2539 (`cap = 2x K2539 upper chop bound`, 13453 ≠ 2·6726) |
| M2 | lemma EIGHT radius `2s²−4s+4` → `2s²−4s+5` | **KILLED** | CHK-EIGHT-ALGEBRA (`point (1,0) not on circle s=3`) |
| M3 | perimeter identity `4(s−2)+4√2` → `4(s−1)+4√2` | **KILLED** | CHK-EIGHT-PERIM (`perim identity s=3`) |
| M4 | solution count `cnt !== 8` → `cnt !== 7` | **KILLED** | CHK-EIGHT-ALGEBRA (`solution count s=3: 8 != 8`) |
| M5 | census filter `pts.length < 5` → `< 4` (m≥4 admitted) | **KILLED** | CHK-CENSUS-DEFICIT (`argmin corners=0: n=3 m=4 (expected n=4 m=8)`) |
| M6 | corner filter `>= 3` → `>= 4` | benign (no-op) | see below |
| M7 | K2539 sanity budget `−239` → `−238` | benign | see below |
| M8 | published string `279.363012389191` → `...392` | **KILLED** | CHK-CROSS-K2539 (string equality) |
| M9 | 2-corner closed form `6−2√5` → `6−2√5+0.01` | **KILLED** | CHK-CENSUS-DEFICIT (`argmin deficit corners=2: 1.5278… vs 1.5378…`) |
| M10 | band upper endpoint `Phi[70]` → `Phi[69]` in `dHi` | survived | sensitivity note (see below) |

## M6 is a structural no-op (with proof)

A circle through 3 board corners always passes through the 4th: any 3 corners
of the square board, say (0,0), (s,0), (0,s), determine the unique circle
through them, which is the circumcircle of the square (center (s/2,s/2),
radius² = s²/2) and contains (s,s). Hence no circle carries exactly 3 board
corners, `cornerPts.length >= 3` and `>= 4` are semantically identical, and
the mutation cannot change behavior (verified: m5total identical 7,966 and
all checks PASS under the mutation). The census corner classes are exactly
{0, 1, 2, 4}.

## M7 is benign (trivially implied)

The census sanity counts circles satisfying `Σ|v| ≤ 4(n−1) − 239/204`
(K2539 proven budget). Lowering the deficit constant 239 → 238 loosens the
budget; every circle that satisfies the 239-budget also satisfies the
238-budget, so the check still passes. This mirrors the K2539 kit's published
insensitivity band: d = 238/204 ≈ 1.1667 lies inside (0.637, 2.468] where the
threshold stays 71, so the mutation is within the documented benign band.

## M10 — sensitivity note (not an erratum)

`dHi = 276·10¹² − Phi[70]` feeds only two wide-margin inequalities
(`cap < d_hi`, `239/204 < d_hi`) and a display field. Corrupting the index to
`Phi[69]` leaves both inequalities true (d_hi becomes 8.298891400430 instead
of 2.467939505584) so no check fails; the corruption is visible only in the
`d_hi` output field of log.json. The original value is correct and is
redundantly derivable from the string-asserted `P_hi(70) = 273.532060494416`
(CHK-CROSS-K2539). Detection power for the band *endpoint* is therefore
weaker than for the band *membership*; the published band
(0.636987610809, 2.467939505584] itself is confirmed independently by XR-4
(exact recomputation from the independent P_lo/P_hi machinery, string match
on both endpoints).
