// verify_2adic_theorems.js
// Machine verification of the refined 2-adic structure theorems for the
// sig19 slope family, on all found members (A <= 2000) and as coverage
// counts over all eligible slopes.
//
// Theorems (paper-proved by 2-adic valuation analysis; see K2072):
//  lam-lemma  any prime l | lam (lam | X, lam | Y) forces l = 2, so lam = 2^k;
//             in classes with X odd (A, C) this forces lam = 1.
//  A  case3 18|B      : member has M' odd, L odd, lam = 1.
//  B1 case3 A,B odd, A^2=B^2 (mod 16)  : excluded unless P=A^2-B^2 = 16 (mod 64);
//     survivors have M' odd, L even.
//  B2 case3 A,B odd, A^2!=B^2 (mod 16) : excluded unless P = 56 (mod 64);
//     survivors have M' even, L odd.
//  C  case3 B odd, A even : member has M' odd, L odd, lam = 1.
//  D1 case2 A',B odd, A'^2!=B^2 (mod 16): excluded unless Q=81A'^2-B^2 = 8 (mod 64);
//     survivors have M odd, L' even.
//  D2 case2 A',B odd, A'^2=B^2 (mod 16) : excluded unless P=729A'^2-B^2 = 56 (mod 64);
//     survivors have M even, L' odd.
//  E  case2 (A' odd,B even) or (A' even,B odd): M, L' both odd.
'use strict';
function isqrt(n){const r=Math.floor(Math.sqrt(n));while((r+1)*(r+1)<=n)r++;while(r*r>n)r--;return r;}
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
const PHI3 = Math.sqrt(9+4*Math.sqrt(5));
function slopeCase(A,B){ if(gcd(A,B)!==1) return 0; if(!(3*B<A)) return 0; if(!(B*PHI3<A)) return 0; if(A%27===0) return 2; if(B%9===0) return 3; return 0; }
const fs = require('fs');
const files = ['sweep_1000.jsonl','sweep_ext_1001_1200.jsonl','sweep_ext_1201_1400.jsonl','sweep_ext_1401_1600.jsonl','sweep_ext_1601_1800.jsonl','sweep_ext_1801_2000.jsonl'];
const rows = files.flatMap(f=>fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse));
const verdict = new Map(rows.map(r=>[`${r.A},${r.B},${r.case}`, r.verdict]));
// late resolution of the 6 unresolved-period slopes (high-cap rescan):
const resolved = new Map();
for (const l of (fs.existsSync('resolve_unresolved.jsonl') ? fs.readFileSync('resolve_unresolved.jsonl','utf8').trim().split('\n') : [])) {
  const r = JSON.parse(l);
  resolved.set(`${r.A},${r.B},${r.case}`, r.verdict);
}

// ---- member-level verification (parity + lam + mod-64 conditions) ----
// memberParity: CF iteration mod 2K (from verify_structure_lemmas.js)
function memberParity(A, B, c, found) {
  const g = c === 2 ? 3 : 1;
  const P = A*A - B*B, Q = (A*A - 9*B*B)/(g*g);
  const N = c === 2 ? 8*Q : -8*P;
  const K = c === 2 ? Q : P;
  const Dt = 81*P*Q;
  const a0 = isqrt(Dt);
  const [v, lam, ipos] = found;
  const MOD = 2*K;
  const m1 = a0, d1 = Dt - a0*a0, a1 = Math.floor((a0+m1)/d1);
  let sign = -1;
  let m = m1, d = d1, a = a1, dprev = d1;
  let p_im2 = 1 % MOD, p_im1 = a0 % MOD;
  let q_im2 = 0, q_im1 = 1;
  let i = 1, steps = 0;
  const VSET = new Map();
  for (let lam2 = 1; lam2 <= isqrt(Math.abs(N)); lam2++)
    if (N % (lam2*lam2) === 0) VSET.set(N/(lam2*lam2), lam2);
  while (true) {
    if (VSET.has(sign*d) && VSET.get(sign*d) === lam && i === ipos)
      return { p: p_im1, q: q_im1, kind: 'conv' };
    if (a > 1) {
      if (a - 1 <= 4096) {
        for (let t = 1; t <= a - 1; t++) {
          const val = sign*(t*t*d - 2*t*m - dprev);
          if (VSET.has(val) && VSET.get(val) === lam && i === ipos)
            return { p: (p_im2 + t*p_im1) % MOD, q: (q_im2 + t*q_im1) % MOD, kind: 'semiconv' };
        }
      } else {
        for (const [val, lam2] of VSET) {
          if (lam2 !== lam) continue;
          const disc = m*m + d*(dprev + val*sign);
          if (disc < 0) continue;
          const s = isqrt(disc);
          if (s*s !== disc) continue;
          for (const sgn of [1,-1]) {
            const num = m + sgn*s;
            if (num % d !== 0) continue;
            const t = num / d;
            if (t >= 1 && t <= a-1 && i === ipos)
              return { p: (p_im2 + t*p_im1) % MOD, q: (q_im2 + t*q_im1) % MOD, kind: 'semiconv' };
          }
        }
      }
    }
    const ai = a;
    const m_n = d*ai - m, d_n = (Dt - m_n*m_n)/d, a_n = Math.floor((a0+m_n)/d_n);
    dprev = d; m = m_n; d = d_n; a = a_n;
    const p_i = (ai*p_im1 + p_im2) % MOD;
    const q_i = (ai*q_im1 + q_im2) % MOD;
    p_im2 = p_im1; p_im1 = p_i;
    q_im2 = q_im1; q_im1 = q_i;
    sign = -sign; i++; steps++;
    if (steps > 3000000) return null;
  }
}

