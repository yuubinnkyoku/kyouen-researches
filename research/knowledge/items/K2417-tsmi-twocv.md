---
id: K2417
title: "K2416次課題(b)決着 TSMI-TWOCV: 2変種表{tsmxm,tsmixc_pos_2}はCV下でもOOS利得の89.0%を回収（CV 502,455・in-sample 90.5%とほぼ同等）してdeployable・OOS下では変種追加が過適合で4変種表CV 499,734が13変種表CV 499,847を113上回り出版順序5変種prefix {tsmxm,pos_2,pos_4,neg_1,neg_16}のCV 499,111がOOS最良（736上回る・W4曲線はsize 5で最小後上昇の非単調）・per-fold train-greedyはfold 4でneg_32を誤選択して劣化し実装順序は全censusから事前固定が正しい"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, cross-validation, oos, overfitting, implementation-order, greedy-chain, measurement, certificates]
aliases: [TSMI-TWOCV, TWOCV, TWO-VARIANT-CV, OOS-DEPLOYABILITY, FIXED-ORDER-CV]
relations:
  - {type: extends, target: K2416, note: "次課題(b)決着: 2変種表のCV測定とOOS転移・greedy鎖のfold安定性・出版順序の事前固定の検証"}
  - {type: extends, target: K2414, note: "U1 CV枠組み（fold=position_index%5）を(dm2,d2,wk)メニュー表に適用"}
  - {type: extends, target: K2411, note: "deployable表のサイズ選択にOOS制約を導入——in-sample最良13変種表はCV下で5変種prefixに劣る"}
