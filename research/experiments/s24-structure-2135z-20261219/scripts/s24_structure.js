// s24_structure.js — s in {2,4} family spots: full C(n,5) exact enumeration.
// n = 4k+2 with k = s/2+1 (s=2: n=10, s=4: n=14). All subsets exact BigInt.
// Modes:
//   census           -> outputs/s24-census.json (B<=60, A<=500, gcd=1, s in {2,4})
//   spot A B         -> stdout: winners + second winners of one spot
// All arithmetic exact BigInt; floats only for diagnostics.
//
// Closed forms (integer-exact, verified per spot):
//   s=2 (all spots, ep<0):  D = 2A(A^2+B^2)^(k-2)(A+B)(2AB-(A-B)^2)
//     [= M*2cos(phi)*(sin3phi - cos3phi)]
//   s=4, ep>0:              D = 4AB(A^2+B^2)^(k-1)   [= M*2sin2phi]
//   s=4, ep<0:              D = D(T) = 2M sin2phi (cos e + sin e), exact integer:
//     D(T) = 4AB*N^(k-3)*[4AB(A^2-B^2)+(A^2-B^2)^2-4A^2B^2]
//   second: s=2 and s=4 ep>0 -> D(T) (s=2: 4AB(A^2-B^2+2AB)*N^(k-2));
//           s=4 ep<0 -> minV = 2M cos2phi = 2(A^2-B^2)(A^2+B^2)^(k-1)

const { model_points, box5 } = require('./model.js');
const fs = require('fs');

function combos5(n) {
  const out = [];
  for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
    for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
      for (let e = d + 1; e < n; e++) out.push([a, b, c, d, e]);
  return out;
}

function label(i) {
  if (i === 0) return 'q0+';
  if (i === 1) return 'q0-';
  const j = i - 2;
  return 'P' + 'abcd'[j % 4] + '@' + (Math.floor(j / 4) + 1);
}

function spotFull(A, B, s) {
  const k = s / 2 + 1;
  const pts = model_points(k, A, B);
  const n = pts.length;
  const combos = combos5(n);
  const entries = [];
  for (const cb of combos) entries.push([box5(pts, cb), cb]);
  entries.sort((x, y) => (x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : x[1] < y[1] ? -1 : 1));
  const D = entries[0][0];
  const winners = entries.filter(e => e[0] === D).map(e => e[1].map(label).join('+'));
  let si = 0; while (si < entries.length && entries[si][0] === D) si++;
  const second = si < entries.length ? entries[si][0] : null;
  const secondWinners = second === null ? [] : entries.filter(e => e[0] === second).map(e => e[1].map(label).join('+'));
  const M = BigInt(A * A + B * B) ** BigInt(k);
  return { k, n, D, second, winners, secondWinners, M, nSubsets: combos.length };
}

function sOf(A, B) {
  return Math.round(Math.PI / (2 * Math.atan(B / A)));
}

function exactForms(A, B, s, k) {
  const AA = BigInt(A * A), BB = BigInt(B * B), N = AA + BB;
  const Ab = BigInt(A), Bb = BigInt(B);
  const out = {};
  if (s === 2) {
    out.D2 = 2n * Ab * N ** BigInt(k - 2) * (Ab + Bb) * (2n * Ab * Bb - (Ab - Bb) ** 2n);
    out.DT2 = 4n * Ab * Bb * (AA - BB + 2n * Ab * Bb) * N ** BigInt(k - 2);
  } else if (s === 4) {
    const d = AA - BB;
    // D(T) for ep<0: cos e + sin e = sin4phi + cos4phi
    out.DT = 4n * Ab * Bb * N ** BigInt(k - 3) * (4n * Ab * Bb * d + d * d - 4n * AA * BB);
    // D(T) for ep>0: cos e + sin e = sin4phi - cos4phi
    out.DTp = 4n * Ab * Bb * N ** BigInt(k - 3) * (4n * Ab * Bb * d - d * d + 4n * AA * BB);
    out.D4p = 4n * Ab * Bb * N ** BigInt(k - 1);
    out.minV4n = 2n * d * N ** BigInt(k - 1);
    // minV for ep>0: 2M sin(2phi+e) = -2M cos6phi = 2(A^2-B^2)(14A^2B^2-A^4-B^4)*N^(k-3)
    out.minV4p = 2n * d * (14n * AA * BB - AA * AA - BB * BB) * N ** BigInt(k - 3);
  }
  return out;
}

