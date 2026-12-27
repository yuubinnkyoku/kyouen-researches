'use strict';
// Verifier suite for the all-ones residual closed form CF(k,z,R).
const fs = require('fs');
const { CF } = require('./cf.js');

// ---------- Engine 1: memoized H, specialized numeric key (k,z,R) ----------
const memo = new Map();
function H(k, z, R) {
  if (k <= 0) return 0;
  if (R <= 0) return 0;
  const key = k + ',' + z + ',' + R;
  const got = memo.get(key); if (got !== undefined) return got;
  const s = new Set();
  s.add(H(k - 1, z + 1, R - 1));                 // B-move: drop a 1-token, z+1
  if (z >= 1) s.add(1 ^ H(k, z - 1, R - 1));     // C-move: z-1, XOR 1
  let m = 0; while (s.has(m)) m++;
  memo.set(key, m); return m;
}
// ---------- Engine 2: structural, generic token-multiset key (independent encoding+mex) ----------
const memo2 = new Map();
function H2(toks, z, R) {
  if (R <= 0) return 0;
  if (toks.length === 0) return 0;
  const key = JSON.stringify(toks) + '|' + z + '|' + R;
  const got = memo2.get(key); if (got !== undefined) return got;
  const vals = [];
  for (let i = 0; i < toks.length; i++) {
    const t = toks[i];
    if (t >= 2) { // A-move (never fires for all-ones; kept for generality)
      const nt = toks.slice(); nt[i] = t - 1; nt.sort((a,b)=>a-b);
      vals.push(H2(nt, z, R - 1));
    } else {      // B-move
      const nt = toks.slice(); nt.splice(i,1);
      vals.push(H2(nt, z + 1, R - 1));
    }
  }
  if (z >= 1) vals.push(1 ^ H2(toks, z - 1, R - 1));
  let m = 0;
  outer: for (;;m++) { for (const v of vals) if (v === m) continue outer; break; }
  memo2.set(key, m); return m;
}
// ---------- Engine 3: truly raw, no memo (small box only) ----------
function Hraw(toks, z, R) {
  if (R <= 0) return 0;
  if (toks.length === 0) return 0;
  const s = new Set();
  for (let i = 0; i < toks.length; i++) {
    const t = toks[i];
    if (t >= 2) { const nt = toks.slice(); nt[i] = t - 1; nt.sort((a,b)=>a-b); s.add(Hraw(nt, z, R - 1)); }
    else { const nt = toks.slice(); nt.splice(i,1); s.add(Hraw(nt, z + 1, R - 1)); }
  }
  if (z >= 1) s.add(1 ^ Hraw(toks, z - 1, R - 1));
  let m = 0; while (s.has(m)) m++;
  return m;
}

const audit = { checks: {} };

