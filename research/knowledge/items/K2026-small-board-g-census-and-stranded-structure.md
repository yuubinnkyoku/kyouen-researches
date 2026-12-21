---
id: K2026
title: n=4〜6の全G_kセンサス（minSize=3）: k*(n)=5/7/8、n=6のG_9に296個のstranded極大10石（トリプルスター16成分を含む）、極大成分のスター和公式とD4軌道センサス
kind: computation
status: computed
topics:
- reconfiguration
- maximum-safe
- maximal-safe
aliases:
- small board G_k census
- k star values 5 7 8
- 296 stranded maximal-10
- triple star component
- 55 D4 orbits of stranded maximal-11
relations:
- type: depends_on
  target: K2024
  note: 前段（n=6/n=7、minSize=7/10）を minSize=3 まで延伸し「最小k」観察を修正
- type: depends_on
  target: K2025
  note: P(3)の全称成立により修正後の不変量は k*(n)=max{k:P(k)}
- type: related
  target: K0030
  note: 極大サイズ分布（n=4..6）と完全一致。別パイプラインによる独立再検証
- type: related
  target: K0029
  note: K_4=7・K_5=9・K_6=11 と一致
- type: related
  target: K0282
  note: 次の課題だった428個stranded極大11石の幾何学的特徴付け（55 D4軌道）を実行
- type: related
  target: K2027
  note: stranded全数の minBlock≥2 と臨界点定理
artifacts:
- path: research/experiments/small-board-g-census-20261209/README.md
  role: source
  note: 主張・方法・検証・限界
- path: research/experiments/small-board-g-census-20261209/output/n6-analysis.json
  role: certificate
  note: n=6 G_3..G_11 全成分センサス（G_3..G_5単一成分・G_9の296 stranded）
- path: research/experiments/small-board-g-census-20261209/output/n5-analysis.json
  role: certificate
  note: n=5 G_3..G_9
- path: research/experiments/small-board-g-census-20261209/output/n4-analysis.json
  role: certificate
  note: n=4 G_3..G_7
- path: research/experiments/small-board-g-census-20261209/output/n6-extract-9-stranded.json
  role: certificate
  note: stranded-10の296個（37 D4軌道×8）と成分サイズ {11:168, 21:40, 31:16}
- path: research/experiments/small-board-g-census-20261209/output/n7-stranded11-features.json
  role: certificate
  note: n=7 stranded-11の55 D4軌道と特徴量（bbox・境界・minBlock等）
- path: research/experiments/small-board-g-census-20261209/output/n6-extract-10-maxima.json
  role: certificate
  note: n=6 G_10 極大成分248個（58 D4軌道×8）
---

# n=4〜6の全G_kセンサスとstranded・極大成分構造

## 安全部分集合計数 c(k)（完全列挙）

n=4: 560 / 1,626 / 2,360 / 1,064 / 64（k=3..7）。
n=5: 2,300 / 11,824 / 37,272 / 59,192 / 35,208 / 5,172 / 100（k=3..9）。
n=6: 7,140 / 56,414 / 301,952 / 997,796 / 1,783,296 / 1,459,292 / 438,952 / 35,316 / 464（k=3..11）。
c(3)=C(P,3)（全三つ組は安全）。禁止四点組数 F_n=C(P,4)−c(4): F_4=194、F_5=826、F_6=2,491。

## P(k) と k*(n)

- n=4: P(k) は k=3,4,5 で成立、k=6（=K−1）で不成立（極大7石64個が2成分に分裂）。k*=5=K−2。
- n=5: P(k) は k=3..7 で成立、k=8（=K−1）で不成立（極大9石100個が44成分に分裂）。k*=7=K−2。
- n=6: P(k) は k=3..8 で成立、k=9（=K−2）で不成立（296 stranded極大10石）、k=10でも不成立
  （極大11石464個が248成分に分裂）。k*=8=K−3。G_3..G_5 は単一成分（5,080,622 / 5,073,482 / 5,017,068頂点）。