function census() {
  const rows = [];
  for (let B = 1; B <= 60; B++) {
    for (let A = B + 1; A <= 500; A++) {
      const ratio = B / A;
      if (ratio <= 0.36397 || ratio >= 1) continue;
      let gg = A, bb = B;
      while (bb) { const t = gg % bb; gg = bb; bb = t; }
      if (gg !== 1) continue;
      const s = sOf(A, B);
      if (s !== 2 && s !== 4) continue;
      const r = spotFull(A, B, s);
      const phi = Math.atan(B / A);
      const ep = s * phi - Math.PI / 2;
      const e = Math.abs(ep);
      const ex = exactForms(A, B, s, r.k);
      let expWinners = null;
      if (s === 2) expWinners = ['q0++Pa@1+Pc@1+Pb@2+Pd@2', 'q0-+Pb@1+Pd@1+Pa@2+Pc@2'];
      else if (ep > 0) expWinners = ['q0++Pa@1+Pc@1+Pb@3+Pd@3', 'q0-+Pb@1+Pd@1+Pa@3+Pc@3'];
      const winOK = expWinners !== null &&
        r.winners.length === expWinners.length && expWinners.every(w => r.winners.includes(w));
      const Dcf = s === 2 ? ex.D2 : (ep > 0 ? ex.D4p : ex.DT);
      const secondOK = s === 2 ? r.second === ex.DT2 : (ep > 0 ? r.second === ex.DTp : r.second === ex.minV4n);
      rows.push({
        A, B, s, k: r.k, n: r.n, t: A + '/' + B,
        phi, ep, e, eOverPhi: e / phi,
        D: r.D.toString(), DOverM: Number(r.D * 1000000000000000n / r.M) / 1e15,
        DcfMatch: r.D === Dcf,
        DTOverM: Number((s === 2 ? ex.DT2 : (ep > 0 ? ex.DTp : ex.DT)) * 1000000000000000n / r.M) / 1e15,
        minVOverM: s === 2 ? 2 * Math.sin(2 * phi + e) : Number((ep > 0 ? ex.minV4p : ex.minV4n) * 1000000000000000n / r.M) / 1e15,
        nWinners: r.winners.length, winners: r.winners, winOK,
        second: r.second === null ? null : r.second.toString(),
        secondOverM: r.second === null ? null : Number(r.second * 1000000000000000n / r.M) / 1e15,
        nSecondWinners: r.secondWinners.length, secondOK,
      });
    }
  }
  const s2 = rows.filter(r => r.s === 2), s4p = rows.filter(r => r.s === 4 && r.ep > 0), s4n = rows.filter(r => r.s === 4 && r.ep < 0);
  const out = {
    generated: 's24_structure.js census',
    domain: 'rational B<=60, A<=500, gcd=1, s in {2,4} (k=s/2+1, n=4k+2), all C(n,5) exact BigInt',
    n: rows.length,
    byClass: { s2: s2.length, s4epPos: s4p.length, s4epNeg: s4n.length },
    checks: {
      s2_DcfMatch: s2.filter(r => r.DcfMatch).length,
      s2_winOK: s2.filter(r => r.winOK).length,
      s2_secondOK: s2.filter(r => r.secondOK).length,
      s2_nWinners2: s2.filter(r => r.nWinners === 2).length,
      s4p_DcfMatch: s4p.filter(r => r.DcfMatch).length,
      s4p_winOK: s4p.filter(r => r.winOK).length,
      s4p_secondOK: s4p.filter(r => r.secondOK).length,
      s4p_nWinners2: s4p.filter(r => r.nWinners === 2).length,
      s4n_DcfMatch: s4n.filter(r => r.DcfMatch).length,
      s4n_winnersAreTfamily: s4n.filter(r => r.nWinners === 4).length,
      s4n_secondOK: s4n.filter(r => r.secondOK).length,
      s4n_nSecond8: s4n.filter(r => r.nSecondWinners === 8).length,
    },
    rows,
  };
  fs.mkdirSync('outputs', { recursive: true });
  fs.writeFileSync('outputs/s24-census.json', JSON.stringify(out));
  console.log(JSON.stringify({ n: out.n, byClass: out.byClass, checks: out.checks }));
}

