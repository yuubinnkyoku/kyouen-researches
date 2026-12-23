# Claim: Wdiag 1.555e-15残差はrf floor — 0853z 2026-12-23 パート3（erratum）

Status: CLOSED (complete; erratum note, verifier, output and docs published)

高速レーン 0853zセッション パート3。パート1 P1′のWdiag残差解釈を訂正する
erratumを出版した。K item: K3043（push直前にrepoスコープsearch_codeで
空番確認済み）。

## 主張

1. **[COMPUTED] 残差の正体**: パート1が「rf floor以上の本物の閉形式残差
   （定理A値公式の高次項）」とした Wdiag の 1.555e-15 残差は、出版floatの
   量子化器 rf(a,b)=(a<<64)//b/2^64 のfloor（相対誤差 2⁻⁶⁴/(a/b)）である。
   最大偏差レコード（tscan-big t=64902・k=203896..203906・比2.179e-5）の
   floorは 2⁻⁶⁴/2.179e-5 = 2.488e-15 で、観測1.555e-15は自分のfloor以下
   （dev/floor = 0.625）。パート1はfloor分析をminTTにのみ適用し、
   Wdiagの比に対するfloorを数値確認していなかった。
2. **[COMPUTED] 検証（604/604）**: T1 bound試験（dev ≤ 2.3e-16+2⁻⁶⁴/ratio）
   超過0件・T2 sharp試験 max (dev−2.3e-16)·ratio = 2.887e-20 ≤ 2⁻⁶⁴ = 5.421e-20・
   T3 符号試験違反0件（残差担い12件 t=64902/t=31687 のオフセット
   (model−recorded)/2⁻⁶⁴ はちょうど+0.6250/+0.3750のfloor切り捨て）・
   T4 窓タイプ固定（4 coset窓値のbest-to-2nd-bestギャップ ≥ 1.364e-8、
   誤タイプ勝者は残差の7桁上にずれる）すべてPASS。
3. **帰結（エピステミック状態の更新）**: 定理A値公式（K3039）は出版float自身の
   量化floorまで604/604で確認（minTT/Lemma B と同status。範囲外40件も
   精密s*で再確認・max dev 1.732e-16）。1e-15レベルの高次窓構造は存在しない。
   レジューム(a)は負の答えでクローズ。パート1の数値は不変・解釈のみ訂正。
   K3041の文言は本claim/K3043がsupersede。K3039/K3041/K3042の命題は不変。

## 範囲と限界

- 有限計算（604レコード・60桁固定小数点s*）。全称主張なし。
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch不変。

## 成果物

- 実験キット（ktpi-bprime-n2-verification-0853z-20261223）へ:
  notes/wdiag-floor-erratum.md・scripts/wdiag_floor_check.py・
  outputs/wdiag-floor-check.txt を追加、README/MANIFEST更新（計26ファイル）。
- K item: K3043（kind computation・status computed）。
- log: 2026-12-23-bprime-n2-0853z.md パート3セクション。
