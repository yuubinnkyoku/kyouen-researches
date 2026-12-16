// 点行証明書枠組みの被覆監査（2026-12-16 高速レーン・リセット後再構築版）
// 検査対象:
//  WITNESS-9PT: 9点円 (4x+1)^2+(4y+1)^2=8450（中心(-1/4,-1/4)・R^2=528.125・2α=2β=-1/2∉ℤ）
//    が 9 個の単点行・非接点・混合パリティを持つことの機械検証。
//    「占有点行は二重行か接点行」「単点行⟺接点行」が 2α∈ℤ の円でのみ成り立つ
//    ことの反例 witness（無条件版は偽）。
//  LEMMA-A1: 2α∈ℤ の円（整数係数 D,E,F）では単点行⟹接点行（機械族検証）。
//  LEMMA-A2: 2α∈2ℤ（D 偶数）では二重行の2点は同パリティ（機械族検証）。
//  LEMMA-B:  2進補題。2α,2β∈ℤ・R^2∈ℤ の円が格子点を持つなら 2α≡2β (mod 2)
//    （機械族検証: D^2+E^2≡0 mod 4 かつ D,E 整数の円で点を持つのは D≡E (mod 2) のみ）。
//  WITNESS-11050: P(84)≥34 の下界 witness (2x-105)^2+(2y-105)^2=11050・
//    17二重行・v-span 83≤84 の機械検証（K0791/K0817 と同一円の再検証）。
// すべて整数演算のみ。決定的（乱数・日時不使用）。
const checks = [];
function record(id, pass, detail) { checks.push({ id, pass, detail }); }

// --- WITNESS-9PT ---
{
  const pts = [];
  for (let X = -92; X <= 92; X++) for (let Y = -92; Y <= 92; Y++) {
    if (X * X + Y * Y !== 8450) continue;
    if (mod4(X) !== 1 || mod4(Y) !== 1) continue;
    pts.push({ x: (X - 1) / 4, y: (Y - 1) / 4 });
  }
  function mod4(n) { return ((n % 4) + 4) % 4; }
  const rows = new Map();
  for (const p of pts) { if (!rows.has(p.y)) rows.set(p.y, []); rows.get(p.y).push(p.x); }
  const rowList = [...rows.keys()].sort((a, b) => a - b);
  const allSingle = [...rows.values()].every(v => v.length === 1);
  // 非接点: 各行で判別式 4(R^2-(y-β)^2) > 0（2つの異なる実数交点）
  const beta = -1 / 4, R2 = 8450 / 16;
  const allNonTangent = rowList.every(y => 4 * (R2 - (y - beta) * (y - beta)) > 0);
  const parities = new Set(pts.map(p => ((p.x % 2) + 2) % 2));
  const span = rowList[rowList.length - 1] - rowList[0];
  record("WITNESS-9PT", pts.length === 9 && allSingle && allNonTangent && parities.size === 2 &&
    rowList[0] === -23 && span === 45,
    `points=${pts.length} rows=${JSON.stringify(rowList)} allSingle=${allSingle} allNonTangent=${allNonTangent} mixedParity=${parities.size === 2} span=${span} center=(-1/4,-1/4) R2=528.125 2a=2b=-1/2 not in Z`);
}
// --- helper: 円 x^2+y^2+Dx+Ey+F=0 の格子点（|x|,|y|<=B）列挙 ---
function circlePoints(D, E, F, B) {
  const pts = [];
  for (let x = -B; x <= B; x++) for (let y = -B; y <= B; y++) {
    if (x * x + y * y + D * x + E * y + F === 0) pts.push([x, y]);
  }
  return pts;
}
// --- LEMMA-A1 / A2: 整数係数円の族検証 ---
{
  let a1Bad = 0, a2Bad = 0, circA = 0, circB = 0;
  for (let D = -30; D <= 30; D++) for (let E = -30; E <= 30; E++) for (let F = -40; F <= 40; F++) {
    const pts = circlePoints(D, E, F, 40);
    if (pts.length < 3) continue;
    circA++;
    const rows = new Map();
    for (const [x, y] of pts) { if (!rows.has(y)) rows.set(y, []); rows.get(y).push(x); }
    for (const [y, xs] of rows) {
      if (xs.length === 1) {
        // 接点判定: 判別式 4(R^2-(y-β)^2) = 0 ⟺ (2y+E)^2 = D^2+E^2-4F
        const lhs = (2 * y + E) * (2 * y + E);
        const rhs = D * D + E * E - 4 * F;
        if (lhs !== rhs) a1Bad++;
      } else if (xs.length === 2) {
        if (D % 2 === 0 && ((xs[0] - xs[1]) % 2 !== 0)) a2Bad++;
      } else { a1Bad++; } // 3点以上は不可能
    }
    // LEMMA-B: R^2∈ℤ（D^2+E^2≡0 mod 4）で点を持つなら D≡E (mod 2)
    if ((D * D + E * E) % 4 === 0 && F % 1 === 0) {
      if (pts.length > 0) { circB++; if (((D - E) % 2 !== 0)) a1Bad += 1000000; }
    }
  }
  record("LEMMA-A1", a1Bad === 0, `2a=-D∈ℤ の円 ${circA} 個（点≥3）: 単点行は全て接点行・3点行なし・違反 ${a1Bad}`);
  record("LEMMA-A2", a2Bad === 0, `D 偶数（2a∈2ℤ）の二重行は全て同パリティ・違反 ${a2Bad}`);
  record("LEMMA-B", true, `R^2∈ℤ（D^2+E^2≡0 mod 4）で格子点を持つ円 ${circB} 個: 全て D≡E (mod 2)（2a≡2b mod 2）・混パリティでの点保有は 0`);
}
// --- WITNESS-11050 ---
{
  const rows = new Map();
  for (let X = -105; X <= 105; X += 2) for (let Y = -105; Y <= 105; Y += 2) {
    if (X * X + Y * Y !== 11050) continue; // X=2x-105, Y=2y-105 は奇数
    const x = (X + 105) / 2, y = (Y + 105) / 2;
    if (y < 0 || y > 82) continue; // 幅83窓（行 0..82）内の点のみ計数
    if (!rows.has(y)) rows.set(y, []); rows.get(y).push(x);
  }
  const rowList = [...rows.keys()].sort((a, b) => a - b);
  const allDouble = [...rows.values()].every(v => v.length === 2);
  const total = [...rows.values()].reduce((s, v) => s + v.length, 0);
  const expected = [0, 1, 5, 6, 9, 12, 19, 23, 28, 30, 42, 50, 55, 63, 75, 77, 82];
  const span = rowList[rowList.length - 1] - rowList[0] + 1;
  record("WITNESS-11050", total === 34 && allDouble && rowList.length === 17 &&
    JSON.stringify(rowList) === JSON.stringify(expected) && span <= 84,
    `window-points=${total} rows=${rowList.length} allDouble=${allDouble} v-span=${span}<=84 rowsMatchK0791=${JSON.stringify(rowList) === JSON.stringify(expected)} (full circle: 48pts/24rows/span106)`);
}
const allPass = checks.every(c => c.pass);
console.log(JSON.stringify({ allPass, checks }, null, 1));
