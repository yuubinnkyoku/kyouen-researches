// row-t4 extension (1115z, post-kit): E1 census t=21..24, E2/E3 B2-prime s=19..22,
// E4 GAP-2 profile s=6..22 (required-w scan + Theorem U supply check).
'use strict';
const { H, Hraw, norm } = require('./engine.js');
function q(k) { return (k % 2 === 1) ? k : k - 1; }
function p(k) { return (k % 2 === 0) ? k : k - 1; }
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }

function famsMin2(t) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { if (cur.length >= 3 && Math.min(...cur) === 2) out.push(cur.slice()); return; }
    for (let pt = Math.min(max, rem); pt >= 2; pt--) rec(rem - pt, pt, cur.concat([pt]));
  })(t, t, []);
  return out;
}
function famsAll(s) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0 && cur.length >= 2) { out.push(cur.slice()); return; }
    if (cur.length >= 12) return;
    for (let pt = Math.min(max, rem); pt >= 2; pt--) rec(rem - pt, pt, cur.concat([pt]));
  })(s, s, []);
  return out;
}
function classify(X) {
  const n = X.length;
  if (n === 2) return 'two';
  let alleq = true; for (const t of X) if (t !== X[0]) { alleq = false; break; }
  if (alleq) return 'alleq';
  if (n === 3) {
    const [a, b, c] = X;
    if ((a === b + 1 && b === c) || (a === b && b === c + 1)) return 'z0';
  }
  return 'mixed';
}

// ---- E1: ROW-T4 census extension t=21..24 ----
function e1() {
  const perT = {}; const cls = { alleq: 0, z0: 0, mixed: 0 };
  let fams = 0, pts = 0;
  const bad = [];
  for (let t = 21; t <= 24; t++) {
    let famT = 0;
    const z = t - 4, body = norm([t - 2, 2]);
    for (const X of famsMin2(t)) {
      fams++; famT++;
      const c = classify(X); cls[c]++;
      const Rm = t + z + X.length - 2;
      for (let R = 0; R <= Rm; R++) {
        pts++;
        const a = H(R, X, z), b = H(R, body, z);
        if (a !== b) bad.push({ t, X: X.join(','), cls: c, R, Xval: a, bodyVal: b });
      }
    }
    perT[t] = famT;
  }
  return { fams, cls, pts, bad, perT };
}

// ---- B2 pass (modes true/body), also returns per-R data for the profile ----
function passB2full(X, mode) {
  const s = X.reduce((a, b) => a + b, 0);
  const kind = classify(X);
  const z = s - 5, Y = norm([s - 2, 2]);
  const nn = X.length, Rm = s + z + nn - 2;
  const srt = X.slice().sort((a, b) => b - a);
  const m2 = srt[nn - 2];
  const EX = (kind === 'mixed') ? q(s - 2 + m2) : -1;
  const end = 2 * s - 5;
  const v = (R) => {
    const b = H(R, Y, z);
    if (kind === 'mixed' && R % 2 === 1 && R > EX && R <= end) return s % 2;
    return b;
  };
  let bad = 0; const diffPts = [];
  const reqPts = []; // {R, w, v, known}
  let anomalies = 0; let freePts = 0;
  for (let R = 1; R <= Rm; R++) {
    const opts = new Set();
    for (const t of new Set(X)) {
      let child;
      if (t === 2) child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
      else { const i = X.indexOf(t); child = norm(X.map((u, j) => j === i ? u - 1 : u)); }
      if (t === 2) {
        const tp = s - 1, zz = tp - 4;
        const srtZ = child.slice().sort((a, b) => b - a);
        const m2p = srtZ[srtZ.length - 2];
        const S2 = p(tp + m2p), E2 = tp + zz;
        const inBlk = (R - 1) % 2 === 0 && (R - 1) >= S2 && (R - 1) <= E2;
        const val = inBlk ? tp % 2 : H(R - 1, norm([tp - 1, 1]), zz);
        opts.add(val);
      } else {
        const trueVal = H(R - 1, child, z);
        const bodyVal = H(R - 1, norm([s - 3, 2]), s - 5);
        if (trueVal !== bodyVal) diffPts.push({ s, X: X.join(','), R, child: child.join(','), rr: R - 1, trueVal, bodyVal });
        opts.add(mode === 'true' ? trueVal : bodyVal);
      }
    }
    // (iii) C-child: for profile, compute required-w from opts WITHOUT it
    const vv = v(R);
    const missing = [];
    for (let g = 0; g < vv; g++) if (!opts.has(g)) missing.push(g);
    if (missing.length === 1) {
      const w = 1 ^ missing[0];
      reqPts.push({ R, rr: R - 1, w, v: vv, known: [...opts].sort().join('') });
    } else if (missing.length >= 2) {
      anomalies++;
    } else {
      freePts++;
    }
    // full option set with C-child (engine value) -> bad check
    if (z - 1 >= 0) opts.add(1 ^ H(R - 1, X, z - 1));
    if (mex(opts) !== vv) bad++;
  }
  return { bad, diffPts, reqPts, anomalies, freePts };
}

