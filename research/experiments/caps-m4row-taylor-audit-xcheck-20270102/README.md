# caps-m4row-taylor-audit-xcheck-20270102 — K8502 (t35 taylor audit) 第三者検証キット

対象: 0545z fast-lane レーンが出版した taylor audit
`caps-m4row-taylor-audit-20270102` (K8502, commit df16fa79be,
2027-01-02T06:27:04Z)。auditの主張は次の3点: (1) 出版T35キット
(caps-m4row-t35exact-20270102) の `newton_to_taylor` は第2種
Stirling数を使っており補間多項式を再現しない (符号付き第1種が
必要)、(2) 影響範囲は冗長な「Taylor certificate」正値ゲート
(G3/G4/G6) のみで定理・出口法則・band法則・零点集合への影響は
ない、(3) 修正した正しいTaylor certificate 193枚はすべて非負
なので出版された「all-nonneg Taylor」主張は訂正後も成立する。
本キットは先行xcheck (rowkminus1-xcheck, t35exact-xcheck) と同じ
形式の第三者独立検証である。

## 実行法

```
python3 scripts/xcheck_audit_taylor.py \
    ../caps-m4row-taylor-audit-20270102 \
    <repo_root>            # T35キットを含むrepoルート
```

第1引数は検証対象のauditキット、第2引数はT35キット
(`research/experiments/caps-m4row-t35exact-20270102`) を含む
repoルート。stdlibのみ・決定論的・fail-closed。全層PASSのとき
のみ `output/xcheck_tayloraudit_report.json` に
`"status": "ALL PASS"` を書き、終了コード0。所要 ~43秒
(出版audit再実行 ~18秒を含む)。

## 検証層 (X1〜X6)

- **X1 provenance**: auditキットMANIFEST sha256 3/3一致
  (README 1d533010…, script 0bdbba1d…, report 19d5296d…) +
  T35 verify script blob SHA pin 3f36104f… 一致。
- **X2 出版audit再実行**: ~18秒・PASS (10 checks)・出力が出版
  reportとbyte-identical (md5 2dabcff1457c187daac0b97310126b60)。
- **X3 バグ実証の独立再現** (3構成):
  (a) 出版 `newton_to_taylor` はデモ値 [5,13,27,49] で
  [5, 34/3, 4, 1/3] を返し w=1 で 62/3 ≠ 13 — 出版reportの
  リテラルと一致。**さらにバグの正体を恒等式として確定**:
  出版変換は任意の入力で「第2種Stirling数 S2(j,i)/j! 変換」と
  厳密一致 (7リストで全一致、本xcheckの新規寄与)。
  (b) 独立変換 (符号付き第1種 s1 恒等式 comb(w,j) =
  (1/j!) Σ s1(j,i) w^i) が正しいTaylor [5, 17/3, 2, 1/3] を
  与え、w=0..3で値を再現・w=0..5で `newton_eval` と一致。
  (c) Newton係数も独立経路 (二項変換 nc[j] =
  Σ (-1)^(j-i) comb(j,i) vals[i]) で再計算し出版の差分表と
  全リストで一致。
- **X4 全193 certificateの独立再計算**: 同じ値リスト
  (G3: C35_i 35行 base 37..71 + (36,35) 例外スライス、G4:
  S34_i 35行 + E123_i 35行 a=123、G6: shift 87スライス
  a=36..122) を出版T35エンジンから生成し、**独立s1変換**で
  Taylor certificateを再計算。**193/193で非負判定フラグと
  min値の文字列が出版reportと厳密一致** (G3例外は全正・
  G6は87/87非負)。
- **X4b d35 spot検証**: G6の値源 `d35(a, off+w)` を自作NumL
  整数範囲積エンジン (T35 xcheck系譜) と26点で照合
  (a=36/61/80/122)。
- **X5 summary検閲**: status PASS・checks=10・非負カウント
  35/1/35/35/87・total 193・negative 0・verdict文字列厳密一致。
- **X6 tamper 4/4検出**: reportのmin反転・非負フラグ反転・
  correct_taylor改竄がそれぞれ対応層で検出、T35エンジンblob
  改竄で出版auditのP0がexit 1でfail-closed。

## 結果

`output/xcheck_tayloraudit_report.json`: **ALL PASS** (6層
979チェック ~43秒・決定論論的: 再実行でreport md5
8f0a8d864a1f9e24d2e61d4a57d257d3 同一)。

## 制限

- 値リストの生成には出版T35エンジンを使用するが、エンジン自体は
  T35 xcheck (caps-m4row-t35exact-xcheck-20270102) のX2グリッド
  (1,215点) で独立検証済み。本キットはd35の26点を追加照合。
- 出版T35キットのバグったTaylorゲートは「間違った多項式」を
  検査していたが、本xcheckはauditの主張通り**修正後も全主張が
  成立する**ことを確認したものであり、T35 xcheck (96de6eee5e)
  の再現検証 (byte-identity) の妥当性は影響を受けない。
- 11×11空盤は UNKNOWN・verdicts不消費・WIN/LOSS adjudicationは
  chain owner専権。
