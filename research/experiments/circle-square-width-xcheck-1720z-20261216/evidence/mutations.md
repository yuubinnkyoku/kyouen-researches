# MUT 記録 — circle-square-width-1745z-20261216（K2538）外部変異 4 種

スクラッチコピー（mut/mA.js … mut/mD.js）に 1 箇所ずつ変異を注入して実行。
対照（無変異）は X1 の 3 回実行すべて allPass=true。

## 変異と結果（4/4 kill）

### MUT-A: 予算 4 → 6（README 記載の「予算 +2 で n₀ 反転」）
- 箇所: `Plo[n] > BigInt(4 * (n - 1)) * E12` → `BigInt(6 * (n - 1)) * E12`（THRESH-SQ 系）
- 結果: rc=1・`CHK-THRESH-SQ FAIL :: square threshold n0: got 158 expected 72` → **kill**
- 補足: 予算を 6 にすると閾値は 72 → 158 に移動（P_lo(158) が初めて 6(n−1) を超える）。
  検査の pin（eq(t,72)）が正しく反転を検出。

### MUT-B: K_P 予算 4 → 4.1（README 記載の「K_P 予算 4.1 でピン破壊」）
- 箇所: `const KP4 = (n) => KPbudget(n, 4, 1);` → `KPbudget(n, 41, 10);`
- 結果: rc=1・`CHK-KP4-TABLE FAIL :: KP4(140): got 113 expected 111` → **kill**
  （連鎖: `CHK-LB3-UPSET FAIL :: new up-set k=12: got 134 expected 133`）

### MUT-C（XR 独自）: sqrtLo24 off-by-one（sqrt 下界の破壊）
- 箇所: `function sqrtLo24` の `return x;` → `return x + 1n;`
- 結果: rc=1・`CHK-P-CROSS-K2534 FAIL :: P_lo(89): got "392.152126237830" expected
  "392.152126237741"` → **kill**
  （連鎖: CHK-S-SQ の S_lo(182) 窓が公刊値を除外・CHK-LEMMA-SQUARE-GEO の
  witness perim n=3 が 8.000000000004 ≠ 8）
- 補足: K2533/K2534/K2538 全体の交叉ピン（P_lo(89) 文字列）が sqrt 実装の
  境界破壊を検出することを確認。

### MUT-D（XR 独自）: Lmax 分母 6 → 7（⌊k(k−1)/6⌋ → ⌊k(k−1)/7⌋）
- 箇所: `const Lmax = (k) => Math.floor(k * (k - 1) / 6);` → `/ 7`
- 結果: rc=1・`CHK-LB3-UPSET FAIL :: K2535 up-set cross k=12: got 139 expected 140` → **kill**
- 補足: 直線項の計数定数の改変が K2535 交叉表の再構成で検出されることを確認。

## 内部 CHK-MUT（出版スクリプト組み込み・X1 で再確認）

- 予算 4 → 9/2: 閾値 72 → 91 へ移動（mut1_threshold_9halves = 91）✓
- 軸ベクトル (+1,0),(−1,0) 欠落: P_lo(89) 変化 ✓
- K_P^{(4)}(133) + 5: 決定行反転（11 が排除されなくなる）✓
