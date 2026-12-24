// witness87_check.mjs — w=87 L=18 掃引の生残2件が 11050 円の 87 行窓への2配置であることの
// witness 機械検証（整数演算のみ・決定的・乱数不使用）。
//
// 幾何の要約（すべて下で機械検証する）:
//  C1: (2x−105)²+(2y−105)² = 11050（48 格子点）。窓 x∈[0,86] に 36 点・18 行（各行2点）
//      → 行集合 S1（直置）。
//  第2配置: C1 の x∈[19,105] 部分（36 点・18 行）を窓へ移したもの。行集合は S2。
//    - 平行移動で見る: (x,y)→(x−19,y−19) 移動後の円は (2x−67)²+(2y−67)² = 11050。
//    - 鏡映で見る: x→86−x 鏡映円 (2x−67)²+(2y−105)² = 11050 の窓 [0,86] 行集合。
//    - claim 1145z の表記 (2x−105)²+(2y−67)² = 11050 は x 並進前（行 19..105 側）の円で
//      y→86−y 鏡映により C1 と一致、行集合は同じ S2+19。
//  鏡映関係: S2 = {86−r : r∈S1}。
//  生残条件: 掃引（出版 width_sweep_L.mjs・sha256 88e198c7…）の rowMask 式
//    t = (a − 4i² − u·i) mod m が平方剰余（m ∈ {19,23,7,29,43,47}）
//  の AND が全素数で非零。実円のパラメータ:
//    C1: x²+y²−105x−105y+2750=0 → a = v²−4w = 25, u = 4·(x係数) = −420
//    第2配置の円: x²+y²−67x−67y−518=0（(2x−67)²+(2y−67)²=11050）→ a = 6561, u = −268
//  （y 鏡映版 x²+y²−67x−105y+1116=0 も a=6561・u=−268 で同一パラメータ）
//  実円パラメータが S の全行で live ⟺ 判別式 Δ(i)=a−4i²−u·i が QR mod m ⟺
//  掃引生残＝実円の mod パラメータ生存、の交叉検証になる。

// ── rowMask 構成（出版 width_sweep_L.mjs と同一式）──
const REST = [19, 23, 7, 29, 43, 47];
const NM = REST.length;
const wordsOf = REST.map(m => Math.ceil(m * m / 32));
const wOff = []; { let o = 0; for (const wn of wordsOf) { wOff.push(o); o += wn; } }
const TOTW = wOff[NM - 1] + wordsOf[NM - 1];
const W = 87;
const qrC = {};
const getQR = (m) => {
  if (!qrC[m]) { const s = new Uint8Array(m); for (let x = 0; x < m; x++) s[(x * x) % m] = 1; qrC[m] = s; }
  return qrC[m];
};
const rowMask = [];
for (let i = 0; i < W; i++) {
  const bs = new Uint32Array(TOTW);
  for (let mi = 0; mi < NM; mi++) {
    const m = REST[mi], qr = getQR(m), off = wOff[mi];
    const ii4 = (4 * i * i) % m;
    for (let a = 0; a < m; a++) { const am = a - ii4; for (let u = 0; u < m; u++) {
      let t = (am - u * i) % m; if (t < 0) t += m;
      if (qr[t]) { const bit = a * m + u; bs[off + (bit >> 5)] |= 1 << (bit & 31); }
    } }
  }
  rowMask.push(bs);
}
function survivalAND(S, a0, u0) {
  const res = [];
  for (let mi = 0; mi < NM; mi++) {
    const m = REST[mi], off = wOff[mi], wn = wordsOf[mi];
    const acc = new Uint32Array(wn);
    acc.fill(0xFFFFFFFF);
    for (const i of S) for (let k = 0; k < wn; k++) acc[k] &= rowMask[i][off + k];
    let any = false;
    for (let k = 0; k < wn; k++) if (acc[k] !== 0) { any = true; break; }
    const am = a0 % m, um = ((u0 % m) + m) % m;
    const bit = am * m + um;
    const liveAU = (acc[bit >> 5] & (1 << (bit & 31))) !== 0;
    res.push({ m, alive: any, liveActualCircle: liveAU });
  }
  return res;
}

// ── 円の格子点全列挙（整数演算）: (2x−cxE)²+(2y−cyE)² = rhs ──
function pointsOfCircle(cxE, cyE, rhs) {
  const pts = [];
  const r = Math.sqrt(rhs);
  const xmin = Math.floor((cxE - r) / 2) - 1, xmax = Math.ceil((cxE + r) / 2) + 1;
  for (let x = xmin; x <= xmax; x++) {
    const dx = 2 * x - cxE;
    const rem = rhs - dx * dx;
    if (rem < 0) continue;
    for (let s = 0; s * s <= rem; s++) {
      if (s * s === rem) {
        for (const sg of (s === 0 ? [1] : [1, -1])) {
          const dy = sg * s;
          if ((dy + cyE) % 2 !== 0) continue;
          pts.push([x, (dy + cyE) / 2]);
        }
      }
    }
  }
  return pts;
}
const C1 = pointsOfCircle(105, 105, 11050);        // (2x−105)²+(2y−105)²=11050
const C2pre = pointsOfCircle(105, 67, 11050);      // (2x−105)²+(2y−67)²=11050（x並進前・claim表記）
const C2tr = pointsOfCircle(67, 67, 11050);        // (2x−67)²+(2y−67)²=11050（平行移動後）
const C2mir = pointsOfCircle(67, 105, 11050);      // (2x−67)²+(2y−105)²=11050（x→86−x 鏡映円）

