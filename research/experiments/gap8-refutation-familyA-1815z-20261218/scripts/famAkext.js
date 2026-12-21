'use strict';
// Family A k-range extension: chunk [klo, khi], m <= 1e12. Same classification.
const { pointsOf, rungsOf, WDfast, squarefree, pellM4 } = require('./core.js');
const klo = Number(process.argv[2]), khi = Number(process.argv[3]);
const mmax = 1e12;
let nClasses = 0, nCE = 0;
for (let k = klo; k <= khi; k += 2) {
  const n = 4 * k * k + 1;
  let sf;
  try { sf = squarefree(n); } catch (e) { continue; }
  if (!sf) continue;
  const s = sf[0], a = sf[1];
  if (s % 8 !== 5) continue;
  const emax = Math.floor(mmax / (s * a));
  if (emax < 1) continue;
  let sols;
  try { sols = pellM4(s, emax); } catch (e) { continue; }
  for (const [w, e] of sols) {
    if (w <= 4 * k) continue;
    const m = s * a * e;
    if (m > mmax) continue;
    const c = 2 + 2 * k * w, H = w - 4 * k, b = w + 4 * k, sx = c - 4;
    let rungs;
    try { rungs = rungsOf(m); } catch (er) { continue; }
    if (rungs.get(c) !== H || rungs.get(sx) !== b) { console.error('STRUCTFAIL m=' + m); continue; }
    const beyond = [...rungs.keys()].filter(x => x > c).sort((p, q) => p - q);
    const pts = pointsOf(m);
    const [W, D] = WDfast(pts);
    const ce = ((W % 4) + 4) % 4 === 2 && D - W <= 6;
    nClasses++; if (ce) nCE++;
    console.log(JSON.stringify({ m, k, w, nrungs: rungs.size, nb: beyond.length, W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4, Weq2w: W === 2 * w, COUNTEREXAMPLE: ce }));
  }
}
console.log('chunk ' + klo + '-' + khi + ': classes=' + nClasses + ' CEs=' + nCE);