artifacts:
  - {path: research/experiments/n11-tsmi-twocv-1915z-20261215/scripts/xc_twocv.py, role: measurement, note: "出版K2416 kit（xc_ktie.py・sha256 7d7407c7…）verbatim + part W（W1部分表CV・W2部分表floor・W3 per-fold train-greedy OOS曲線・W4出版順序固定OOS曲線）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-twocv-1915z-20261215/output/xctwocv-log.json, role: log, note: "XCTWOCV_OK checks=5,282,918 failures=0・part_o〜part_v（K2416全pin再現）+part_w・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-twocv-1915z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# two-variant table CV + OOS overfitting of variant additions (TSMI-TWOCV)

K2416 次課題 (b) の決着。出版 K2416 kit（xc_ktie.py）を
verbatim 再利用し、part T/U の per-pair record から part W
を組んだ。(c) は mount 必須のため本レーンでは実施不可。

## 設計

1. **W1**: 8 個の部分表（1/2/3/4/13 変種・floor 鎖系統の
   pos_16 系を含む）の in-sample メニューと CV メニュー
   （K2414 U1 枠組み: fold = position_index % 5・5 fold・
   train 4 fold で表を fit し残り 1 fold で評価・
   empty_train_groups は tsmxm 単一に fallback）の対。
2. **W2**: 同じ部分表の per-pair floor と headroom 回収率
   （全 13 変種 floor 440,234 との差 83,228 を分母）。
3. **W3**: per-fold train-greedy で順序を再 fit して 1 変種
   ずつ追加する OOS 曲線。
4. **W4**: 出版 in-sample greedy 順序（V3 メニュー鎖）を
   事前固定し per-group 表のみ fold fit する OOS 曲線。
   OOS 曲線は非単調になりうるため単調性検証は意図
   的に除外（開発中に一時入れた入れ子鎖単調性 check は
   非入れ子ペアで 5 件 FAIL し、明示的鎖 W_CHAIN_A/B/C
   に置き換えて閉じた）。

## 主結果

1. **2 変種表 {tsmxm, tsmixc_pos_2} は OOS でも
   deployable（K2416(b) 決着）**: CV メニュー 502,455
   （in-sample 493,333・inflation 9,122）。OOS 利得
   21,007 は 13 変種表の OOS 利得 23,615 の 89.0%
   （in-sample 90.5% とほぼ同等）。pos_2 の第 2 変種
   としての正しさは OOS でも維持（pos_16 は CV
   511,191 と 8,736 劣る）。
2. **OOS 下では変種追加が過適合**: 4 変種表 {tsmxm,
   pos_2, pos_4, neg_1} CV 499,734 は 13 変種表 CV
   499,847 を 113 上回る。in-sample では 13 変種が最良
   （490,182 < 491,279）だが CV で順序が逆転。
3. **出版順序 5 変種 prefix {tsmxm, pos_2, pos_4, neg_1,
   neg_16} が OOS 最良 CV 499,111**: W4 固定順序曲線
   [523462, 502455, 500520, 499734, 499111, 499432,
   499866, 499861, 499726, 499748, 499815, 499862,
   499847] は size 5 で最小を取り以降上昇（size 6 以降
   の追加は全て悪化）。size 4 値 499,734 は W1 の 4 変種
   表 CV と一致（同一部分表・同一手続きの交差検証）。
4. **実装順序は全 census から事前固定が正しい**: W3
   per-fold train-greedy は size 4 で 500,096・size 6
   で最小 499,623 に留まり、W4 固定順序（499,734 /
   499,111）にいずれも劣る。fold 4 の train-greedy は
   4 番目に neg_1 でなく neg_32 を選び OOS を悪化さ
   せる。順序の事前固定 + 表のみの fold fit が最も
   安定する。
5. **W2 floor 系統の対照**: {tsmxm,pos_2} floor 469,776
   （回収 64.5%）・{tsmxm,pos_2,pos_4} 465,605
   （69.5%）・{tsmxm,pos_2,pos_16} 458,268（78.3%）・
   {tsmxm,pos_2,pos_4,neg_1} 463,197（72.4%）・
   {tsmxm,pos_16} 464,068（71.4%）・{tsmxm,pos_16,
   neg_32} 449,854（88.4%）。表価値と per-pair 価値の
   系統差は CV 下でも保存。

## 検証

- K2416 kit 全 pin を同 run で再現（part O〜V・出版値
  hard pin: メニュー 490,182・floor 440,234・tsmxm 単一
  523,462・2 変種メニュー 493,333・greedy 初期順序）。
- part W 固有: W1 の 8 表 in-sample 値は V3 出版値と一
  致 pin・empty_train_groups 59 全表共通 pin・W2 floor
  再計算 pin・W3/W4 の size 1 == 523,462・size 13 ==
  all13 CV 499,847・W4 order == V3 出版順序 pin・
  W3 と W4 の size 2/3 一致。
- XCTWOCV_OK checks=5,282,918 failures=0・3 回
  byte-identical（run log sha256 25059b89…・JSON
  sha256 8f8ec7d8…・stderr 空・~35s/run）。
- 開発中バグ 2 件（checks で即検出・誤 PASS なし）:
  (a) heredoc 経由の print 挿入で 1 行のみ 8 スペース
  indent の SyntaxError→sed 修正。(b) W_SUBSETS を入れ
  子鎖と誤認した隣接単調性 check が非入れ子ペアで 5 件
  FAIL→明示的鎖 W_CHAIN_A/B/C へ修正。

## エピステミック状態と次課題

- 全測定は K2370〜K2416 と同一 229 合成 census（固定
  LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
  証明会計。CV は同一 census 内の位置分割（a-priori
  開示）での転移測定で、実 df-pn 局面への外挿は別課
  題。表・チェーンは sound な walk 順序の費用選択で
  soundness に影響しない。census fit で普遍定数では
  ない。
- 実装への含意: deployable 表は in-sample 最良の 13
  変種でなく 5 変種 prefix（順序事前固定）が OOS 最
  良。coordinator の表実装は「順序を全 census から事
  前固定し、per-group 表のみ fit する」設計にする。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。
- 次課題: (a) W4 曲線の fold 安定性——size 5 prefix の
  CV 499,111 の per-fold 分解と、fold 数（5→10）変更
  下での 499,111 / 499,734 / 499,847 の順位保存
  （census 内で測定可能）。
  【→ K2418 で決着: size 5 の
   優位は全 5 fold に分散
   （per-fold 差 −192/−21/
   −360/−31/−132）・K=3/5/10
   で size 5 が OOS 最小かつ
   all13 を下回るが K=7 では
   size 9（500,342）が最小で
   all13（500,437）が size 5
   （500,481）を上回り逆転—
   —「13 変種全実装は非最適」
   は全 K で頑健・最適 size
   の特定値は分割依存・L2O
   （train 3 fold）では
   argmin size が 3〜13 に
   不安定化（size 5 < all13
   は 8/10 分割）】
  (b) 実 df-pn 探索局面での
  5 変種 prefix 表の再フィット（mount 必須・
  K2416(c)/K2413(c)/K2414(c) と統合）。(c) closed 残差
  45,917 の per-pair 試行シミュレーション（K2416(d)
  と同課題・W2 floor は hindsight のみで per-pair 試
  行の費用対効果は未測定）。
  【→ K2424 で決着: pair/cell 順の回収
   曲線は集中が強い（90% が 5,257
   ペア・94.1% が 200 cells）が、train
   fold fitting による OOS cell
   targeting は失敗（K=5 saving 203 vs
   oracle 7,578・top-200 13,032 vs
   45,515・train-fitted 残差 46,406）
   =対象選定は hindsight 専攻で、表側
   の key 細分化（wk 3-key で残差
   41,571）のみが OOS safe】(d) winner mask 56 通りの
  幾何学的特徴付け（K2416(a) と同課題）。
  【→ K2424 で決着: 56 mask 全ての tt
   構成・k-span・特徴平均を K2422 と
   独立に測定（first-winner 集中 neg_1
   9,674・pos_1 6,641・(tsmxm) 単独
   2,663 は全 closed）。cross-sign
   3,538 は特徴分離不能（best 1D
   dp2≥2: 3,230・best 2D d2≥8∧wk≤3:
   3,249）。within-key 特徴 (g,nbd,dp2)
   の per-pair 矩形 rule は per-group 表
   に in-sample/OOS 両方で全面敗北
   （m2 CV 513,510 vs 502,455）】
