#!/usr/bin/env node
// probe_symtab2.js — 2026-12-17 0730z session (high-speed lane s11), final census.
// Combines three machine checks over the wide corpus (q0=3..33 odd, M<=1e6):
//  (1) Doubling-slack identity: slack(C) = 2*(ncut5(C) - ncut5(S(C)))
//      for every class C (odd M: D = doubled class of 2M mod 2q0; even M:
//      D = image class of 2M mod 2q0). Follows from L3; verified pointwise.
//  (2) Reflection-symmetry cross-tab vs slack (odd-M classes, >=5 pts).
//  (3) Even-M census: slack histogram + symmetry of slack<=4 classes.
// Deterministic: no randomness, no time dependence in outputs.
'use strict';
const V = require('./verify_doubling.js');

function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}

function main() {
  const t0 = Date.now();
  const res = {
    odd: { classes: 0, identityOk: 0, sym: 0, asym: 0, asymMinSlack: Infinity, asymMinSlackInfo: null, lowSlackAsym: 0, symHist: {}, asymHist: {}, lowSlack: [] },
    even: { classes: 0, identityOk: 0, slackHist: {}, lowSlack: [] },
  };
  for (let q0 = 3; q0 <= 33; q0 += 2) {
    for (let M = 5; M <= 1000000; M += 1) {
      if (M % 4 === 3) continue;
      const even = (M % 2 === 0);
      for (const c of V.classesOf(M, q0)) {
        if (c.pts.length < 5) continue;
        const n = V.ncut5(c.pts), d = V.ndiagMin(c.pts);
        const s = 2 * n - 4 - d;
        // (1) doubling identity. Uniform parity: odd M -> E iff (w0x+w0y)
        // odd (L1 rule, 0530z); even M -> E iff w0x = w0y mod 2 (all reps
        // of even M are (odd,odd) or (even,even)). delta=0 for E, 1 for O.
        const inE = even ? (c.w0[0] % 2 === c.w0[1] % 2) : (((c.w0[0] + c.w0[1]) % 2 + 2) % 2 === 1);
        // verify uniform parity of the class points against the rule
        for (const p of c.pts) {
          const pe = (p[0] - p[1]) % 2 === 0;
          if (pe !== inE) throw new Error('parity rule violated q0=' + q0 + ' M=' + M);
        }
        const dl = inE ? 0 : 1;
        const wpp = [c.w0[0] - c.w0[1] - dl * q0, c.w0[0] + c.w0[1] - dl * q0];
        const Dpts = V.doubledClassDirect(M, q0, wpp);
        const nD = Dpts.length >= 5 ? V.ncut5(Dpts) : null;
        // slack identity: s = 2*(n - nD - 1)  (from L3: nD = d/2 + 1)
        const ident = nD === null ? null : (s === 2 * (n - nD - 1));
        if (even) {
          res.even.classes++;
          if (ident === true) res.even.identityOk++;
          res.even.slackHist[s] = (res.even.slackHist[s] || 0) + 1;
          if (s <= 4) {
            const t = symTypes(c.w0, q0);
            res.even.lowSlack.push({ q0, M, w0: c.w0, size: c.pts.length, n, d, s, nD, sym: t.join('') });
          }
        } else {
          if (s < 0) throw new Error('L4 violated q0=' + q0 + ' M=' + M);
          res.odd.classes++;
          if (ident === true) res.odd.identityOk++;
          const t = symTypes(c.w0, q0);
          if (t.length) { res.odd.sym++; res.odd.symHist[s] = (res.odd.symHist[s] || 0) + 1; }
          else {
            res.odd.asym++;
            res.odd.asymHist[s] = (res.odd.asymHist[s] || 0) + 1;
            if (s < res.odd.asymMinSlack) { res.odd.asymMinSlack = s; res.odd.asymMinSlackInfo = { q0, M, w0: c.w0, size: c.pts.length, n, d, s }; }
          }
          if (s <= 4) {
            if (!t.length) res.odd.lowSlackAsym++;
            res.odd.lowSlack.push({ q0, M, w0: c.w0, size: c.pts.length, n, d, s, nD, sym: t.join('') });
          }
        }
      }
    }
  }
  // compact histograms (<=16)
  const cut = h => Object.fromEntries(Object.entries(h).filter(([k]) => +k <= 16).sort((a, b) => a[0] - b[0]));
  res.odd.symHist = cut(res.odd.symHist); res.odd.asymHist = cut(res.odd.asymHist);
  res.even.slackHist = cut(res.even.slackHist);
  require('fs').writeFileSync(__dirname + '/../outputs/probe-symtab2.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({
    oddClasses: res.odd.classes, oddIdentityOk: res.odd.identityOk,
    evenClasses: res.even.classes, evenIdentityOk: res.even.identityOk,
    oddSym: res.odd.sym, oddAsym: res.odd.asym, lowSlackAsym: res.odd.lowSlackAsym,
    asymMinSlack: res.odd.asymMinSlack, asymMinSlackInfo: res.odd.asymMinSlackInfo,
    seconds: ((Date.now() - t0) / 1000 | 0),
  }));
}
main();