const found = rows.filter(r=>r.verdict==='found');
const bad = [];
const msum = { A:0, B1:0, B2:0, C:0, D1:0, D2:0, E:0 };
for (const r of found) {
  const { A, B, case: c } = r;
  const g = c === 2 ? 3 : 1;
  const P = A*A - B*B, Q = (A*A - 9*B*B)/(g*g);
  const par = memberParity(A, B, c, r.found);
  if (!par) { bad.push(`parity-fail (${A},${B})`); continue; }
  const lam = r.found[1];
  if (c === 3) {
    const Yodd = (lam % 2 === 1) && (par.q % 2 === 1);       // M' = Y
    const Lodd = ((lam * par.p) % (2*P)) === (P % (2*P));    // L = X/P
    if (B % 18 === 0) {                                      // Theorem A
      msum.A++;
      if (!(Yodd && Lodd && lam === 1)) bad.push(`A (${A},${B}) M'=${Yodd} L=${Lodd} lam=${lam}`);
    } else if (A % 2 === 0) {                                // Theorem C
      msum.C++;
      if (!(Yodd && Lodd && lam === 1)) bad.push(`C (${A},${B}) M'=${Yodd} L=${Lodd} lam=${lam}`);
    } else if ((A*A - B*B) % 16 === 0) {                     // Theorem B1
      msum.B1++;
      if (P % 64 !== 16) bad.push(`B1-mod64 (${A},${B}) P%64=${P%64}`);
      if (!(Yodd && !Lodd)) bad.push(`B1-par (${A},${B})`);
    } else {                                                 // Theorem B2
      msum.B2++;
      if (P % 64 !== 56) bad.push(`B2-mod64 (${A},${B}) P%64=${P%64}`);
      if (!(!Yodd && Lodd)) bad.push(`B2-par (${A},${B})`);
    }
  } else {
    const Ap = A / 27;
    const Q2 = 81*Ap*Ap - B*B;    // = Q for case 2
    const P2 = 729*Ap*Ap - B*B;  // = P for case 2
    const Modd = ((lam * par.p) % (2*Q2)) === (Q2 % (2*Q2)); // M = X/Q
    const Lpodd = (lam % 2 === 1) && (par.q % 2 === 1);       // L' = Y
    if (Ap % 2 === 1 && B % 2 === 1) {
      if ((Ap*Ap - B*B) % 16 !== 0) {                        // Theorem D1
        msum.D1++;
        if (Q2 % 64 !== 8) bad.push(`D1-mod64 (${A},${B}) Q%64=${Q2%64}`);
        if (!(Modd && !Lpodd)) bad.push(`D1-par (${A},${B}) M=${Modd} L'=${Lpodd}`);
      } else {                                               // Theorem D2
        msum.D2++;
        if (P2 % 64 !== 56) bad.push(`D2-mod64 (${A},${B}) P%64=${P2%64}`);
        if (!(!Modd && Lpodd)) bad.push(`D2-par (${A},${B})`);
      }
    } else {                                                 // Theorem E
      msum.E++;
      if (!(Modd && Lpodd)) bad.push(`E (${A},${B}) M=${Modd} L'=${Lpodd}`);
    }
  }
}
console.log('member class summary:', JSON.stringify(msum));
console.log(bad.length === 0 ? 'ALL 2-ADIC CLAIMS HOLD on ' + found.length + ' found members'
  : 'VIOLATIONS: ' + bad.slice(0,20).join(' | '));

// ---- slope-level coverage census (A <= 2000) ----
const census = {};
function bump(k, v, extra) {
  if (!census[k]) census[k] = { elig: 0, paperExcl: 0, localKilled: 0, scanExcl: 0, scanExclDiv: 0, found: 0, unresolved: 0, survivors: 0 };
  const c = census[k];
  c.elig++;
  if (v === 'found') c.found++;
  else if (v === 'unresolved-period') c.unresolved++;
  else if (v === 'localKilled') c.localKilled++;
  else if (v === 'excluded-div') c.scanExclDiv++;
  else if (v === 'excluded-late') { c.scanExcl++; c.resolvedLate = (c.resolvedLate||0)+1; }
  else c.scanExcl++;
  if (extra === 'excl') c.paperExcl++; else c.survivors++;
}
for (let A = 2; A <= 2000; A++) for (let B = 1; B < A; B++) {
  const c = slopeCase(A, B); if (!c) continue;
  let v = verdict.get(`${A},${B},${c}`) || 'localKilled';
  if (v === 'unresolved-period' && resolved.get(`${A},${B},${c}`) === 'excluded') v = 'excluded-late';
  if (c === 3) {
    const P = A*A - B*B;
    if (B % 18 === 0) bump('A', v);
    else if (A % 2 === 0) bump('C', v);
    else if (P % 16 === 0) bump('B1', v, (P % 64 === 16) ? 'ok' : 'excl');
    else bump('B2', v, (P % 64 === 56) ? 'ok' : 'excl');
  } else {
    const Ap = A / 27;
    const Q2 = 81*Ap*Ap - B*B, P2 = 729*Ap*Ap - B*B;
    if (Ap % 2 === 1 && B % 2 === 1) {
      if ((Ap*Ap - B*B) % 16 !== 0) bump('D1', v, (Q2 % 64 === 8) ? 'ok' : 'excl');
      else bump('D2', v, (P2 % 64 === 56) ? 'ok' : 'excl');
    } else bump('E', v);
  }
}
console.log('census:', JSON.stringify(census, null, 1));
