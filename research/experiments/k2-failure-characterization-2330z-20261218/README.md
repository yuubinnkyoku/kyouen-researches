# k2-failure-characterization-2330z-20261218 — 定理 F（k=2 failure の完全特徴付け）+ k2scan-1e7 エラッタ

2026-12-18 高速レーン 2330z セッション（2100z〜2240z スレッドの継続）。
K2643 resume ⑤「failure 族 52,284 の (A,B) 条件の特徴付け」を完了し、
さらに走査範囲のエラッタを確定した。

## ハイライト

1. **定理 F（全称・機械証明）**: k=2 クラス（m = p²u）は
   **failure ⟺ A² − 4AB − B² > 0 ⟺ t = A/B > 2+√5**。
   failure のとき W = D = 2x₂ = 8AB(A²−B²)u。
   52,284（実は 98,079）の failure 族が単一の二次不等式で完全に説明される。
2. **エラッタ**: 公表の k2scan-1e7 走査（217,866 素数・52,284 族）は
   外側ループ上限により **A ≤ 2236** で打ち切られていた（p ≤ 10⁷ の完全
   列挙ではない）。完全列挙は **332,180 ユニット・98,079 failure**。
   族の正当性は不変（p ≤ 4,999,696 で完全）。
3. **系 F1**: failure ⟹ W ≡ 0 mod 16（K2623 の mod 8 を強化）・
   k=2 の failure はすべて非 w2。
4. **系 F3**: 閾値直下セルで gap = 2u(A²−B²)|A²−4AB−B²|、
   最小例は負の Pell 方程式 (A−2B)²−5B² = −1 の解 (4,1)（p=17・gap=30u）。

## 内容

- `proof.md` — 定理 F の主張と証明構造（Part 1 恒等式連鎖 + Part 2
  セル完全列挙）、系 F1〜F4、エラッタの詳細、エピステミック状態表。
- `scripts/failchar.py` — 定理 F 検証本体（Part 1 + Part 2）。269 原子
  多項式（26 要素ペア差 325 + gap 原子 96・重複除去）の厳密 Sturm 根分離、
  ゾーン精密化（互いに疪・gcd 根同一性マージ）、有理根カット、
  セル完全列挙（R⁻ 33 セル + t=2、R⁺ 16 セル + t=3）、
  タイル被覆カバレッジ監査。1.1 秒・決定的。
- `scripts/failcount.py` — p ≤ 10⁷ 完全列挙（A ≤ √(2·10⁷)）。
  gap₁ = 0 ⟺ A²−4AB−B² > 0 の完全一致（332,180 ユニット・0 不一致）
  と総数 98,079 の再現、failure 値 W = D = 2x₂ の全数確認。
- `scripts/failcount2.py` — k2scan.py のループ構造（外側
  `while 2*A*A - 1 < Pmax + 2*A` 込み）の正確な複製。
  217,866/52,284・max A = 2236 を再現しエラッタを確定。
- `scripts/brutefail.py` — 完全独立レッグ。m ≤ 3×10⁵ の全 2902 クラスで
  10 点集合を S10a パラメータ化から再生（円周全列挙で点集合自体を検証
  （m ≤ 10⁵））、C(10,5) = 252 部分集合の総当たり span から W・D を
  直接計算し failure を判定。閉形式とは独立に 78/78 failure が
  A²−4AB−B² > 0 と一致。W ≡ 0 mod 16・W = D = 2x₂・
  S10b/D2 閉形式照合も全クラス 0 不一致。
- `scripts/poly.py` — 分数係数多項式機械（rung-census kit からの
  無変更コピー・Sturm 根分離・gcd・有理根定理）。
- `outputs/failchar.log` — failchar.py の実行ログ（ALL CHECKS PASSED・
  セル表・カバレッジ監査込み）。
- `outputs/failcount.log` — 完全列挙の結果（FAILCOUNT OK）。
- `outputs/failcount2.log` — k2scan 複製の結果（エラッタ診断）。
- `outputs/brutefail.log` — ブルートレッグの結果（BRUTEFAIL OK）。
- `MANIFEST-sha256` — 上記ファイルの sha256（MANIFEST 自身を除く）。

## 再現

```sh
python3 scripts/failchar.py      # 1.1 秒
python3 scripts/failcount.py     # 15 秒
python3 scripts/failcount2.py    # 15 秒
python3 scripts/brutefail.py 300000 100000   # 46 秒
```

すべて決定的で、2 回実行は byte-identical（検証済み）。
依存: Python 3 標準ライブラリのみ（外部パッケージ不要）。

## 他の成果との関係

- K2643（S10b・D2・S10f・S10g）の上に載る: W と D の閉形式が
  全称確定済みだったため、failure ⟺ min(δ1,δ2) = W が t = A/B だけの
  半代数条件になり、既存の Sturm 機械（poly.py・d2verify.py と同一方式）
  で厳密決定できた。
- K2623（failure ⟹ W ≡ 0 mod 8）の k=2 部分の構造的説明（系 F1 で
  mod 16 に強化）。
- 長期レーン（11×11 等）への接続: なし（k=2 クラスの値論の結果で
  枝刈りへの直接的効能なし。ただし failure クラスの列挙が
  O(1) 判定式になったことは今後のセンサス実装の高速化に使える）。

## エピステミック状態

- 定理 F・系 F1〜F3: **全称・機械証明済み**（Lean 形式化は未実施）。
- 系 F4（密度）・failcount/failcount2/brutefail の数値: 有限・決定的。
- エラッタ: 確定（複製で再現）。
- 52,284 族の各々が無限 failure 族: 従来通り全称（影響なし）。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。
