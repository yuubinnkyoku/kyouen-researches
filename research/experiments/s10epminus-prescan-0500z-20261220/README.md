# s=10 ep<0 q0 rank prescan (fast lane s11, 0500z second task, 2026-12-20)

s=10, ep<0 (Re(z^10) > 0, φ ∈ (π/21, π/20)) の prescan。model_points(6, A, B) 26 点、
C(26,5) = 65,780 集合を B≤40 の 156 spot で全列挙し、box_q0 未満の達成値を
原子線形形式 (±atom±atom, M = N^6 正規化, 原子 f_{2r}/g_{2r} r=1..6 + 定数) で
BigInt 厳密同定した。結果はすべて [COMPUTED] (有限列挙) / [OBSERVED] (float) で、
全称証明は次回の certify で行う。

## 主な結果

1. **below-set**: 26 常時形式 + 3 条件付き形式 (入れ子, 高 t 側でのみ box_q0 未満):
   - 常時: +f4+g4, +f6+g6, +f8+1, +f8+g8, +g12+1, +g2+f6, +g2+f8, +g4+f6,
     -f2+f10, -f2+f12, -f2+g10, -f2+g12, -f2+g2, -f2+g8, -f4+f10, -f4+f12,
     -f4+g10, -f4+g4, -f4+g6, -f4+g8, -f6+f12, -f6+g10, -f6+g6, -f6+g8,
     -f8+f12, -f8+g8
   - 条件付き: +f10+1 (68/156 spot) ⊃ +g4+f8 (43) ⊃ +g6+f8 (31)
   - 未同定値 0 (全 below 値が候補形式に厳密一致)
2. **rank(box_q0) ∈ {27, 28, 29, 30}** (4 相位): 88/25/12/31 spot。
   box_q0 交差は 3 本 (t = cot φ, float): +f10+1×boxq0 @ 6.486055、
   +g4+f8×boxq0 @ 6.548211、+g6+f8×boxq0 @ 6.571333 (すべて interior、高 t 順)。
   K2689 の観測下界 rank ≥ 23 を 27..30 に精密化。
3. **達成値総数 67 不変** (全 156 spot、s=6: 27 / s=8: 45 / s=10: 67)。
4. **交差 14 本 (ラベル 15 → 重複 1 除去)**: interior 12 本 + 境界 2 本。
   - 境界 (φ=π/20, ep=0 退化点, t=6.3137515…): +f8+g8 = −f2+g2 と
     −f2+f12 = −f2+g2 (f12 = g2) が境界で縮退。strip C0/C1 処理が必要
     (s=8 の領域 A touches と同様)。両者の reduced 多項式は次数 5 の共通因子を持つ。
   - interior 12 本に同一地点の一致なし (s=8 の t6 型の一致は存在しない)。
     → pin 12 本 + 境界 strip。pairwise gcd の共有因子はすべて次数 ≤ 2
     (窓外の根、t=±1 系) で samePoint は境界組のみ。
   - 重複: (+f4+g4 × −f6+g8) と (+g4+f6 × −f4+g8) は同一差関数
     (f4+g4+f6−g8)。
5. **整数多項式検査**: 交差の P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12) について
   P_h(A/B)·B^12 === ゲーム整数値差 を 12 ペア × 6 spot で exact 検査、不一致 0。
   K=6 枠組 (tstar8 の s=8 版の一般化) がそのまま動く。

## 次回の certify に必要なもの (見積り)

- 型数: 65,780 集合の pair 分解は s=8 (26,334 → 6,526 型) 比で ~2.5 倍の
  16,000 型程度と推定。gap 条件は below 29 値の鎖 + 12 pin + 境界で
  s=8 (58 条件) の ~2 倍強。
- 境界 φ0 = π/20 の原子値は Q(α) (α = 2cos(π/10), 5 次単拡大... cos(π/10) =
  cos18° = √(10+2√5)/4 は 4 次) に落ちる → s=8 の F4 体演算を Q(√5) 拡張
  (cos18° ∈ Q(√5)) にする必要がある。
- LEOR 分岐・GE min 設計則・pin 辺端拡張・部分窓達成族分離を最初から適用。
- 交差の単調性認証は 14 本 (mono 14)。

## 再現

```bash
node prescan10.js 20   # ~3 s, 41 spot
node prescan10.js 40   # ~12 s, 156 spot
```

## ファイル

- `model.js` — 盤面生成 (s8epminus-rank kit と同一)。
- `prescan10.js` — spot 列挙 (exact Re(z^10)>0 + float 窓スクリーン) →
  C(26,5) 全列挙 (BigInt) → below 値の形式同定 (338 候補から exact) →
  dense pair scan (4000 サンプル) + float 二分 → 交差重複除去 (差関数で正規化) →
  整数多項式化 P_h = (1+t²)^6·h → exact spot 検査 → (1+t²) 芸術除去後の
  pairwise gcd 表。
- `outputs/prescan-b20.json`, `outputs/prescan-b40.json` — 実行結果。
- `MANIFEST-sha256.txt` — sha256。
