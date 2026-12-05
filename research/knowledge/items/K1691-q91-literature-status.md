---
id: K1691
title: "Q9.1 の文献状況を原文で確定: 出典は Bamberg–Law–Penttila, Combinatorica 29(1) (2009) 1–17 §9 で、問いは『q>5 の奇数素数冪の W(3,q) に 3-ovoid は存在するか』、著者らは非存在を予想している。2026-12 時点で証明・反証・構成・公表された全数探索のいずれも無く未決。あわせて重要な訂正を 2 つ確定した: (a) BLT の唯一の表 Table 1 は『Q(4,q) の m-ovoid』であり W(3,q) の表ではない（q=7 known {1,3,4,5,7}/unknown {2,6}、q=9 known {1,3,4,5,6,7,9}/unknown {2,8}）。(b) Q(4,9) の m=5 は hemisystem 値で既知であり（BLT §3 と Feng–Momihara–Xiang Thm 5）、K1687 の未構成は文献の穴ではなく自分の構成の穴である。一方 q=9 の unknown {2,8} は K1687 の明示構成が実際に埋めている。Q(4,q) の hemisystem に合同条件の iff 定理は無く全ての奇数 q で存在する。Ball–Govaerts–Storme DCC 38(1) (2006) 131–145 の Cor 1 が『q 素数なら Q(4,q) の ovoid は楕円二次曲面』、Thm 8 が『q 素数の W₃(q) の spread は regular』"
kind: verification
status: verified
topics: [geometry, provenance, verification]
aliases:
- Q9.1 attribution is Bamberg Law Penttila not Ball Lavrauw Penttila
- BLP Table 1 tabulates Q(4,q) m-ovoids not W(3,q)
- the 5-ovoid of Q(4,9) is known as a hemisystem
- K1687 filled the q=9 unknowns 2 and 8 of Table 1
- hemisystems of Q(4,q) exist for every odd q with no congruence restriction
- Ball-Govaerts-Storme author order and theorem numbers
- Feng-Momihara-Xiang closed form for a 3-ovoid of Q(4,7)
- transposition hazard at q=7 is invisible because points and lines both number 400
relations:
- type: verifies
  target: K1519
  note: "K1519 は一貫する予想の形と『published な非存在定理は Thas の m=1 以外に無い』を記録した。本項はその上流を原文で確定する: Q9.1 の帰属（Bamberg–Law–Penttila）と問いの文言、そして q=7/q=9 の既知・未知が Q(4,q) の表の話であること。K1519 の結論は変わらない"
- type: related
  target: K1687
  note: "K1687 は『文献の q=9 の表を確認していないので新規性は未確定』と留保していた。本項で確定: Q(4,9) の m=5 は既知（hemisystem, 文献）なので K1687 の m=5 未構成は自分の構成の穴。逆に Table 1 の q=9 unknown は {2,8} で、K1687 の明示構成は m=2 と m=8 を含むので、そこは実際に表を埋めている"
- type: depends_on
  target: K1663
  note: "点側と直線側が別問題であるという非自己双対性を前提にする。本項はその文献的な裏づけを与える: q=7 では点側 m=3 が未決（Q9.1）、直線側 m=3 は Q(4,7) の 3-ovoid として published に存在する。しかも 400 点・400 直線なので転置の取り違えが次元的に検出できない"
- type: related
  target: K1694
  note: "本項の Q(4,9) m=5 既知という事実は、K1694 が hemisystem 値 m=(q+1)/2 を代数的に特徴づけた（右辺 0）ことと整合する。m=5 が既知なのは偶然ではなく、その m だけが線形写像の核に入るからである"
