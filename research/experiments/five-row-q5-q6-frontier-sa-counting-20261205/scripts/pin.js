// pin.js: SA witness search with pinned stones (never moved). Tests structural hypotheses
// like "occupy both corners of the deficient row".
// Usage: node pin.js W M Q K PINSJSON SEED STEPS T0 [PROFJSON]
'use strict';
const { buildCensus } = require('./engine.js');
const { Search, mulberry32, moveOk } = require('./sa.js');

const [W, M, Q, K, pinsJson, seedVal, steps, T0, profJson] = process.argv.slice(2);
const w = +W, m = +M, q = +Q, k = +K;
const pins = JSON.parse(pinsJson).map(([x, y]) => y * m + x);
const pinSet = new Set(pins);

const cen = buildCensus(w, m, q);
const rng = mulberry32(+seedVal);
const S = new Search(cen);

// start: pins + random fill with row caps (each row <= q-1, min row <= q-2)
const rows = Array(w).fill(0);
for (const p of pins) rows[Math.floor(p / m)]++;
let rem = k - pins.length;
if (profJson) {
  const prof = JSON.parse(profJson);
  for (let y = 0; y < w; y++) {
    const pinInRow = pins.filter(p => Math.floor(p / m) === y).length;
    if (prof[y] < pinInRow) { console.log('profile below pin count'); process.exit(1); }
    rem -= prof[y] - pinInRow;
    rows[y] = prof[y];
  }
  if (rem !== 0) { console.log('profile sum mismatch, rem=' + rem); process.exit(1); }
} else {
  for (let tries = 0; tries < 10000 && rem > 0; tries++) {
    const y = Math.floor(rng() * w);
    if (rows[y] < q - 1) { rows[y]++; rem--; }
  }
  for (let y = 0; y < w && rem > 0; y++) { const a = Math.min(q - 1 - rows[y], rem); rows[y] += a; rem -= a; }
  if (rem > 0) { console.log('cannot place k stones under caps'); process.exit(1); }
  if (Math.min(...rows) > q - 2) {
    const y = Math.floor(rng() * w);
    if (rows[y] > pins.filter(p => Math.floor(p / m) === y).length) rows[y]--;
    else rows[(y + 1) % w]--;
  }
}
for (const p of pins) S.addStone(p);
for (let y = 0; y < w; y++) {
  const pinInRow = pins.filter(p => Math.floor(p / m) === y).length;
  const chosen = new Set();
  while (chosen.size < rows[y] - pinInRow) chosen.add(Math.floor(rng() * m));
  for (const x of chosen) { const c = y * m + x; if (!S.occ[c]) S.addStone(c); else { let xx = (x + 1) % m; while (S.occ[y * m + xx]) xx = (xx + 1) % m; S.addStone(y * m + xx); } }
}
S.recomputeAll();
console.log('pin start rows:', JSON.stringify(rows), 'E:', S.energy());

const { N } = cen;
let bestE = S.energy(), bestStones = Int32Array.from(S.stones);
for (let step = 0; step < +steps; step++) {
  let s = -1, e = -1;
  const pick = rng();
  if (S.unblockedEmpty > 0 && pick < 0.5) {
    for (let tries = 0; tries < 128; tries++) {
      const c = Math.floor(rng() * N);
      if (!S.occ[c] && S.blockedBy[c] === 0) {
        const cands = cen.cellCurves[c];
        const ci = cands[Math.floor(rng() * cands.length)];
        const pts = cen.curvePts[ci];
        const target = pts[Math.floor(rng() * pts.length)];
        if (!S.occ[target]) {
          const st = S.stones[Math.floor(rng() * S.stones.length)];
          if (!pinSet.has(st) && moveOk(S, st, target, q)) { s = st; e = target; break; }
        }
      }
    }
  } else if (S.violations > 0 && pick < 0.85) {
    for (let tries = 0; tries < 128; tries++) {
      const ci = Math.floor(rng() * cen.curves.length);
      if (S.cnt[ci] >= q) {
        const pts = cen.curvePts[ci];
        const from = pts[Math.floor(rng() * pts.length)];
        if (S.occ[from] && !pinSet.has(from)) {
          const to = Math.floor(rng() * N);
          if (moveOk(S, from, to, q)) { s = from; e = to; break; }
        }
      }
    }
  }
  if (s < 0) {
    for (let tries = 0; tries < 128; tries++) {
      const st = S.stones[Math.floor(rng() * S.stones.length)];
      if (pinSet.has(st)) continue;
      const to = Math.floor(rng() * N);
      if (moveOk(S, st, to, q)) { s = st; e = to; break; }
    }
  }
  if (s < 0) continue;
  const preE = S.energy();
  S.removeStone(s); S.addStone(e);
  const postE = S.energy();
  const dE = postE - preE;
  const Temp = Math.max(0.15, +T0 * (1 - step / +steps));
  if (dE <= 0 || rng() < Math.exp(-dE / Temp)) {
    if (postE < bestE) { bestE = postE; bestStones = Int32Array.from(S.stones); }
    if (postE === 0) {
      console.log('WITNESS ' + JSON.stringify(S.stones.map(c => [c % m, Math.floor(c / m)])));
      process.exit(0);
    }
  } else {
    S.removeStone(e); S.addStone(s);
  }
}
console.log(JSON.stringify({ found: false, bestE }));
if (bestE <= 3) console.log('BEST ' + JSON.stringify({ E: bestE, stones: Array.from(bestStones, c => [c % m, Math.floor(c / m)]) }));