# s6rank89-0330z-20261220 — s=6, ep<0: q0 rank = 8 or 9 exactly (R89-UNIV)

定理 R89-UNIV の証明キット。s=6 かつ ep<0（Re(z⁶)>0, φ ∈ (π/13, π/12)）の全有理 spot で
box_q0 未満の達成 box 値を完全決定し、rank(box_q0) = 8 or 9 exactly を認証する。

## 内容

- `proof.md` — 主張・盤面・境界閉形式・gap カスケード・2 段階認証・達成族・交差 φ*・機械検証・依存関係
- `r89cert.js` — 検証器（node, 全演算 BigInt / Q(√3) 厳密）。モード: `enum` / `sweep` / `polyid` / `certify` / `all`
- `xcheck.js` — 独立 float 経路（A0..A8 + 区別不等式の全数チェック、viol=0）
- `model.js` — 盤面モデル（fourth-2355z kit と同一、SHA-256 は MANIFEST 参照）
- `outputs/r89-enum.json` — 158 spot（B≤40, A≤400）: 達成値リスト完全一致・族完全一致・rank8=131/rank9=27・D 不達成・達成値総数 27 不変
- `outputs/r89-sweep.json` — 357 spot（B≤60, A≤1200）: 族 box5 === 整数形（BigInt）・値鎖・crossBelow=62/crossAbove=295
- `outputs/r89-polyid.json` — 多項式恒等式 41 本（9 整数形 + 32 点恒等式）全部 zero=true
- `outputs/r89-certify.json` — 77,236 タスク全 OK、区別 9 本 OK、h 単調・端符号 OK、allOK=true

## 再実行

```sh
node r89cert.js all   # 全モード（certify は ~2 分）
node xcheck.js        # float 独立チェック
```

## 主結果

1. [PROVED] rank(box_q0) = 8 (φ > φ*) or 9 (φ < φ*)。box_q0 未満の達成値は
   {f8f4, minV, X, apex2, near, sr1, far, crossF} のうち crossF ≤ boxq0 を満たすもののみ。
2. [PROVED] 値鎖 D < f8f4 < minV < X < apex2 < near < sr1 < far < crossF, far < boxq0（窓全体）。
3. [PROVED] h = crossF − boxq0 は窓上厳密単調増加で交差は窓内にちょうど 1 つ（h(π/12) = 2−√3 > 0）。
4. [PROVED] D = g4−g8 は ep<0 で不達成（ep+ の最小達成値が ep− では f8f4 に交代）。
5. [COMPUTED] t* = cot φ* ∈ (3.995, 4.000)（境界 spot (799,200) rank8 / (4,1) rank9 の BigInt 挟み込み）。

## 関係

- K2692（本結果の knowledge 項目）、K2691（ep+ 側 rank=4、非対称の完成）、K2681（SHARP-core、
  f8f4 = D(T) の s=6 ep− 実例と一致）、K2686/K2690（整数形の一致）、fifth-0055z（残課題「rank≥7 の
  全称化」を解消し 8/9 exactly に決定）。