artifacts:
- path: research/experiments/q91-literature-20261205/REPORT.md
  role: source
  note: "574 行の文献報告。arXiv の all:\"m-ovoid\" 18 件を全読、all:\"3-ovoid\" 1 件、OpenAlex の title+abstract、BLT の被引用 58 件の Semantic Scholar 引用グラフ、De Beule–Mannaert–Smaldore EJC 2024 と Smaldore の 164 頁 thesis の全文 grep を含む。§Q1〜§Q6 の各問いに原文引用と信頼度ラベル（[V]/[S]/[D]）を付けて答えた。§Q3 に BLT Table 1 の該当行、§Q6 に Feng–Momihara–Xiang Thm 3 の q=7 実装レシピ（a=1, d=3, S と 4 軌道、期待サイズ 48/48/24/6/24）が入る"
scope: "文献の帰属・文言・表の内容の確認であって、Q9.1 の真偽についての主張ではない。Q9.1 は未決のまま。『公表された全数探索が無い』は探索した範囲（arXiv 全件、OpenAlex、Semantic Scholar 引用グラフ、主要論文と学位論文の全文 grep）での不在主張であり、未発見の未公表計算を排除しない。Ball–Govaerts–Storme の Thm 8 から『q 素数で W(3,p) に互いに素な spread が 2 本無い』を導く段は報告者自身が『自分の演繹であって引用定理ではない』と明記しており、本項もその扱いを踏襲する。"
evidence: |
  **(1) Q9.1 の帰属と文言（訂正）**: 出典は
      `J. Bamberg, M. Law, T. Penttila, Tight sets and m-ovoids of generalised
      quadrangles, Combinatorica 29(1) (2009) 1–17, §9`
      で、原文は
      > "Question 9.1. Is there a 3-ovoid of W(3,q) for q an odd prime power
      >  greater than 5?" の直前に "We conjecture that 3-ovoids of W(3,q) do
      > not exist in larger characteristic."
      **"Ball–Lavrauw–Penttila" という共著論文は Crossref に存在しない**（本項の
      作成中に corpus の外側で一度この誤った展開を使ったので、ここに記録して
      再発を防ぐ）。corpus 内の `BLP` は Bamberg–Law–Penttila の意味で使われて
      おり、これは正しい。

  **(2) Q9.1 は未決**: 証明・反証・構成・公表された全数探索のいずれも無い。
      * De Beule–Mannaert–Smaldore, EJC 2024, Thm 1.1 は **r ≥ 3 を仮定**し、
        Remark 1.3 で `W(3,q)` を除外された退化場合として明記する。
      * Bamberg–Bishnoi–Ihringer–Ravi, Cor 1.2 は `W(3,7)` で `m < 0.13` を
        与えるだけで空虚。
      * Smaldore の 164 頁 thesis に "3-ovoid" の出現は **0 回**。
      よって計算による攻撃は無意味ではない。

  **(3) 表の帰属（訂正）**: BLT の表は **Table 1「m-ovoids of Q(4,q)」ただ 1 つ**で、
      `W(3,q)` の表は存在しない。`W(3,q)` 側の結果は本文中に散在する
      （全ての偶数 m、m=(q+1)/2、q 奇数で 1-ovoid 無し、q=5 で m=3）。
      **q=7 と q=9 について BLT は m=3 を明示的に論じていない。**
      Table 1 の該当行は
      ```
        Q(4,7):  known {1,3,4,5,7}          unknown {2,6}
        Q(4,9):  known {1,3,4,5,6,7,9}      unknown {2,8}
      ```

  **(4) Q(4,9) の m=5 は既知（K1687 の訂正）**: `5 = (q+1)/2` は hemisystem 値で、
      全ての奇数 q に対し `Q(4,q)` の `(q+1)/2`-ovoid が存在する
      （Cossidente–Penttila JLMS 2005 の `Q⁻(5,q)` の対象を超平面で切る、BLT §3。
      独立に Lansdown–Niemeyer, JCTA 175 (2020) 105280, Thm 1.1 が `Q(2d,q)`,
      `d ≥ 2`, q 奇数の hemisystem を構成）。q=9 では Feng–Momihara–Xiang,
      JCTA 140 (2016) 97–111, Thm 5 が明示構成を与える。
      **したがって K1687 の「m=5 だけ未構成」は文献の穴ではなく自分の構成の穴
      である。**一方 Table 1 の q=9 unknown は `{2,8}` で、K1687 の明示構成は
      m=2 と m=8 を含むので、**そこは実際に表を埋めている**。

  **(5) hemisystem に合同条件の iff 定理は無い**: `Q(4,q)` の hemisystem は
      **全ての奇数素数冪 q** で存在する。`q ≡ 1` vs `3 (mod 4)` は特定構成の
      場合分け（BLT Examples 2/3、FMX Thm 3 が q≡3、Thm 5 が q≡1）と
      「指定された群をもつ hemisystem」の存在問題にしか現れない。存在自体を
      制限する合同条件は無い。q=9 では m=5、q=7 では m=4 が hemisystem 値で、
      いずれも存在する。

  **(6) Ball–Govaerts–Storme（著者順の訂正）**: 正しい書誌は
      `S. Ball, P. Govaerts, L. Storme, On ovoids of parabolic quadrics,
      Des. Codes Cryptogr. 38(1) (2006) 131–145, DOI 10.1007/s10623-005-5666-0`
      で、**"Ball–Storme–Govaerts" ではない**。Cor 1 が
      「q が素数なら `Q(4,q)` の ovoid は全て楕円二次曲面」、Thm 8 が
      その双対「q 素数の `W₃(q)` の spread は `PG(3,q)` の regular spread」。
      ここから「q 素数では `Q(4,p)` の 2 つの ovoid は必ず交わる（共に超平面
      切断だから）。双対して `W(3,p)` に互いに素な spread は 2 本も無い」が
      従うが、**この 1 段は演繹であって引用定理ではない**（報告者自身がそう
      明記している）。K1663 と K1687 の該当箇所を本項の訂正に合わせて更新した。

  **(7) 転置の罠（q=7 に固有の危険）**: `W(3,7)` は 400 点・400 直線なので
      接続行列は 400×400 で、`Aᵀx = 3·1` は次元的に `A x = 3·1` と区別できない。
      しかも `Aᵀx = 3·1` は**実行可能**（`W(3,7)` の 3-cover = `Q(4,7)` の
      3-ovoid の双対、BLT §8 Example 5 と FMX Thm 3）。よって直線側の
      列挙は必ず「成功」する。**点側と直線側を別々に検証し、既知の 3-cover を
      同じコードに通して負の対照にすること**が必須。あわせて m=3 と m=5 は
      補集合で同値なので、2 つ別の定理として報告しないこと。

  **(8) `Q(4,7)` の 3-ovoid は 2 回出版されている**: BLT 2009 §8 Example 5
      （位数 96 の部分群、点軌道長 `{2,6,8,24⁴,48⁶}` のうち `6,24,24,48,48` の
      合併、直線軌道長 `{16,48²,96³}`）と、閉じた形では Feng–Momihara–Xiang
      JCTA 140 (2016) §2 + Thm 3（`q ≡ 3 (mod 4)` に対する `(q−1)/2`-ovoid、
      q=7 で m=3）。**これは `Q(4,7)` の 3-ovoid であって `W(3,7)` の 3-ovoid
      ではない。** Q9.1 の証拠として引用してはならない。
---

## 確認したこと

Q9.1 の出典・文言・未決 status、BLT の唯一の表が `Q(4,q)` のものであること、
`Q(4,9)` の `m=5` が hemisystem として既知であること、hemisystem に合同条件の
iff 定理が無いこと、Ball–Govaerts–Storme の書誌と定理番号。

## 範囲と限界

文献の帰属と表の内容の確認であって、Q9.1 の真偽についての主張ではない。
「公表された全数探索が無い」は探索した範囲での不在主張であり、未公表の計算を
排除しない。Thm 8 から「`q` 素数で互いに素な spread が 2 本無い」を導く段は
本項の演繹であって引用定理ではない。
