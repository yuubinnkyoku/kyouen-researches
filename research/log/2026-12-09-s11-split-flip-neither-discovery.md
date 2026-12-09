# 2026-12-09 s11高速レーン: s±因数分解定理族・flip特徴付け・初のneither点発見

第18セッション。前回（K1973/K1974、fab05c39/f2c06084）の次課題
①「フリップ全有効19分岐の特徴付け」と②「一般分岐でのneither-side点の存在」
に理論+機械検証で回答した。**pos(89,17) に初のneither-side点 (±55,±219) を発見**。

## 成果

1. **K1975**（proposition/proved）: s±因数分解定理族 T1-T5。
   - T1: pq(r²−9w²) = σ·2C²(w²+1)（分岐方程式の一行変形、668行で精確成立）
   - T2: Cの奇素数冪はs±の片側を完全被覆（1192件検査）
   - T3: v₂(s⁺s⁻) = 1+2t+v₂(w²+1)−v₂(pq) 精確（668行）
   - T4: neither ⟺ 被覆単位の両側分割 or 8|pq。110分岐中8不可能/102原理可能
   - T5: s±' = λ±·s± + σ2C²vw、λ± は mod C 単元、validity class は軌道不変
     （K1946 UNIFORMの説明、negは aL>0 自動成立で全110分岐に適用可）
2. **K1976**（proposition/proved）: Prop F: flip ⟺ C|6w ⟺ C₀|w。
   Q={C₀|w∧C₀|r} は軌道閉包 ⟹ quartet/family軌道は永久both。
   19全有効分岐のcensus点はすべて C₀|w∧C₀|r（family 3 / quartet 8 / 独立8、
   τ分子にPell(10) r値 721・27379・1039681、quartet対はτ分子=相手分母）。
3. **K1977**（computation/computed）: **初のneither-side点**。pos(89,17)
   （quartet・C=72=2³·3²）の (±55,±219): 8|s⁺=384 ∧ 9|s⁻=54 の分割被覆
   （両向き実現）。軌道neither定数（T5）。w=55 は類 mod 1513 の最小類。
   census 4点（both・Q軌道）と同居、censusからは原理的に不可視。
4. **census独立再導出**: 二次合同類（Tonelli-Shanks+Hensel+2進Hensel+CRT）で
   box内全列挙を110/110分岐で実行（類法107+unitウォーク2+約数対1、スキップ0）、
   main有効点集合がK1947 censusと全分岐で集合一致。flip-only集合=census
   main-only行のflip。in-box総計 220/220/116/4。
5. **ゴースト軌道6本はすべてflip-only**（T2予測どおり、neg(52,29)×2,
   neg(277,145), pos(25,2), pos(409,13), neg(5,4)）。完全掃引6分岐の窓内neither=0。

## キット

`research/experiments/e2-split-flip-20261209/`: e2_split_flip.js（S0-S11+S10b）、
入力3件（sha256ピン、K1947正本2件と同一bytes・K1946掃引ログ）、
run1/run2（15396アサーション TOTAL_BAD=0、byte-identical 43bcbc83…）、
README、MANIFEST-sha256。

## 実装上の失敗と修正（再現性メモ）

- sweepログの分割に `(?===== )`（4イコール先読み）を使うと分割位置が1文字
  ずれて全ブロックが落ちた → ヘッダー位置ベースの分割に変更。
- 軌道ウォークで k ごとに seed をリセットしていなかった（k=2 が実質3步になる）
  → 各 k で (w,r)=(w₀,r₀) からやり直す方式に修正。このバグがT5対角合同の
  偽BADを大量発生させていた（本質的にはT5は正しかった）。
- BigInt の負の剰余: (λ₊λ₋) % C が負になり得る（neg分岐でλ₋<0）→
  (λ₊λ₋−1) % C === 0 で判定。
- 分岐表正規表現のグループ番号ずれ（M:Nの2グループ忘れ）。

## 決定・方針

- K1973/K1974 の frontmatter enum を SCHEMA/VOCABULARY 準拠に修正
  （K1973: kind erratum→verification, status machine-verified→verified、
  K1974: kind theorem→proposition, status proven→proved）。
  **topics語彙の逸脱はE2レーン全体で系統的**（circle-4, census, branch-structure 等
  がVOCABULARY.yamlに未登録、K1944-K1977で数十項目）であり、
  VOCABULARY.yamlへの語彙拡張が必要。本セッションでは見送り、このログに記録する
  （check.pyは現状E2レーン項目全てでunknown topicエラーを出す）。
- K1947分岐表 M:N列のpos(823021,1537) 1桁誤り（K1973発見）は履歴ログ書き換え
  方針（AGENTS.md）により原本修正せず、K1973/K1975の記録のみで運用継続
  （前回セッションの決定を踏襲）。
- neither点の発見は「大発見」として扱い、独立K項目（K1977）に分離した
  （AGENTS.md「後から独立して参照したい知識単位で分ける」）。

## 未解決・次課題

- 原理可能101分岐のbox外・窓内neither軌道（類法のw範囲拡張で探索可能、
  neg(25,13) C=38、pos(37,1) C=36 が小C候補）。
- 19分岐のQ構造（census最小解の非原始性 C₀|gcd(w,r)）の起源の一般則。
- C² 上の情報（被覆の深さ v_ℓ(s±) の軌道内変動）の活用。
- VOCABULARY.yaml topics拡張（要: E2レーン語彙の登録）。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 並走状況

- push前に最新main（61d95637）を取り直し、K1975/K1976/K1977の空きを確認済み。
- n11レーン（dec6716, 61d95637）との接触なし。競合なし。