// ---------- V0a: H vs H2 (structural) over extended box ----------
{
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 16; k++)
    for (let z = 0; z <= Math.min(24, k + 8); z++)
      for (let R = 0; R <= Math.min(48, 2 * k + 16); R++) {
        pts++;
        const a = H(k, z, R), b = H2(Array(k).fill(1), z, R);
        if (a !== b) { bad++; if (badList.length < 10) badList.push({k,z,R,a,b}); }
      }
  audit.checks.V0a_engine_cross_structural = { points: pts, bad, badList };
}
// ---------- V0b: H vs Hraw (no memo) small box ----------
{
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 7; k++)
    for (let z = 0; z <= Math.min(10, k + 3); z++)
      for (let R = 0; R <= Math.min(16, 2 * k + 4); R++) {
        pts++;
        const a = H(k, z, R), b = Hraw(Array(k).fill(1), z, R);
        if (a !== b) { bad++; if (badList.length < 10) badList.push({k,z,R,a,b}); }
      }
  audit.checks.V0b_engine_cross_raw = { points: pts, bad, badList };
}
// ---------- V1: CF vs engine (extended census) ----------
{
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 20; k++)
    for (let z = 0; z <= 70; z++)
      for (let R = 0; R <= 200; R++) {
        pts++;
        const a = H(k, z, R), c = CF(k, z, R);
        if (a !== c) { bad++; if (badList.length < 10) badList.push({k,z,R,engine:a,cf:c}); }
      }
  audit.checks.V1_cf_vs_engine = { points: pts, bad, badList };
}
// ---------- V2: CF-only mex fixed-point ----------
{
  let pts = 0, bad = 0; const badList = [];
  for (let k = 1; k <= 40; k++) {
    for (let z = 0; z <= k + 8; z++)
      for (let R = 0; R <= 2 * k + 16; R++) {
        pts++;
        if (R === 0) { if (CF(k, z, 0) !== 0) { bad++; badList.push({k,z,R}); } continue; }
        const kids = new Set();
        kids.add(CF(k - 1, z + 1, R - 1));
        if (z >= 1) kids.add(1 ^ CF(k, z - 1, R - 1));
        let m = 0; while (kids.has(m)) m++;
        const c = CF(k, z, R);
        if (m !== c) { bad++; if (badList.length < 12) badList.push({k,z,R,mex:m,cf:c}); }
      }
  }
  audit.checks.V2_cf_fixed_point = { points: pts, bad, badList };
}
// ---------- V3: shell sweeps at large k ----------
{
  let pts = 0, bad = 0; const badList = [];
  const ks = [];
  for (let k = 41; k <= 64; k++) ks.push(k);
  ks.push(100, 200, 500);
  for (const k of ks) {
    for (let z = Math.max(0, k - 8); z <= k + 8; z++)
      for (let R = 0; R <= 2 * k + 16; R++) {
        pts++;
        let m = 0;
        if (R > 0) {
          const kids = new Set();
          kids.add(CF(k - 1, z + 1, R - 1));
          if (z >= 1) kids.add(1 ^ CF(k, z - 1, R - 1));
          while (kids.has(m)) m++;
        }
        const c = CF(k, z, R);
        if (m !== c) { bad++; if (badList.length < 12) badList.push({k,z,R,mex:m,cf:c}); }
      }
  }
  audit.checks.V3_shell_sweep = { points: pts, bad, badList };
}
// ---------- V4: tamper battery (fail-closed) ----------
{
  function CFt(k, z, R, mode) {
    if (k <= 0) return 0; if (R <= 0) return 0;
    if (z <= 0) { const base = CF(k - 1, 1, R - 1); return base === 0 ? 1 : 0; }
    if (z >= k + 1) {
      const m = (k % 2 === 1) ? k : k - 1;
      const m2 = mode === 'merge_shift' ? m + 2 : m;
      if (R % 2 === 1 && R <= m2) return 2;
      if (R % 2 === 0 && R <= m2) return 0;
      return mode === 'tail_flip' ? 1 - (k % 2) : (k % 2);
    }
    if (z % 2 === 1) {
      const j = (z - 1) / 2;
      if (k % 2 === 1) {
        const t2 = mode === 'twos_shift' ? k - 2 : k;
        if (R % 2 === 1 && R <= t2) return 2;
        if (R % 2 === 0) {
          if (R <= 2 * j) return 0;
          const t = R - (2 * j + 4);
          const edge = mode === 'band_edge' ? 2 * k - 2 * j - 4 : 2 * k - 2 * j - 2;
          if (t >= 0 && t % 4 === 0 && R <= edge) return 0;
          return 1;
        }
        return 1;
      } else {
        if (R % 2 === 1 && R <= k - 1) return 2;
        if (R % 2 === 0) {
          if (R <= 2 * j) return 0;
          const t = R - (2 * j + 4);
          if (t >= 0 && t % 4 === 0 && R <= 2 * k - 2 * j - 4) return 0;
          if (R <= 2 * k - 2 * j - 2) return 1;
          return 0;
        }
        return 0;
      }
    } else {
      const j = z / 2;
      const far = mode === 'far_shift' ? 2 * k - 2 * j + 3 : (mode === 'far_shift_down' ? 2 * k - 2 * j - 1 : 2 * k - 2 * j + 1);
      if (R % 2 === 1) {
        if (R <= 2 * j - 1) return 2;
        if (R === far) return 2;
        if (R <= 2 * k - 2 * j - 1) {
          const phase = mode === 'phase_flip' ? 2 : 0;
          return ((R - (2 * j + 1 + phase)) % 4 === 0) ? 1 : 0;
        }
        return k % 2;
      }
      if (k % 2 === 1) return R <= k - 1 ? 0 : 1;
      return 0;
    }
  }
  const modes = ['far_shift', 'far_shift_down', 'tail_flip', 'band_edge', 'twos_shift', 'phase_flip', 'merge_shift'];
  const res = {};
  for (const mode of modes) {
    let bad = 0;
    outer:
    for (let k = 1; k <= 30; k++)
      for (let z = 0; z <= k + 4; z++)
        for (let R = 1; R <= 2 * k + 12; R++) {
          const kids = new Set();
          kids.add(CFt(k - 1, z + 1, R - 1, mode));
          if (z >= 1) kids.add(1 ^ CFt(k, z - 1, R - 1, mode));
          let m = 0; while (kids.has(m)) m++;
          if (m !== CFt(k, z, R, mode)) { bad++; if (bad >= 3) break outer; }
        }
    res[mode] = { violations: bad, detected: bad > 0 };
  }
  audit.checks.V4_tamper_battery = res;
  audit.checks.V4_tamper_battery_all_detected = Object.values(res).every(r => r.detected);
}
fs.writeFileSync('output/audit.json', JSON.stringify(audit, null, 1));
const ok = audit.checks.V0a_engine_cross_structural.bad === 0 &&
           audit.checks.V0b_engine_cross_raw.bad === 0 &&
           audit.checks.V1_cf_vs_engine.bad === 0 &&
           audit.checks.V2_cf_fixed_point.bad === 0 &&
           audit.checks.V3_shell_sweep.bad === 0 &&
           audit.checks.V4_tamper_battery_all_detected === true;
console.log(JSON.stringify({
  ok,
  V0a: { points: audit.checks.V0a_engine_cross_structural.points, bad: audit.checks.V0a_engine_cross_structural.bad },
  V0b: { points: audit.checks.V0b_engine_cross_raw.points, bad: audit.checks.V0b_engine_cross_raw.bad },
  V1: { points: audit.checks.V1_cf_vs_engine.points, bad: audit.checks.V1_cf_vs_engine.bad },
  V2: { points: audit.checks.V2_cf_fixed_point.points, bad: audit.checks.V2_cf_fixed_point.bad },
  V3: { points: audit.checks.V3_shell_sweep.points, bad: audit.checks.V3_shell_sweep.bad },
  V4: audit.checks.V4_tamper_battery,
}));
