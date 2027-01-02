# 2027-01-02 0130z long-term lane: a0(32)=110 exact confirmation (fourth deliverable, finite observation)

長期レーン（毎時並走タスク、0130zセッション）の第4成果物。
第1〜第3成果物は T28/T29 xcheck（43d3a117）・T30 xcheck
（72d95669）・T27 xcheck（1ed5211c）で、この3つでcaps m4行の
全出版キット（T26..T30）のthird-party xcheckが揃った。

## 成果

0145zセッション（T30-EXACT出版）のレジューム項目「a₀(31)/a₀(32)
の厳密整数確認が未実施 (T31/T32前に)」の残り半分を閉じた:

1. **a₀(32) = 110 を厳密確定**。出版定義（t2829 xcheck kitの
   a0_first: A ≥ 3 で k^(A−2) ≤ (k−1)^(A−1) かつ
   (k−1)^A < k^(A−1) を両方満たす最初のA）を2実装（出版上向き
   走査 / Fraction有理数比較+二分探索）で交叉確認。境界の全
   詳細: A=109 はcond1成立・cond2不成立、A=110は両成立。
2. 出版表の全再現: a₀(5..29) 全25値・a₀(30)=101・a₀(31)=105。
3. **前方watch項目**: a₀(33)=114・a₀(34)=119・a₀(35)=123・
   a₀(36)=128（観測として記録・未消費）。
4. **NEXP予想 a₀(k)−k (k=27..36)**: 61, 64, 67, 71, 74, 
   **78**, 81, 85, 88, 92。T32-EXACTのBASE=110・最初のE_N合格
   予想N=78が確定。T33+のビルダーはN=81/85/88/92を予想値として
   使用できる。

ALL PASS 79チェック・再実行byte-identical・tamper 1/1
fail-closed。kit: `research/experiments/caps-m4row-a0-32-exact-20270102/`
（README・MANIFEST・scripts/a0_32_exact.py・output/a0_32_exact.json）。

## 意義

- T32-EXACTキットのBASE（110）とNEXP（78）が事前確定した。
  T31キット（BASE=105・NEXP=74）は0145zセッションレジュームどおり
  高速レーンが出版予定。
- m4行の覗き在庫はT32で消費完了（K8481覗きk=30..32ピン）。
  T33以降は新覻きの追加計算が必要になるため、a₀表の前方延長
  （本キットのwatch項目）がキットビルドの前置条件になる。

## 次回への引き継ぎ

- T31-EXACTキットが出版され次第、xcheck（第一候補）。
- 11×11空盤は **UNKNOWN** のまま。verdicts不消費。WIN/LOSS
  adjudicationはchain owner専権。