// ── 掃引生残（width_sweep_dump.mjs による独立再導出・chunk進行は元 state と完全一致済み）──
const S1 = [0, 1, 5, 6, 9, 12, 19, 23, 28, 30, 42, 50, 55, 63, 75, 77, 82, 86]; // 直置 x∈[0,86]
const S2 = [0, 4, 9, 11, 23, 31, 36, 44, 56, 58, 63, 67, 74, 77, 80, 81, 85, 86]; // 平行移動版

const checks = {};
const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const key = (p) => p.join(",");
const setOf = (pts) => [...new Set(pts.map(key))].sort();
const rowsOf = (pts) => [...new Set(pts.map(([x]) => x))].sort((a, b) => a - b);
const eachRowDouble = (pts) => {
  const cnt = {};
  for (const [x] of pts) cnt[x] = (cnt[x] || 0) + 1;
  return pts.length === 36 && Object.keys(cnt).length === 18 && Object.values(cnt).every(v => v === 2);
};

// (1) C1 直置
const win1 = C1.filter(([x]) => x >= 0 && x <= 86);
checks.c1_full_points = C1.length; // 48
checks.c1_window = { points: win1.length, rows: rowsOf(win1).length };
checks.c1_rows_match_S1 = eq(rowsOf(win1), S1);
checks.c1_each_row_double_36pts = eachRowDouble(win1);

// (2) 第2配置: 平行移動 (x−19, y−19)
const win2src = C1.filter(([x]) => x >= 19 && x <= 105);
const placement2 = win2src.map(([x, y]) => [x - 19, y - 19]);
checks.p2_rows_match_S2 = eq(rowsOf(placement2), S2);
checks.p2_each_row_double_36pts = eachRowDouble(placement2);
checks.p2_on_shifted_circle = placement2.every(([x, y]) =>
  (2 * x - 67) * (2 * x - 67) + (2 * y - 67) * (2 * y - 67) === 11050);
checks.p2_equals_indep_enum_C2tr_window = eq(setOf(placement2),
  setOf(C2tr.filter(([x]) => x >= 0 && x <= 86)));

// (3) 第2配置の鏡映表示: x→86−x 鏡映円 C2mir の窓 [0,86]
const win2mir = C2mir.filter(([x]) => x >= 0 && x <= 86);
checks.p2mirror_rows_match_S2 = eq(rowsOf(win2mir), S2);
checks.p2mirror_each_row_double_36pts = eachRowDouble(win2mir);

// (4) claim 表記の x並進前円 C2pre との整合: C2pre は C1 の y→86−y 鏡映
checks.c2pre_is_y_mirror_of_C1 = eq(
  setOf(C2pre), setOf(C1.map(([x, y]) => [x, 86 - y])));
const win2pre = C2pre.filter(([x]) => x >= 19 && x <= 105);
checks.c2pre_rows19to105_match_S2plus19 = eq(rowsOf(win2pre), S2.map(r => r + 19));
checks.c2pre_each_row_double_36pts = eachRowDouble(win2pre);

// (5) 行集合の鏡映関係
checks.mirror_S2_eq_86minus_S1 = eq(S1.map(r => 86 - r).sort((a, b) => a - b), S2);

// (6) 生残条件（掃引 rowMask AND）と実円パラメータの live 検証
const surv1 = survivalAND(S1, 25, -420);      // C1: a=v²−4w=105²−4·2750=25, u=4·(−105)=−420
const surv2 = survivalAND(S2, 6561, -268);    // (2x−67)²+(2y−67)²: a=67²−4·(−518)=6561, u=4·(−67)=−268
checks.survival_S1 = surv1;
checks.survival_S2 = surv2;
checks.survival_all_alive = surv1.every(r => r.alive) && surv2.every(r => r.alive);
checks.actual_circle_params_live_all = surv1.every(r => r.liveActualCircle) && surv2.every(r => r.liveActualCircle);

// (7) 行集合の妥当性
checks.S1_valid = S1.length === 18 && S1.every((r, i) => r >= 0 && r <= 86 && (i === 0 || S1[i - 1] < r));
checks.S2_valid = S2.length === 18 && S2.every((r, i) => r >= 0 && r <= 86 && (i === 0 || S2[i - 1] < r));

checks.all = Object.entries(checks).filter(([k, v]) => typeof v === "boolean" && k !== "all").every(([k, v]) => v === true);

console.log(JSON.stringify({
  witness: "w=87 L=18 sweep survivors = 11050-circle placements (36 pts, 18 double rows each)",
  S1, S2, checks,
}, null, 1));
