// verify_death_theorems.js — 定理1(D類@m=14・mod 19障害)と定理2(C類実効上限14)の
// 機械検証。定理自体は紙証明だが、以下を確認する:
//  V1: 予算上限 configMaxM([1,3,3,2])=14・[2,2,2,3]=16（出版calibと同一コード）
//  V2: 定理1のmod 19フィルタ: 全 a∈[0,14) で 19 ∤ (91+24a)（第一段階で全滅）
//  V3: 定理1の恒等式導出の各ステップを数値で検証（ランダム3集合で ΣPS=2Σ 等）
//  V4: 定理2の計数表: 全エッジ割当 (Ey1,Ex1)∈{0,1}² で min(col0,col1,col2)上限
//  V5: 定理2の鍵ステップ: m≥15 で col0→Ey1=Ex1=1→col1→Ex0=1→安全性矛盾
//  V6: m=12の224証人で機構分解モデルがisMaximalTypeと完全一致（0 uncovered）
'use strict';
const fs = require('fs');
function maskHeights(H) {
  const hs = []; let h = H;
  while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; }
  return hs;
}
function pairSumsOf(H) {
  const hs = maskHeights(H); const out = [];
  for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) out.push(hs[i] + hs[j]);
  return out;
}
const checks = [];
function chk(name, ok, detail) { checks.push({ name, ok, detail }); }

// V1: configMaxM の再実装（sconstruct_22m.js と同一ロジック）
function configMaxM(profile) {
  const C2 = (k) => (k * (k - 1)) / 2;
  let best = Infinity;
  for (let i = 0; i < 4; i++) {
    const ki = profile[i];
    if (ki === 3) continue;
    let pairSum = 0, p1 = 0, p2 = 0;
    for (let j = 0; j < 4; j++) {
      if (j === i) continue;
      pairSum += C2(profile[j]);
      if (j === (i ^ 1)) p1 = profile[j];
      if (j === (i ^ 2)) p2 = profile[j];
    }
    const boundB = ki === 0 ? (p1 + p2) : ki * pairSum + p1 + p2;
    best = Math.min(best, boundB + ki);
  }
  return best;
}
chk('V1a configMaxM([1,3,3,2])=14', configMaxM([1,3,3,2]) === 14, configMaxM([1,3,3,2]));
chk('V1b configMaxM([2,2,2,3])=16', configMaxM([2,2,2,3]) === 16, configMaxM([2,2,2,3]));
chk('V1c configMaxM([1,2,3,3])=13', configMaxM([1,2,3,3]) === 13, configMaxM([1,2,3,3]));

// V2: 定理1 mod 19フィルタ
let v2ok = true, v2ex = [];
for (let a = 0; a < 14; a++) {
  if ((91 + 24 * a) % 19 === 0) { v2ok = false; v2ex.push(a); }
}
chk('V2 mod19: no a in [0,14) with 19|(91+24a)', v2ok, v2ex);
// 念のため解の所在: a≡16 (mod 19)
chk('V2b solution class a≡16 (mod 19)', (91 + 24 * 16) % 19 === 0, (91 + 24 * 16) / 19);

// V3: 恒等式の構成要素を数値検証
// (i) ΣPS(3集合) = 2·Σ(要素)
let v3a = true;
for (let t = 0; t < 2000; t++) {
  const s = new Set(); while (s.size < 3) s.add(Math.floor(Math.random() * 30));
  const arr = [...s];
  const ps = pairSumsOf((1 << arr[0]) | (1 << arr[1]) | (1 << arr[2]));
  if (ps.reduce((x, y) => x + y, 0) !== 2 * arr.reduce((x, y) => x + y, 0)) v3a = false;
}
chk('V3a sum(PS(3set))=2*sum(set) random 2000', v3a, '');
// (ii) 定理1の連立: 3B+w=91+6a かつ 4B=91+5w を満たす整数解 (a,w,B) の検査
//      → w=(91+24a)/19, B=(91+5w)/4。a∈[0,14)で解なし、a=16で w=47/19? 再確認
let v3sols = [];
for (let a = -100; a <= 100; a++) {
  if ((91 + 24 * a) % 19 !== 0) continue;
  const w = (91 + 24 * a) / 19;
  if ((91 + 5 * w) % 4 !== 0) continue;
  const B = (91 + 5 * w) / 4;
  if ((91 + 6 * a - w) % 3 !== 0) continue;
  if ((91 + 6 * a - w) / 3 !== B) continue;
  v3sols.push({ a, w, B });
}
chk('V3b integer solutions of identity system near range', v3sols.length > 0,
  v3sols.slice(0, 5).map(s => `a=${s.a},w=${s.w},B=${s.B}`).join('; '));

