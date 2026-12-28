---
id: K3580
title: "D8-SLICE LAW OOS拡張 (v2): [R,3,3]族のW-LAW 窓W=c−(c≡σ?1:0)・[a,b,c,2,2]非等価c>=5則 flip k≢σ k<=c−2+終端2 at k=c−1・[a,4,3^j] a=6はk0のみ・[4,3^j]奇数j>=5はT=4(9−j反証)・[4,4,3^j] k0'統一・[3^j]/[3^j,2^n2]/[3^j,1^r]構造継続・[a,b,3^j]修正([5,5]k0・a>=10 σ1 T=2)・[R,2,1]c=7σ1 T4・[a,a,a,3,1] W=a−3・[R,3,1]σ1 k2・[a,a,a,2,2] a−3/a−1則、OOS census s=25..28失敗尾 62→9点、回帰179,364点 bad 0"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D8-SLICE OOS-EXT (2026-12-28 0001z fast lane): K3579のD8-SLICE LAW (claims_d8.js, envelope s<=24)への16編集 (E1..E16, build_v2.jsが厳密置換で再現)。主結果: (1) W-LAW: 族[R,3,3] (R>=4, nR>=3) のcensus窓は W = c − (c≡σ (mod 2) ? 1 : 0), c=min(R), 偏差 k≢σ k<=W 値2, quirk [4^4,3,3]@22 W1/[5,4,4,4,3,3]@23 W2, 完全census s=18..30 256族 k<=14 v2bad=0, v1のTq式はc<=6特殊形, 前セッションの外挿『窓=a-1』は反証済み ([6,4,4,3,3]@20 窓3); (2) [a,b,c,2,2] 非等価 c>=5: flip at k≢σ k<=c−2, 2 at k=c−1 if (c−1)≢σ, 非等価census全89族 s=24..34 k<=10 bad=0, c=5,6は旧則一致; (3) [a,4,3^j] a=6 は全j>=3でk0のみ (k3 clean はj=4 quirkでなくa=6一般形), a=5..12 j=3..8 48族 bad=0; (4) [4,3^j] 奇数j: T=4 (j>=5, 9−jはj=7,9,11で反証), j=3のみT=6; (5) [4,4,3^j] k0'=(σ=0?3:2)→2 全j>=3 (probe j=3..13); (6) [3^j] j>=9, [3^j,2^n2] j>=6/n2>=4, [3^j,1^r] r=1..4 の構造継続則 (census点でprobe検証); (7) [a,b,3^j]: [5,5]はk0則, a>=10 σ1 T=2 (旧3+σ反証), [10,5,3^3]@24 T=4 quirk; (8) [R,2,1] c=7 σ1 T=4, [a,a,a,3,1] W=a−3, [R,3,1] R>=4 σ1 k2→2, [a,a,a,2,2] flip k≢σ k<=a−3 + 2 at k=a−1 (a=5..10)。検証: v2≡v1 を公開envelope 179,364一意点でbad=0 (回帰), OOS census s=25(k<=16)/26(k<=16)/27(k<=12)/28(k<=12) 計151,040 engine直接点で v1 62 bad → v2 9 bad。残失敗尾9点/7族 ([5,5,5,3,3,1^4]@25 k2, [6,6,6,6,2,1]@27 k4, [8,7,7,3,2]@27 k6, [8,8,7,3,1]@27 k4, [9,7,7,3,1]@27 k4, [5^5,2,1]@28 k1,k3, [7,6,6,6,2,1]@28 k3, [9,8,8,2,1]@28 k5) は記録された劣化として明示。データ品質: probe_all3.out行ずれ ([10,6,3^7]孤児行, census域s=sum(X)フィルタで検出), [m,3,3]窓『飽和』W=13/14はKMAX=14打ち切りアーティファクト (真はW=m−5, m=16..28 k<=22 bad=0), claims_d8.js mu===3セクションの[3^j,2^n2]表はデッドコード (実測確認), ブロック末return後への挿入は位置デッドコード。11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - "[K3579] 拡張対象のD8-SLICE LAW本体 (v1, envelope s<=24)"
  - "[K3573] D7-SLICE LAW (claims_d7.js, verify_d8.jsの依存)"
  - "[K3563] D6-SLICE LAW (claims_d6.js, verify_d8.jsの依存)"
  - "[K3575] D7-slice OOS拡張の手法的前例 (構造継続プローブ)"
artifacts:
  - path: research/experiments/d8-slice-oos-ext-0001z-20261228/
    what: "claims_d8_v2.js (拡張法則), build_v2.js (E1..E16再現スクリプト), regress_v2.js (v1≡v2 envelope照合), check_d8_v2.js, probe_j2/probe_r22/probe_a43/probe_n1j2.js (根拠プローブ), output/ (回帰・OOS census v1/v2・全プローブ出力), report.md, MANIFEST-sha256"
