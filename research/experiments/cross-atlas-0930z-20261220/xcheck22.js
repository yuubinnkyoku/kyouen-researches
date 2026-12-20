'use strict';
// xcheck22.js — independent re-implementation (recursive combination enumeration
// + model.js box5) cross-checking prescan22.js on 4 spots (fast lane s11, 0930z).
// Verifies: q0count, otherPinCount, distinct, belowDistinct+belowForms set,
// global min (value/count/subs), ep+ achievers == S+-, ep- achiever structure
// totals (perPole 91/91, poleNone 480 in 120 groups of 4, poleBoth 0).
const { model_points, box5, cipow } = require('./model.js');
const K = 12;
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); vals.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  vals.push(nk);
  return vals;
}
function rungOf(idx) { return idx < 2 ? 0 : Math.floor((idx + 2) / 4); }
function xcheck(A, B, side) {
  const at = atoms(A, B);
  const pinEpPlus = at[2 * K - 2] + at[2 * K - 1];
  const pinEpMinus = at[1] + at[2 * K - 1];
  const pin = side === 'ep+' ? pinEpPlus : pinEpMinus;
  const otherPin = side === 'ep+' ? pinEpMinus : pinEpPlus;
  // form universe for below identification (independent construction)
  const names = [];
  for (let r = 1; r <= K; r++) { names.push('f' + 2 * r); names.push('g' + 2 * r); }
  names.push('1');
  const vmap = new Map();
  const addForm = (val, nm) => { if (!vmap.has(val)) vmap.set(val, new Set()); vmap.get(val).add(nm); };
  for (let i = 0; i < names.length; i++) {
    addForm(at[i], '+' + names[i]); addForm(-at[i], '-' + names[i]);
    addForm(2n * at[i], '+2' + names[i]); addForm(-2n * at[i], '-2' + names[i]);
    for (let j = i + 1; j < names.length; j++) {
      for (const [si, sj] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
        const nm = (si > 0 ? '+' : '-') + names[i] + (sj > 0 ? '+' : '-') + names[j];
        addForm(at[i] * BigInt(si) + at[j] * BigInt(sj), nm);
      }
    }
  }
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const cur = [];
  const counts = new Map();
  const pinSubs = [], otherPinSubs = [], minSubs = [];
  let minVal = null, minCount = 0, pinCount = 0, otherPinCount = 0;
  function rec(start, depth) {
    if (depth === 5) {
      const box = box5(pts, cur);   // model.js box5 (shared, different code path)
      const cnt = counts.get(box) || 0;
      counts.set(box, cnt + 1);
      if (box === pin) { pinCount++; if (pinSubs.length < 4000) pinSubs.push(cur.slice()); }
      if (box === otherPin) { otherPinCount++; if (otherPinSubs.length < 4000) otherPinSubs.push(cur.slice()); }
      if (minVal === null || box < minVal) { minVal = box; minCount = 1; minSubs.length = 0; minSubs.push(cur.slice()); }
      else if (box === minVal) { minCount++; minSubs.push(cur.slice()); }
      return;
    }
    for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, depth + 1); cur.pop(); }
  }
  rec(0, 0);
  let belowDistinct = 0;
  const belowForms = new Set();
  let universeMiss = 0;
  for (const [val, cnt] of counts) {
    if (val < pin) {
      belowDistinct++;
      const fs = vmap.get(val);
      if (!fs) universeMiss++; else for (const nm of fs) belowForms.add(nm);
    }
  }
  // ep- structure totals
  let struct = null;
  if (side === 'ep-') {
    const perPole = [0, 0];
    const poleNoneGroups = new Map();
    let poleBoth = 0;
    for (const ix of pinSubs) {
      const poles = ix.filter(i => i < 2);
      if (poles.length === 2) { poleBoth++; continue; }
      if (poles.length === 1) { perPole[poles[0]]++; continue; }
      const kk = ix.filter(i => i >= 2).map(rungOf).sort((a, b) => a - b).join(',');
      poleNoneGroups.set(kk, (poleNoneGroups.get(kk) || 0) + 1);
    }
    const sizes = [...poleNoneGroups.values()];
    struct = {
      total: pinSubs.length, poleBoth, perPole,
      poleNone: [...poleNoneGroups.values()].reduce((s, x) => s + x, 0),
      poleNoneGroupCount: poleNoneGroups.size,
      allGroupsSize4: sizes.every(s => s === 4),
    };
  }
  return {
    K, A, B, side,
    pinCount, otherPinCount, distinct: counts.size,
    belowDistinct, belowForms: [...belowForms].sort(), universeMiss,
    min: minVal.toString(), minCount, minSubs: minSubs.map(ix => ix.join(',')),
    struct,
  };
}
function main() {
  const out = [
    xcheck(14, 1, 'ep-'),
    xcheck(143, 10, 'ep-'),
    xcheck(41, 3, 'ep+'),
    xcheck(251, 18, 'ep+'),
  ];
  console.log(JSON.stringify(out));
}
main();
