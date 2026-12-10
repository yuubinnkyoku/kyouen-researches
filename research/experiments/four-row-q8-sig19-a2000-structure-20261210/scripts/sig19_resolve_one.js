// sig19_resolve_one.js -- single-slope high-cap scan for unresolved slopes.
// Usage: node sig19_resolve_one.js A B case [maxSteps]
'use strict';
function isqrt(n){const r=Math.floor(Math.sqrt(n));while((r+1)*(r+1)<=n)r++;while(r*r>n)r--;return r;}
const [A, B, c] = [parseInt(process.argv[2]), parseInt(process.argv[3]), parseInt(process.argv[4])];
const maxSteps = parseInt(process.argv[5] || '300000000');
const g = c === 2 ? 3 : 1;
const P = A*A - B*B, Q = (A*A - 9*B*B)/(g*g);
const N = c === 2 ? 8*Q : -8*P;
const K = c === 2 ? Q : P;
const Dt = 81*P*Q;
const a0 = isqrt(Dt);
const VSET = new Map();
const aN = Math.abs(N);
const lamMax = isqrt(aN);
for (let lam = 1; lam <= lamMax; lam++) if (N % (lam*lam) === 0) VSET.set(N/(lam*lam), lam);
const t0 = Date.now();
const m1 = a0, d1 = Dt - a0*a0;
const a1 = Math.floor((a0+m1)/d1);
let m = m1, d = d1, a = a1, dprev = d1;
let p_im2 = 1 % K, p_im1 = a0 % K;
let sign = -1, i = 1, steps = 0, period = 0;
const matches = [];
let found = null;
function tryCandidate(v, pc) {
  const lam = VSET.get(v);
  if (lam === undefined) return false;
  if ((lam*pc) % K === 0) { found = [v, lam, i, pc]; return true; }
  matches.push([v, lam, i, pc]);
  return false;
}
function doStep() {
  if (tryCandidate(sign*d, p_im1)) return true;
  if (a > 1) {
    if (i === 1) {
      for (const [v, lam] of VSET) {
        const disc = a0*a0 - d1*(v-1);
        if (disc < 0) continue;
        const s = isqrt(disc);
        if (s*s !== disc) continue;
        for (const sgn of [1,-1]) {
          const num = a0 + sgn*s;
          if (num % d1 !== 0) continue;
          const t = num/d1;
          if (t >= 1 && t <= a-1) {
            if ((lam*((1+t*a0)%K))%K === 0) { found = [v, lam, i, (1+t*a0)%K]; return true; }
            matches.push([v, lam, i, (1+t*a0)%K]);
          }
        }
      }
    } else {
      const tLoopMax = Math.min(a-1, 4096);
      if (a-1 <= 4096) {
        const base = -dprev, dd = d, mm = m;
        for (let t = 1; t <= tLoopMax; t++)
          if (tryCandidate(sign*(t*t*dd - 2*t*mm + base), (p_im2 + t*p_im1) % K)) return true;
      } else {
        for (const [v, lam] of VSET) {
          const rhs = dprev + v*sign;
          const disc = m*m + d*rhs;
          if (disc < 0) continue;
          const s = isqrt(disc);
          if (s*s !== disc) continue;
          for (const sgn of [1,-1]) {
            const num = m + sgn*s;
            if (num % d !== 0) continue;
            const t = num/d;
            if (t >= 1 && t <= a-1) {
              if ((lam*((p_im2 + t*p_im1)%K))%K === 0) { found = [v, lam, i, (p_im2+t*p_im1)%K]; return true; }
              matches.push([v, lam, i, (p_im2+t*p_im1)%K]);
            }
          }
        }
      }
    }
  }
  return false;
}
function advance() {
  const ai = a;
  const m_n = d*ai - m, d_n = (Dt - m_n*m_n)/d, a_n = Math.floor((a0+m_n)/d_n);
  dprev = d; m = m_n; d = d_n; a = a_n;
  const p_i = (ai*p_im1 + p_im2) % K;
  p_im2 = p_im1; p_im1 = p_i;
  sign = -sign; i++; steps++;
}
let verdict = null;
// phase A: first period
while (true) {
  if (steps > maxSteps) { verdict = 'unresolved-period'; break; }
  if (doStep()) { verdict = 'found'; break; }
  advance();
  if (i > 2 && m === m1 && d === d1 && a === a1) { period = i-1; break; }
}
if (!verdict && !found) {
  // phase B: second period
  for (let s = 0; s < period; s++) {
    if (steps > maxSteps) { verdict = 'unresolved-period'; break; }
    if (doStep()) { verdict = 'found'; break; }
    advance();
  }
  if (!found && !verdict) {
    if (matches.length === 0) verdict = 'excluded';
  }
}
if (verdict === 'found') verdict = 'FOUND';
const elapsed = ((Date.now()-t0)/1000).toFixed(1);
console.log(JSON.stringify({verdict, A, B, case: c, steps, period, nmatch: matches.length, found, elapsed_s: parseFloat(elapsed), P, Q, Dt}));
