MUT — external mutation testing (3/3 killed; scratch copies, published kit untouched)

Each mutation is a single-line edit of a scratch copy of scripts/circle_barbier_cap.js,
run with `node mN.js outN.json`. Detection = the mutated script's own checks report
allPass=false (rc stays 0; the script reports via log/allPass, exit code is not the signal).

eMUT-1 (budget constant inflation):
  change: `const PI_355_113 = R(355n, 113n);` -> `R(355n, 112n)`
  effect: B_NEW and B_OLD both inflate (~0.89%); threshold structure shifts
  killed by: CHK-CONSTS (B != 204835/46104), CHK-K2532-CROSS (182/184 no longer
  reproduced under inflated b_old), CHK-K2533-CROSS (116/118 no longer reproduced)
  allPass=false. Note: CHK-THRESH-P-BARBIER itself stays self-consistent (it does not
  pin n0=89), so the kill rides on the constant and cross checks — as designed.

eMUT-2 (primitive enumeration corruption):
  change: `if (igcd(x, y) !== 1) continue;`
          -> `if (igcd(x, y) !== 1 || (x === 1 && y === 0)) continue;`
  effect: the 2 axis vectors (+1,0)/(-1,0) drop from pvec; P(k) shrinks for k >= 1
  killed by: CHK-PRIM-ENUM (Mobius cross-check count mismatch), CHK-K2533-CROSS
  (116/118 shift under shrunken P)
  allPass=false.

eMUT-3 (census dedup corruption):
  change: circle key `uxN,uyN,dN,K` -> `uxN,uyN,dN` (K = r^2*dN^2 dropped:
          concentric circles merged)
  effect: distinct concentric circles collapse; per-n counts drop below published
  killed by: CHK-CENSUS-SMALL (per_n vs published 633,708 mismatch)
  allPass=false.

Interpretation: the kit's constant layer, primitive-table layer, cross-check layer and
census layer each detect their own corruption; the composite theorem check pins its
thresholds indirectly through the cross checks rather than a hardcoded n0, which the
eMUT-1 result makes explicit (recorded as an observation, not a defect).