const mode = process.argv[2];
if (mode === 'census') census();
else if (mode === 'spot') {
  const A = parseInt(process.argv[3]), B = parseInt(process.argv[4]);
  const s = sOf(A, B);
  const r = spotFull(A, B, s);
  console.log(JSON.stringify({
    A, B, s, k: r.k, n: r.n,
    D: r.D.toString(), nWinners: r.winners.length, winners: r.winners,
    second: r.second === null ? null : r.second.toString(),
    nSecondWinners: r.secondWinners.length, secondWinners: r.secondWinners,
  }, null, 1));
} else if (process.argv[2] !== 'q0ep') console.log('modes: census | spot A B | q0ep');

// ---- addendum mode: q0ep ----
// q0-family box on both s=4 branches + s=2 gap identity.
// [PROVED claims verified]:
//   s=4 ep<0: box_q0 = cot(2phi)*D(T)  -> box_q0*2AB == (A^2-B^2)*D(T), box_q0 > D(T)
//   s=4 ep>0: box_q0 = 4AB*N^(k-1) (= D)
//   s=2:      DT2 - D2 == 2A(A-B)*N^(k-1)   [= M(1-sin2phi+cos2phi)]
function q0ep() {
  const rows = [];
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 500; A++) {
    const ratio = B / A;
    if (ratio <= 0.36397 || ratio >= 1) continue;
    let gg = A, bb = B;
    while (bb) { const t = gg % bb; gg = bb; bb = t; }
    if (gg !== 1) continue;
    const s = sOf(A, B);
    if (s !== 2 && s !== 4) continue;
    const k = s / 2 + 1;
    const ex = exactForms(A, B, s, k);
    const phi = Math.atan(B / A);
    const ep = s * phi - Math.PI / 2;
    if (s === 2) {
      if (ex.DT2 - ex.D2 !== 2n * BigInt(A) * BigInt(A - B) * BigInt(A * A + B * B) ** BigInt(k - 1))
        return 's2 gap identity FAIL at ' + A + '/' + B;
    } else {
      const pts = model_points(k, A, B);
      // q0-family: q0+ = idx 0, Pa@1 = idxOf(0,1) = 2, Pc@1 = idxOf(2,1) = 4,
      // Pb@k = idxOf(1,k), Pd@k = idxOf(3,k)
      const idxOf = (t, r) => 2 + 4 * (r - 1) + t;
      const set = [0, idxOf(0, 1), idxOf(2, 1), idxOf(1, k), idxOf(3, k)];
      const box = box5(pts, set);
      if (ep > 0) {
        if (box !== ex.D4p) return 's4p q0 box FAIL at ' + A + '/' + B;
      } else {
        if (box * BigInt(2 * A * B) !== BigInt(A * A - B * B) * ex.DT) return 's4n cot2phi FAIL at ' + A + '/' + B;
        if (box <= ex.DT) return 's4n q0 not > DT at ' + A + '/' + B;
      }
      rows.push({ A, B, ep: ep > 0 ? 1 : -1, box: box.toString() });
    }
  }
  fs.writeFileSync('outputs/q0ep-check.json', JSON.stringify({
    mode: 'q0ep', allOK: true, nS4: rows.length,
    claims: [
      's=2 (413 spots): DT2 - D2 == 2A(A-B)*N^(k-1) [gap identity, PROVED-compatible]',
      's=4 ep>0 (374): box_q0 == 4AB*N^(k-1)',
      's=4 ep<0 (369): box_q0*2AB == (A^2-B^2)*D(T) i.e. box_q0 = cot(2phi)*D(T), strict >',
    ],
  }));
  console.log(JSON.stringify({ allOK: true, nS4: rows.length }));
}
if (process.argv[2] === 'q0ep') q0ep();
