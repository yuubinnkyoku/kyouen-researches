---
id: K8502
title: "t35 キット (caps-m4row-t35exact-20270102) の newton_to_taylor 誤変換の監査: 同関数は Stirling 第2種を使う誤変換で補間多項式を再現しない (値 [5,13,27,49] → Taylor [5,34/3,4,1/3]、w=1 で 62/3≠13) が、誤変換が使われていたのは冗長な「Taylor 証明」非負ゲート (G3 35行+例外・G4 S34/E123 各35行・G6 shift 87スライス) のみで、正しい変換 (符号付き第1種) で全193枚の Taylor 証明を再計算した結果 193/193 が非負 (例外と G6 は厳密に正) であり、出版済みの全「all-nonneg Newton AND Taylor」主張は訂正後も生存、既存のいかなる定理・exit 法則・帯法則・零点集合の記述も影響を受けない。併せて newton_eval の comb(w,j) if w>=j else 0 規約が a<x0 で暗黙に全項 0 を返すことを記録 (既存キットはすべて a≥x0 で評価しており出版数値への影響なし)"
kind: verification
status: verified
topics: [caps, caps-m4-row, verification, audit, taylor-certificate, newton-forms]
aliases: [taylor certificate audit, newton_to_taylor bug audit, t35 kit audit]
relations:
  - type: verifies
    target: K8493
    note: "T35-EXACT の README が証拠に挙げる「all-nonneg Newton AND Taylor certificates」(G3 base 37・G4 a=123・G6 shift) を正しい変換で再計算し 193/193 非負を確認。定理本文の数学的内容は Newton 証明と直接評価が担っており影響なし"
  - type: related
    target: K8501
    note: "行 k−2 キット開発中に発覚 (小 base 評価で全ゼロ行)。同キットは正しい comb_to_taylor を実装し全域で厳密評価。README に両バグの記録と監査結果への接続あり"
artifacts:
  - path: research/experiments/caps-m4row-taylor-audit-20270102/scripts/audit_taylor.py
    role: verifier
    note: "fail-closed 監査器 (P0 出所: t35 script blob SHA 固定 + 出版出力 ALL PASS 確認・P0a バグ実演と comb_to_taylor 自己検査 (newton_eval と w≥0 で一致)・G3/G4/G6 の同一値リストで正しい Taylor 証明 193 枚を再計算、10 チェック + 193 証明、PASS・再実行バイト同一)"
  - path: research/experiments/caps-m4row-taylor-audit-20270102/output/audit_taylor_report.json
    role: data
    note: "記録された実行 (status PASS・193 枚すべて nonneg・負は 0 枚・verdict 'published claims SURVIVE')"
  - path: research/experiments/caps-m4row-taylor-audit-20270102/README.md
    role: certificate
    note: "バグの正体 (Stirling 第2種 vs 符号付き第1種)・使われていた場所 (冗長 Taylor ゲートのみ)・影響範囲の分析・監査結果"
---

## 内容

`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py` の
`newton_to_taylor` (300行目) は comb 基底 Newton 係数の Taylor 変換に
Stirling **第2種**数 (S[r][c]=c·S[r−1][c]+S[r−1][c−1]) を使うが、
正しくは**符号付き第1種** (comb(w,j)=(1/j!)Σ s1(j,i)w^i) が必要で、
結果は補間多項式を表さない (値 [5,13,27,49] → [5,34/3,4,1/3]、w=1 で
62/3≠13。キット P0a で実演し fail-closed 検査)。

使われていたのは t35 キットの冗長な「Taylor 証明」非負ゲートのみ
(G3: base 37 の 35 行 + (36,35) 例外スライス、G4: a=123 の S34_i 35 行
と E123_i 35 行、G6: a=36..122 の shift スライス 87 枚)。定理・exit
法則・帯法則・零点集合の証明は正しい `newton_from_values`/`newton_eval`
による Newton 証明と直接厳密評価が担っており、誤変換に依存しない。

**監査結果 (ALL PASS):** 正しい変換で同じ値リストから 193 枚の
Taylor 証明を再計算したところ、**193/193 が非負** (G3 例外と G6 の
87 スライスは厳密に正)。よって出版済みの全「all-nonneg Newton AND
Taylor」記述は訂正後も真であり、既存結果の改訂は不要。ゲートが検査
していた多項式が誤っていたという欠陥の記録として本項目を残す。

併せて記録: `newton_eval` は `comb(w,j) if w>=j else 0` 規約により
w=a−x0<0 で j=0 を含む全項を落とし暗黙に 0 を返す。既存キットは
すべて a≥x0 で評価しているため出版数値への影響はないが、小 base
評価では全ゼロ行という形で顕在化する (K8501 キット開発中に発覚、
同キットは Taylor 係数への正変換で全域厳密評価に切り替え)。

## 限界

- 監査は t35 キットの G3/G4/G6 Taylor ゲートの値リストを対象とする
  (193 枚)。他キットで `newton_to_taylor` を使っているものは今の
  ところ確認されていない (entrans・rowkminus1 キットは不使用を確認済み)。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
