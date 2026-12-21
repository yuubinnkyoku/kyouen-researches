# w105: witness calculus (定理 W)・flip-merge 存在基準 (定理 FM)・f=2 表 k=37..170 拡張

高速レーン 2026-12-03。w102 (K1581) の直接後続。

## 内容

- **proof.md**: 定理 W (witness 素数の完全特徴付け・全称) と定理 FM (alive フリップ対の
  存在は k が素数 ≡ 1 (mod 4) と同値・全単射つき) の完全証明、周期補題 (実効モジュラス
  公式) の証明概要、機械検証の範囲、限界。
- **w105.js**: 検証器。w102.js からコア (patternN/G, onPins, forcingFlag, pinState,
  cylinders, strictlyBlocked, ldcDead, trivialWits) を不改変移植し、列挙ループを増分集計
  (クラス文字列を保持しない・メモリ安全) に再構成。新規: witness calculus 検査一式
  (定理 W)、フリップ対検出と a10/a20 全単射検査 (定理 FM)、実効モジュラスによる最小周期
  (effA/effB/f2Period)、公表値回帰 (崩壊数 k=4..36・周期 k=4..36・フリップ対 k=5/13/17/29)。
- **outputs/w105_full_4_100.txt** / **101_130.txt** / **131_160.txt** / **161_170.txt**:
  per-k 行 (k, side, M, patterns, dead, forcing, starvation, killers, conflicts, collapse,
  period, flips, a10, a20) + サマリ。全 VIOLATION 0。k=4..160 の w102 互換列は
  w102 公表 output と 314/314 完全一致。k=161..170 は out-of-sample。

## 主張の要約

1. **定理 W** (両側・k ≥ 4・全称): witness-2 ⟺ tw2、witness-3 ⟺ tw3、
   witness-5 ⟺ tw5 ⟺ (5 | k ∧ 5 unpinned) (**5 ∤ k なら witness-5 なし** — K1583 と独立の繊維二分法で証明)
   証明)、p ≥ 7: witness-p ⟺ (ε_p = −1 ∧ p ≡ 3 (mod 4))、このとき forcing ∧ p | k。
   系: 飢餓 witness ⊆ {2,3,5} (w102 定理 L″ の独立再導出)。
2. **定理 FM** (両側・k ≥ 4・全称): Merge-Lemma フリップ対が alive として実在するのは
   k が素数 ≡ 1 (mod 4) のとき、かつそのときに限る。フリップは全単射で対数 = a10 = a20。
3. **f=2 崩壊・周期表の拡張** (有限計算): k=37..170 両側。k=121 = 24/48 (NPGL/GSPLIT)、
   k=169 = 20/40、フリップ対は 17 個の素数 ≡ 1 (mod 4) のみ (定理 FM どおり)。
4. **LDC 回帰**: 独立実装で k=4..160 を完全再現 (314/314 per-k 行一致)。

## 再現

```bash
node w105.js full 4 100     # 約 11s
node w105.js full 101 130    # 約 23s
node w105.js full 131 160    # 約 46s
node w105.js full 161 170    # 約 23s
```

## 関連

- K1581 (w102・定理 LDC): 本項の p≥7 特徴付けが定理 L/L″ を forcing 死の witness まで精密化。LDC バッテリを独立実装で再現。
- K1578 (命題 W・tw ⟹ dead)、K1577 (死亡構造)、K1576 (定理 Q・f=2 表 k=29..36)、
  K1573 (Merge Lemma・f=2 表 k=4..28): 回帰基準。
- 11×11 盤面探索への直接的効果なし (PGL(2,q) 軌道理論レーン・全時点 UNKNOWN・verdict 不消費)。