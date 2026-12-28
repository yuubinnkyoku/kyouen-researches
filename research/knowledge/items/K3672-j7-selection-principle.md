---
id: K3672
title: "J=7 固定点の選択原理の解決: 候補分類定理 CLS + 単一セル法則 SEL (2候補 122 コア全検証、族判定との完全一致)"
kind: proposition
status: computed
topics: [grundy, residual-games]
aliases: [selection principle, single-cell law, candidate classification, spike walk, pre-stable line, family criterion, spike CA, CLS-N, infertile-child classification]
relations:
- type: extends
  target: K3670
  note: K3670 §7 の open 問題「選択原理」を解決。2候補 {cmin-1, cmin+1} のどちらを engine が取るかが pre-stable ラインの 1 セルで決まり、結果は族判定と完全一致 (98=98)
- type: depends_on
  target: K3660
  note: 補題 INV・REC (J=7 に留まる 1 次元再帰) の上に CLS/SEL の証明を置く
- type: related
  target: K3658
  note: GU (J=3) では固定点が一意で選択不要。J=7 の 2候補性は CLS により「A子の z* が全て等しい」ことと同値だと判明し、J=3 との差の所在が確定
artifacts:
- path: research/experiments/j7-stability-1650z-20261228/PROOF-K3672-SEL.md
  role: proof
  note: §1 定理 CLS (候補分類、数値子のみ、行ごとの REC 計算で証明) + §2 定理 SEL (単一セル法則、条件付き証明 + 全選択肢の直接再計算による機構検証 109/109) + §3 系 FAM + §4 ウォーク観察 + §5 検証設計 + §6 open + §7 CLS-N (不妊子 812 コアへの拡張、REC 計算で証明、TOTAL BAD=0)
- path: research/experiments/j7-stability-1650z-20261228/clsx.py
  role: verifier
  note: CLS-N 検証器。V1 + CLS-N (不妊子持ち 812 コア、census {∅:529, {0}:132, {1}:151}、不可能 S は 0 発生、cons 一意 812/812、ez 一致) + CLS 回帰 (762 コア)。TOTAL BAD=0
- path: research/experiments/j7-stability-1650z-20261228/output/output_clsx.txt
  role: output
  note: CLS-N の実行記録 (TOTAL BAD=0)
- path: research/experiments/j7-stability-1650z-20261228/sel3.py
  role: verifier
  note: 決定版 fail-closed 検証器。V1 + CLS (762 コア 0 bad) + SEL (109 コア、選択肢集合の直接検証で 0 fail) + FAM (98=98) + WLK (79 ウォーク 0 違反)。TOTAL BAD=0
- path: research/experiments/j7-stability-1650z-20261228/output/output_sel3.txt
  role: output
  note: TOTAL BAD=0 の実行記録
- path: research/experiments/j7-stability-1650z-20261228/sel2.py
  role: code
  note: 導出中間版 (単一セル法則の発見・子安定性 79 例外の発見・k₀ ヒストグラム)
- path: research/experiments/j7-stability-1650z-20261228/output/output_sel2.txt
  role: output
  note: 中間版の実行記録 (SEL ok=109 fail=0、pick+1 98=族 98)
- path: research/experiments/j7-stability-1650z-20261228/sel.py
  role: code
  note: 第 1 仮説 (S1: B子 c+2 ブロッカー説 / S3: line_prev[c]=1⊕σ 常時説) の誤りを示した探索版。この失敗が正法則の導出につながった (log 参照)
- path: research/experiments/j7-stability-1650z-20261228/output/output_sel.txt
  role: output
  note: 第 1 仮説の失敗記録 (S1 24 fail / S3 85 fail)
- path: research/experiments/j7-stability-1650z-20261228/clsx26.py
  role: verifier
  note: clsx.py の s 上限を 26 にした版。2,435 コア (s<=26) で V1 + CLS-N (1,299 コア、不可能 S 0) + CLS 回帰 (1,136 コア) TOTAL BAD=0
- path: research/experiments/j7-stability-1650z-20261228/output/output_clsx26.txt
  role: output
  note: s<=26 延長の実行記録 (TOTAL BAD=0)
- path: research/experiments/j7-stability-1650z-20261228/MANIFEST-sha256
  role: manifest
  note: 18 エントリ (K3670 7 + K3672 11)
date: 2026-12-28
---

## 主結果

K3670 で残っていた open 問題「2候補固定点 {cmin-1, cmin+1} の
どちらを engine が選ぶか (選択原理)」を解決した。s <= 24 の
1,574 コア、2候補 122 コアすべてで検証 (sel3.py fail-closed、
TOTAL BAD=0)。

