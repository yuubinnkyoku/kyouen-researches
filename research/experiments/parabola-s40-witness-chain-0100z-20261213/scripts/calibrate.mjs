// calibrate.mjs — reproduce published maxSat values for all 15 chain witnesses
// + structure stats of the top witness on the n=40 board.
import { readFileSync } from 'fs';
import { safe, maxSat, covers, uncovered, tripleSums } from './core.mjs';

const seeds = JSON.parse(readFileSync('./seeds.json', 'utf8'));
let bad = 0;
for (const w of seeds.published_witnesses) {
  const ms = maxSat(w.t);
  const ok = ms === w.maxSat_pub;
  if (!ok) bad++;
  console.log(`${ok ? 'OK ' : 'BAD'} ${w.tag} maxSat=${ms} pub=${w.maxSat_pub} safe=${safe(w.t)}`);
}
for (const w of seeds.greedy_witnesses) {
  const ms = maxSat(w.t);
  console.log(`INFO ${w.tag} maxSat=${ms} safe=${safe(w.t)}`);
}

// structure of the maxSat=39 witness on the n=40 board
const T = seeds.published_witnesses.find(w => w.tag === 's3_39').t;
console.log('\n--- structure of s3_39 on board 40 ---');
console.log('uncovered on 40:', JSON.stringify(uncovered(T, 40)));
const S = tripleSums(T);
let inWin = 0;
for (const v of S) if (v >= -40 && v <= 40) inWin++;
console.log(`triple-sum values: ${S.size} distinct, ${inWin} within [-40,40]`);
// how many triples produce in-window sums; spare structure
const triples = [];
for (let a = 0; a < 8; a++) for (let b = a+1; b < 9; b++) for (let c = b+1; c < 10; c++)
  triples.push([T[a], T[b], T[c]]);
const inWinT = triples.filter(x => { const s = x[0]+x[1]+x[2]; return s >= -40 && s <= 40; });
console.log(`triples: ${triples.length}, in-window-sum triples: ${inWinT.length}`);
// which values in window are hit and multiplicity
const mult = new Map();
for (const x of triples) { const s = x[0]+x[1]+x[2]; if (s>=-40&&s<=40) mult.set(s, (mult.get(s)||0)+1); }
const need = [];
for (let p = -40; p <= 40; p++) if (!T.includes(p)) need.push(-p);
const missing = need.filter(v => !mult.has(v));
console.log('exterior needed:', need.length, 'missing:', JSON.stringify(missing));
const spares = [...mult.entries()].filter(([v,m]) => m >= 2).length;
console.log('values with >=2 triples (spares):', spares, 'single-coverage values:', [...mult.values()].filter(m=>m===1).length);
console.log(bad === 0 ? '\nCALIBRATION OK' : `\nCALIBRATION BAD=${bad}`);
