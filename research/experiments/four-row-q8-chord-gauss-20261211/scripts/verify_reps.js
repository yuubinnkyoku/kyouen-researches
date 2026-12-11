#!/usr/bin/env node
// verify_reps.js — ガウス整数 rep 列挙の完全性の交叉検査。
// fast2.js の repsOfN（因数分解ベース）を、s_0²+s_2²=N の直接全列挙（s_0,s_2 は奇数・
// s_0² < N まで）と比較する。fast2 と同じ因数分解コードを移植し、サンプル s_1 で照合。
'use strict';
const L = Number(process.argv[2] || 20000);

// fast2 と同一のロジック（Number 版・L ≤ 2e7 では double が正確）
const N = L + 2;
const spf = new Int32Array(N + 1);
for (let i = 2; i <= N; i++) if (spf[i] === 0) for (let j = i; j <= N; j += i) if (spf[j] === 0) spf[j] = i;
const piX = new Uint32Array((N >> 1) + 2);
for (let x = 1; x * x <= N; x++) {
  const x2 = x * x;
  for (let y = 0; y <= x; y++) {
    const n = x2 + y * y;
    if (n > N) break;
    if (n & 1) piX[(n - 1) >> 1] = x;
  }
}
function gaussReps(s1) {
  // N = 2(s1−2)(s1+2) の (s0,s2)（正・奇数・s0 ≤ s2）の集合を返す
  const parts = [];
  for (const n0 of [s1 - 2, s1 + 2]) {
    let n = n0;
    const f = [];
    while (n > 1) {
      const p = spf[n];
      let e = 0;
      while (n % p === 0) { n /= p; e++; }
      f.push([p, e]);
    }
    parts.push(f);
  }
  let G = 1;
  const splits = [];
  for (const f of parts) for (const [p, e] of f) {
    if (p % 4 === 3) { if (e % 2) return null; G *= Math.pow(p, e / 2); }
    else if (p % 4 === 1) splits.push([p, e]);
  }
  let prods = [[1, 0]];
  for (const [p, e] of splits) {
    const x = piX[(p - 1) >> 1];
    const y = Math.floor(Math.sqrt(p - x * x));
    const powPlus = [[1, 0]], powMinus = [[1, 0]];
    let pr = 1, pi2 = 0, qr = 1, qi = 0;
    for (let j = 1; j <= e; j++) {
      const nr = pr * x - pi2 * y, ni = pr * y + pi2 * x; pr = nr; pi2 = ni; powPlus.push([pr, pi2]);
      const mr = qr * x + qi * y, mi = -qr * y + qi * x; qr = mr; qi = mi; powMinus.push([qr, qi]);
    }
    const next = [];
    for (const [wr, wi] of prods) {
      for (let j = 0; j <= e; j++) {
        const [ar, ai] = powPlus[j];
        const [br, bi] = powMinus[e - j];
        const cr = wr * ar - wi * ai, ci = wr * ai + wi * ar;
        next.push([cr * br - ci * bi, cr * bi + ci * br]);
      }
    }
    prods = next;
  }
  const out = new Set();
  for (const [wr, wi] of prods) {
    const a = Math.abs(G * (wr - wi)), b = Math.abs(G * (wr + wi));
    if (a === 0 || b === 0) continue;
    out.add(Math.min(a, b) + ',' + Math.max(a, b));
  }
  return out;
}

let tested = 0, bad = 0;
for (let s1 = 3; s1 <= L; s1 += 2) {
  const Nv = 2 * (s1 - 2) * (s1 + 2);
  // 直接全列挙
  const direct = new Set();
  for (let s0 = 1; s0 * s0 < Nv; s0 += 2) {
    const r = Nv - s0 * s0;
    const s2 = Math.floor(Math.sqrt(r));
    if (s2 * s2 !== r || s2 % 2 === 0 || s2 === 0) continue;
    direct.add(Math.min(s0, s2) + ',' + Math.max(s0, s2));
  }
  const gauss = gaussReps(s1);
  const gset = gauss || new Set();
  tested++;
  let same = direct.size === gset.size;
  if (same) for (const k of direct) if (!gset.has(k)) { same = false; break; }
  if (!same) {
    bad++;
    if (bad < 5) console.log('MISMATCH s1=' + s1 + ' direct=[' + [...direct] + '] gauss=[' + [...gset] + ']');
  }
}
console.log('verify_reps: s1 tested=' + tested + ' mismatches=' + bad + ' -> ' + (bad === 0 ? 'ALL MATCH' : 'FAIL'));