**(1) 定理 CLS (候補分類、証明あり)**: A子がすべて数値 z* を
持つコアでは、整合候補集合の数値部は A子の z* 値集合 S と
その最小値 c = min S だけで完全決定される:
- S = {c}, c >= 1 ⟹ {c-1, c+1} (2候補) — 122 コア
- S = {0} ⟹ 不妊 (cons = {None}) — 16 コア
- c+1 ∈ S ⟹ 数値候補なし — 0 コア (存在しない)
- c+1 ∉ S, max S >= c+2 ⟹ {c+1} のみ — 624 コア
証明は predict_line の行ごとの REC 計算 (PROOF §1)。鍵は
p=c-1 が z=c で選択肢 {σ, 1⊕σ, 2, 3} の mex=4 ≠ σ を生む
(=「c より大きい子が 1 つでもあれば c-1 は死ぬ」)ことと、
S={c} のときは mex がちょうど σ に落ちること。762/762 検証。
**2候補 ⟺ 全 A子の z* が等しい**。また S が c と c+1 を同時に
含む例は 0/762 (兄弟 z* は隣接しない、観察・open)。

**(2) 定理 SEL (単一セル法則、機構直接検証 109/109)**:
2候補コアで k₀ >= 1 のとき
  **ez = c-1 ⟺ U_C(k₀-1)[c] = 1⊕σ(k₀)**。
位置 (k₀, c-1) の選択肢集合がちょうど {σ(k₀), U(k₀-1)[c]} に
なることが機構 (全子が z* >= c > c-1 で σ を寄与、C子も σ) で、
mex が 2 になるのは第 2 要素が 1⊕σ のときだけ。等価には、
pre-stable ラインが (k₀-1, c) で「上側ゾーン値」ならスパイクは
c-1、「下側ゾーン値」なら c+1 に載る。**選択はこの 1 セルで決まる**。
子の k₀ での安定性は 79/122 で成り立たないが、engine で全選択肢
(A/B/C 各手) をコアごとに再計算しても選択肢集合は 109/109 で
{σ, U(k₀-1)[c]} に一致した (0 fail)。全称証明に必要な「pre-stable
子の寄与 σ」補題は open。k₀=0 の 13 コアはすべて族。

**(3) 系 FAM (選択 = 族判定)**: 2候補 122 コアのうち pick c+1 は
98 個で **98/98 すべて族** (K3670 V4 の all-AB-2 センサスの
98 族と完全一致)、pick c-1 は 24 個で **0/24 が族**。つまり
**2候補コアでは engine の選択がそのまま族判定になっている**。
K3670 の固定点理論 (候補集合・不妊判定・族分類) の最後の
未決定部分が閉じ、s <= 24 で J=7 スライスの z* は「子の z* 集合
(CLS) + pre-stable ラインの 1 セル (SEL)」で完全に決まる。

**(4) 観察: スパイク・ウォーク**: k₀ ヒストグラム
{0:13, 1:55, 2:16, 3:23, 4:10, 5:5}。pick+1 (族) の 85 個中
79 はクリーンウォーク (各 k で 2 は唯一、位置 q(k) は非増加・
歩幅 0 または -2・q(k₀)=c+1 でロック、79/79 違反 0)。残る 6 個
は c=1 の族で {0,2} ペア型の messy 軌跡。pick-1 (非族) は
23/24 が messy (ただし (6,4,4,2,2) は q(0)=c-1 で生まれて
ロック)。(k,z) 平面のこのダイナミクス (spike CA) が、単一セル
を engine なしで予測する最後の障害。

**(5) 定理 CLS-N (不妊子への拡張、証明あり、clsx.py)**: A子に
不妊子 (z*=None, 全位置で 1⊕σ を寄与) を 1つ以上持つ 812 コア
では、数値子の z* 集合 S は **∅, {0}, {1} のいずれかしか
存在せず**、cons は S だけで完全決定・常に一意: S=∅/{0} ⟹
cons={None} (コア不妊、ez=None)、S={1} ⟹ cons={0} (ez=0)、
その他の S は存在しない (0/812)。機構: 不妊子のため p=c+1 は
z=0 で mex{σ,1⊕σ}=2 で即死、p=c-1 は c>=2 で死に、生き残る
のは c=1 の p=0 (スパイクが z=0 に落ちる) と p=None だけ。
「その他の S」があれば cons=∅ となり V2/V3 と矛盾するため
存在し得ない (安定性予想の下)。帰結: (i) 不妊子持ちコアの
cons は常に一意 — sel.py の「None+x cores: 0」の説明、
(ii) 2候補コアは全員数値子のみ、**1574 コア全数の候補分類が
閉じた**、(iii) 不妊は孫に伝播するには数値子がすべて z*=0
であることが必要。
s<=26 でも再検証 (2,435 コア、CLS-N 1,299 コア census
{∅:881, {0}:198, {1}:220}、CLS 1,136 コア、TOTAL BAD=0、
clsx26.py)。

## 限界

- 有限検証は s <= 26 (2,435 コア; s<=24 では 1,574)。
  CLS+CLS-N で全コアの候補分類は閉じた (s<=24 では数値子のみ
  CLS 762 + 不妊子持ち CLS-N 812、s<=26 では 1,136 + 1,299)。
  CLS-N の「不可能 S」の全称性は安定性予想に条件付き。
- SEL の全称証明は「pre-stable 子の (k₀, c-1) での寄与 σ」に
  条件付き。機構自体は 109/109 で直接検証済み。
- 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right; check.py/build.py not run (PC unreachable, scheduled task).
