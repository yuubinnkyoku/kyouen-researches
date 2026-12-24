// g0_accounting_L19.mjs — g0_accounting_L18.mjs（出版 width85 キット・sha256 757101306…）の L=19 実行用最小パッチ版。
// 開示つき差分（会計本体・意味論は一切不変）: L=18 専用制御 l18_sweep_vs_direct（g5 size18 の増分sweep vs
// 直接法照合）を coefOf[5] 存在時のみ実行。L=19 では g5 の最大類サイズ ceil(87/5)=18 < 19 で自明扱いとなり
// coefOf から除外されるため、旧制御は swTab 未構築で crash する。スキップを明示記録するだけの差分。
// 由来: g0_accounting_L18.mjs — convention B g0会計の L パラメータ化版（高速レーン 2026-12-16・1045zセッション）。
// 出版版 g0_accounting_extended.ts（K0797・g0-accounting-extended-20261113・git blobはキットMANIFEST参照）
// からの派生。差分は開示つき:
//   (1) TypeScript型注釈を除去（node直実行のため・semantics不変）
//   (2) L を argv[2]（既定17）・WMIN を argv[3]（既定65）・WMAX を argv[4]（既定90）にパラメータ化
//   (3) wループの early-break（frontier連続性）を廃止し WMIN..WMAX の全幅を計上
//   (4) 出力JSONの claim 欄は本実行の実測値のみ（固定文を埋め込まない）
//   (5) L>=18 用の制御として g3 size29 witness の L=17 での再現（cm==17・K0797出版値）に加え
//       sweep_vs_direct 2点・base18制御4点（L非依存の同一計算）をそのまま保持
// 意味論は出版版と同一: classMax(類, 4g0^2, uOdd) = min_m max_{a,u} #{t in 0..size-1:
//   a - 4g0^2 t^2 - u t in QR(m)}（0込み・x^2 mod m 全列挙で厳密・合成法も正確）。
// classMax < L ⟹ L点行集合（全点行が同一 g0 形）はどの (a,u) でもどこかの法で死ぬ。
// 依存なし・決定的（乱数・日時不使用）。
const qrC = {};
const getQR = (m) => {
  if (!qrC[m]) { const s = new Uint8Array(m); for (let x = 0; x < m; x++) s[(x * x) % m] = 1; qrC[m] = s; }
  return qrC[m];
};
const BASE18 = [9, 11, 19, 23, 7, 5, 13, 17, 8, 16, 25, 27, 29, 31, 37, 41, 43, 47];
const EXTRA = [49, 121, 53, 59, 61, 67, 71, 73, 32, 64, 81, 125, 169, 79, 83];
const BIG = [343, 89, 97, 101, 103, 107, 109, 113, 127, 128, 243, 289, 131, 137, 139];
const COMBINED = [...BASE18, ...EXTRA, ...BIG];
function sweepBests(m, coef, uOdd, sMax) {
  const qr = getQR(m);
  const cnt = new Int16Array(m * m);
  const best = new Int16Array(sMax + 1);
  for (let s = 1; s <= sMax; s++) {
    const t = s - 1, tt = (coef * t * t) % m;
    for (let a = 0; a < m; a++) for (let u = 0; u < m; u++) {
      if (uOdd && m % 2 === 0 && u % 2 === 0) continue;
      let v = (a - tt - (u * t) % m) % m; if (v < 0) v += m;
      if (qr[v]) cnt[a * m + u]++;
    }
    let b = 0; for (let k = 0; k < cnt.length; k++) if (cnt[k] > b) b = cnt[k];
    best[s] = b;
  }
  return best;
}
function classMaxDirect(size, coef, uOdd, mods) {
  let best = Infinity, bestM = -1, wA = -1, wU = -1;
  for (const m of mods) {
    const qr = getQR(m); let bm = 0, wa = -1, wu = -1;
    for (let a = 0; a < m; a++) for (let u = 0; u < m; u++) {
      if (uOdd && m % 2 === 0 && u % 2 === 0) continue;
      let c = 0;
      for (let t = 0; t < size; t++) { let v = (a - (coef * t * t) % m - (u * t) % m) % m; if (v < 0) v += m; if (qr[v]) c++; }
      if (c > bm) { bm = c; wa = a; wu = u; }
    }
    if (bm < best) { best = bm; bestM = m; wA = wa; wU = wu; }
  }
  return { cm: best, bestM, witnessAU: [wA, wU] };
}
const L = parseInt(process.argv[2], 10) || 17;
const WMIN = parseInt(process.argv[3], 10) || 65;
const WMAX = parseInt(process.argv[4], 10) || 90;
const coefOf = {};
for (let g0 = 2; g0 <= 6; g0++) {
  if (Math.ceil(WMAX / g0) < L) break;
  coefOf[g0] = { coef: 4 * g0 * g0, uOdd: g0 % 2 === 0, sMax: Math.ceil(WMAX / g0) };
}
const swTab = {};
for (const g0 of Object.keys(coefOf).map(Number)) {
  const { coef, uOdd, sMax } = coefOf[g0];
  for (const m of COMBINED) swTab[g0 + ':' + m] = sweepBests(m, coef, uOdd, sMax);
}
function classMaxCombined(g0, size) {
  let best = Infinity, bestM = -1;
  for (const m of COMBINED) { const b = swTab[g0 + ':' + m][size]; if (b < best) { best = b; bestM = m; } }
  return { cm: best, bestM };
}
const accounting = {};
let frontier = WMIN - 1;
for (let w = WMIN; w <= WMAX; w++) {
  const forms = {}; let valid = true;
  for (const g0 of Object.keys(coefOf).map(Number)) {
    const size = Math.ceil(w / g0);
    if (size < L) { forms['g' + g0] = { size, trivial: true }; continue; }
    const r = classMaxCombined(g0, size);
    forms['g' + g0] = { size, cm: r.cm, bestM: r.bestM };
    if (r.cm >= L) valid = false;
  }
  accounting['w' + w] = { valid, forms };
  if (valid) frontier = w;
}
const controls = {};
controls.k0788_k0792_k0794_base18 = {
  w36: { g2: classMaxDirect(18, 16, true, BASE18).cm, g3: classMaxDirect(12, 36, false, BASE18).cm },
  w42: { g2: classMaxDirect(21, 16, true, BASE18).cm, g3: classMaxDirect(14, 36, false, BASE18).cm },
  w48: { g2: classMaxDirect(24, 16, true, BASE18).cm, g3: classMaxDirect(16, 36, false, BASE18).cm },
  w64: { g2: classMaxDirect(32, 16, true, BASE18).cm, g3: classMaxDirect(22, 36, false, BASE18).cm },
  expect: { w36: [6, 8], w42: [7, 10], w48: [7, 11], w64: [8, 13] },
};
controls.sweep_vs_direct = {
  g2_m16_s32: [swTab['2:16'][32], classMaxDirect(32, 16, true, [16]).cm],
  g3_m49_s28: [swTab['3:49'][28], classMaxDirect(28, 36, false, [49]).cm],
};
{ const r = classMaxDirect(29, 36, false, COMBINED); controls.g3_size29_failure = { cm: r.cm, bestM: r.bestM, witness_au: r.witnessAU }; }
// L=18 拡張固有の直接法クロスチェック: g5 size18（w=86/87 の新規類）を増分sweepと直接法で照合
{ if (coefOf[5]) { const sw = swTab["5:" + classMaxCombined(5, 18).bestM]; controls.l18_sweep_vs_direct = { g5_size18: [classMaxCombined(5, 18).cm, classMaxDirect(18, 100, false, [classMaxCombined(5, 18).bestM]).cm], g2_size44: [classMaxCombined(2, 44).cm, classMaxDirect(44, 16, true, [classMaxCombined(2, 44).bestM]).cm] }; } else { controls.l18_sweep_vs_direct = { skipped: true, reason: "g5 excluded from coefOf at this L (max class size < L, trivial)" }; } }
const out = {
  generated: '2026-12-16',
  params: { L, WMIN, WMAX, g0s: Object.keys(coefOf).map(Number) },
  frontier,
  accounting,
  controls,
  modulusLists: { BASE18, EXTRA, BIG, COMBINED_count: COMBINED.length },
};
console.log(JSON.stringify(out, null, 1));