- n=7: P(9) 成立（K2024）、k*≥9（G_8未計算）。

P(k)の破れは2つの様式: (a) top手前でのstranded極大（n=6: K−2、n=7: K−4。n=4,5には発生なし）、
(b) K−1での極大成分分裂（全nで発生）。様式(a)の開始位置がnとともにK_nから遠ざかる。

## n=6 の stranded 極大10石（新結果）

G_9 の主成分外の size-10 は 296個、全て極大。成分は 168スター（K_{1,10}、11頂点）+
40ダブルスター（21頂点）+ **16トリプルスター（31頂点）**。トリプルスターは共通9点核 T に
3個の極大10点集合が載る構造（3+1+3×9=31）で、n=7 の 428（412スター+8ダブルスター）には現れない。
D4軌道は37個、全て size 8（対称軌道なし）。n=7 の 428 は55軌道（52×8 + 3×4、後者は stabilizer {e, r180}）。

## 極大成分のスター和公式（観測全クラスで厳密検証）

成分が2層（size k と k+1 のみ、size k+1 は全て極大）のとき、M を成分内の極大(k+1)集合族とすると
|C| = m(k+2) − Σ_T (t_T − 1)（m=|M|、t_T = k点部分集合 T を含む M の元の個数）。
代表成分で predicted=actual を全クラスで確認: n=4 G_6（m=32, Σ=36 → 220、2成分）、
n=5 G_8（m=1,2,4,5 → 10,19,37,43; 16+16+8+4成分）、n=6 G_10（m=1,2,5,7,11 → 12,23,56,75,117;
168+56+8+8+8成分、248成分に464極大）、n=6 G_9 stranded（m=1,2,3 → 11,21,31）、
n=7 G_10 stranded（m=1,2 → 12,23）。全頂点会計も一致（n=6 G_10: 30,492+5,288=35,780 等）。
H（極大隣接グラフ、辺=|S∩S'|=k）のスペクトル: n=4: 32頂点36辺; n=5: m=5で8辺;
n=6 G_10: m=5で5辺、m=7で10辺、m=11で16辺。

## D4軌道センサス（極大・最小極大）

- n=7 stranded-11: 55軌道（52×8 + 3×4）。特徴量: bbox 6×6が42軌道、境界石3..8、隅0..2、
  中心占有25/55軌道、minBlock 2（48軌道）/ 3（7軌道）。
- n=6 stranded-10: 37軌道×8。n=6 極大11石464: 58軌道×8。n=5 極大9石100: 13軌道（1×4+12×8）。
- n=4 極大7石64: 8軌道×8。G_6の2成分（各220頂点・32極大）に軌道は分割される
  （証人 [0,1,3,5,8,10,14] の8つのD4像のうち6つが同一成分）。
- 最小極大: n=5 5石4個・n=6 6石8個、いずれも単一D4軌道（K0030/K0111の主張を独立確認）。

## 交差検証

- 極大分布は K0030 と完全一致（別パイプライン: 本項目は avail バイトによる判定、K0030は包含極大列挙cpp）。
- n=6 の G_7..G_11 は既存ラン（batch-07・K2024）と bit-exact。5×5 は minSize=2/3/4 の3ランで一致。
- BAD表は N=4,5,6 で全 C(P,4) 組を独立Leibniz行列式と照合（不一致0）。証人39設定を純Python独立実装で
  安全・極大確認（ALL PASS）。g10.js の P<32 バグ（avail のファントムビット）を修正。n≥6 では元コードは正しく、
  K2024 の出版結果は不変。

## 限界

- n=4..6（と n=7 既存データの再解析）の有限計算。一般nへの外挿なし。
- k*(7) は下界のみ（G_8 は約1.1億頂点で in-RAM 解析不能、外部メモリ union-find は長期レーン）。
- スター和公式は2層成分に限る。Hグラフの同型分類は代表成分のみ。
- minBlock 対比のベースラインは系統抽出（n=7: 2,131/2,131,684、n=6: 3,000/30,492）。