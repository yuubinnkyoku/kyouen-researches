// ---------------- MY: remaining-8 out-of-scope branch lean cycle census ----------------
// 目的: wave-5 後の残り8分岐（kept boundD3 計 6,262）について:
//   (1) e13EnumClasses によるクラス列挙と、e11 branchBoundD3・out-of-scope-38 表
//       （hardFpp/D2/D3/boundD3/nLive）との再照合（e15JudgeBranch と同一 semantics）
//   (2) e15WalkToReduced による group（reduced entry）集合の計算
//   (3) lean CF 歩行（行列・snapshot なし・pending 照合のみ）による周期 census:
//       全 group が割当たるまで「未割当 group の周期を1本歩いて途中照合」を繰り返し、
//       各周期の λ・group 数・類数・Σλ・maxlam を測る。
//       これは出版 streaming judge の周期ループと同じ割当 algorithm（判定のみ省略）。
//   pos(2062141,205) は出版 λ 測定が timeout（lam=-1）した唯一の分岐。cap は env MY_CAP
//   （既定 5G）。1 周期でも cap を超えたらその分岐の census は打ち切り（F3 と同じ根拠:
//   同一長周期上の未照合 group が個別に cap 歩を消費するのを防ぐ）。
//   出力は構造測定（judged ではない）。勝敗とは無関係。11x11 は UNKNOWN のまま。
const MY_BRANCHES = [
  ['pos(2062141,205)',       {hardFpp:2242, D2:98,  D3:0,    boundD3:2144, nLive:3168}],
  ['neg(1338397,1020548)',   {hardFpp:1770, D2:0,   D3:0,    boundD3:1770, nLive:2430}],
  ['pos(301729,60817)',      {hardFpp:5604, D2:228, D3:4670, boundD3:896,  nLive:1440}],
  ['pos(313921,113797)',     {hardFpp:756,  D2:68,  D3:0,    boundD3:688,  nLive:1152}],
  ['neg(2992580,1533781)',   {hardFpp:474,  D2:0,   D3:0,    boundD3:474,  nLive:918}],
  ['pos(639097,575521)',     {hardFpp:158,  D2:6,   D3:0,    boundD3:152,  nLive:360}],
  ['neg(17305348,12046613)', {hardFpp:4788, D2:0,   D3:4674, boundD3:114,  nLive:270}],
  ['pos(8875105,825266)',    {hardFpp:36,   D2:0,   D3:12,   boundD3:24,   nLive:54}],
  ['pos(2026009,53353)',     {hardFpp:3378, D2:162, D3:0,    boundD3:3216, nLive:4320}],
  ['pos(471745,99793)',      {hardFpp:2242, D2:98,  D3:0,    boundD3:2144, nLive:3168}],
];
// 注意: 分岐キー自身がカンマを含むため、MY_ONLY の区切りは ';' を使う
// （例: MY_ONLY='pos(2062141,205);neg(1338397,1020548)'）。
const MY_CAP = Number(process.env.MY_CAP || 5000000000);
// MY_MODE=first: 各分岐は最初の1周期（完了 or cap 超過）だけで打ち切り、残り周期は
// 未割当のまま次の分岐へ進む（大D分岐の代表 λ のみを測る計画表モード）。
const MY_MODE = process.env.MY_MODE || 'full';
const MY_ONLY = process.env.MY_ONLY ? process.env.MY_ONLY.split(';') : null;
for (const [key, exp] of MY_BRANCHES) {
  if (MY_ONLY && !MY_ONLY.includes(key)) continue;
  const tB = Date.now();
  const bm = branchModels.get(key);
  check(4n * bm.D >= E15_NUMMAX, `my ${key}: in-scope?!`);
  const classes = e13EnumClasses(bm);
  let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
  for (const cl of classes) {
    const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
    if (cl.type === 'DEAD') nDEAD++;
    if (live) nLive++;
    if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
  }
  check(nBoundD3 === branchBoundD3.get(key), `my ${key}: boundD3 ${nBoundD3} != e11 ${branchBoundD3.get(key)}`);
  check(nHardFpp === exp.hardFpp && nD2 === exp.D2 && nD3 === exp.D3 && nBoundD3 === exp.boundD3 && nLive === exp.nLive,
    `my ${key}: enum mismatch vs out-of-scope-38 (hf ${nHardFpp}/${exp.hardFpp} d2 ${nD2}/${exp.D2} d3 ${nD3}/${exp.D3} bd3 ${nBoundD3}/${exp.boundD3} live ${nLive}/${exp.nLive})`);
  const primUnion = []; const primUset = new Set();
  const clsPrims = classes.map(cl => e13Prims(cl.N));
  for (const pr of clsPrims) for (const l of pr) if (!primUset.has(l)) { primUset.add(l); primUnion.push(l); }
  const scratchA = new Float64Array(primUnion.length), scratchB = new Float64Array(primUnion.length);
  const groups = new Map(); let nUnresWalk = 0;
  for (let i = 0; i < classes.length; i++) {
    const w = e15WalkToReduced(bm.D, classes[i].N, classes[i].z, clsPrims[i], scratchA, scratchB);
    if (w.unresolved) { nUnresWalk++; continue; }
    const k = w.hp.toString() + '/' + w.hq.toString();
    if (!groups.has(k)) groups.set(k, { entryP: w.hp, entryQ: w.hq, clsIdx: [], pi: -1 });
    groups.get(k).clsIdx.push(i);
  }
  console.log(`MY ${key}: classes=${classes.length} DEAD=${nDEAD} live=${nLive} hardFpp=${nHardFpp} D2=${nD2} D3=${nD3} boundD3=${nBoundD3} primUnion=${primUnion.length} groups=${groups.size} unresReduce=${nUnresWalk} (enum+reduce ${((Date.now()-tB)/1000).toFixed(1)}s)`);
  // ---- lean cycle census（出版 judge の周期ループと同じ割当 algorithm・判定なし）----
  const tC = Date.now();
  const pending = new E15PendingNest();
  for (const [k, g] of groups) pending.set(g);
  const s = isqrtB(bm.D);
  const cycles = [];
  let sumLam = 0, maxLam = 0, nAssigned = 0, exceeded = false, exceedPos = 0;
  let branchWalkSec = 0;
  for (const [k0, g0] of groups) {
    if (g0.pi >= 0) continue;
    let hp = g0.entryP, hq = g0.entryQ, pos = 0;
    const tW = Date.now();
    let timedOut = false; let matchedCount = 0; let matchedCls = 0;
    for (;;) {
      const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
      const Pn = a * hq - hp; const Qn = (bm.D - Pn * Pn) / hq; hp = Pn; hq = Qn; pos++;
      if (hp === g0.entryP && hq === g0.entryQ) break;
      const g2 = pending.get(hp, hq);
      if (g2 !== undefined && g2.pi < 0) { g2.pi = pos; matchedCount++; matchedCls += g2.clsIdx.length; pending.delete(hp, hq); }
      if (pos % 100000000 === 0) { const now = Date.now(); console.log(`MY ${key}: walk pos=${pos} assigned=${nAssigned + matchedCount + 1}/${groups.size} rate=${(pos / ((now - tW) / 1000) / 1e6).toFixed(2)}M/s`); }
      if (pos > MY_CAP) { timedOut = true; break; }
    }
    const wSec = (Date.now() - tW) / 1000;
    branchWalkSec += wSec;
    if (timedOut) {
      exceeded = true; exceedPos = pos;
      // F3 と同じ根拠で打ち切り: 残り未割当 group はこの長周期（または別の長周期）に
      // 乗っている可能性が高く、個別再歩行は最悪 (group 数)×cap 歩を消費する。
      console.log(`MY ${key}: cycle EXCEEDED cap=${MY_CAP} at pos=${pos} (rate=${(pos / wSec / 1e6).toFixed(2)}M/s, ${wSec.toFixed(1)}s); branch census truncated`);
      break;
    }
    g0.pi = 0; pending.delete(g0.entryP, g0.entryQ);
    nAssigned += 1 + matchedCount;
    const clsOnCycle = matchedCls + g0.clsIdx.length;
    cycles.push({ lam: pos, groups: 1 + matchedCount, classes: clsOnCycle });
    sumLam += pos; if (pos > maxLam) maxLam = pos;
    console.log(`MY ${key}: cycle#${cycles.length} lam=${pos} groups=${1 + matchedCount} classes=${clsOnCycle} walkSec=${wSec.toFixed(1)} rate=${(pos / wSec / 1e6).toFixed(2)}M/s`);
    if (MY_MODE === 'first') { console.log(`MY ${key}: FIRST-ONLY mode: stopping after cycle#1 (remaining cycles/groups unassigned; representative lambda recorded)`); break; }
  }
  let nRemGroups = 0, nRemCls = 0;
  for (const [k, g] of groups) if (g.pi < 0) { nRemGroups++; nRemCls += g.clsIdx.length; }
  console.log(`MY ${key}: CENSUS cycles=${cycles.length} sumLam=${sumLam} maxLam=${maxLam} assignedGroups=${nAssigned}/${groups.size} remainingGroups=${nRemGroups} remainingClasses=${nRemCls} exceeded=${exceeded}${exceeded ? ' (lambda > ' + MY_CAP + ' on the truncated cycle)' : ''} censusSec=${branchWalkSec.toFixed(1)} totalSec=${((Date.now() - tB) / 1000).toFixed(1)}`);
}
console.log(`MY_TOTAL_BAD=${BAD}`);
console.log('MY_DONE');
