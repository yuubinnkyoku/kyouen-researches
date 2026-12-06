// Independent verification, FIXED modular arithmetic (proper non-negative mod).
function sqSet(M) { const s = new Set(); for (let x = 0; x < M; x++) s.add((x*x) % M); return s; }
function mod(n, M) { return ((n % M) + M) % M; }
function maxhits(M, W) {
  const SQ = sqSet(M);
  let best = -1, br = 0, bc = 0;
  for (let R = 0; R < M; R++) {
    for (let c = 0; c < M; c++) {
      let n = 0;
      for (let k = 0; k < W; k++) { const v = (c + 2*k) % M; if (SQ.has(mod(R - v*v, M))) n++; }
      if (n > best) { best = n; br = R; bc = c; }
    }
  }
  return [best, br, bc];
}
const targets = [
  // curated hunt key values (Python hunt.py is the reference)
  [441, 16, 8], [693, 16, 8], [63, 16, 9],
  [441, 17, 9], [441, 18, 9], [63, 17, 10], [63, 18, 10],
  [63, 19, 10], [63, 20, 10], [441, 19, 10], [441, 20, 10],
  // regression: the original 24 published values (M<=63, safe zone but re-check with fixed mod)
  [9,5,4],[9,6,4],[9,7,5],[7,7,5],[7,8,6],[9,8,6],[11,8,6],[9,9,6],
  [63,10,6],[99,10,6],[126,10,6],[9,10,7],[11,11,7],[63,11,7],[9,12,8],[11,12,8],
  [49,13,8],[63,13,8],[49,14,8],[63,14,8],[63,15,8],[63,16,9],[63,17,10],[63,18,10],
];
let allOk = true;
for (const [M, W, exp] of targets) {
  const [got, r, c] = maxhits(M, W);
  const ok = got === exp;
  if (!ok) allOk = false;
  console.log((ok ? 'OK  ' : 'FAIL') + ` M=${M} W=${W} maxhits=${got} expected=${exp} (R=${r}, c=${c})`);
}
console.log(allOk ? 'ALL FIXED-MOD CHECKS PASS' : 'MISMATCH');