function main() {
  const t0 = Date.now();
  const out = { kit: 'row-t4-ext-1115z-20261227' };

  // E1
  const e1r = e1();
  out.E1_census_t21_24 = { fams: e1r.fams, cls: e1r.cls, pts: e1r.pts, perT: e1r.perT, exceptions: e1r.bad };
  console.error('E1 done ' + (Date.now() - t0) + 'ms fams=' + e1r.fams + ' pts=' + e1r.pts + ' exc=' + e1r.bad.length);

  // E2/E3: B2-prime s=19..22, modes true and body
  for (const mode of ['true', 'body']) {
    let fams = 0, bad = 0; const counts = { two: 0, z0: 0, mixed: 0 };
    const diffs = [];
    for (let s = 19; s <= 22; s++) {
      for (const X of famsAll(s)) {
        if (Math.min(...X) !== 2) continue;
        const c = classify(X);
        if (c === 'alleq') continue;
        fams++; counts[c === 'two' ? 'two' : c === 'z0' ? 'z0' : 'mixed']++;
        const r = passB2full(X, mode);
        bad += r.bad;
        if (mode === 'true') diffs.push(...r.diffPts);
      }
    }
    out['E' + (mode === 'true' ? '2' : '3') + '_b2prime_' + mode + '_s19_22'] = { fams, counts, bad, trueIDiffersFromBody: diffs };
    console.error('E2/3 ' + mode + ' done ' + (Date.now() - t0) + 'ms fams=' + fams + ' bad=' + bad + ' diffs=' + diffs.length);
  }

  // E4: GAP-2 profile s=6..22 (body mode, matching published B2/C5 baseline)
  {
    let req = 0, free = 0, anom = 0;
    const patterns = {}; // w,v -> count
    const unsupplied = [];
    const perS = {};
    for (let s = 6; s <= 22; s++) {
      let sReq = 0, sPts = 0;
      for (const X of famsAll(s)) {
        if (Math.min(...X) !== 2) continue;
        if (classify(X) === 'alleq') continue;
        const r = passB2full(X, 'body');
        anom += r.anomalies; free += r.freePts;
        sPts += r.reqPts.length + r.freePts + r.anomalies;
        for (const q of r.reqPts) {
          req++; sReq++;
          const key = 'w' + q.w + 'v' + q.v;
          patterns[key] = (patterns[key] || 0) + 1;
          const rr = q.rr, z2 = s - 6;
          const supplied = (rr % 2 === 0 && rr <= z2 && q.w === 0) || (rr === z2 + 1 && q.w === 1);
          if (!supplied) unsupplied.push({ s, X: X.join(','), R: q.R, rr, w: q.w, v: q.v, known: q.known });
        }
      }
      perS[s] = { req: sReq, pts: sPts };
    }
    out.E4_gap2_profile_s6_22 = { required: req, free, anomalies: anom, patterns, unsupplied, perS };
    console.error('E4 done ' + (Date.now() - t0) + 'ms req=' + req + ' free=' + free + ' anom=' + anom + ' unsup=' + unsupplied.length);
  }

  console.log(JSON.stringify(out));
}
main();