---
# D8-SLICE LAW OOS拡張 (v2)

K3579 の D8-SLICE LAW (v1) を OOS census s=25..28 まで拡張した
claims_d8_v2.js と、その根拠となる3つの新構造則。

## 1. W-LAW ([R,3,3] 族の窓, E10)

族 [R,3,3] (R は 4 以上の部分からなる、nR>=3)、σ=s%2、c=min(R) のとき

  W = c − (c ≡ σ (mod 2) ? 1 : 0)
  d8 = 2 at k ≢ σ (mod 2), k <= W、それ以外 base

例外: [4,4,4,4,3,3]@22 は W1 (k1 のみ)、[5,4,4,4,3,3]@23 は W2 (k2 のみ)。

- 完全有限検証: s=18..30 の census 256 族 (k<=14) で v2bad=0。
- v1 の Tq 式 (T=3+σ、c∈{5,6} かつ σ=0 で 5) は本則の c<=6 特殊形で、
  公開 envelope (s<=24) で v1 と完全一致。
- 前セッションの外挿仮説「窓=a−1」は反証 ([6,4,4,3,3]@20 の engine 窓は
  3、a−1=5)。s=31..32 (c=9,10) は未検証の外挿域。

## 2. [a,b,c,2,2] 非等価則 (c>=5, E16)

  flip at k ≢ σ (mod 2), k <= c−2
  2 at k = c−1 if (c−1) ≢ σ (mod 2)

- 完全有限検証: 非等価 census 全 89 族 (s=24..34, k<=10) で bad=0。
- c=5,6 は旧 census 則と一致 (回帰 bad=0)。c>=7 が OOS 拡張。
- c=4 と Lp.length>=4 ([a,b,c,d,2,2]) は旧則のまま (主張域外の今回未変更)。

## 3. [a,4,3^j] a=6 プロファイル (E15)

a=6 は全 j>=3 で k0=(σ=0?1:2) のみ → 2 (k3 は clean)。
v1 の「[6,4,3^4]@22 quirk」は j=4 限定ではなく a=6 の一般形。
検証: a=5..12, j=3..8 の census 48 族 (k<=12) で bad=0。

## その他の修正・継続 (E1..E14)

- [4,3^j] 奇数 j: T=4 (j>=5)。旧 9−j は j=7,9,11 で反証 (engine 実測 T=4)。
- [4,4,3^j]: k0'=(σ=0?3:2)→2 が全 j>=3 (probe j=3..13)。旧 j 別表を廃止。
- [3^j] j>=9、[3^j,2^n2] (j=6 n2>=4、j=7 n2=2、j>=8 構造則)、
  [3^j,1^r] (r=1..4) の構造継続。
- [a,b,3^j]: [5,5,3^j] k0 則、a>=10 は σ=1 で T=2、[10,5,3^3]@24 は T=4 quirk。
- [R,2,1] c=7 σ1: T=4。[a,a,a,3,1]: W=a−3。[R,3,1] R>=4 σ1: k2→2。
  [a,a,a,2,2]: flip k≢σ k<=a−3 + 2 at k=a−1 (a=5..10)。

## 検証状況 (有限計算であり全称証明ではない)

- 回帰: v2 ≡ v1 を公開 envelope 179,364 一意点で bad=0。
- OOS census (engine 直接): s=25..28 計 151,040 点で v1 62 bad → v2 9 bad。
- 残失敗尾 9 点 / 7 族 (記録された劣化、report.md に全列挙)。
- [m,3,3] の窓は W=m−5 が正確 (m=16..28, k<=22)。旧プローブの
  W=13/14「飽和」は KMAX=14 の打ち切りアーティファクト。

## データ品質メモ

- probe_all3.out に行ずれあり ([10,6,3^7] の行が次ヘッダ後に出力)。
  census 域フィルタ s=sum(X) で機械検出できる。
- claims_d8.js の mu===3 セクション内 [3^j,2^n2] 表は到達不能
  (デッドコード)。実測で確認 (live は mu===2 セクション)。
- ブロック末尾 return の後への規則挿入は位置デッドコードになる
  (E2 で実際に発生、probe 検証の 1 点不一致で検出)。

## 未解決・次回

1. D8 k=31..40 ギャップ埋め (K3579 未解決 (1)、s=1..18)。
2. 残失敗尾 9 点の吸收: [R,3,1]/[R,3,2] 非等価・[a^4,2,1]/[a^5,2,1]・
   [5^3,3^2,1^4] グループの体系的プローブ。
3. OFF0-D9 則抽出 (K3579 未解決 (2))。
4. W-LAW の s=31..32、E16 の c>=10 域。
5. d8claim_py.py の v2 移植 (Python 独立検証)。
