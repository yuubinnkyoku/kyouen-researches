'use strict';
// y3-closed core violations vs window: all "b>=kh" violations should have F < 2k (outside window).
// Also: within window F>=2k, expect 0 violations of (i)-(iv),(vi), and record t+b>=kh cases.
const { isqrtN } = require('./ksmall-lib.js');
const { factorBig } = require('./lib-extra.js');

function famJSolutions(j, h) {
  const k = j * h + 1;
  const R = k * k + (k - 1) * (k - 1);
  const N = BigInt(k) * BigInt(R);
  const fac = factorBig(N);
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let x = 0; x <= e; x++) rec(i + 1, d * p ** BigInt(x));
  })(0, 1n);
  const out = [];
  for (const F of divs) {
    if (F < BigInt(k)) continue;
    const G = N / F;
    if (G < F) continue;
    if ((F - BigInt(k)) % BigInt(j) !== 0n) continue;
    if ((G - BigInt(k)) % BigInt(j) !== 0n) continue;
    const t = Number((F - BigInt(k)) / BigInt(j));
    const b = Number((G - BigInt(k)) / BigInt(j));
    if (t < 1 || b < 1) continue;
    out.push({ F, t, b });
  }
  return out;
}

const JMAX = Number(process.argv[2] || 8);
const HMAX = Number(process.argv[3] || 240);
const res = { parSols: 0, inWin: 0, outWin: 0,
  coreViol: [],           // (i)(ii)(iii)(vi) violations anywhere
  bGEkhInWin: [],         // b>=kh inside window (should be empty)
  bGEkhOutWinFGE2k: [],   // b>=kh outside window but F>=2k (would refute auto claim)
  tbGEkhInWin: [],        // t+b>=kh inside window
  tbGEkhInWinJ1: 0 };
for (let j = 1; j <= JMAX; j++) {
  for (let h = 4; h <= HMAX; h++) {
    const k = j * h + 1;
    for (const s of famJSolutions(j, h)) {
      if ((s.t - s.b) % 2 !== 0) continue;
      res.parSols++;
      const { t, b, F } = s;
      const inWin = F >= 2n * BigInt(k);
      if (inWin) res.inWin++; else res.outWin++;
      const P = BigInt(t) * BigInt(b);
      let core = null;
      if (P % BigInt(k) !== 0n) core = 'k-does-not-divide-tb';
      else {
        const m = P / BigInt(k), n = 2n * BigInt(k) * BigInt(h * h);
        const U = BigInt(t + h) * BigInt(b + h);
        if (m + n !== U) core = 'MN-identity';
        else {
          const disc = U * U - 8n * BigInt(h * h) * P;
          const sabs = (n > m) ? (n - m) : (m - n);
          const sq = isqrtN(disc);
          if (sq * sq !== disc || sq !== sabs) core = 'disc-square';
          else {
            const A1 = P + BigInt(h * h);
            const y2 = BigInt((b + t) / 2);
            const y3cfm = BigInt(k) * BigInt(h) - y2;
            const base = P + BigInt(h * h) - BigInt(h) * BigInt(BigInt(t) + BigInt(b));
            const numP = base + sabs, numM = base - sabs;
            let cfmFound = false;
            if (numP % BigInt(4 * h) === 0n && numP / BigInt(4 * h) === y3cfm) cfmFound = true;
            if (numM % BigInt(4 * h) === 0n && numM / BigInt(4 * h) === y3cfm) cfmFound = true;
            if (!cfmFound) core = 'y3-closed-not-found';
            else {
              const A3cfm = A1 - 2n * BigInt(k) * BigInt(h * h);
              // other branch value check
              const vals = [];
              if (numP % BigInt(4 * h) === 0n) vals.push(numP / BigInt(4 * h));
              if (numM % BigInt(4 * h) === 0n) vals.push(numM / BigInt(4 * h));
              for (const v of vals) {
                if (v === y3cfm) continue;
                if (A3cfm % (2n * BigInt(h)) !== 0n || v !== A3cfm / (2n * BigInt(h))) core = 'other-branch-not-A3/2h';
              }
            }
          }
        }
      }
      if (core) res.coreViol.push({ j, h, t, b, kind: core, inWin });
      if (BigInt(b) >= BigInt(k) * BigInt(h)) {
        if (inWin) res.bGEkhInWin.push({ j, h, t, b });
        else if (F >= 2n * BigInt(k)) res.bGEkhOutWinFGE2k.push({ j, h, t, b });
      }
      if (inWin && BigInt(t + b) >= BigInt(k) * BigInt(h)) {
        res.tbGEkhInWin.push({ j, h, t, b });
        if (j === 1) res.tbGEkhInWinJ1++;
      }
    }
  }
}
console.log(JSON.stringify({
  JMAX, HMAX, parSols: res.parSols, inWin: res.inWin, outWin: res.outWin,
  coreViolations: res.coreViol.length, coreViolDetails: res.coreViol.slice(0, 5),
  bGEkhInWin: res.bGEkhInWin.length, bGEkhOutWinFGE2k: res.bGEkhOutWinFGE2k.length,
  tbGEkhInWin: res.tbGEkhInWin.length, tbGEkhInWinJ1: res.tbGEkhInWinJ1,
  tbGEkhInWinSample: res.tbGEkhInWin.slice(0, 10)
}, null, 1));