// V4: 定理2計数表
const C2f = (k) => (k * (k - 1)) / 2;
function cBound(m, Ey1, Ex1, Ey0, Ex0) {
  // col0: (b)=2*(C(2,2)+C(2,2)+C(3,2))=10, c1=2*[Ey1], c2=2*[Ex1]
  // col1: (b)=10, c1=2*[Ey1], c2=3*[Ex0]
  // col2: (b)=10, c1=3*[Ey0], c2=2*[Ex1]
  const c0 = 10 + 2 * Ey1 + 2 * Ex1;
  const c1 = 10 + 2 * Ey1 + 3 * Ex0;
  const c2 = 10 + 3 * Ey0 + 2 * Ex1;
  return { c0, c1, c2, min: Math.min(c0, c1, c2) };
}
let best = -1, bestCfg = null;
for (const [Ey0, Ey1] of [[0, 0], [0, 1], [1, 0]]) for (const [Ex0, Ex1] of [[0, 0], [0, 1], [1, 0]]) {
  // 安全性: Ey0∧Ey1 禁止・Ex0∧Ex1 禁止（上のループは既に除外済み）
  const r = cBound(0, Ey1, Ex1, Ey0, Ex0);
  if (r.min > best) { best = r.min; bestCfg = { Ey0, Ey1, Ex0, Ex1, ...r }; }
}
chk('V4 class-C effective max m = min+2', best + 2 === 14, JSON.stringify(bestCfg));

// V5: m=15で全割当が死ぬことを明示
let v5dead = true, v5alive = [];
for (const [Ey0, Ey1] of [[0, 0], [0, 1], [1, 0]]) for (const [Ex0, Ex1] of [[0, 0], [0, 1], [1, 0]]) {
  const r = cBound(0, Ey1, Ex1, Ey0, Ex0);
  if (r.min >= 13) v5alive.push({ Ey0, Ey1, Ex0, Ex1, ...r });
}
chk('V5 no edge assignment covers m=15 (need min>=13)', v5alive.length === 0, JSON.stringify(v5alive));

// V6: 224証人で機構分解が完全（uncovered 0）
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let uncov = 0, n = 0;
for (const prof of data.profiles) {
  if (!prof.dump) continue;
  for (const W of prof.dump) {
    n++;
    const H = W, PS = W.map(pairSumsOf);
    const full = (1 << 12) - 1;
    const Ey0 = H[0] & H[1], Ey1 = H[2] & H[3], Ex0 = H[0] & H[2], Ex1 = H[1] & H[3];
    for (let i = 0; i < 4; i++) {
      if (maskHeights(H[i]).length === 3) continue;
      const hs = maskHeights(H[i]);
      let D = 0;
      for (let j = 0; j < 4; j++) { if (j === i) continue; for (const s of PS[j]) for (const a of hs) { const t = s - a; if (t >= 0 && t < 12) D |= 1 << t; } }
      let B = D;
      if (i >> 1 === 0 ? Ey1 !== 0 : Ey0 !== 0) B |= H[i ^ 1];
      if ((i & 1) === 0 ? Ex1 !== 0 : Ex0 !== 0) B |= H[i ^ 2];
      if ((full & ~H[i] & ~B) !== 0) uncov++;
    }
  }
}
chk('V6 mechanism model = predicate on 224 witnesses (0 uncovered cols)', uncov === 0 && n === 224, `n=${n}, uncovered=${uncov}`);

const bad = checks.filter(c => !c.ok);
console.log(JSON.stringify({ checks, ALL_PASS: bad.length === 0 }, null, 1));
