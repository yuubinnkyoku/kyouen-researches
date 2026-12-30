# 2026-12-30 (6,6) 前線 6x26 マルチターゲット two-edit surgery — 単一オーナー宣言 (publish-then-execute)

宣言時 HEAD: `9956819722f9d723dbdf3dcf6d2267a92bbd3136` (2026-12-30T20:12:40Z 時点の main)。

## 主題

- **(6,6) 出版 witness 全4種（6x23 anchor・6x24 class{1}/class{2}・6x25 class{2}）の完全
  two-edit 近傍**（ターゲットセル固定なし・S' = seed − R + A・1 ≤ |R| ≤ 2・0 ≤ |A| ≤ |R|・
  最終サイズ ≤ 29 = 行欠損要件・A は空セル）の **6x25・6x26 両盤での完全列挙**（8構成）。
  種はすべて出版正本（6x25 は sha256 pin `4ec0887057b0d60397401f99a15ec43c3c61076eddd0b4e6c1fdd88fb4b4f309`
  と byte 一致・他3種も出版 kit から fetch 一致）。
- 各 run の候補数は閉形式 29(1+|E|) + 406(1+|E|+C(|E|,2)) で in-engine assert
  （6x25: 3,000,630・6x26: 3,304,086）。
- 全候補棄却なら: **出版 witness のどの 2 編集近傍にも 6x26（resp. 6x25）witness は
  存在しない**という局所的負（不在主張ではない）。witness 発見なら 6x26 witness で
  M_{6,6} 下界 26 → 27。

## 器具 (fresh 実装・既出版手法の一般化)

- `surgery_multi.py`: 出版 single-target two-edit surgery
  (`six-row-q6-m26-two-edit-surgery-20261127`・その源流は
  `seven-row-q6-m32-two-edit-surgery-20261127`) の完全遮断場合分け
  (c=5: t=0 free / t=1 k=1 / t=2 k=2・c=4: k=1+t・c=3: k=2・c−t≤2 は不可能) を
  ターゲット固定なし（任意個の未遮断セル）に一般化した fresh 実装。
  Exact Fraction・bitset 高速経路（細胞指数のみ・幾何なし）・U-first sound prefilter。
- 較正: single-target 移植エンジン `surgery_engine.py`（出版 7行 m=31 エンジンの系統）が
  出版 7x31 m=31 記録（candidates 2,140,633 / safe 1 / witnesses 1・R={(19,2),(25,4)}→
  A={(27,2),(29,4)} 完全一致）を正確に再現。さらに同エンジンは出版 6x26 single-target
  記録（836,890 / 0 / 0・T-curve c4=3 c3=3）も正確に再現（実装系統の異なる独立再現）。

## 対照・検証計画 (本宣言の出版後に実行)

1. r=1 prefilter vs naive 全数交差照合。2. 陽性対照: m=25 witness の 1石・2石移動損傷
  seed からの再発見（各 exactly 1 witness・正しい R/A）。3. 決定性 2 走 byte 同一（8構成）。
4. 独立 method-disjoint 検証器（セル直構成・Fraction・seed 表・bitset 不使用）による
  棄却サンプル全数再確認 + 未遮断 census 再確認。5. tamper 電池（遮断閾値緩和 →
  fail-loud 発散）。

## 正直な開示

- 宣言出版前に、器材構築・較正・予備列挙（8構成・すべて 0 witness）・対照一式を
  本 sandbox で実行済み。公式記録 run は本宣言の出版後に実施し、出版された kit に記録する。
- verdict 不消費。11x11 空盤・二石 root・第三手・S2・closure class は全時点 UNKNOWN。
  candidates/safe 数は bookkeeping。
- 並行レーン（caps 汎j理論 fast lane・n11 長期レーン・Phase5x 幾何レーン）と非干渉。
  SAT レーン（6x26 class splits・multidef・minpos-REST）には一切触れない
  （本作業は solver-free）。
